# Switch / light rig. Narrow specular fields separated by negative fill.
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
 s=n('ShaderNodeVectorMath');s.operation='DOT_PRODUCT';s.inputs[1].default_value=(.910,.158,0)
 l(coord.outputs['Window'],s.inputs[0])
 sep=n('ShaderNodeSeparateXYZ');l(coord.outputs['Window'],sep.inputs[0])
 mv=n('ShaderNodeCombineXYZ');l(s.outputs['Value'],mv.inputs[0]);l(sep.outputs['Y'],mv.inputs[1])
 l(mv.outputs[0],sq.inputs[0]);sq.inputs[1].default_value=(.635,.856,0)
 val=n('ShaderNodeValToRGB');val.location=(-622,0);cr=val.color_ramp;cr.interpolation='B_SPLINE'
 cr.elements.remove(cr.elements[1])
 for ix,(x,v)in enumerate([(0,.552),(.22,.575),(.42,.416),(.62,.243),(.865,.131),(1,.097)]):
  (cr.elements.new(x) if ix else cr.elements[0]).color=(v,v,v,1)
 l(sq.outputs['Value'],val.inputs[0])
 e=n('ShaderNodeEmission');e.location=(-197,34);l(val.outputs[0],e.inputs[0])
 l(e.outputs[0],nt.nodes['Material Output'].inputs[0])
 k=kit('Gradient sweep',cam,(0,0,-70));k.add([(-126,-126,0),(126,-126,0),(126,126,0),(-126,126,0)],[(0,1,2,3)],ma)
 ob=k.build().children[0];ob.visible_diffuse=ob.visible_glossy=ob.visible_shadow=ob.visible_volume_scatter=False
sweep()

b.inputs[1].default_value=.028
cd.lens=92;cd.sensor_fit='HORIZONTAL';cd.dof.aperture_blades=9
light('Seamless rear silk',(-.1,4.51,1.61),6.012,2.38,11,(1,1,1),(0,0,.226))
light('Rim left',(-4.873,2.06,1.63),.354,3.6,22,(1,1,1),(0,0,.4))
light('Right flag slit',(4.63,1.86,1.575),.221,3.02,9,(1,1,1),(0,0,.5))
light('Catch   /   wire',(-2.7,-3.8,.69),.257,1.63,9,(1,1,1),(0,0,.11))
light('Pin   /   wire',(2.21,-4.53,.55),.16,2.41,14,(1,1,1),(0,0,.11))
light('Overhead',(0,1.07,4.782),4.16,1.49,22,(1,1,1),(0,0,.26))

light('Long reflection • tail',(.36,6.03,-.425),4.73,1.29,21,(1,1,1),(0,0,.419))
light('Silver edge A',(-1.66,-3.11,.052),.328,.251,12,(1,1,1),(0,0,.222))
light('Silver edge B',(2.769,-1.13,-.047),.285,.282,15,(1,1,1),(0,0,.373))
light('Low return',(-2.56,-2.33,-1.418),1.19,.318,10,(1,1,1),(0,0,.519))

light('Gate return   /  edge',(-1.28,4.3,.438),5.24,.657,52,(1,1,1),(0,0,-.731))
light('Spring glint • left',(-4.32,-.98,1.929),.142,3.094,58,(1,1,1),(0.,0.,.222))
light('Spring glint • right',(4.328,-.373,.321),.103,3.785,45,(1,1,1),(0.,0.,.272))

light('Back flag   /   ivory',(0.08,5.41,2.236),4.47,1.46,4.7,(1,1,1),(0,0,.34))
light('Bevel glint',(.218,3.23,1.03),2.18,.423,2.1,(1,1,1),(0,0,.416))
for ob0 in sc.objects:
 if ob0.type=='LIGHT':
  ob0.visible_transmission='Seamless' not in ob0.name and 'Gate return' not in ob0.name and 'Long reflection' not in ob0.name

light('Pearl low   /   strip',(.073,4.62,.741),5.3,.766,7.45,(1,1,1),(0,0,.53))
light('Low tracing strip',(.03,3.72,-.215),4.91,.495,4.1,(1,1,1),(0,0,.106))
light('Left wall',(-3.79,1.4,0),1.511,4.758,26,(1,1,1),(0,0,.338))

light('Foot strip    /   acrylic',(.73,-2.95,-.56),4.28,.162,10,(1,1,1),(0,0,.244))
light('Trace    /   graphite',(-3.87,.81,-.53),.154,1.836,24,(1,1,1),(0,0,.225))
