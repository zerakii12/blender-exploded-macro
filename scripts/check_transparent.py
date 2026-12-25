"""Read-only validation for still, intact and animated Cycles products."""
from pathlib import Path
import json
import math
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

s=bpy.context.scene
r=s.render
cam=s.camera
def require(ok,msg):
    if not ok:raise ValueError(msg)

require(bpy.app.background and bpy.data.filepath and cam,'Open an exported scene with blender -b FILE.blend')
require(s.get('preset') in ('product','switch','speaker'),'Use check_scene.py for the five-view template')
require(s.frame_start==1 and s.frame_step==1 and s.frame_end>=1,'Expected a continuous frame range')
ax,ay=map(int,s.get('aspect','1:1').split(':'))
require(r.resolution_percentage==100 and r.resolution_x*ay==r.resolution_y*ax and not r.use_border,
        'Check the original image dimensions and aspect ratio')
require(r.fps/r.fps_base==24 and r.image_settings.color_depth=='16','Check the frame rate and PNG depth')
require(all(i.name in ('Render Result','Viewer Node') or i.source=='GENERATED' or i.packed_file
            for i in bpy.data.images),'Missing packed lighting map')
roots=[o for o in s.objects if o.get('assembly_group')]
action=s.get('action_id','assemble')
require(len(roots)>=(1 if action=='intact' else 2),'Register each movable assembly as an assembly_group')
kind=s['preset']
rest=s['rest_frame']
require(1<=rest<=s.frame_end,'Missing assembled reference pose')
def node(prefix):
    return next(o for o in roots if o.name.startswith(prefix))
def matrices():
    return [o.matrix_world.copy() for o in roots]
def delta(a,b):
    return max(abs(u-v) for l,r in zip(a,b) for u,v in zip(l,r))
def corners():
    return [world_to_camera_view(s,cam,ch.matrix_world@Vector(c))
            for o in roots for ch in o.children_recursive if ch.type=='MESH' for c in ch.bound_box]

s.frame_set(rest)
seated=matrices()
travel=[]
camera_start=None
camera_range=0.
for frame in range(1,s.frame_end+1):
    s.frame_set(frame)
    m=matrices()
    if camera_start is None:
        camera_start=cam.matrix_world.copy()
    camera_range=max(camera_range,delta(camera_start,cam.matrix_world))
    require(all(math.isfinite(v) for mat in m+[cam.matrix_world] for row in mat for v in row),
            f'Non-finite transform at {frame}')
    require(cam.data.clip_start<cam.data.dof.focus_distance<cam.data.clip_end,f'Focus out of range at {frame}')
    travel.append(max(delta(a,b) for a,b in zip(m,seated)))
    if frame in (1,rest,s.frame_end):
        p=corners()
        require(p and min(v.z for v in p)>0,'Assembly behind camera')
        # A rotated rectangular envelope can overestimate the silhouette of round parts.
        print('Frame',frame,'projected envelope',
              [tuple(round(fn(v[k] for v in p),3) for fn in (min,max)) for k in (0,1)])
        for axis in (0,1):
            require(max(v[axis] for v in p)>0 and min(v[axis] for v in p)<1,'Subject outside frame')
    if kind=='switch':
        lower,stem,cap,contact,coil=(node(f'0{i}.1') for i in range(1,6))
        z=lower.location.z
        compression=coil.children[0].data.shape_keys.key_blocks['Contact compression'].value
        length=min(1.472,.675+stem.location.z-z)
        require(abs(coil.location.z-z+.2)<1.e-5 and abs(1.472-1.1*compression-length)<1.e-5,
                f'Check spring contact at frame {frame}')
        if frame>=rest:
            require(abs(cap.location.z-z)<1.e-5 and abs(contact.location.z-z)<1.e-5,'Clips slipped after seating')
    elif kind=='speaker' and frame>=rest:
        dz=node('03.1').location.z
        require(abs(node('04.1').location.z-dz)<1.e-5,'Cone and former out of sync')
        require(abs(node('01.2').location.z)+abs(node('02.1').location.z)<1.e-5,'Fixed frame moved')
        for idx in ('03.2','03.3','04.2'):
            for mesh in node(idx).children:
                keys=mesh.data.shape_keys.key_blocks
                require(abs(.36*keys['Extension'].value-.25*keys['Compression'].value-dz)<1.e-5,
                        f'{idx} lost the moving joint at frame {frame}')
if kind=='product' and s.get('camera_id') in ('orbit','macro','hover'):
    require(camera_range>1.e-5,'Expected the camera to move')
if s.get('output_mode') in ('still','model'):
    require(s.frame_end==1 and not cam.animation_data and not cam.data.animation_data,'Unexpected camera keys')
if action=='intact':
    require(max(travel)<1.e-5,'A component moved in an intact shot')
elif action=='explode':
    require(travel[0]<1.e-4 and max(travel)>1.e-4,'Check home and separation poses')
else:
    require(travel[0]>1.e-4,'No initial separation')
require(travel[-1]<1.e-4,'Last pose does not match the assembled pose')
if kind in ('switch','speaker'):
    require(max(travel[rest:])>.01,'Expected a functional stroke')
print(json.dumps(dict(project=Path(bpy.data.filepath).name,preset=kind,frames=len(travel),width=r.resolution_x,
    height=r.resolution_y,action=action,camera=s.get('camera_id'),camera_range=camera_range,groups=len(roots),rest=rest,home_error=travel[-1],
    max_excursion=max(travel),post_assembly_excursion=max(travel[rest:],default=0.))))
print('Scene checks passed. Inspect rendered motion, surface highlights and transparency.')
