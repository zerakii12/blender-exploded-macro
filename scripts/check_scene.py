"""Audit the skill's Blender scenes without modifying or saving them."""
import argparse
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

parser = argparse.ArgumentParser()
parser.add_argument("--frames", type=int, default=192)
parser.add_argument("--fps", type=float, default=24)
parser.add_argument("--width", type=int, default=2560)
parser.add_argument("--picks", nargs="+", type=int, default=[8,49,74,109,130,149,165,190])
parser.add_argument("--root", action="append", help="Rigid assembly node expected to return home. Repeat as needed.")
args = parser.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
sc = bpy.context.scene
cam = sc.camera
r = sc.render
if not bpy.app.background or not bpy.data.filepath or not cam or cam.data.type!="PERSP":
    raise ValueError("Open a saved scene with a perspective camera using blender -b.")
if not (sc.frame_start==1 and sc.frame_end==args.frames and sc.frame_step==1 and
        abs(r.fps/r.fps_base-args.fps)<.001 and r.resolution_percentage==100 and
        r.resolution_x==args.width and r.resolution_y*16==r.resolution_x*9):
    raise ValueError("Check frame range, fps and native render dimensions.")
if sorted(set(args.picks))!=args.picks or len(args.picks)<4 or not (1<=args.picks[0]<args.picks[-1]<=args.frames):
    parser.error("Use increasing frames for opening, overview, details and final.")
presets = {
    "FEED ASSEMBLY":["01 / Case and grip","02 / Peel door","03 / Platen","04 / Drive roller",
                     "05 / Print head","06 / Supply hub","07 / Touch panel","08 / Control bezel","09 / Power cassette"],
    "CALIBRE":["Main plate","Gear train","Screwed bridges","Scalloped case","Silver dial",
               "Crystal and bezel","Exhibition back","Onion crown"]
}
nodes = args.root or [o.name for o in sc.objects if o.get("check_home")]
if not nodes:
    nodes = next((v for k,v in presets.items() if k in sc.name),[])
    if "FEED ASSEMBLY" in sc.name:
        nodes += [o.name for o in sc.objects if o.type=="EMPTY" and o.name.startswith(("Tie screw ","Transmission / idler "))]
    if "CALIBRE" in sc.name:
        nodes += [o.name for o in sc.objects if o.type=="EMPTY" and o.name.startswith(("Band / ","Spring bar"))]
if not nodes:
    parser.error("Pass --root for each rigid node or set its check_home custom property.")
def pose(i):
    sc.frame_set(i)
    return {name:sc.objects[name].matrix_world.copy() for name in nodes}
def error(a,b):
    return max(abs(x-y) for row1,row2 in zip(a,b) for x,y in zip(row1,row2))
start=pose(1)
away=pose(args.picks[1])
end=pose(args.frames)
for name in nodes:
    if error(start[name],end[name])>1e-4:
        raise AssertionError(f"Home mismatch {name}: {list(start[name].translation)} -> {list(end[name].translation)}")
if not any(error(start[n],away[n])>1e-4 for n in nodes):
    raise AssertionError("No registered part separates in the wide view")
records=[]
for t in range(1,args.frames+1):
    sc.frame_set(t)
    optics = cam.data
    dof = optics.dof
    if not all(math.isfinite(x) for row in cam.matrix_world for x in row):
        raise ValueError(f"Invalid camera pose at frame {t}")
    if dof.use_dof and not dof.focus_object and not (optics.clip_start<dof.focus_distance<optics.clip_end):
        raise ValueError(f"Focus out of clipping range at frame {t}")
    if t in args.picks:
        axis=cam.matrix_world.to_quaternion() @ Vector((0,0,-1))
        records.append((t,axis.copy()))
        print(t, "view",tuple(round(x,3) for x in axis), "lens",round(optics.lens,1),
              "focus",round(dof.focus_distance,2),"stop",round(dof.aperture_fstop,3))
details = records[2:-1]
angles = [round(math.degrees(a[1].angle(b[1])),2) for a,b in zip(details,details[1:])]
if angles and max(angles)<1:
    raise ValueError("All detail views share the same camera direction")
if any(x<5 for x in angles):
    print("Review near-parallel detail angles and check for duplicated compositions.")
print(json.dumps({"file":Path(bpy.data.filepath).name,"home":len(nodes),
                  "moving":sum(error(start[n],away[n])>1e-4 for n in nodes),
                  "detail_turn_degrees":angles},ensure_ascii=False))
print("Scene checks passed. Inspect actual frames for occlusion, scale and focus.")
