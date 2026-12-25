"""Turn a contiguous Blender f_0001.png sequence into silent H.264 or HEVC and a review board."""
import argparse
import json
from pathlib import Path
import os
import struct
import shutil
import subprocess as sp
import tempfile

parser = argparse.ArgumentParser()
parser.add_argument("frames", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--count", type=int, default=None)
parser.add_argument("--fps", type=int, default=None)
parser.add_argument("--width", type=int, help="Default 960 for preview, 2560 for video")
parser.add_argument("--board-only", action="store_true", help="Only combine --picks into a .jpg, without a full sequence")
parser.add_argument("--ffmpeg", default=os.getenv("FFMPEG","ffmpeg"))
parser.add_argument("--picks", type=int, nargs="+")
parser.add_argument("--square", action="store_true", help="Square input. Transparent shot.json folders are detected automatically.")
parser.add_argument("--hevc", action="store_true", help="Encode 10-bit HEVC using libx265 with hvc1 tagging.")
args = parser.parse_args()
folder = args.frames.resolve()
metadata = (folder.parent if folder.name=="frames" and (folder.parent/"shot.json").is_file() else folder)/"shot.json"
plan = json.loads(metadata.read_text(encoding="utf8")) if metadata.is_file() else {}
if args.width is None: args.width=plan.get("width",960 if args.board_only else 2560)
if args.fps is None: args.fps=plan.get("fps",24)
if args.count is None: args.count=plan.get("count",192)
if args.picks is None: args.picks=plan.get("picks",[8,49,74,109,130,149,165,190])
if plan.get("width") and plan.get("height"):
    height, remainder = divmod(args.width * plan["height"], plan["width"])
elif args.square:
    height, remainder = args.width, 0
else:
    height, remainder = divmod(args.width * 9, 16)
if min(args.width, height)<2 or remainder or (args.width | height) % 2:
    parser.error("Use the exact aspect ratio and even pixel dimensions.")
if args.square and height!=args.width:
    parser.error("Square override conflicts with shot.json.")
thumb = {(1,1):"480:480",(16,9):"608:342",(3,4):"360:480",(9,16):"270:480"}
thumb = next((size for (a,b),size in thumb.items() if a*height==b*args.width), "480:-2")
cols = 2 if len(args.picks)==4 else min(4,len(args.picks))
rows = (len(args.picks)+cols-1)//cols
out = args.output.resolve()
jpg = out.with_suffix(".jpg")
if args.board_only:
    if out.suffix.lower()!=".jpg" or out.exists():
        parser.error("Choose a new .jpg path")
    jpg=out
elif out.suffix.lower()!=".mp4" or out.exists() or jpg.exists():
    parser.error("Choose a new .mp4 path and a free matching .jpg name")
if args.fps<1 or not (1<=min(args.picks)<=max(args.picks)<=args.count):
    parser.error("Check frame rate, count and picks")
if sorted(set(args.picks))!=args.picks:
    parser.error("Use unique, increasing keyframes")
for n in (args.picks if args.board_only else range(1,args.count+1)):
    file=folder/f"f_{n:04d}.png"
    with file.open("rb") as f:
        header = f.read(24)
    if (header[:8]!=b"\x89PNG\r\n\x1a\n" or len(header)!=24 or
        struct.unpack(">II",header[16:])!=(args.width,height)):
        raise ValueError(f"Unexpected image size or format {file}")
if not args.board_only and (folder/f"f_{args.count+1:04d}.png").exists():
    parser.error("Extra frames in input. Verify --count and sequence directory.")
out.parent.mkdir(parents=True,exist_ok=True)
def ff(*args2, **opts):
    return sp.run([args.ffmpeg,"-nostdin","-v","error","-xerror","-n",*map(str,args2)],
                  check=True, **opts)
with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
    draft=Path(tmp)/"take.mp4"
    grid=Path(tmp)/"board.jpg"
    if args.board_only:
        for i,n in enumerate(args.picks):
            shutil.copyfile(folder/f"f_{n:04d}.png",Path(tmp)/f"pick_{i:04d}.png")
        filt=f"scale={thumb}:flags=lanczos,tile={cols}x{rows}:padding=4:color=0x292929"
        ff("-start_number",0,"-i",Path(tmp)/"pick_%04d.png","-vf",filt,"-frames:v",1,"-q:v",2,"-update",1,grid)
        grid.rename(jpg)
        print(f"Preview board from {len(args.picks)} frames — {jpg}")
        raise SystemExit(0)
    fmt,codec,tag,bsf=("yuv420p10le","libx265","hvc1","hevc_metadata") if args.hevc else ("yuv420p","libx264","avc1","h264_metadata")
    ff("-framerate",args.fps,"-start_number",1,"-i",folder/"f_%04d.png",
       "-frames:v",args.count,"-vf",f"scale=out_color_matrix=bt709:in_range=full:out_range=tv:flags=lanczos+accurate_rnd,format={fmt}",
       "-an","-c:v",codec,"-tag:v",tag,"-crf",13,"-preset","fast","-g",args.fps*2,
       "-bsf:v",bsf+"=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0",
       "-color_range","tv","-color_primaries","bt709","-colorspace","bt709","-color_trc","bt709",
       "-movflags","+faststart+write_colr",draft)
    decoded=ff("-i",draft,"-vf","scale=16:9","-pix_fmt","rgb24","-f","rawvideo","pipe:1",
               stdout=sp.PIPE).stdout
    if len(decoded)!=args.count*16*9*3:
        raise RuntimeError("Decoded length differs from source")
    select="+".join(f"eq(n\\,{f-1})" for f in args.picks)
    filt=f"select={select},scale={thumb}:flags=lanczos,tile={cols}x{rows}:padding=4:color=0x292929"
    ff("-i",draft,"-vf",filt,"-frames:v",1,"-q:v",2,"-update",1,grid)
    draft.rename(out)
    grid.rename(jpg)
print(f"Checked {args.count} frames at {args.fps} fps — {out} and {jpg}")
