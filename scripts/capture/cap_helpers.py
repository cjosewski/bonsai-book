"""Helpers for capturing screenshots from a running Blender with Bonsai.

Load them in the capture Blender (through its Python Console or a remote-control
add-on) with:

    import sys, importlib
    sys.path.insert(0, r"<path to scripts/capture>")
    import cap_helpers as C

Bonsai's load_project(should_start_fresh_session=True) starts a new Blender
session, so import the module again after opening a project.

Licence: GPL-3.0-or-later.
"""
import os

import bpy

# Raw full-window captures go here. The folder is git-ignored.
OUT = os.path.join(os.path.dirname(__file__), "..", "..", ".capture")


def _ws():
    win = bpy.context.window_manager.windows[0]
    return win, win.screen


def _area(area_type):
    win, screen = _ws()
    return [a for a in screen.areas if a.type == area_type][0]


def _region(area):
    return [r for r in area.regions if r.type == "WINDOW"][0]


def redraw():
    """Redraw the whole window once, so the next screenshot is current."""
    win, screen = _ws()
    with bpy.context.temp_override(window=win, screen=screen):
        bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)


def shot(name):
    """Save a screenshot of the whole window as .capture/<name>.png."""
    path = os.path.join(OUT, name + ".png")
    win, screen = _ws()
    with bpy.context.temp_override(window=win, screen=screen, area=screen.areas[0]):
        bpy.ops.screen.screenshot(filepath=path)
    return path


def shot_later(name, seconds=1.5):
    """Screenshot after a delay. Blender animates panels opening, so a shot taken
    in the same call as a layout change can catch panels overlapping."""

    def later():
        redraw()
        shot(name)
        return None

    bpy.app.timers.register(later, first_interval=seconds)


def tab(name):
    """Show a Bonsai tab (PROJECT, OBJECT, GEOMETRY, QUALITY, ...) in the Properties editor."""
    win, screen = _ws()
    for i, area in enumerate(screen.areas):
        if area.type == "PROPERTIES":
            area.spaces[0].context = "SCENE"
            screen.BIMAreaProperties[i].tab = name


def wide(name):
    """Turn the 3D Viewport into a wide Properties editor on a Bonsai tab, for panels
    whose content is cut off at the normal width. Undo with unwide()."""
    win, screen = _ws()
    i = [k for k, a in enumerate(screen.areas) if a.type == "VIEW_3D"][0]
    area = screen.areas[i]
    area.type = "PROPERTIES"
    area.spaces[0].context = "SCENE"
    screen.BIMAreaProperties[i].tab = name
    with bpy.context.temp_override(window=win, area=area, region=_region(area)):
        for _ in range(30):
            bpy.ops.view2d.scroll_up(page=True)
    bpy.app.driver_namespace["wide_index"] = i
    return area


def wscroll(dy):
    """Scroll the wide Properties editor by about 10 px per unit; negative scrolls up."""
    win, screen = _ws()
    area = screen.areas[bpy.app.driver_namespace.get("wide_index", 1)]
    with bpy.context.temp_override(window=win, area=area, region=_region(area)):
        (bpy.ops.view2d.scroll_down if dy > 0 else bpy.ops.view2d.scroll_up)(deltay=abs(dy))


def unwide():
    win, screen = _ws()
    screen.areas[bpy.app.driver_namespace.get("wide_index", 1)].type = "VIEW_3D"


def v3():
    """The window, 3D Viewport area and its main region, for context overrides."""
    win, screen = _ws()
    area = _area("VIEW_3D")
    return win, area, _region(area)


def clone_panel(cls, new_idname, parent=None):
    """A copy of a panel class that starts open. Unregister the original, register the
    clone, take the shot, then swap back. Pass parent to re-attach child panels."""
    attributes = {k: v for k, v in cls.__dict__.items() if k not in ("__dict__", "__weakref__", "bl_rna")}
    attributes["bl_idname"] = new_idname
    attributes["bl_options"] = set()
    if parent:
        attributes["bl_parent_id"] = parent
    return type(cls.__name__ + "_cap", (bpy.types.Panel,), attributes)
