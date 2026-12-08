# Renders every shot in a shots file with FreeCAD.
#
# Run it through the FreeCAD GUI executable so the 3D view exists:
#   CAD_MODEL=/path/to/assembly.FCStd CAD_SHOTS=shots.json CAD_OUT=out freecad render.py
#
# For every shot this writes <name>.raw.png (the plain render) and
# <name>.meta.json (the exact camera used and the pixel position of every
# annotation anchor). annotate.py turns those two files into the final image.
#
# Nothing is saved back to the CAD files. Colors, visibility and exploded
# positions only exist while this script runs.

import json
import math
import os
import sys
import traceback

import FreeCAD as App
import FreeCADGui as Gui
import Part

SHOTS = os.environ["CAD_SHOTS"]
MODEL = os.environ["CAD_MODEL"]
OUT = os.environ["CAD_OUT"]
ONLY = [s for s in os.environ.get("CAD_ONLY", "").split(",") if s]

HIDDEN_TYPES = (
    "App::Origin", "App::Line", "App::Plane", "App::Point",
    "Sketcher::SketchObject", "PartDesign::Plane", "PartDesign::Line",
    "PartDesign::Point", "PartDesign::CoordinateSystem",
    "PartDesign::ShapeBinder", "PartDesign::SubShapeBinder",
    "App::LocalCoordinateSystem", "Part::LocalCoordinateSystem",
)

log = open(os.path.join(OUT, "render.log"), "w")


def say(*a):
    log.write(" ".join(str(x) for x in a) + "\n")
    log.flush()


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def norm(v):
    l = math.sqrt(sum(c * c for c in v))
    return [c / l for c in v]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def camera_axes(direction, up):
    """Right, up and view direction unit vectors for a camera."""
    d = norm(direction)
    r = norm(cross(d, up))
    u = cross(r, d)
    return r, u, d


def part_points(obj):
    """Corner points of a part's bounding box in assembly coordinates."""
    bb = Part.getShape(obj).BoundBox
    return bb, [
        [x, y, z]
        for x in (bb.XMin, bb.XMax)
        for y in (bb.YMin, bb.YMax)
        for z in (bb.ZMin, bb.ZMax)
    ]


def part_vertices(obj, limit=4000):
    """Real vertices of the part, used for a tight fit. Falls back to the box."""
    sh = Part.getShape(obj)
    vs = sh.Vertexes
    if not vs or len(vs) > limit:
        step = max(1, len(vs) // limit) if vs else 1
        vs = vs[::step]
    pts = [[v.X, v.Y, v.Z] for v in vs]
    return pts or part_points(obj)[1]


def anchor_point(bb, frac):
    return [
        bb.XMin + frac[0] * (bb.XMax - bb.XMin),
        bb.YMin + frac[1] * (bb.YMax - bb.YMin),
        bb.ZMin + frac[2] * (bb.ZMax - bb.ZMin),
    ]


def main():
    spec = json.load(open(SHOTS))
    defaults = spec.get("defaults", {})
    style = defaults.get("style", {})

    prefs = App.ParamGet("User parameter:BaseApp/Preferences/NaviCube")
    prefs.SetBool("ShowNaviCube", False)
    view_prefs = App.ParamGet("User parameter:BaseApp/Preferences/View")
    view_prefs.SetBool("CornerCoordSystem", False)
    view_prefs.SetBool("ShowRotationCenter", False)
    view_prefs.SetInt("AntiAliasing", 0)

    doc = App.openDocument(MODEL)
    asm = doc.getObject(spec.get("assembly", "Assembly"))
    Gui.updateGui()

    # Hide construction geometry in every loaded file and set one edge style.
    edge = hex_rgb(style.get("edge", "#1a1a1a"))
    for d in App.listDocuments().values():
        for o in d.Objects:
            vo = getattr(o, "ViewObject", None)
            if vo is None:
                continue
            if o.TypeId in HIDDEN_TYPES:
                vo.Visibility = False
                continue
            try:
                if hasattr(vo, "LineColor"):
                    vo.LineColor = edge
                if hasattr(vo, "LineWidth"):
                    vo.LineWidth = float(style.get("edge_width", 2.0))
                if hasattr(vo, "PointSize"):
                    vo.PointSize = 1.0
                if hasattr(vo, "Transparency"):
                    vo.Transparency = 0
                if hasattr(vo, "DisplayMode") and "Flat Lines" in vo.listDisplayModes():
                    vo.DisplayMode = "Flat Lines"
            except Exception as e:
                say("style skip", d.Name, o.Name, e)

    parts = {}
    for o in asm.Group:
        if o.TypeId.startswith("Assembly::Joint") or o.TypeId == "App::FeaturePython":
            continue
        if not hasattr(o, "Placement"):
            continue
        parts[o.Label] = o
    home = {label: o.Placement for label, o in parts.items()}
    say("parts", sorted(parts))

    view = Gui.ActiveDocument.ActiveView
    view.setCameraType("Orthographic")
    for call in (lambda: view.setAxisCross(False),
                 lambda: view.setCornerCrossVisible(False),
                 lambda: view.getViewer().setEnabledNaviCube(False)):
        try:
            call()
        except Exception as e:
            say("view setup skip", e)

    for shot in spec["shots"]:
        name = shot["name"]
        if ONLY and name not in ONLY:
            continue
        say("shot", name)
        w, h = shot.get("size", defaults.get("size", [1600, 1100]))
        ss = int(defaults.get("supersample", 2))
        aspect = w / float(h)

        show = shot.get("show", sorted(parts))
        highlight = set(shot.get("highlight", []))
        ghost = set(shot.get("ghost", []))
        explode = shot.get("explode", {})
        for label in list(show) + list(highlight) + list(ghost) + list(explode):
            if label not in parts:
                raise KeyError("shot %s names a part that is not in the assembly: %s" % (name, label))

        # Visibility, color, exploded position.
        for label, o in parts.items():
            vo = o.ViewObject
            vo.Visibility = label in show
            o.Placement = home[label]
            if label in explode:
                off = App.Vector(*explode[label])
                p = home[label]
                o.Placement = App.Placement(p.Base + off, p.Rotation)
            if label in highlight:
                color, alpha = style.get("highlight", "#DAA520"), 0
            elif label in ghost:
                color, alpha = style.get("ghost", "#d0d0d0"), float(style.get("ghost_transparency", 0.75))
            else:
                color, alpha = style.get("body", "#c9c9c9"), 0
            try:
                vo.OverrideMaterial = True
                m = App.Material()
                rgb = hex_rgb(color)
                m.DiffuseColor = rgb + (1.0,)
                m.AmbientColor = tuple(c * 0.4 for c in rgb) + (1.0,)
                m.SpecularColor = (0.0, 0.0, 0.0, 1.0)
                glow = float(style.get("highlight_glow", 0.3)) if label in highlight else 0.0
                m.EmissiveColor = tuple(c * glow for c in rgb) + (1.0,)
                m.Shininess = 0.0
                m.Transparency = alpha
                vo.ShapeAppearance = (m,)
            except Exception as e:
                say("color skip", label, e)

        # Camera.
        v = shot["view"]
        r, u, d = camera_axes(v["dir"], v.get("up", [0, 0, 1]))
        fit = shot.get("fit", show)
        pts = []
        for label in fit:
            pts += part_vertices(parts[label])
        for extra in shot.get("fit_points", []):
            pts.append(extra)
        rs = [dot(p, r) for p in pts]
        us = [dot(p, u) for p in pts]
        ds = [dot(p, d) for p in pts]
        mid_r, mid_u = (min(rs) + max(rs)) / 2.0, (min(us) + max(us)) / 2.0
        span_r, span_u = max(rs) - min(rs), max(us) - min(us)
        margin = float(shot.get("margin", defaults.get("margin", 0.12)))
        height = max(span_u, span_r / aspect) * (1.0 + margin)
        pan = shot.get("pan", [0, 0])  # fraction of the view, moves the model
        mid_r -= pan[0] * height * aspect
        mid_u -= pan[1] * height
        depth = max(ds) - min(ds)
        back = min(ds) - depth - 500.0
        pos = [r[i] * mid_r + u[i] * mid_u + d[i] * back for i in range(3)]

        rot = App.Rotation(App.Vector(*r), App.Vector(*u), App.Vector(*[-c for c in d]), "ZXY")
        ax, ang = rot.Axis, rot.Angle
        cam = (
            "#Inventor V2.1 ascii\n\nOrthographicCamera {\n"
            "  viewportMapping ADJUST_CAMERA\n"
            "  position %.6f %.6f %.6f\n"
            "  orientation %.8f %.8f %.8f  %.8f\n"
            "  nearDistance %.4f\n  farDistance %.4f\n"
            "  aspectRatio 1\n  focalDistance %.4f\n  height %.6f\n}\n"
        ) % (pos[0], pos[1], pos[2], ax.x, ax.y, ax.z, ang,
             400.0, 2.0 * depth + 800.0, depth + 500.0, height)
        view.setCamera(cam)
        Gui.updateGui()

        raw = os.path.join(OUT, name + ".raw.png")
        view.saveImage(raw, w * ss, h * ss, shot.get("background", defaults.get("background", "Transparent")))

        def project(p):
            x = w / 2.0 + (dot(p, r) - mid_r) * (w / (height * aspect))
            y = h / 2.0 - (dot(p, u) - mid_u) * (h / height)
            return [round(x, 2), round(y, 2)]

        meta = {"name": name, "size": [w, h], "supersample": ss, "camera": cam,
                "annotations": [], "traces": [], "px_per_mm": w / (height * aspect)}
        for a in shot.get("annotations", []):
            item = dict(a)
            item["px"] = []
            for t in a["targets"]:
                bb, _ = part_points(parts[t["part"]])
                item["px"].append(project(anchor_point(bb, t.get("anchor", [0.5, 0.5, 0.5]))))
            meta["annotations"].append(item)
        # A trace line runs from where an exploded part sits now to where it goes.
        for label, off in explode.items():
            if label not in show or shot.get("traces", True) is False:
                continue
            bb, _ = part_points(parts[label])
            frac = shot.get("trace_anchor", {}).get(label, [0.5, 0.5, 0.5])
            now = anchor_point(bb, frac)
            then = [now[i] - off[i] for i in range(3)]
            meta["traces"].append({"part": label, "from": project(now), "to": project(then)})
        for a in shot.get("arrows", []):
            meta.setdefault("arrows", []).append(
                {"from": project(a["from"]), "to": project(a["to"]), "text": a.get("text", "")})
        json.dump(meta, open(os.path.join(OUT, name + ".meta.json"), "w"), indent=1)
        say("  saved", raw, "height", round(height, 2))

    for label, o in parts.items():
        o.Placement = home[label]


try:
    main()
    say("done")
except Exception:
    say(traceback.format_exc())
log.close()
os._exit(0)
