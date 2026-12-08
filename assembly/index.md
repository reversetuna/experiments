# Frame Assembly

!!! note "Draft"
    The assembly order and the fasteners on this page are assumed. They have not been checked on a real build.

## Intro

The purpose of this work instruction is to explain the assembly process for the frame. The frame is the `work-plate`, the four extrusions around it, the two Y linear rails, and the two Y motors.

Left and right are named from the front of the machine. The Y motors are at the back.

![The assembled frame with each part labeled](img/00-overview.png)

## Parts

| Part | Quantity |
| --- | --- |
| `work-plate` | 1 |
| `vslot-extrusion-20mmx80mmx600mm` | 2 |
| `vslot-extrusion-20mmx20mmx600mm` | 2 |
| `MGN12-600mm` | 1 |
| `MGN12H-550mm` | 1 |
| `y-gantry-endcap` | 2 |
| `y-motor-mounting-bracket` | 2 |
| `y-motor-mounting-plate` | 2 |
| `NEMA17-stepper` | 2 |

## Mount Y Extrusions

- Place the `work-plate` on the bench with the bent flanges pointing down
- Stand a `vslot-extrusion-20mmx80mmx600mm` on the left edge of the `work-plate`, with the 80 mm side vertical
	- The outer face of the extrusion is flush with the edge of the `work-plate`
	- The extrusion overhangs the `work-plate` by 40 mm at the front and 40 mm at the back
- Fasten the extrusion from below through the holes along the edge of the `work-plate` with `M5x8-bolt` and `M5-t-nut`
- Repeat for the right edge

![The two 20x80 extrusions above the work plate](img/01-y-extrusions.png)

## Add Front And Back Extrusions

- Slide a `vslot-extrusion-20mmx20mmx600mm` under the front ends of the two Y extrusions until it touches the front edge of the `work-plate`
	- The top of the extrusion is level with the top of the `work-plate`
- Fasten each end to the Y extrusion above it with an `M5x25-bolt` and `M5-t-nut`
- Repeat at the back with the second `vslot-extrusion-20mmx20mmx600mm`

![The front and back 20x20 extrusions next to the frame](img/02-crossbars.png)

## Install Linear Rails

- Place the `MGN12-600mm` rail on top of the left Y extrusion, centered over the top slot
- Place the `MGN12H-550mm` rail on top of the right Y extrusion
- Fasten each rail with an `M3x8-bolt` and `M3-t-nut` in every hole. Leave the bolts loose for now

	!!! info "The rails are tightened later, after the X gantry is installed, so the two rails end up parallel."

![The two linear rails above the Y extrusions](img/03-linear-rails.png)

## Install Y Gantry Endcaps

- Slide a `y-gantry-endcap` over the front end of the left Y extrusion
	- The endcap covers the top half of the end of the extrusion
- Fasten the endcap with an `M5x10-bolt` through the hole in its front face
- Repeat on the right Y extrusion

![The Y gantry endcap in front of the left Y extrusion](img/04-endcap.png)

## Install Y Motor Mounts

- Place a `y-motor-mounting-bracket` against the outer face of the left Y extrusion, flush with the back end
- Fasten the bracket to the side slots of the extrusion with 2x `M5x16-bolt` and `M5-t-nut`
- Place a `y-motor-mounting-plate` against the back end of the extrusion, with the motor opening on top and the flange pointing down
- Fasten the flange of the plate to the back face of the bracket with 2x `M3x8-bolt`
- Repeat on the right Y extrusion

![The Y motor mounting bracket and plate next to the back end of the left Y extrusion](img/05-motor-mount.png)

## Install Y Motors

- Lift a `NEMA17-stepper` up into the `y-motor-mounting-plate` from below, with the shaft pointing up through the opening
	- The connector on the motor faces away from the `work-plate`
- Fasten the motor to the plate from above with 4x `M3x8-bolt`
- Repeat on the right side

![The stepper motor below the Y motor mounting plate](img/06-motor.png)

## Quality Checks

- Both Y extrusions are flush with the left and right edges of the `work-plate`
- Each Y extrusion overhangs the `work-plate` by 40 mm at the front and at the back
- The front and back extrusions touch the edges of the `work-plate` and sit level with its top
- Both motor shafts point up
- The completed frame matches the image shown below

![The completed frame seen from the back](img/07-finished.png)

## Image Pipeline

Every image on this page is rendered from a FreeCAD assembly file by a script, then labeled by a second script. One JSON file holds the settings for every image, so the images can be rendered again when the CAD or the instructions change. This section holds everything needed to repeat the process on another assembly, including the full source of every file.

### Overview

1. `shots.json` describes each image: view direction, visible parts, highlighted parts, explode offsets, and labels.
2. `render.py` runs inside FreeCAD. For each shot it sets visibility, color and part positions, sets the camera, saves a plain render, and writes a small data file with the pixel position of every label anchor.
3. `annotate.py` runs in plain Python. It draws the explode arrows, leader lines and labels on top of each render and writes the finished image.
4. `build_page.py` converts `index.md` to `index.html`.

The files are in the `pipeline` folder next to this page: [shots.json](pipeline/shots.json), [render.py](pipeline/render.py), [annotate.py](pipeline/annotate.py), [build_page.py](pipeline/build_page.py), [page.html](pipeline/page.html). Their full contents are also at the end of this section.

### Environment

The images were made on Linux (x86_64) with this setup. It has not been run on macOS or Windows.

- FreeCAD 26.3 from conda-forge, installed with micromamba into its own environment together with Python 3.12. The micromamba program itself is a single file inside the `micromamba` package on conda-forge
- Python packages in the same environment: `pillow`, `fonttools`, `brotli`, `markdown`
- `xvfb-run`, which gives FreeCAD a virtual display on a machine with no screen
- The Figtree font file from this site, `../assets/fonts/figtree.woff2`

```
micromamba create -y -n fc -c conda-forge freecad=26.3 python=3.12 pillow
micromamba run -n fc pip install fonttools brotli markdown
```

The script must be run with the FreeCAD GUI executable (`freecad`), not `freecadcmd`. The 3D view only exists in the GUI, and `saveImage` needs the 3D view. On a machine with no screen, wrap the command in `xvfb-run`.

The assembly file links to one file per part. All linked files must be present at the same relative paths as on the original machine, or the links do not load.

### Commands

Run these from the folder that holds `index.md`, with the environment active. `CAD_MODEL` is the path to the assembly file.

```
CAD_MODEL=/path/to/assembly.FCStd CAD_SHOTS=$PWD/pipeline/shots.json CAD_OUT=$PWD/pipeline/render xvfb-run -a -s "-screen 0 1920x1200x24" freecad pipeline/render.py
python pipeline/annotate.py pipeline/render img ../assets/fonts/figtree.woff2 pipeline/shots.json
python pipeline/build_page.py
```

- `CAD_SHOTS` and `CAD_OUT` must be absolute paths
- Set `CAD_ONLY` to a comma separated list of shot names to render only those shots
- `render.py` writes its progress and any error to `render.log` inside `CAD_OUT`. FreeCAD's own console output is not useful, so read that file
- `render.py` ends with `os._exit(0)`, which closes FreeCAD without saving anything and without the unsaved changes prompt
- Rendering all eight shots takes well under three minutes. Wrap the command in `timeout 170` so a hang does not block forever

### Shots File

`shots.json` has three top level keys.

| Key | Meaning |
| --- | --- |
| `assembly` | Internal name of the assembly object in the file. FreeCAD names the first one `Assembly` |
| `defaults` | Settings shared by all shots |
| `shots` | List of shots, one per image |

Keys in `defaults`:

| Key | Meaning |
| --- | --- |
| `size` | Finished image size in pixels, `[width, height]` |
| `supersample` | The render is made this many times larger and scaled down, which smooths the edges. `2` is used here |
| `margin` | Empty space around the fitted parts, as a fraction of the view. `0.12` adds 12 percent |
| `background` | Passed to FreeCAD's `saveImage`. `Transparent` or `White` |
| `style.body` | Color of normal parts |
| `style.highlight` | Color of highlighted parts |
| `style.highlight_glow` | Fraction of the highlight color added as emissive light, so highlighted parts stay bright on their shaded faces |
| `style.ghost` and `style.ghost_transparency` | Color and transparency (0 to 1) of ghosted parts |
| `style.edge` and `style.edge_width` | Color and width of part edges. The width is in pixels of the large render, so `2.0` with `supersample` 2 gives 1 pixel edges |
| `style.paper` | Color placed behind the finished image and behind each label. Match it to the page background |

Keys in one shot. Only `name` and `view` are required.

| Key | Meaning |
| --- | --- |
| `name` | File name of the image, without the extension |
| `view.dir` | Direction the camera looks, as a vector in assembly coordinates. `[1, 1, -0.8]` looks toward +X and +Y and slightly down. It does not need to be unit length |
| `view.up` | Which way is up on screen. Default `[0, 0, 1]` |
| `show` | Labels of the parts that are visible. Default is every part |
| `highlight` | Labels of the parts drawn in the highlight color |
| `ghost` | Labels of the parts drawn transparent |
| `explode` | Map of part label to `[dx, dy, dz]` in millimeters. The part is moved by that amount for this shot only |
| `fit` | Labels of the parts the camera frames. Default is the `show` list. Use it for detail views: show everything, fit one small part |
| `fit_points` | Extra `[x, y, z]` points the camera must also include |
| `margin` | Overrides the default. Large values zoom out. Detail views here use 0.9 to 2.2 |
| `pan` | `[x, y]` as a fraction of the view. Moves the model right and up on screen. Negative `y` moves it down |
| `size`, `background` | Override the defaults |
| `traces` | Set to `false` to turn off the dashed explode arrows |
| `trace_anchor` | Map of part label to the point on the part where its explode arrow starts, in the same form as a label anchor. Default is the center |
| `annotations` | List of labels |

Keys in one annotation:

| Key | Meaning |
| --- | --- |
| `text` | Label text. `\n` starts a new line |
| `targets` | List of points the label points at. Each has `part` (the part label) and `anchor`. A label with two targets gets two leader lines |
| `anchor` | `[fx, fy, fz]`, each from 0 to 1, a position inside the part's bounding box along X, Y and Z. `[0.5, 0.5, 1.0]` is the middle of the top. Default is the center |
| `offset` | `[dx, dy]` in finished image pixels from the first target to the label. Positive `dy` is down |
| `align` | `left`, `right` or `center`. Default is `left` when `dx` is positive and `right` when it is negative, so the text grows away from the part |

Parts are named by their label, which is the name shown in the FreeCAD tree. Two copies of the same part have different labels, for example `y-gantry-endcap` and `y-gantry-endcap001`. A label that is not in the assembly stops the render with an error that names it.

### Rendering Method

- **Finding parts.** The script walks the `Group` of the assembly object and keeps every child that has a `Placement`, skipping joint objects. Each part is an `App::Link` to a body in another file.
- **Hiding clutter.** Origins, datum planes, sketches and similar objects are hidden in every loaded file. Without this, the origin planes of every linked part show up in the render.
- **Edges.** Every object is set to the `Flat Lines` display mode with one edge color and width, so the result looks like a line drawing with shading.
- **Color.** A link takes its color from the linked part unless told otherwise. The script sets `OverrideMaterial = True` on the link's view object and assigns a new `App.Material` to `ShapeAppearance`. In FreeCAD 26.3 the property is `ShapeAppearance` and takes a tuple of materials. The older `ShapeMaterial` property does not exist on links in this version.
- **Transparency.** Some source parts have their own transparency set. The script sets `Transparency = 0` on every source object so that only the shot settings decide what is transparent.
- **Exploded views.** The script adds the offset to the part's `Placement` and does not recompute the document. The original placements are kept in memory and restored for the next shot. The assembly used here has no constraints. An assembly with joints may move parts back if it is recomputed.
- **Navigation cube.** `view.getViewer().setEnabledNaviCube(False)` removes it. Setting the `ShowNaviCube` preference at run time had no effect on a view that was already open.
- **Camera.** The camera is orthographic and is set from a full camera string with `view.setCamera`, so nothing depends on the size of the FreeCAD window. The script builds right, up and view vectors from `view.dir` and `view.up`, projects every vertex of the fitted parts onto them, centers the camera on the middle of that range, and sets the camera height to the larger of the vertical span and the horizontal span divided by the aspect ratio, times one plus the margin.
- **Saving.** `view.saveImage(path, width, height, background)` renders off screen at any size. The camera string uses `viewportMapping ADJUST_CAMERA`, so for an image wider than it is tall the camera height maps to the image height.
- **Label positions.** The script does not ask FreeCAD where a 3D point lands on screen. Because it set the camera itself, it calculates the pixel directly: `x = W/2 + (p·right − center_right) × W / (height × aspect)` and `y = H/2 − (p·up − center_up) × H / height`. The dots landed on the intended points in every image here.
- **Output.** For each shot the script writes `<name>.raw.png` and `<name>.meta.json`. The data file holds the image size, the exact camera string, the pixel position of every label target, and the start and end pixel of every explode arrow.

Messages in FreeCAD's console about a blocked import of `SheetMetalCmd` and about `hasher mismatch` appeared on every run and did not affect the result. The sheet metal parts render from the shapes saved in their files.

### Annotation Method

`annotate.py` uses Pillow. It draws on a transparent layer at twice the finished size, then scales the result down so that lines and text are smooth.

- **Explode arrows.** A dashed gray line runs from the anchor point on the moved part to where that point sits when the part is installed, with an arrow head at the installed end.
- **Leader lines.** A black line runs from each target point to the nearest point on the edge of the label box. A black dot with a ring in the paper color marks the target.
- **Labels.** Text is Figtree at weight 600 and 26 pixels, on a box filled with the paper color so the text stays readable on top of the model.
- **Font.** Pillow cannot read `.woff2`, so the script unpacks the font to a temporary `.ttf` with `fontTools` first. The `brotli` package is needed for that.
- **No second render needed.** When `shots.json` is passed as the fourth argument, label text, offset and alignment are read from it instead of from the data file. Label positions can then be adjusted and redrawn in a second or two without running FreeCAD. Changing an `anchor` or a target does need a new render, because the pixel position is calculated in FreeCAD.
- **Check.** The script prints a warning when a label box falls outside the image.

### Choosing Views

This is the working order that produced the images above.

1. Open the assembly once with a short script that prints every part's label, type and bounding box. This gives the part names and shows which way the axes run. The script is below this list. Run it the same way as `render.py`.
2. Write rough shots with no labels, `supersample` 1 and a white background. Render them, paste them into one contact sheet image, and look at it. Use this to learn how the parts fit together and to pick view directions and explode directions.
3. Write the real shots. Give each label an `offset` of `[0, 0]` at first and render.
4. Read the target pixel positions from the `.meta.json` files, then choose each `offset` so the label sits in empty space inside the image.
5. Run `annotate.py` alone, look at every image, and adjust offsets, anchors, margin and pan until each image reads clearly. Look at the finished images at full size at least once.

```
import os
import FreeCAD as App, FreeCADGui as Gui, Part
doc = App.openDocument(os.environ["CAD_MODEL"])
with open(os.path.join(os.environ["CAD_OUT"], "parts.txt"), "w") as f:
    for o in doc.getObject("Assembly").Group:
        if not hasattr(o, "Placement"):
            continue
        bb = Part.getShape(o).BoundBox
        f.write("%s | %s | X %.0f..%.0f Y %.0f..%.0f Z %.0f..%.0f\n" % (
            o.Label, o.TypeId, bb.XMin, bb.XMax, bb.YMin, bb.YMax, bb.ZMin, bb.ZMax))
os._exit(0)
```

Two view directions cover most of this page: `[1, 1, -0.8]` from the front left for whole frame views, and `[1.2, -1, -0.7]` from the back left for the motor mount detail. Explode distances between 55 and 150 mm worked for parts on a 600 mm frame.

### Page Build

`index.md` is written in the same form as the existing assembly instructions: one heading per stage, one bullet per action, part names in backticks, and the image for the stage under its steps. `build_page.py` converts it with the Python `markdown` package and places the result into `page.html`. A line of the form `{{file:path}}` in the markdown is replaced with the contents of that file, which is how the source below gets onto the page.

### Source

{{file:pipeline/shots.json}}

{{file:pipeline/render.py}}

{{file:pipeline/annotate.py}}

{{file:pipeline/build_page.py}}

{{file:pipeline/page.html}}
