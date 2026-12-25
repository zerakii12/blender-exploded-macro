"""Blender 4.5 batch entry point. Run with -b --factory-startup --python-exit-code 1."""
import argparse, json, sys, random, math
from pathlib import Path
from math import pi, sin, cos, sqrt, tau, atan2, radians, exp
import bpy
from mathutils import Vector as V, Matrix, Quaternion, Euler

base = Path(__file__).resolve().parent
if not bpy.app.background or bpy.data.filepath:
    raise RuntimeError("Use a new --background --factory-startup session, without an input .blend.")
parser = argparse.ArgumentParser()
parser.add_argument("shot", choices=["product", "A", "B"])
parser.add_argument("mode", choices=["preview", "scene", "render"])
parser.add_argument("output", type=Path, help="A new folder outside the skill.")
parser.add_argument("--width", type=int)
parser.add_argument("--samples", type=int)
parser.add_argument("--frames", nargs="+", type=int)
parser.add_argument("--device", default="AUTO", choices=["AUTO","CPU","METAL","OPTIX","CUDA","HIP","ONEAPI"])
opt = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
shot, mode = opt.shot, opt.mode
root = opt.output.expanduser().resolve()
NFR, FPS = 192, 24
res = opt.width if opt.width is not None else (960 if mode == "preview" else 2560)
spp = opt.samples if opt.samples is not None else (10 if mode=="preview" else 24 if shot=="B" else 28)
stops = [8,49,109,190] if mode=="preview" else [8,49,74,109,130,149,165,190]
if res < 64 or res % 32 or spp < 1:
    parser.error("For 16:9 4:2:0 use a width divisible by 32 and positive samples.")
if opt.frames and (mode != "preview" or not all(1<=t<=NFR for t in opt.frames)):
    parser.error("--frames is for preview frames in 1..192")
if root.exists():
    parser.error("Use a new version directory to preserve prior work.")
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.name = {"A":"FEED ASSEMBLY", "B":"CALIBRE", "product":"PRODUCT"}[shot]
sc.render.engine = "CYCLES"
cfg = bpy.context.preferences.addons["cycles"].preferences
sc.cycles.device = "CPU"
types = ["METAL"] if sys.platform=="darwin" else ["OPTIX","CUDA","HIP","ONEAPI"]
for kind in (types if opt.device=="AUTO" else ([] if opt.device=="CPU" else [opt.device])):
    try:
        cfg.compute_device_type = kind
        cfg.refresh_devices()
        if not any(d.type==kind for d in cfg.devices):
            continue
        for d in cfg.devices:
            d.use = d.type==kind
        sc.cycles.device = "GPU"
        break
    except (TypeError,ValueError,RuntimeError):
        continue
if opt.device not in {"CPU","AUTO"} and sc.cycles.device=="CPU":
    parser.error("Requested device unavailable. Use AUTO or CPU.")
sc.cycles.denoising_use_gpu = sc.cycles.device=="GPU"
print("Cycles", sc.cycles.device, res, res*9//16, spp, flush=True)

def load_source(file):
    path = base/file
    exec(compile(path.read_text(encoding="utf8"), str(path), "exec"), globals())

load_source("geometry.py")
if shot=="product":
    load_source("motion.py")
load_source(shot+".py")
load_source("studio.py")
if set(range(1,NFR+1))-focusmark.keys():
    raise ValueError("Missing focus frames")
for ob in list(bpy.data.objects) + [cam.data]:
    if ob.animation_data and ob.animation_data.action:
        for fc in ob.animation_data.action.fcurves:
            for k in fc.keyframe_points:
                k.interpolation='LINEAR'
sc.render.filepath = "//frames/f_"
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=="VIEW_3D":
            view=area.spaces.active
            view.region_3d.view_perspective='CAMERA'
            view.overlay.show_overlays=False
            view.shading.color_type='MATERIAL'
            view.region_3d.view_camera_zoom=8
sc.frame_set(49)
root.mkdir(exist_ok=False,parents=True)
picks=sorted(set(opt.frames or stops))
(root/"shot.json").write_text(json.dumps(dict(width=res,height=res*9//16,fps=FPS,count=NFR,picks=picks,
    preset=shot,mode=mode),indent=2)+"\n",encoding="utf-8")
if mode=="preview":
    for f in picks:
        sc.frame_set(f)
        sc.render.filepath=str(root/f"f_{f:04d}.png")
        bpy.ops.render.render(write_still=True)
else:
    bpy.ops.wm.save_as_mainfile(filepath=str(root/(shot+".blend")),compress=True)
    if mode=="render":
        (root/"frames").mkdir(exist_ok=True)
        sc.render.filepath=str(root/"frames"/"f_")
        bpy.ops.render.render(animation=True)
print("Complete",mode,shot,root,flush=True)
