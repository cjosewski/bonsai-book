# 4. Blender essentials for CAD users

--8<-- "tested-on.md"

Blender was built for animation and visual effects, and its controls feel strange if you come from AutoCAD, Revit or Archicad. This chapter teaches the small part of Blender you need for BIM work: navigating, selecting, hiding, moving things precisely, snapping and measuring. It also covers the parts of Blender you should avoid in a Bonsai model.

Have any IFC model open while you read (the sample model from [Chapter 5](05-exploring-a-model/index.md) works well) and try each control as you go.

## The Viewport header

The strip across the top of the 3D Viewport is the **header**. From left to right, Blender's own controls are:

| Control | What it's for | In a Bonsai model |
| --- | --- | --- |
| **Editor type** | Changes the area into a different kind of editor | Leave it as 3D Viewport |
| **Mode** (Object Mode, Edit Mode and so on) | Blender's modes | Use Bonsai's IFC mode drop-down beside it instead, or ++tab++. Switching with Blender's drop-down can leave the IFC out of step |
| **View**, **Select**, **Add**, **Object** menus | Menu versions of most commands in this chapter | Bonsai adds its IFC items to the bottom of **Object** and the top of **Add**. Use those for IFC elements |
| **Transform Orientation** | Which axes ++g++ ++x++ and friends use: Global, Local and so on | Global is right for most building work |
| **Pivot Point** | What rotations and scales turn around | Median Point or 3D Cursor are the usual choices |
| **Snapping** (magnet) and its drop-down | See [Snapping](#snapping) | Bonsai adds a *Bonsai Snap Target* section |
| **Proportional Editing** | Drags nearby points along with the one you move | Turn it off |
| **Object Types Visibility** | Shows or hides whole kinds of object, such as cameras or empties | Handy for hiding drawing cameras |
| **Show Gizmo** | The navigation gizmo and the move, rotate and scale handles | Bonsai's parametric handles appear here too |
| **Overlays** | Grid, axes, outlines and other drawing aids | Bonsai adds a *Bonsai Decorators* section |
| **X-Ray** | See through surfaces | See [Seeing inside](#seeing-inside-hide-isolate-x-ray) |
| **Shading** (four spheres) | Wireframe, Solid, Material Preview and Rendered | Solid is best for modelling. Material Preview shows textures |

[Chapter 3](03-interface/index.md#the-viewport-header) describes what Bonsai adds to the header.

## Navigating the view

| Action | Mouse | Keyboard |
| --- | --- | --- |
| Orbit | Drag with ++middle-button++ | |
| Pan | ++shift++ + drag with ++middle-button++ | |
| Zoom | Scroll the wheel, or ++ctrl++ + drag with ++middle-button++ | |
| Zoom to selection | | ++numpad-decimal++ (*View › Frame Selected*) |
| Zoom to everything | | ++home++ (*View › Frame All*) |

Orbiting turns around the centre of the view. Zoom to an object with ++numpad-decimal++ first and later orbits turn around that object, which is usually what you want.

### Standard views

| View | Key | With ++ctrl++ |
| --- | --- | --- |
| Top (plan) | ++numpad-7++ | Bottom |
| Front | ++numpad-1++ | Back |
| Right | ++numpad-3++ | Left |
| Perspective ↔ orthographic | ++numpad-5++ | |
| Opposite side of current view | ++numpad-9++ | |

If you have no numeric keypad, use the **navigation gizmo** at the top right of the Viewport. Click an axis ball to look along it, drag the gizmo to orbit, drag the magnifier to zoom, drag the hand to pan, and click the grid icon to toggle perspective and orthographic. You can also turn on **Edit › Preferences › Input › Emulate Numpad**, which makes the number row act as a keypad.

![Screenshot 04-01 · The navigation gizmo, labelled](images/04-01-navigation-gizmo.png){ width="580" }

### Walking through a building

For interiors, select the **Explore** tool in the toolbar and press ++shift+w++ to enter walk mode. Move with ++w++ ++a++ ++s++ ++d++, look with the mouse, hold ++shift++ to go faster, and scroll to change speed. Click to stay where you are or press ++esc++ to go back to where you started.

## Seeing inside: hide, isolate, X-ray

| Action | Key | Menu |
| --- | --- | --- |
| Hide selected | ++h++ | *Object › Show/Hide › Hide Selected* |
| Hide everything *except* the selection | ++shift+h++ | *Object › Show/Hide › Hide Unselected* |
| Show everything again | ++alt+h++ | *Object › Show/Hide › Show Hidden Objects* |
| Look at the selection on its own | ++numpad-slash++ (again to return) | *View › Local View* |
| See through surfaces | ++alt+z++ | X-Ray button, top right of the Viewport |

![Screenshot 04-02 · FZK-Haus with X-Ray on](images/04-02-x-ray-on.png)

Hiding only affects what you see. It doesn't change the IFC.

## Selecting

| Action | How |
| --- | --- |
| Select one object | Click it |
| Add or remove from the selection | ++shift++ + click |
| Select everything visible | ++a++ |
| Select nothing | ++alt+a++ |
| Box select | Drag from empty space with the **Select Box** or **Explore** tool |

The last object you click is the **active** object, drawn in a lighter outline. The Properties panel shows data for the active object. When this book says "select the wall", it means make it the active object.

Clicking in the Viewport selects whole elements. In [Chapter 5](05-exploring-a-model/index.md) you'll use Bonsai's **Select** buttons, which pick every element of a class, type, container or material at once. That's usually faster than clicking.

## Moving things precisely

Blender transforms work differently from CAD commands. You press a key, move the mouse, and click to confirm. Precision comes from constraining and typing values *while* the transform is running.

1. Select the object.
2. Press ++g++ to move ("grab"), ++r++ to rotate or ++s++ to scale.
3. Optionally press ++x++, ++y++ or ++z++ to lock to that axis. Press the same key again to switch between global and local axes. Press ++shift++ with an axis key to lock to the *other two* axes instead.
4. Optionally type a number, such as `2.4`. It's in the project's units, so metres in a metric project.
5. Press ++enter++ or click to confirm, or ++esc++ / right-click to cancel.

So ++g++ ++z++ `3` ++enter++ moves the selection up three metres.

![Screenshot 04-03 · A move in progress: G, Z, 3 reads D: 3 m along global Z](images/04-03-a-typed-move-in-progress.png)

!!! warning "Scaling building elements"
    Don't use ++s++ to resize walls, slabs, columns or beams. Their size comes from IFC parameters: layer thicknesses, profiles, heights. IFC can't store a scaled object, so Bonsai resets the active element's scale back to 1 as soon as you change it. Other selected elements can still end up scaled, and the Properties panel then warns *Object scaling will be lost*. Part 3 shows the proper way to change each element's dimensions.

The *Geometry and Materials › Placement* panel in Properties shows and edits an element's exact position and rotation, if you'd rather type coordinates.

## Snapping

1. Click the **magnet** icon at the top centre of the Viewport, or press ++shift+tab++, to turn snapping on.
2. Open the drop-down next to it and choose what to snap to under **Snap Target**. Hold ++shift++ to pick more than one. **Vertex**, **Edge**, **Edge Center** and **Face** together work well for building work.
3. While moving something, hold ++ctrl++ to flip snapping on or off temporarily.

Further down the same drop-down, a **Bonsai Snap Target** section sets what Bonsai's own creation tools (Wall, Slab and so on) snap to. Part 3 covers it.

![Screenshot 04-04 · The snapping drop-down with Vertex, Edge, Face and Edge Center selected](images/04-04-snap-targets.png){ width="350" }

## Measuring

1. Turn on snapping as above.
2. Select the **Measure** tool from the toolbar (the ruler icon).
3. Drag from the first point to the second. Press ++x++, ++y++ or ++z++ while dragging to lock the line to an axis.
4. To remove a measurement, click one of its ends and press ++delete++.

![Screenshot 04-05 · The Measure tool showing the external wall is 10 m long](images/04-05-a-measurement.png){ width="850" }

For an element's overall size, see *Geometry and Materials › Placement › Derived Coordinates*. Measurements are only on screen. They aren't saved to the IFC.

## Where Bonsai changes Blender's keys

Some Blender operations, such as duplicating, deleting and joining, would leave the IFC data out of step if they ran unchanged. Bonsai replaces their hotkeys with IFC-aware versions. Over the 3D Viewport, in Object Mode:

| Key | In Bonsai |
| --- | --- |
| ++g++ | **IFC Move**. Behaves like Blender's ++g++, and also picks up every part of an assembly, so a stair moves with its railings |
| ++shift+d++ | **IFC Duplicate**: copies the selected elements as new IFC elements, each with a new `GlobalId`, then moves them |
| ++alt+d++ | **IFC Duplicate Linked**: copies that share their shape with the original |
| ++ctrl+shift+d++ | **IFC Duplicate and Move Linked Aggregate**: copies a whole assembly so that the copies stay linked to it |
| ++ctrl+j++ | **IFC Join**: joins the selected elements' shapes into the active one |
| ++ctrl+v++ | **IFC Paste**: pastes copied objects, without their IFC data |
| ++x++ | **IFC Delete**, after asking |
| ++delete++ | **IFC Delete** without asking |
| ++shift+x++ and ++shift+delete++ | **IFC Delete** from every scene, not just this one |
| ++tab++ | Steps through Bonsai's interaction modes: from IFC Object Mode to IFC Item Mode to IFC Edit Mode ([Chapter 3](03-interface/index.md#the-viewport-header)) |
| ++space++ | **IFC Direct Profile Edit**: goes straight into editing an element's profile or axis, or back out again |
| ++esc++ | Steps back out: leaves Item or Edit Mode without saving, hides openings you were editing, and cancels a parametric edit in progress |

In Edit Mode, ++tab++ saves your edits and returns to Object Mode, ++space++ does the same as above, and ++p++ opens **IFC Separate**.

Anywhere:

| Key | In Bonsai |
| --- | --- |
| ++ctrl+n++ | The **New Project** menu ([Chapter 3](03-interface/index.md#blenders-own-file-items)) |
| ++ctrl+s++ | **Save IFC Project** |
| ++ctrl+tab++ | Over the Properties panel, switches between the last two tabs |

Over the Outliner, ++x++ and ++delete++ run **IFC Delete**, and ++ctrl+v++ runs **IFC Paste**.

The complete list is in the [hotkeys appendix](../appendices/hotkeys.md). **Use the hotkeys rather than hunting for the same command in Blender's menus.** The menu entry may run Blender's original, which doesn't know about IFC. Where Bonsai has a menu version, it's labelled with **IFC**, such as *Object › IFC Duplicate Objects*.

## Blender features to avoid in a Bonsai model

Your model is stored as IFC, and IFC has no place for some Blender features. Use them on IFC elements and the result may not save, or may be lost the next time you open the file:

- **Modifiers** (Array, Mirror, Boolean, Bevel…). Bonsai has its own IFC-native tools for arrays, openings and Booleans.
- **Sculpting** and other mesh-deformation modes.
- **Animation keyframes.** Construction sequencing uses IFC work schedules instead (Part 6).
- **Blender materials applied directly.** Use IFC materials and styles (Part 4), which Bonsai turns into Blender materials for you.

!!! note "Why it works this way"
    Anything you see in the Viewport should be something that exists in the IFC. When a Blender-only feature changes what's on screen, the screen and the file disagree. You'll find out when someone else opens your IFC and sees something different.

Plain Blender objects that aren't IFC elements, such as a reference mesh or a camera for a render, are fine in your scene. They just won't be saved in the IFC.

Next: [Exploring an IFC model](05-exploring-a-model/index.md).
