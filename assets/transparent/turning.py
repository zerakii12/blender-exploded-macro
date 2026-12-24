# Microgrooves follow the spindle axis. Keep the cut edges mirror polished.
def machined_finish(m,base,grain,anis,finish="turned"):
 nt=m.node_tree;n=nt.nodes.new;l=nt.links.new;b=nt.nodes['Principled BSDF']
 if finish=="turned":
  tangent=n('ShaderNodeTangent');tangent.direction_type='RADIAL';tangent.axis='Z'
  t=tangent.outputs['Tangent']
  rates=(1.8,1.8,159)
 else:
  axis=['brush_x','brush_y','brush_z'].index(finish)
  tangent=n('ShaderNodeVectorTransform')
  tangent.vector_type='VECTOR';tangent.convert_from='OBJECT';tangent.convert_to='WORLD'
  tangent.inputs[0].default_value=tuple(1. if i==axis else 0. for i in range(3))
  t=tangent.outputs[0]
  rates=tuple(2.8 if i==axis else 134. for i in range(3))
 tangent.location=(-435,-512)
 b.inputs['Anisotropic'].default_value=anis
 l(t,b.inputs['Tangent'])
 ref=n('ShaderNodeTexCoord');ref.location=(-1440,-622)
 scale=n('ShaderNodeVectorMath');scale.operation='MULTIPLY';scale.location=(-1198,-622)
 scale.inputs[1].default_value=rates
 l(ref.outputs['Object'],scale.inputs[0])
 noise=n('ShaderNodeTexNoise');noise.location=(-943,-613);noise.inputs['Scale'].default_value=1.17
 noise.inputs['Roughness'].default_value=.548;noise.inputs['Detail'].default_value=1.8
 l(scale.outputs[0],noise.inputs['Vector'])
 sr=n('ShaderNodeMapRange');sr.inputs['To Min'].default_value=base-grain;sr.inputs['To Max'].default_value=base+grain;sr.location=(-610,-181)
 l(noise.outputs['Fac'],sr.inputs[0]);l(sr.outputs[0],b.inputs['Roughness'])
 relief=n('ShaderNodeBump');relief.inputs['Strength'].default_value=.168;relief.inputs['Distance'].default_value=.00064
 relief.location=(-671,-754)
 l(noise.outputs[0],relief.inputs['Height']);l(relief.outputs[0],b.inputs['Normal'])
