# CAD Image Pipeline

The images on this page are rendered from the FreeCAD assembly, not drawn by hand. Rerun the pipeline when the CAD or the instructions change.

## Files

- `shots.json` holds one entry per image: view direction, which parts are shown, which are highlighted, how far each part is moved for the exploded view, and the labels.
- `render.py` runs inside FreeCAD. It writes a plain render and a small data file for every shot into `render/`.
- `annotate.py` draws the labels, leader lines and explode arrows, and writes the finished images into `../img/`.
- `build_page.py` turns `../index.md` into `../index.html` using `page.html`.

## Running

Run these from the experiment folder. They need FreeCAD 26.3 and a Python with `pillow`, `fonttools`, `brotli` and `markdown`.

```
CAD_MODEL=$HOME/cad/assembly.FCStd CAD_SHOTS=$PWD/pipeline/shots.json CAD_OUT=$PWD/pipeline/render freecad pipeline/render.py
python pipeline/annotate.py pipeline/render img ../assets/fonts/figtree.woff2 pipeline/shots.json
python pipeline/build_page.py
```

`CAD_MODEL` is the path to the FreeCAD assembly file. `render.py` opens the FreeCAD window, renders, and closes FreeCAD without saving anything. Set `CAD_ONLY` to a comma separated list of shot names to render only those.

## Notes

- Parts are named by their label in the assembly. A renamed part makes the render stop with an error that names it.
- A label is anchored to a point on its part, given as a fraction of the part's bounding box. The label position is an offset in pixels from that point, so labels follow the part when the camera or the CAD changes.
- Colors, visibility and exploded positions are applied in memory only. The CAD files are not modified.
- The images so far were rendered with the Linux build of FreeCAD 26.3. The scripts have not been run on macOS yet.
