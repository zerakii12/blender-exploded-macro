# The inside is bonded to the cone, the outside to the basket. Travel in centimetres.
# The rolling crest shifts sideways as well as axially, and relaxes after each reversal.
outside=.36
inside=.25
waveKeys=[]
def flexGeometry(group0,action):
 items=[]
 for obj in group0.children:
  if obj.type!='MESH':continue
  obj.shape_key_add(name='Rest')
  for m,stroke in [(-1,inside),(1,outside)]:
   key=obj.shape_key_add(name='Compression' if m<0 else 'Extension')
   for d in key.data:
    x,y,z=d.co
    rad=hypot(x,y)
    if action=='leads':rate=1.-ramp(1.004,1.889,rad)
    elif action=='damping':rate=1.-ease(.995,1.617,rad)
    else:rate=1.-sat((rad-1.779)/.52)
    bend=sin(pi*rate)
    if action=='edge':
     # Fold rolls out as the cone lifts. The outer clamping land never changes radius.
     radius=rad+(.084 if m>0 else -.067)*bend
     d.co.x=x*radius/rad;d.co.y=y*radius/rad
     d.co.z=z+rate*stroke*m-(.052 if m>0 else .028)*bend**1.3
    elif action=='damping':
     d.co.z=z+rate*stroke*m-.008*bend*bend
    else:
     d.co.z=z+rate*stroke*m+.029*m*bend
   items.append((m,key))
  if action=='edge':
   key=obj.shape_key_add(name='Roll / follow through')
   key.slider_min=-1;key.slider_max=1
   for d in key.data:
    x,y,z=d.co;rad=hypot(x,y)
    w=sat((rad-1.779)/.52)
    d.co.z=z+.052*sin(w*pi)**2
   waveKeys.append(key)
 return items
