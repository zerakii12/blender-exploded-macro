"""Blender 4.5 / Cycles. One of two mechanisms, or a product described in a local JSON file."""
import argparse, json, math, random, sys
from math import pi, tau, sqrt, atan2, sin, cos, radians, exp, hypot, acos
from pathlib import Path
import bpy
import numpy as np
from mathutils import Vector as V, Matrix, Quaternion, Euler

base = Path(__file__).resolve().parent
if not bpy.app.background or bpy.data.filepath:
    raise RuntimeError("Start a clean background Blender session without a .blend argument.")
ap = argparse.ArgumentParser()
ap.add_argument("preset", choices=["switch","speaker","product"])
ap.add_argument("mode", choices=["preview","scene","render"])
ap.add_argument("output", type=Path)
ap.add_argument("--spec", type=Path, help="Local JSON for product, never executed as code.")
ap.add_argument("--width", type=int)
ap.add_argument("--samples", type=int)
ap.add_argument("--seconds", type=float)
ap.add_argument("--device", default="AUTO", choices=["AUTO","CPU","METAL","OPTIX","CUDA","HIP","ONEAPI"])
ap.add_argument("--frames", nargs="+", type=int)
opt=ap.parse_args(sys.argv[sys.argv.index("--")+1:])
preset=opt.preset
if (preset=="product") != bool(opt.spec):
    ap.error("Use --spec with product only. For a new product prepare a file from the supplied details.")
spec=json.loads(opt.spec.read_text(encoding="utf8")) if opt.spec else {}
if not isinstance(spec,dict):
    ap.error("The product description must be a JSON object.")
target=opt.output.expanduser().resolve()
if target.exists():
    ap.error("Choose a new output folder. Previous work is preserved.")
if target.is_relative_to(base):
    ap.error("Keep results outside the template directory.")
FPS=24
reference_frames={"switch":120,"speaker":240,"product":192}[preset]
duration=opt.seconds if opt.seconds is not None else spec.get("seconds",reference_frames/FPS)
if not math.isfinite(duration) or duration<1:
    ap.error("Use a duration of at least one second.")
NFR=round(duration*FPS)
def marker_frame(f):
    return 1+round((f-1)*(NFR-1)/(reference_frames-1))
res=opt.width if opt.width is not None else (768 if opt.mode=="preview" else 1440)
spp=opt.samples if opt.samples is not None else (8 if opt.mode=="preview" else 32)
if res<64 or res%2 or spp<1:
    ap.error("Use an even positive square size >= 64 and a positive sample count.")
if opt.frames and (opt.mode!="preview" or not all(1<=f<=NFR for f in opt.frames)):
    ap.error(f"--frames is for preview frames in 1..{NFR}.")
review={"switch":[1,19,38,54,69,81,92,120],"speaker":[1,36,65,82,86,159,164,240],
        "product":[1,25,51,75,95,118,147,192]}[preset]
picks=sorted(set(opt.frames or [marker_frame(f) for f in review]))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
sc.cycles.device='CPU'
cfg=bpy.context.preferences.addons['cycles'].preferences
kinds=['METAL'] if sys.platform=='darwin' else ['OPTIX','CUDA','HIP','ONEAPI']
for kind in (kinds if opt.device=='AUTO' else [] if opt.device=='CPU' else [opt.device]):
    try:
        cfg.compute_device_type=kind
        cfg.refresh_devices()
        if not any(d.type==kind for d in cfg.devices):continue
        for d in cfg.devices:d.use=(d.type==kind)
        sc.cycles.device='GPU'
        break
    except (ValueError,TypeError,RuntimeError):
        continue
if opt.device not in ('CPU','AUTO') and sc.cycles.device=='CPU':
    ap.error('Unavailable device. Use --device AUTO or CPU.')
print("Transparent /",preset,sc.cycles.device,res,NFR,spp,flush=True)
O=(0,0,0)
X,Y,Z=V((1,0,0)),V((0,1,0)),V((0,0,1))
D=pi/180
def src(name):
    # All names in the registry come from this package. Never execute a path from a product file.
    allowed={'parts','studio','silk','optics','key','action','driver','turning','carrier','flex','motion','product'}
    if name not in allowed:raise ValueError(name)
    p=base/(name+'.py')
    exec(compile(p.read_text(encoding='utf8'),str(p),'exec'),globals())

geometry=base.parent/'starter'/'geometry.py'
exec(compile(geometry.read_text(encoding='utf8'),str(geometry),'exec'),globals())
src('silk')
bpy.context.preferences.filepaths.save_version=0
sc.render.resolution_x=sc.render.resolution_y=res
sc.render.image_settings.compression=15
sc.render.image_settings.color_depth='16'
sc.render.dither_intensity=0.
sc.render.motion_blur_shutter=.61 if preset=='switch' else .38
sc.render.filter_size=1.19
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Very High Contrast' if preset=='switch' else 'AgX - High Contrast'
sc.cycles.denoising_use_gpu=sc.cycles.device=='GPU'
sc.cycles.max_bounces=17
sc.cycles.diffuse_bounces=2
sc.cycles.glossy_bounces=5
sc.cycles.transparent_max_bounces=36
sc.cycles.transmission_bounces=14
sc.cycles.caustics_refractive=False
sc.cycles.caustics_reflective=False
sc.cycles.sample_clamp_indirect=8.
sc.cycles.sample_clamp_direct=35
sc.cycles.blur_glossy=.12
sc.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL'
sc.cycles.denoising_prefilter='ACCURATE'
sc.cycles.seed=132
sc.cycles.use_animated_seed=False
sc.cycles.adaptive_threshold=.026
src('parts')
src('studio' if preset=='switch' else 'optics')
src({'switch':'key','speaker':'driver','product':'product'}[preset])

if preset=='switch':
    audit_roots=[basegroup,slider,covergroup,leaf,springgroup]
    rest=marker_frame(54)
elif preset=='speaker':
    audit_roots=[plate,magnet,topPlate,basket,terminal,coil,spider,leads,cone,edge,rim,fast]
    rest=marker_frame(71)
for obj in audit_roots:obj['assembly_group']=True
sc['style']='Transparent Industrial CGI'
sc['preset']=preset
sc['rest_frame']=rest
sc['review_frames']=picks
for act in bpy.data.actions:
    if not act.users:continue
    for fc in act.fcurves:
        for point in fc.keyframe_points:point.interpolation='LINEAR'
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            view0=area.spaces.active
            view0.region_3d.view_perspective='CAMERA'
            view0.overlay.show_overlays=False
            view0.shading.color_type='MATERIAL'
sc.frame_start,sc.frame_end=1,NFR
sc.frame_set(1)
sc.render.filepath='//frames/f_'
target.mkdir(parents=True,exist_ok=False)
(target/'shot.json').write_text(json.dumps(dict(width=res,height=res,fps=FPS,count=NFR,picks=picks,
    preset=preset,mode=opt.mode,rest=rest),indent=2)+'\n',encoding='utf8')
if opt.mode=='preview':
    for f in picks:
        sc.frame_set(f)
        sc.render.filepath=str(target/f'f_{f:04d}.png')
        bpy.ops.render.render(write_still=True)
else:
    bpy.ops.wm.save_as_mainfile(filepath=str(target/(preset+'.blend')),compress=True)
    if opt.mode=='render':
        (target/'frames').mkdir()
        sc.render.filepath=str(target/'frames'/'f_')
        bpy.ops.render.render(animation=True)
print('Complete',target,flush=True)
