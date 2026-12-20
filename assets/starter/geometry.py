"""Geometry batching, lathed profiles, thin rings, fasteners, camera and base stage."""
sc.cycles.use_adaptive_sampling=(spp>=20);sc.cycles.adaptive_min_samples=8;sc.cycles.adaptive_threshold=.028;sc.cycles.samples=spp
sc.cycles.use_denoising=True;sc.cycles.seed=117;sc.cycles.use_animated_seed=False
sc.cycles.max_bounces=6;sc.cycles.diffuse_bounces=1;sc.cycles.glossy_bounces=3;sc.cycles.transmission_bounces=5;sc.cycles.transparent_max_bounces=5
sc.cycles.sample_clamp_indirect=3.0
sc.render.resolution_percentage=100;sc.render.resolution_x=res;sc.render.resolution_y=round(res*9/16)
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB';sc.render.image_settings.color_depth='8'
sc.render.image_settings.compression=12;sc.render.dither_intensity=1
sc.view_settings.view_transform='Khronos PBR Neutral'
sc.render.use_persistent_data=True
sc.render.use_motion_blur=True;sc.render.motion_blur_shutter=.392
sc.render.film_transparent=False
sc.render.fps=FPS;sc.frame_start=1;sc.frame_end=NFR
sc.unit_settings.system='METRIC';sc.unit_settings.scale_length=.01
random.seed(7)
def collection(name):
 global bucket
 bucket=bpy.data.collections.new(name);sc.collection.children.link(bucket)
def put(o,parent=None,pos=(0,0,0),rot=(0,0,0)):
 bucket.objects.link(o);o.parent=parent;o.location=pos;o.rotation_euler=rot
 return o
def group(name,parent=None,pos=(0,0,0),rot=(0,0,0)):
 o=put(bpy.data.objects.new(name,None),parent,pos,rot)
 o.empty_display_type='PLAIN_AXES';o.empty_display_size=.25;return o
def col(h):
 def linear(z):return z/12.92 if z<.04045 else ((z+.055)/1.055)**2.4
 return tuple(linear(int(h[i:i+2],16)/255) for i in (0,2,4))+(1,) if isinstance(h,str) else (*h[:3],1)
def mat(name,h,m,r,gr=0,coat=0,emit=0):
 ma=bpy.data.materials.new(name);ma.diffuse_color=col(h);ma.use_nodes=True
 nt=ma.node_tree;b=nt.nodes.get('Principled BSDF')
 for key,value in [('Base Color',col(h)),('Metallic',m),('Roughness',r),('Coat Weight',coat),('Coat Roughness',.16),('Emission Color',col(h)),('Emission Strength',emit)]:b.inputs[key].default_value=value
 if gr:
  def node(typ,x,y):
   u=nt.nodes.new('ShaderNode'+typ);u.location=(x,y);return u
  u=node('TexCoord',-1050,-50);n=node('TexNoise',-835,-50)
  nt.links.new(u.outputs['Object'],n.inputs['Vector']);n.inputs['Scale'].default_value=184;n.inputs['Detail'].default_value=1.
  a=node('MapRange',-511,16);a.inputs['To Min'].default_value=r-gr;a.inputs['To Max'].default_value=r+gr
  nt.links.new(n.outputs[0],a.inputs[0]);nt.links.new(a.outputs[0],b.inputs['Roughness'])
 return ma
black=mat('Obsidian / bead blast','18191b',.44,.285,.079,.14)
gun=mat('Graphite anodised','3b3d41',.72,.327,.101)
steel=mat('304 satin nickel','b2b5b9',.87,.282,.098)
bright=mat('Diamond cut rhodium','d9dadc',.94,.182,.035)
ti=mat('Titanium / PVD','82858a',.848,.317,.092)
pearl=mat('Porcelain / soft silver','e2e3e5',.49,.261,.07,.18)
ink=mat('Black oxide','090b0e',.22,.426)
dark=mat('Ceramic / graphite','292a2f',.395,.344,.112)
rubber=mat('EPDM','141519',.05,.557)
amber=mat('Vermilion / enamel','ff3913',.32,.212,.027,.41,.052)
red=mat('Dark red oxide','be2108',.45,.218,.032,.23)
cu=mat('Copper winding','c76b37',.927,.238,.074,.17)
brass=mat('Gold contact','eda453',.87,.228)
def ortho(x=0,y=0,z=0):return Euler((x,y,z)).to_matrix()
unit=Matrix.Identity(3)
def posr(r,t,z=0):return (r*cos(t),r*sin(t),z)
def rotz(a):return Matrix.Rotation(a,3,'Z')
def roty(a):return Matrix.Rotation(a,3,'Y')
def rotx(a):return Matrix.Rotation(a,3,'X')
# Geometry is batched per moving part to keep the temporal render light.
class Kit:
 def __init__(self,obj):
  self.o=obj;self.pack={};self.offset=V();self.m=unit
 def local(self,p=(0,0,0),m=unit):
  self.offset=V(p);self.m=m;return self
 def add(self,points,faces,ma,bevel=0,smooth=False):
  key=(bevel,smooth)
  vv,ff,materials,faceids=self.pack.setdefault(key,([],[],[],[]))
  if ma not in materials:materials.append(ma)
  n=len(vv);mid=materials.index(ma)
  vv.extend(self.offset+self.m@V(p) for p in points)
  ff.extend(tuple(k+n for k in f) for f in faces)
  faceids.extend([mid]*len(faces))
 def build(self):
  for (width,smooth),(v,f,m,idx) in self.pack.items():
   d=bpy.data.meshes.new(self.o.name+'  |  body')
   d.from_pydata(v,[],f);d.polygons.foreach_set('material_index',idx)
   for q in m:d.materials.append(q)
   if smooth:d.polygons.foreach_set('use_smooth',[True]*len(f))
   d.update()
   o=put(bpy.data.objects.new(self.o.name+' • '+m[0].name,d),self.o)
   if width:
    mod=o.modifiers.new('Cut highlight','BEVEL');mod.width=width;mod.segments=3 if width<.028 else 5;mod.limit_method='ANGLE';mod.angle_limit=.38
    mod.use_clamp_overlap=False;mod.harden_normals=True
    q=o.modifiers.new('Balanced normals','WEIGHTED_NORMAL');q.keep_sharp=True
  self.pack={}
  return self.o
 def prism(self,p,coords,h,ma,b=0,m=unit):
  n=len(coords);c=V(p)
  v=[c+m@V((x,y,z)) for z in (-h/2,h/2) for x,y in coords]
  ar=sum(x*coords[(i+1)%n][1]-y*coords[(i+1)%n][0] for i,(x,y) in enumerate(coords))
  f=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]
  if ar<0:f=[a[::-1] for a in f]
  self.add(v,f,ma,b)
 def box(self,p,size,ma,b=0,m=unit):
  x=size[0]*.5;y=size[1]*.5
  self.prism(p,[(-x,-y),(x,-y),(x,y),(-x,y)],size[2],ma,b,m)
 # Lathe profile travels CCW in (radius, height).
 def lathe(self,points,ma,n=128,p=(0,0,0),m=unit,smooth=True):
  c=V(p);k=len(points)
  v=[c+m@V(posr(r,a*tau/n,z)) for r,z in points for a in range(n)]
  f=[(u*n+j,u*n+(j+1)%n,(u+1)%k*n+(j+1)%n,(u+1)%k*n+j) for u in range(k) for j in range(n)]
  self.add(v,f,ma,0,smooth)
 def ring(self,z,r,i,h,ma,b=.012,n=128,p=(0,0),m=unit):
  b=min(h*.471,(r-i)*.43,b)
  i=max(i,.0002)
  if b>.0002:
   pairs=[(r-b,-h*.5+b,-pi*.5),(r-b,h*.5-b,0),(i+b,h*.5-b,pi*.5),(i+b,-h*.5+b,pi)]
   steps=2 if b<.02 else 4
   prof=[(u+b*cos(a+t*pi*.5/steps),v+b*sin(a+t*pi*.5/steps)) for u,v,a in pairs for t in range(steps+1)]
  else:prof=[(i,-h*.5),(r,-h*.5),(r,h*.5),(i,h*.5)]
  self.lathe(prof,ma,n,(p[0],p[1],z),m)
 def tor(self,z,r,wire,ma,n=96,p=(0,0),m=unit):
  self.lathe([(r+wire*cos(t*pi/5),wire*sin(t*pi/5)) for t in range(10)],ma,n,(p[0],p[1],z),m)
 def arc(self,z,r,i,h,start,end,ma,b=0,n=20):
  self.prism((0,0,z),[posr(x,start+(end-start)*j/n)[:2] for x,js in ((r,range(n+1)),(i,range(n,-1,-1))) for j in js],h,ma,b)
 def screw(self,x,y,z,s=1,ma=bright,theta=0):
  # Edge-broken head and recessed hexagonal drive.
  v=[];f=[];n=36
  for i,(r,h,ishex) in enumerate([(.001,-.034,0),(.088,-.034,0),(.098,-.027,0),(.098,-.007,0),(.092,-.002,0),(.083,.001,0),(.052,.001,1),(.044,-.006,1),(.044,-.025,1)]):
   for j in range(n):
    a=tau*j/n
    rad=r*s*(.8660254/cos(((a+pi/6)%(pi/3))-pi/6) if ishex else 1.)
    v.append((x+rad*cos(a+theta),y+rad*sin(a+theta),z+h*s))
    if i:f.append(((i-1)*n+j,(i-1)*n+(j+1)%n,i*n+(j+1)%n,i*n+j))
  self.add(v,f,ma)
  self.add(v[-n:],[tuple(range(n))],ink)
 def bolt(self,r,t,z,s=1,ma=bright):
  self.screw(*posr(r,t)[:2],z,s,ma,t)
def dup(parent,name,source):
 o=group(name,parent)
 for child in source.children:
  a=child.copy();bucket.objects.link(a);a.parent=o
 return o
def sat(x):return min(max(x,0),1)
def ease(a,b,t):
 v=sat((t-a)/(b-a));return v*v*(3-2*v)
def ramp(a,b,t):
 v=sat((t-a)/(b-a));return v**3*(10-15*v+6*v*v)
def impulse(a,b,t):
 v=sat((t-a)/(b-a));return 1.-(1.-v)**4*(1.+4.*v)
def mix(a,b,t):return a+(b-a)*t
def keys(o,t,pos=None,rot=None,scale=None):
 if pos is not None:o.location=pos;o.keyframe_insert(data_path='location',frame=t)
 if rot is not None:o.rotation_euler=rot;o.keyframe_insert(data_path='rotation_euler',frame=t)
 if scale is not None:o.scale=scale;o.keyframe_insert(data_path='scale',frame=t)
def vec(a,e):
 a,e=map(radians,(a,e));return V((sin(a)*cos(e),-cos(a)*cos(e),sin(e)))
def orient(a,e,angle):
 az=radians(a)
 z=vec(a,e);x=V((cos(az),sin(az),0));y=z.cross(x)
 return Matrix([x,y,z]).transposed()@rotz(radians(angle))
def stage(a,e,angle,back='white',light=1.,lens=105):
 global cam,focus,ref
 collection('00   /   Photographic stage')
 sc.world=bpy.data.worlds.new('Photographic cyclorama');sc.world.use_nodes=True
 sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.52,.578,.68,1)
 sc.world.node_tree.nodes['Background'].inputs[1].default_value=(.235 if back!='black' else .158)*light
 ref=orient(a,e,angle)
 cam=put(bpy.data.objects.new('Camera   /   '+shot,bpy.data.cameras.new('Prime')))
 cam.data.lens=lens;cam.data.sensor_width=36;cam.data.clip_start=.035;cam.data.clip_end=500;sc.camera=cam
 plane=bpy.data.meshes.new('Backdrop');plane.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[],[(0,1,2,3)])
 bg=put(bpy.data.objects.new('Cyclorama',plane),cam,(0,0,-155));bg.scale=(155*18.6/(min(lens,31.)),155*18.6/(min(lens,31.))*9/16,1)
 for att in ['shadow','diffuse','glossy','transmission','volume_scatter']:setattr(bg,'visible_'+att,False)
 p=bpy.data.materials.new('Horizon');p.use_nodes=True
 plane.materials.append(p)
camera_points={}
def camera(t,width,a,e,tilt,target=(0,0,0)):
 m=orient(a,e,tilt)
 p=V(target)+m@V((0,0,width*cam.data.lens/36))
 camera_points[t]=p.copy()
 ang=m.to_euler('XYZ',cam.rotation_euler)
 keys(cam,t,p,ang)
