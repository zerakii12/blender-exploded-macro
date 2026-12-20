# Final Cycles material, light and camera pass.
sc.cycles.sample_clamp_indirect=5.0
def surface(ma,base,metal,rough,kind='matte',amp=1.0):
 nt=ma.node_tree;ns=nt.nodes;link=nt.links.new;b=ns.get('Principled BSDF')
 for name in ['Base Color','Roughness','Normal','Tangent']:
  for l in list(b.inputs[name].links):nt.links.remove(l)
 for name,val in [('Base Color',col(base)),('Metallic',metal),('Roughness',rough),('Coat Weight',.024 if kind=='cast' else .0),('Specular IOR Level',.397),('Coat Roughness',.24)]:
  b.inputs[name].default_value=val
 ma.diffuse_color=col(base)
 def node(kind,x,y):
  a=ns.new('ShaderNode'+kind);a.location=(x,y);return a
 tex=node('TexCoord',-1800,-120)
 uv=tex.outputs['Object']
 def noise(u,scale,x,y,detail=1.0):
  nd=node('TexNoise',x,y)
  nd.inputs['Scale'].default_value=scale;nd.inputs['Detail'].default_value=detail;nd.inputs['Roughness'].default_value=.518
  link(u,nd.inputs[0]);return nd.outputs[0]
 def vec(u,operation,x,y,arg=1):
  nd=node('VectorMath',x,y);nd.operation=operation
  link(u,nd.inputs[0])
  if operation=='MULTIPLY':nd.inputs[1].default_value=arg
  return nd.outputs['Value' if operation=='LENGTH' else 0]
 def scalar(u,operation,x,y,arg=1):
  nd=node('Math',x,y);nd.operation=operation
  link(u,nd.inputs[0])
  if isinstance(arg,(int,float)):nd.inputs[1].default_value=arg
  else:link(arg,nd.inputs[1])
  return nd.outputs[0]
 def mixfactor(u,y,lo,hi):
  nd=node('MapRange',-280,y);nd.inputs['To Min'].default_value=lo;nd.inputs['To Max'].default_value=hi;link(u,nd.inputs[0]);return nd.outputs[0]
 broad=noise(uv,3.14,-1400,360,2.2)
 if kind in ('spun','brush','satin'):
  # A radius/height field leaves the lathe lines on both faces and walls.
  if kind=='spun':
   uvFlat=vec(uv,'MULTIPLY',-1540,-300,(1,1,0));rad=vec(uvFlat,'LENGTH',-1320,-300)
   split=node('SeparateXYZ',-1490,-611);link(uv,split.inputs[0])
   xy=node('CombineXYZ',-1126,-550);link(rad,xy.inputs[0]);link(split.outputs[2],xy.inputs[1])
   p=xy.outputs[0]
   tangent=node('Tangent',-288,-720);tangent.direction_type='RADIAL';tangent.axis='Z'
   link(tangent.outputs[0],b.inputs['Tangent'])
   b.inputs['Anisotropic'].default_value=.49
  else:
   p=vec(uv,'MULTIPLY',-1274,-313,(1,.051,.82) if ma.name.startswith('Argent / vertical') else (.045,1,.761) if kind=='brush' else (.186,.89,1))
  fine=noise(p,46 if kind=='spun' else 53,-890,-260,1.3)
  strength=.171*amp;depth=.013;wav=.32*amp
  grain=noise(uv,65,-1270,86,1.1)
  detail=scalar(scalar(fine,'MULTIPLY',-775,-30,.694),'ADD',-582,-2,scalar(grain,'MULTIPLY',-923,152,.306))
 else:
  fine=noise(uv,62 if kind=='cast' else 49,-1151,-195,2.1);detail=fine
  strength=(.338 if kind=='cast' else .21)*amp;depth=.014 if kind=='cast' else .014;wav=.253*amp
 val=scalar(scalar(detail,'MULTIPLY',-425,179,.703),'ADD',-229,195,scalar(broad,'MULTIPLY',-607,361,.297))
 link(mixfactor(val,16,max(.06,rough-wav/2),min(.83,rough+wav/2)),b.inputs['Roughness'])
 bn=node('Bump',-208,-329);bn.inputs['Strength'].default_value=strength;bn.inputs['Distance'].default_value=depth
 link(detail,bn.inputs['Height']);link(bn.outputs['Normal'],b.inputs['Normal'])
 mul=node('VectorMath',-219,492);mul.operation='SCALE';mul.inputs[0].default_value=col(base)[:3]
 k=(.526 if kind=='cast' else .38)*amp
 link(mixfactor(val,750,1.-k,1.+k),mul.inputs['Scale']);link(mul.outputs[0],b.inputs['Base Color'])
collection('Light  /  Counterform')
world=sc.world.node_tree.nodes['Background']
world.inputs[0].default_value=(.735,.774,.827,1);world.inputs[1].default_value=.104
cool=(.788,.883,1.);neutral=(.992,.99,.988);ivory=(1,.914,.824)
def soft(name,p,w,h,power,color=neutral,roll=0,aim=(0,0,0),sweep=None):
 l=bpy.data.lights.new(name,'AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.energy=power;l.color=color
 pos=ref@V(p);target=ref@V(aim);o=put(bpy.data.objects.new(name,l))
 def place(position,f=None):
  o.location=position;o.rotation_euler=((target-position).to_track_quat('-Z','Y')@Quaternion((0,0,1),radians(roll))).to_euler()
  if f is not None:
   for prop in ['location','rotation_euler']:o.keyframe_insert(data_path=prop,frame=f)
 if sweep:
  for f,u in [(1,0),(27,.153),(85,1.),(120,0)]:place(pos+ref@V(sweep)*u,f)
 else:place(pos)
 return o
def flag(p,w,h,a,gloss=.008):
 n=V(p).normalized()
 m=bpy.data.meshes.new('Flag fabric')
 m.from_pydata([(-w,-h,0),(w,-h,0),(w,h,0),(-w,h,0)],[],[(0,1,2,3)])
 q=(ref@(-n)).to_track_quat('Z','Y')@Quaternion((0,0,1),radians(a))
 o=put(bpy.data.objects.new('Black flag',m),None,ref@V(p),q.to_euler())
 o.visible_camera=False;o.visible_shadow=False;o.visible_diffuse=False
 o.visible_transmission=False
 mi=bpy.data.materials.new('Negative fill');mi.use_nodes=True;nt=mi.node_tree;em=nt.nodes.new('ShaderNodeEmission')
 em.inputs[1].default_value=gloss;nt.links.new(em.outputs[0],nt.nodes['Material Output'].inputs[0]);m.materials.append(mi)

# A screen-space seamless with the falling light of a large diffusion cloth.
sc.view_settings.look='None'
sc.view_settings.view_transform='Khronos PBR Neutral'
sc.view_settings.exposure=0
sc.render.motion_blur_shutter=.392
sc.render.dither_intensity=1.25
def gradient():
 nt=bpy.data.materials['Horizon'].node_tree
 nt.nodes.clear()
 def n(kind,x,y):
  o=nt.nodes.new('ShaderNode'+kind);o.location=x,y;return o
 xy=n('TexCoord',-1100,0)
 di=n('VectorMath',-815,25);di.operation='DOT_PRODUCT';di.inputs[1].default_value=(1.,-.553,0)
 offset=n('Math',-584,31);offset.operation='ADD';offset.inputs[1].default_value=.553
 div=n('Math',-364,31);div.operation='DIVIDE';div.inputs[1].default_value=1.66
 grad=n('ValToRGB',-92,32);cr=grad.color_ramp
 cr.interpolation='B_SPLINE'
 B=[(0.,(80,85,90)),(.15,(114,118,122)),(.30,(142,144,146)),(.45,(166,167,169)),(.6,(185,185,185)),(.75,(199,199,199)),(.9,(207,207,207)),(1.06,(215,215,215)),(1.21,(219,219,219)),(1.36,(222,222,222)),(1.52,(224,224,224)),(1.66,(226,226,226))]
 for i,(x,triplet) in enumerate(B):
  el=cr.elements[0] if i==0 else cr.elements[-1] if i==len(B)-1 else cr.elements.new(x/1.66)
  el.color=tuple(.04+((v/255+.055)/1.055)**2.4 for v in triplet)+(1,)
 lt=n('Emission',253,32);out=n('OutputMaterial',489,33)
 for u,v in [(xy.outputs['Window'],di.inputs[0]),(di.outputs['Value'],offset.inputs[0]),(offset.outputs[0],div.inputs[0]),(div.outputs[0],grad.inputs[0]),(grad.outputs[0],lt.inputs[0]),(lt.outputs[0],out.inputs[0])]:nt.links.new(u,v)
 for f,k,e in [(1,-.024,.836),(22,-.011,.963),(41,.032,1),(64,.014,1),(94,.015,.993),(120,.001,.956)]:
  for io,value in [(offset.inputs[1],.553+k),(lt.inputs[1],e)]:
   io.default_value=value
   io.keyframe_insert(data_path='default_value',frame=f)
gradient()
# Separate response of graphite overmould, ceramic, machined alloy, bearings, and elastomer.
def finish(ma,hexval,metal,rough,kind='matte',amp=.39,coat=0):
 surface(ma,hexval,metal,rough,kind,amp)
 b=ma.node_tree.nodes['Principled BSDF']
 b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.26
def polish():
 finish(black,'242733',.282,.354,'cast',.59)
 finish(dark,'333a43',.353,.412,'cast',.48)
 finish(ti,'808993',.835,.33,'satin',.594)
 finish(bright,'d5d9df',.968,.19,'satin',.275)
 finish(steel,'a6adb3',.942,.287,'brush',.578)
 finish(ink,'13141b',.265,.483,'matte',.36)
 finish(gun,'3d4655',.821,.341,'satin',.525)
 finish(pearl,'c4c8cd',.621,.273,'satin',.48)
 finish(rubber,'1b1e26',.034,.571,'cast',.75)
 finish(amber,'c41326',.42,.281,'matte',.23,.24)
 finish(brass,'b09a78',.906,.293,'satin',.35)

polish()
# Key reflection on top, bright edge on rear, weak frontal diffusion.
world.inputs[0].default_value=(.725,.795,.904,1)
world.inputs[1].default_value=.121
def booth(scale,frontal):
 global ref
 def light(name,pos,w,h,en,c=neutral,roll=0,move=None):
  return soft(name,V(pos)*scale,w*scale,h*scale,en*scale**2,c,roll,sweep=V(move)*scale if move else None)
 light('Cove / key',(-4.3,10,-2.1),14.3,6.25,1521,(.956,.974,1.),-17)
 light('Cold edge',(-4.5,7.73,-8.73),16.45,1.97,1183,(.79,.865,1),11)
 light('Trailing strip',(11.6,2,-4),2.92,13.7,663,(.727,.813,1),4)
 light('White return',(-12.4,.21,-.54),2.82,13.2,458,ivory,-11)
 light('Camera sheet',(-2,2.91,12.2),12.9,9.6,frontal,(.804,.881,1),-38)
 light('Top sweep',(-9.74,9.32,6.21),6.2,13,713,(.948,.965,1),-21,(15.,.05,0))
 light('Undercut',(-1.8,-7.8,-4.7),12,1.22,178,cool,13)
 flag((6*scale,-2*scale,7*scale),4.37*scale,4.8*scale,-13,.013)
 flag((-3*scale,-6.6*scale,2*scale),7*scale,2.5*scale,23,.021)
if shot=='A':ref=orient(-37,16,0)
if shot=='B':ref=orient(65,64,-65)

booth(1.027 if shot=='A' else 1.,464)
cam.data.dof.use_dof=True;cam.data.dof.aperture_blades=9
for frame in range(1,NFR+1):
 eye=camera_points[frame]
 pt,stop=(focusmark[frame] if 'focusmark' in globals() else ((0,0,.23),.742))
 cam.data.dof.focus_distance=(eye-V(pt)).length
 cam.data.dof.aperture_fstop=stop
 for key in ('dof.focus_distance','dof.aperture_fstop'):cam.data.keyframe_insert(data_path=key,frame=frame)

if shot=='A':
 finish(case,'29292b',.177,.364,'cast',.646)
 finish(polym,'181716',.327,.331,'cast',.47)
 finish(bpy.data.materials['Mineral graphite'],'56595b',.292,.352,'cast',.579)
 finish(gun,'414447',.837,.346,'satin',.394)
 finish(flank,'1a1919',.153,.369,'cast',.435)
 world.inputs[0].default_value=(.79,.81,.86,1)
 fill=soft('Left wall / warm',(-7.851,1.38,9.26),9.437,11.844,1363,(1,.973,.926),0)
 for f,intensity in [(1,931),(33,1181),(45,31),(69,12),(86,12),(105,161),(120,98),(134,192),(144,386),(160,412),(171,398),(180,1470),(192,1054)]:
  fill.data.energy=intensity
  fill.data.keyframe_insert(data_path='energy',frame=f)
 gripLight=soft('Grip',(-8.6,-2,3.1),3.18,7.61,632,(1,.979,.946),12,aim=(0,0,-1.9))

 whitepaper=soft('Web / sheen',(-4.33,7.811,-1.59),9.875,5.22,637,neutral,10)
 for f,intensity in [(1,131),(32,141),(46,2622),(57,2046),(92,253),(120,15)]:
  whitepaper.data.energy=intensity
  whitepaper.data.keyframe_insert(data_path='energy',frame=f)

 for f,intensity in [(1,610),(33,661),(46,49),(63,0),(120,0),(151,0),(161,83),(170,83),(181,479),(192,516)]:
  gripLight.data.energy=intensity
  gripLight.data.keyframe_insert(data_path='energy',frame=f)
 soft('Upper card',(4.5,6.45,6.9),12,4.4,257,neutral,-17)

if shot=='B':
 finish(silver,'e1dfd8',.979,.151,'satin',.18)
 finish(frost,'bcbab7',.918,.263,'brush',.526)
 finish(blue,'254674',.878,.191,'satin',.384)
 finish(deep,'0c1833',.83,.235,'satin',.321)
 finish(gilt,'d3ad79',.934,.273,'satin',.382)
 finish(bpy.data.materials['Argent / vertical brush'],'e7e2d5',.562,.407,'brush',.746)
 finish(track,'c9c8c3',.693,.386,'spun',.497)
 finish(sub,'c5c3bc',.614,.323,'satin',.541)
 finish(hide,'202025',.079,.454,'cast',1.11,.061)
 finish(bpy.data.materials['Calibre / pale beryllium bronze'],'c7a77b',.915,.282,'satin',.46)
 finish(bpy.data.materials['Calibre / rhodium'],'d4d2cb',.946,.268,'satin',.412)
 soft('Polish / blade',(-3.7,-2,8.7),2.1,16,279,neutral,14,sweep=(9.52,-1.34,.1))
 soft('Silk / return',(-3,4.5,10.5),15.3,8,341,ivory,-8)
 flag((3,-3.81,6.69),2.18,7.5,-12,.014)
 flag((-5.44,4.66,9.2),2.81,6.2,16,.021)


def moving_card(label,pos,aim,width,height,angle,curve,tint=neutral):
 light=soft(label,ref.transposed()@V(pos),width,height,1,tint,angle,ref.transposed()@V(aim))
 for f,value in [(1,0),*curve]:
  light.data.energy=value;light.data.keyframe_insert(data_path='energy',frame=f)
if shot=='A':
 moving_card('Core / stripe',(6,-5.9,-1.9),(2.8,-1.,1.35),4.88,6.5,21,[(113,0),(123,582),(134,284),(142,0)])
 moving_card('Core / rake',(-.4,-2.4,3.3),(2.8,-1.,1.35),1.8,2.7,-12,[(113,0),(123,75),(134,255),(142,0)])
 moving_card('Cassette / end',(15.55,2.85,-1.48),(11.46,0,-2.53),2.8,6.1,16,[(153,0),(161,695),(169,964),(176,0)])
 moving_card('Cassette / line',(11.80,-6.29,.81),(8.136,0,-2.211),6.9,3.47,30,[(151,0),(160,259),(169,414),(178,0)])
 moving_card('Hero / case right',(6.9,-6.73,2.4),(.16,-.8,.8),5.1,8.52,-12,[(172,0),(181,517),(192,379)])
if shot=='B':
 moving_card('Caseback / silk',(4.62,-4.41,-12.46),(0,0,-5.18),5.41,8.853,-18,[(134,0),(142,346),(153,279),(161,0)],ivory)
 moving_card('Caseback / slash',(-5.08,2.14,-9.28),(.122,0,-6.63),1.644,11.4,8,[(134,0),(142,394),(153,213),(161,0)])
 moving_card('Coin edge / pick-up',(6.21,-4.27,-2.42),(5,0,-5),1.12,7.72,14,[(153,0),(161,268),(169,141),(175,0)],ivory)

if shot=='product':
 product_lighting()
