"""Static inventory of the Bonsai UI from its source tree.

Usage: python3 bonsai_inventory.py <path to src/bonsai/bonsai> <out.json>

Reads the source with ast (nothing is imported or run) and records panels,
toolbar tools, menus, operators and property groups, with the labels and
tooltips a user sees. Panel draw methods are scanned for the operators and
properties they reference, directly or through helper methods and functions
in the same file.

Licence: GPL-3.0-or-later.
"""

import ast
import json
import pathlib
import sys


def const(node):
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        left, right = const(node.left), const(node.right)
        if isinstance(left, str) and isinstance(right, str):
            return left + right
        return None
    if isinstance(node, ast.JoinedStr):
        return "".join(v.value if isinstance(v, ast.Constant) else "{…}" for v in node.values)
    return None


def kw(call, name):
    for k in call.keywords:
        if k.arg == name:
            return const(k.value)
    return None


def class_attrs(cls):
    out = {}
    for st in cls.body:
        if isinstance(st, ast.Assign) and len(st.targets) == 1 and isinstance(st.targets[0], ast.Name):
            v = const(st.value)
            if v is None and isinstance(st.value, (ast.Set, ast.Tuple, ast.List)):
                v = [const(e) for e in st.value.elts]
            if v is not None:
                out[st.targets[0].id] = v
    return out


def bases(cls):
    names = []
    for b in cls.bases:
        if isinstance(b, ast.Name):
            names.append(b.id)
        elif isinstance(b, ast.Attribute):
            names.append(b.attr)
    return names


PROP_TYPES = {
    "BoolProperty", "IntProperty", "FloatProperty", "StringProperty", "EnumProperty",
    "PointerProperty", "CollectionProperty", "FloatVectorProperty", "IntVectorProperty",
    "BoolVectorProperty",
}


def annotations(cls):
    props = []
    for st in cls.body:
        if isinstance(st, ast.AnnAssign) and isinstance(st.target, ast.Name) and isinstance(st.annotation, ast.Call):
            f = st.annotation.func
            fname = f.id if isinstance(f, ast.Name) else getattr(f, "attr", None)
            if fname in PROP_TYPES:
                p = {"attr": st.target.id, "type": fname.replace("Property", "")}
                for k in ("name", "description", "default", "subtype", "unit"):
                    v = kw(st.annotation, k)
                    if v is not None:
                        p[k] = v
                items = [k.value for k in st.annotation.keywords if k.arg == "items"]
                if items and isinstance(items[0], (ast.List, ast.Tuple)):
                    p["items"] = [
                        [const(x) for x in e.elts][:3]
                        for e in items[0].elts
                        if isinstance(e, ast.Tuple)
                    ]
                opts = kw(st.annotation, "options")
                props.append(p)
    return props


def ui_refs(func_nodes):
    ops, props, labels = [], [], []
    for fn in func_nodes:
        for n in ast.walk(fn):
            if not isinstance(n, ast.Call):
                continue
            fname = n.func.id if isinstance(n.func, ast.Name) else getattr(n.func, "attr", None)
            if fname == "prop_with_search" and len(n.args) >= 3:
                attr = const(n.args[2])
                if attr:
                    props.append({"prop": attr, "text": kw(n, "text")})
                continue
            if fname == "add_layout_hotkey_operator" and len(n.args) >= 3:
                text, hotkey = const(n.args[1]), const(n.args[2])
                desc = const(n.args[3]) if len(n.args) >= 4 else kw(n, "description")
                if text:
                    ops.append({"op": "hotkey", "text": text, "hotkey": hotkey, "description": desc or None})
                continue
            if fname in ("draw_attributes", "draw_attribute") and n.args:
                labels.append("[IFC attributes]")
                continue
            if not isinstance(n.func, ast.Attribute):
                continue
            a = n.func.attr
            if a in ("operator", "operator_menu_enum") and n.args:
                idn = const(n.args[0])
                if idn:
                    ops.append({"op": idn, "text": kw(n, "text"), "icon": kw(n, "icon")})
            elif a in ("prop", "prop_search", "prop_enum", "prop_menu_enum") and len(n.args) >= 2:
                attr = const(n.args[1])
                if attr:
                    props.append({"prop": attr, "text": kw(n, "text")})
            elif a == "label":
                t = kw(n, "text") or (const(n.args[0]) if n.args else None)
                if t:
                    labels.append(t)
    return ops, props, labels


def called_names(fn):
    names = set()
    for n in ast.walk(fn):
        if isinstance(n, ast.Call):
            if isinstance(n.func, ast.Name):
                names.add(n.func.id)
            elif isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name) and n.func.value.id in ("self", "cls"):
                names.add(n.func.attr)
    return names


def closure(start, methods, funcs):
    seen, todo, nodes = set(), [start], []
    while todo:
        fn = todo.pop()
        if id(fn) in seen:
            continue
        seen.add(id(fn))
        nodes.append(fn)
        for name in called_names(fn):
            for pool in (methods, funcs):
                if name in pool:
                    todo.append(pool[name])
    return nodes


def tool_ui(start, own_methods, tree, funcs):
    """Operators and settings a toolbar tool's header can show. draw_settings often hands over to
    UI classes in the same file (CreateObjectUI.draw and so on); each of those is its own group."""
    classes = {n.name: {m.name: m for m in n.body if isinstance(m, ast.FunctionDef)}
               for n in ast.walk(tree) if isinstance(n, ast.ClassDef)}
    groups = {}

    def handed_to(fn):
        out = []
        for n in ast.walk(fn):
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name):
                owner = n.func.value.id
                if owner in classes and n.func.attr in classes[owner] and owner not in ("self", "cls"):
                    out.append(owner)
        return out

    own = closure(start, own_methods, funcs)
    ops, props, labels = ui_refs(own)
    groups["(tool)"] = {"ops": ops, "props": props}
    for fn in own:
        for owner in handed_to(fn):
            if owner in groups:
                continue
            methods = classes[owner]
            nodes = closure(methods.get("draw") or next(iter(methods.values())), methods, funcs)
            ops, props, labels = ui_refs(nodes)
            groups[owner] = {"ops": ops, "props": props}
    return groups


def main(root, out):
    root = pathlib.Path(root)
    inv = {"panels": [], "operators": [], "tools": [], "menus": [], "property_groups": []}
    for path in sorted(root.rglob("*.py")):
        rel = str(path.relative_to(root))
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"))
        except SyntaxError:
            continue
        funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
        for cls in [n for n in ast.walk(tree) if isinstance(n, ast.ClassDef)]:
            b = bases(cls)
            at = class_attrs(cls)
            methods = {n.name: n for n in cls.body if isinstance(n, ast.FunctionDef)}
            doc = ast.get_docstring(cls)
            if "Panel" in b or at.get("bl_region_type") and "bl_label" in at and "draw" in methods and "Operator" not in b:
                if "Menu" in b or "WorkSpaceTool" in b:
                    pass
                else:
                    nodes = closure(methods["draw"], methods, funcs) if "draw" in methods else []
                    if "draw_header" in methods:
                        nodes += closure(methods["draw_header"], methods, funcs)
                    ops, props, labels = ui_refs(nodes)
                    inv["panels"].append({
                        "class": cls.name, "file": rel, **{k: at[k] for k in at if k.startswith("bl_") or k == "bim_tab_name"},
                        "ops": ops, "props": props, "labels": labels,
                    })
                    continue
            if "Menu" in b:
                nodes = closure(methods["draw"], methods, funcs) if "draw" in methods else []
                ops, props, labels = ui_refs(nodes)
                inv["menus"].append({"class": cls.name, "file": rel, **{k: at[k] for k in at if k.startswith("bl_")}, "ops": ops, "props": props})
            elif "WorkSpaceTool" in b or (str(at.get("bl_idname", "")).endswith("_tool") and "bl_label" in at and "Operator" not in b):
                entry = {"class": cls.name, "file": rel, "bases": b, **{k: at[k] for k in at if k.startswith("bl_")}, "doc": doc}
                if "ifc_element_type" in at:
                    entry["ifc_element_type"] = at["ifc_element_type"]
                tool_methods = {n.name: n for n in cls.body if isinstance(n, ast.FunctionDef)}
                if "draw_settings" in tool_methods:
                    entry["ui"] = tool_ui(tool_methods["draw_settings"], tool_methods, tree, funcs)
                inv["tools"].append(entry)
            elif isinstance(at.get("bl_idname"), str) and "." in at["bl_idname"] and ("Operator" in b or "bl_label" in at):
                inv["operators"].append({
                    "class": cls.name, "file": rel, "idname": at["bl_idname"], "label": at.get("bl_label"),
                    "description": at.get("bl_description") or doc, "options": at.get("bl_options"),
                    "bases": b, "props": annotations(cls),
                })
            elif "PropertyGroup" in b:
                inv["property_groups"].append({"class": cls.name, "file": rel, "props": annotations(cls)})
    pathlib.Path(out).write_text(json.dumps(inv, indent=1, ensure_ascii=False))
    for k, v in inv.items():
        print(k, len(v))


if __name__ == "__main__":
    main(*sys.argv[1:])
