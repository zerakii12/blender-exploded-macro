collection('00    /    Porcelain studio')
# Procedural studio environment, shaped strip boxes with negative fill flags.
def latlong():
 w=1024;h=512
 i,j=np.meshgrid(np.linspace(-pi,pi,w),np.linspace(-pi/2,pi/2,h))
 x,y,z=np.cos(j)*np.cos(i),-np.cos(j)*np.sin(i),np.sin(j)
 light=np.zeros((h,w,4),np.float32);light[:,:,3]=1.
 light[:,:,:3]=(.006+.032*(z>0)+.52*np.clip((-z-.06)*1.7,0,1)**1.62)[:,:,None] *np.array([.97,.985,1.04])
 for az,e,hw,hh,d,k,tint in [
 (-43,53,43,15,6.8,.094,(1,.967,.927)),(84,43,57,19,4.3,.38,(.938,.965,1.)),(-164,7,17,44,4.17,.184,(1.,.956,.909)),(154,-19,7,46,1.8,.22,(1.,.95,.91)),(-93,1,9,51,4.1,.16,(.92,.955,1.)),(9,13,4,35,5.1,.17,(1.,.981,.962)),(58,-40,33,14,1.82,.85,(1.,.964,.934)),(-101,83,50,13,2.3,.39,(1.,.98,.94)),(-8,-8,55,1.6,2.05,.21,(1.,.97,.93)),(63,8,19,4,2.8,.25,(1.,.96,.91))]:
  a=az*D;b=e*D;X=x*cos(a)+y*sin(a);F=cos(b)*X+z*sin(b);U=y*cos(a)-x*sin(a);V=z*cos(b)-X*sin(b)
  mask=np.maximum(np.abs(U)/math.tan(hw*D),np.abs(V)/math.tan(hh*D))/np.maximum(.00001,F)
  light[:,:,:3]+=(np.clip((1.1-mask)/k,0,1)*d)[:,:,None]*np.array(tint)
 im=bpy.data.images.new('Silk  •  hand lit panorama',width=w,height=h,float_buffer=True)
 light[:,:,:3]=light[:,:,:3]*.14+.86*np.mean(light[:,:,:3],axis=2,keepdims=True)
 im.pixels.foreach_set(light.ravel());im.pack();return im
sc.world=bpy.data.worlds.new('Opal');sc.world.use_nodes=True
nt=sc.world.node_tree;b=nt.nodes['Background'];ev=nt.nodes.new('ShaderNodeTexEnvironment');ev.image=latlong()
nt.links.new(ev.outputs[0],b.inputs[0]);b.inputs[1].default_value=.85
cam=put(bpy.data.objects.new('Orbit',bpy.data.cameras.new('Prime')))
sc.camera=cam;cam.rotation_mode='QUATERNION';cd=cam.data
cd.sensor_width=36;cd.clip_start=.015;cd.clip_end=4000;cd.dof.use_dof=True;cd.dof.aperture_blades=9
def light(name,pos,w,h,en,c=(1,1,1),aim=O):
 ld=bpy.data.lights.new(name,'AREA');ld.color=c;ld.shape='RECTANGLE';ld.size=w;ld.size_y=h;ld.energy=en
 ob=put(bpy.data.objects.new(name,ld),None,pos,(V(aim)-V(pos)).to_track_quat('-Z','Y').to_euler())
 return ob
