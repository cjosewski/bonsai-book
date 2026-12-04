# 4. Blender essentials for CAD users

--8<-- "tested-on.md"

Blender was built for animation and visual effects, and its controls feel strange if you come from AutoCAD, Revit or Archicad. This chapter teaches the small part of Blender you need for BIM work: navigating, selecting, hiding, moving things precisely, snapping and measuring. It also covers the parts of Blender you should avoid in a Bonsai model.

Have any IFC model open while you read (the sample model from [Chapter 5](05-exploring-a-model.md) works well) and try each control as you go.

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

!!! screenshot "Screenshot 04-01 · Navigation gizmo"
    **File:** `images/04-01-navigation-gizmo.png`  
    **Setup:** Any model, default viewport.  
    **Frame:** Top-right corner of the Viewport: axis gizmo, zoom, pan, camera and perspective/orthographic buttons. Label each.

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

!!! screenshot "Screenshot 04-02 · X-Ray on"
    **File:** `images/04-02-x-ray-on.png`  
    **Setup:** FZK-Haus, perspective view from outside, X-Ray on.  
    **Frame:** Viewport, with the X-Ray button visible and highlighted.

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

Clicking in the Viewport selects whole elements. In [Chapter 5](05-exploring-a-model.md) you'll use Bonsai's **Select** buttons, which pick every element of a class, type, container or material at once. That's usually faster than clicking.

## Moving things precisely

Blender transforms work differently from CAD commands. You press a key, move the mouse, and click to confirm. Precision comes from constraining and typing values *while* the transform is running.

1. Select the object.
2. Press ++g++ to move ("grab"), ++r++ to rotate or ++s++ to scale.
3. Optionally press ++x++, ++y++ or ++z++ to lock to that axis. Press the same key again to switch between global and local axes. Press ++shift++ with an axis key to lock to the *other two* axes instead.
4. Optionally type a number, such as `2.4`. It's in the project's units, so metres in a metric project.
5. Press ++enter++ or click to confirm, or ++esc++ / right-click to cancel.

So ++g++ ++z++ `3` ++enter++ moves the selection up three metres.

!!! screenshot "Screenshot 04-03 · A typed move in progress"
    **File:** `images/04-03-a-typed-move-in-progress.png`  
    **Setup:** First-project column from Chapter 6 selected; G, Z, 3 pressed but not confirmed.  
    **Frame:** Viewport showing the Z axis line and the header text with the typed value (`D: 3 m` or similar).

!!! warning "Scaling building elements"
    Don't use ++s++ to resize walls, slabs, columns or beams. Their size comes from IFC parameters: layer thicknesses, profiles, heights. Scaling the Blender object puts the two out of step. Part 3 shows the proper way to change each element's dimensions.

The *Geometry and Materials › Placement* panel in Properties shows and edits an element's exact position and rotation, if you'd rather type coordinates.

## Snapping

1. Click the **magnet** icon at the top centre of the Viewport, or press ++shift+tab++, to turn snapping on.
2. Open the drop-down next to it and choose what to snap to. Hold ++shift++ to pick more than one. **Vertex**, **Edge**, **Edge Center** and **Face** together work well for building work.
3. While moving something, hold ++ctrl++ to flip snapping on or off temporarily.

!!! screenshot "Screenshot 04-04 · Snap targets"
    **File:** `images/04-04-snap-targets.png`  
    **Setup:** Snap drop-down open with Vertex, Edge, Edge Center and Face selected.  
    **Frame:** Magnet icon and open drop-down.

## Measuring

1. Turn on snapping as above.
2. Select the **Measure** tool from the toolbar (the ruler icon).
3. Drag from the first point to the second. Press ++x++, ++y++ or ++z++ while dragging to lock the line to an axis.
4. To remove a measurement, click one of its ends and press ++delete++.

!!! screenshot "Screenshot 04-05 · A measurement"
    **File:** `images/04-05-a-measurement.png`  
    **Setup:** FZK-Haus, top view, Measure tool active, one measurement across a room snapped wall to wall.  
    **Frame:** Viewport around the measurement, with the length label readable.

For an element's overall size, see *Geometry and Materials › Placement › Derived Coordinates*. Measurements are only on screen. They aren't saved to the IFC.

## Where Bonsai changes Blender's keys

Some Blender operations, such as duplicating, deleting and joining, would leave the IFC data out of step if they ran unchanged. Bonsai replaces their hotkeys with IFC-aware versions:

| Key | In Bonsai |
| --- | --- |
| ++shift+d++ | IFC duplicate (creates a new IFC element with a new `GlobalId`) |
| ++alt+d++ | IFC duplicate linked |
| ++x++ / ++delete++ | IFC delete (++delete++ without confirmation) |
| ++ctrl+j++ | IFC join |
| ++tab++ | Bonsai's own edit mode (what you can edit depends on the element; see Part 3) |
| ++ctrl+s++ | Save the IFC project |

The complete list is in the [hotkeys appendix](../appendices/hotkeys.md). **Use the hotkeys rather than hunting for the same command in Blender's menus.** The menu entry may run Blender's original, which doesn't know about IFC.

## Blender features to avoid in a Bonsai model

Your model is stored as IFC, and IFC has no place for some Blender features. Use them on IFC elements and the result may not save, or may be lost the next time you open the file:

- **Modifiers** (Array, Mirror, Boolean, Bevel…). Bonsai has its own IFC-native tools for arrays, openings and Booleans.
- **Sculpting** and other mesh-deformation modes.
- **Animation keyframes.** Construction sequencing uses IFC work schedules instead (Part 6).
- **Blender materials applied directly.** Use IFC materials and styles (Part 4), which Bonsai turns into Blender materials for you.

!!! note "Why it works this way"
    Anything you see in the Viewport should be something that exists in the IFC. When a Blender-only feature changes what's on screen, the screen and the file disagree. You'll find out when someone else opens your IFC and sees something different.

Plain Blender objects that aren't IFC elements, such as a reference mesh or a camera for a render, are fine in your scene. They just won't be saved in the IFC.

Next: [Exploring an IFC model](05-exploring-a-model.md).
