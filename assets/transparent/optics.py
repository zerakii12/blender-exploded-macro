# Speaker / light rig. Narrow specular fields separated by negative fill.
# All dimensions in 10 mm. Leave the centre unlit to model the ribs by refraction.
def clear(name,tint,rough,unused):
 m=mat(name,tint,0,rough)
 nt=m.node_tree;l=nt.links.new;n=nt.nodes.new
 glass=nt.nodes['Principled BSDF'];glass.location=(-450,200)
 glass.inputs['Transmission Weight'].default_value=1.
 glass.inputs['IOR'].default_value=1.559
 glass.inputs['Coat Weight'].default_value=.035
 glass.inputs['Coat Roughness'].default_value=.042
 ray=n('ShaderNodeLightPath');ray.location=(-1170,-370)
 full=n('ShaderNodeMath');full.operation='GREATER_THAN';full.location=(-955,-665)
 l(ray.outputs['Transmission Depth'],full.inputs[0]);full.inputs[1].default_value=11.25
 vis=n('ShaderNodeMath');vis.operation='MAXIMUM';vis.location=(-720,-346)
 l(ray.outputs['Is Shadow Ray'],vis.inputs[0]);l(full.outputs[0],vis.inputs[1])
 filt=n('ShaderNodeBsdfTransparent');filt.location=(-434,-295)
 filt.inputs[0].default_value=(.941,.945,.95,1.)
 sh=n('ShaderNodeMixShader');sh.location=(13,-76)
 l(vis.outputs[0],sh.inputs[0]);l(glass.outputs[0],sh.inputs[1]);l(filt.outputs[0],sh.inputs[2])
 nt.nodes['Material Output'].location=(318,-76);l(sh.outputs[0],nt.nodes['Material Output'].inputs['Surface'])
 return m
pc=clear('PC   /   moulding','feffff',.019,0)
edg=clear('PC   /   machined face','fbfcfd',.052,0)
acrylic=clear('PC   /   polished facet','ffffff',.023,0)
def sweep():
 ma=mat('Cove   /   grey silver','ffffff',0,1)
 nt=ma.node_tree;n=nt.nodes.new;l=nt.links.new
 coord=n('ShaderNodeTexCoord');coord.location=(-1100,0)
 sq=n('ShaderNodeVectorMath');sq.operation='DISTANCE';sq.location=(-885,0)
 l(coord.outputs['Window'],sq.inputs[0]);sq.inputs[1].default_value=(.557,.858,0)
 val=n('ShaderNodeValToRGB');val.location=(-622,0);cr=val.color_ramp;cr.interpolation='B_SPLINE'
 cr.elements.remove(cr.elements[1])
 for ix,(x,v)in enumerate([(0,.698),(.22,.634),(.42,.434),(.62,.226),(.865,.104),(1,.079)]):
  (cr.elements.new(x) if ix else cr.elements[0]).color=(v,v,v,1)
 l(sq.outputs['Value'],val.inputs[0])
 e=n('ShaderNodeEmission');e.location=(-197,34);l(val.outputs[0],e.inputs[0])
 l(e.outputs[0],nt.nodes['Material Output'].inputs[0])
 k=kit('Gradient sweep',cam,(0,0,-70));k.add([(-126,-126,0),(126,-126,0),(126,126,0),(-126,126,0)],[(0,1,2,3)],ma)
 ob=k.build().children[0];ob.visible_diffuse=ob.visible_glossy=ob.visible_shadow=ob.visible_volume_scatter=False
sweep()
# Broad back card, two edge boxes, two slit reflections in the winding.
b.inputs[1].default_value=.088
light('Softbox   /   back',(-.92,5.6,5.39),6.35,2.306,157,(1,1,1),(0,0,1.873))
light('Key   /   left',(-4.75,2.2,3.87),.9,5.25,157,(1,1,1),(0,0,1.96))
light('Trace   /   right',(4.37,1.45,2.43),.348,5.33,98,(.983,.99,1),(0,0,1.71))
light('Crown   /   grey window',(-.63,-1.51,6.36),3.2,.422,15,(1,1,1),(0,0,1.33))
light('Voice   /   ribbon',(-1.119,-5.72,1.43),.201,3.56,20,(1,.99,.97),(0,0,1.46))
light('Voice   /   foil',(2.93,-5,1.223),.077,1.862,3.25,(1,1,1),(0,0,1.2))
light('Under   /   strip',(1.25,2.2,-4.23),3.44,.284,16,(1,1,1),(0,0,.33))
cd.lens=100;cd.sensor_fit='HORIZONTAL';cd.dof.aperture_fstop=2.42


light('Dome   /   feather box',(-3.57,-1.82,5.315),2.22,4.65,43,(1.,1.,1.),(0,0,2.51))
light('Dome   /   bounce',(4.47,-.612,7.51),.829,4.19,42,(1.,1.,1.),(0,0,2.38))
light('Metal   /   side softbox',(-4.17,-3.27,.729),1.594,3.091,21,(1.,1.,1.),(0,0,1.02))
light('Accent   /   silvers',(3.83,-2.28,1.74),.42,2.996,16.05,(1.,1.,1.),(0,0,1.52))

light('Silk   /   scalp',(-1.14,1.91,8.226),4.632,1.758,87,(1.,1.,1.),(0.,0.,2.56))
light('Baffle   /   edge',(1.425,-3.676,-2.617),4.113,1.451,18.,(1.,1.,1.),(0.,0.,1.29))
for ob in bpy.context.scene.objects:
 if ob.type=='LIGHT':
  tilt={'Metal':-.198,'Accent':.149,'Voice':.061,'Silk':-.52}.get(ob.name.split()[0],0)
  if tilt:ob.rotation_euler=(ob.rotation_euler.to_matrix()@rotz(tilt)).to_euler()
