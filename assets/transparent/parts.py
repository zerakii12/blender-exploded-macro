def disk(k,p,r,h,ma,b=.006,m=unit,n=40):
 k.ring(p[2],r,.0001,h,ma,b,n,p[:2],m)
def bar(k,a,b,r,ma,n=12):
 a=V(a);b=V(b);d=b-a;disk(k,(a+b)*.5,r,d.length,ma,0,d.to_track_quat('Z','Y').to_matrix(),n)
def rod(k,a,b,width,depth,ma,bevel=.008):
 a=V(a);b=V(b);d=b-a;k.box((a+b)*.5,(width,depth,d.length),ma,bevel,d.to_track_quat('Z','Y').to_matrix())
def wire(k,path,r,ma,n=10,closed=False):
 path=list(map(V,path));l=len(path);verts=[];faces=[];up=V((0,0,1))
 for j,p in enumerate(path):
  prev=path[j-1] if j>0 or closed else p;nex=path[(j+1)%l] if j<l-1 or closed else p
  t=(nex-prev).normalized()
  if abs(up.dot(t))>.98:up=V((0,1,0)) if abs(t.y)<.96 else V((1,0,0))
  a=t.cross(up).normalized();up=a.cross(t).normalized()
  for i in range(n):
   th=tau*i/n;verts.append(p+r*(cos(th)*a+sin(th)*up))
   if j or closed:
    h=(j-1)%l;faces.append((h*n+i,j*n+i,j*n+(i+1)%n,h*n+(i+1)%n))
 k.add(verts,faces,ma,0,True)
def polyRound(x,y,w,h,r,steps=8):
 return [(x+ix*(w/2-r)+r*cos((j+i/steps)*pi/2),y+iy*(h/2-r)+r*sin((j+i/steps)*pi/2)) for j,(ix,iy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))) for i in range(steps+1)]
def rbox(k,p,size,r,ma,b=.008,m=unit):
 k.prism(p,polyRound(0,0,*size[:2],r),size[2],ma,b,m)
def kit(name,parent=None,p=O,m=unit):return Kit(group(name,parent,p,m.to_euler()))
matt=mat('Rubber   /   powder','090a0c',.016,.535,.072)
pom=mat('POM   /   injection','0c0d0f',.164,.29,.029,.098)
jet=mat('PVD   /   charcoal','2b2b2f',.8,.229,.037,.12)
nick=mat('Palladium','ccd0d3',.997,.112,.026)
chrome=mat('Bright steel','e6e6e6',.999,.092,.009)
gold=mat('BeCu   /   spring','c6874a',.846,.245,.041)
brz=mat('Satin copper','c47744',.916,.224,.039)
cinnabar=mat('Indicator   /   vermilion','fb430d',.34,.209,.018,.15)
cover=mat('Hard black','0d0d10',.64,.215,.043,.17)
def keys(o,prop,value,f):
 setattr(o,prop,value);o.keyframe_insert(data_path=prop,frame=f)
def tr(o,f,loc=None,rot=None,scale=None):
 if loc is not None:keys(o,'location',loc,f)
 if rot is not None:keys(o,'rotation_euler',rot.to_euler() if type(rot)==Matrix else rot,f)
 if scale is not None:keys(o,'scale',scale,f)
def view(f,az,alt,c,w,lens=91,fo=-.45,ap=2.6,roll=0):
 c=V(c);d=vec(az,alt);dist=w*lens/36
 keys(cam,'location',c+d*dist,f)
 keys(cam,'rotation_quaternion',orient(az,alt,roll).to_quaternion(),f)
 keys(cd,'lens',lens,f);keys(cd.dof,'focus_distance',dist+fo,f);keys(cd.dof,'aperture_fstop',ap,f)
def spring(k,a,b,r,wire_r,turns,ma):
 p=V(a);v=V(b)-p;u=v.normalized();side=u.cross(X if abs(u.x)<.95 else Y).normalized();up=u.cross(side)
 count=round(turns*46)
 def hel(x):
  z=(max(0,min(1,(x-.115)/.77))*.77+x*.23)
  t=2*pi*x*turns
  return p+v*z+(side*cos(t)+up*sin(t))*r
 wire(k,[hel(i/count) for i in range(count+1)],wire_r,ma,12)
def corners(a,b):
 return [(i*a,j*b) for i in (-1,1) for j in (-1,1)]
# Ring with rounded rectangular perimeter and a circular or rectangular aperture.
def mould(k,z,w,d,h,r,cut,ma,bevel=.014):
 outer=polyRound(0,0,w,d,r,15);n=len(outer)
 inner=[posr(cut,atan2(y,x))[:2] for x,y in outer] if isinstance(cut,(float,int)) else polyRound(0,0,*cut,15)
 v=[(x,y,a)for c,a in [(outer,z-h/2),(outer,z+h/2),(inner,z+h/2),(inner,z-h/2)]for x,y in c]
 fs=[]
 for j in range(4):
  for i in range(n):
   a=j*n+i;b=j*n+(i+1)%n;c=(b+n)%(4*n);d=(a+n)%(4*n)
   fs.append((a,b,c,d))
 k.add(v,fs,ma,bevel)
def stud(k,x,y,z,scale=.77):
 k.ring(z,.122*scale,.063*scale,.045*scale,jet,.006,44,(x,y))
 k.screw(x,y,z+.034*scale,scale,nick,pi/5)
def helixCap(k,z,r,n,w,h,ma,tilt=.0):
 for j in range(n):
  t=j*tau/n
  k.box(posr(r,t,z),(w*.95,w,h),ma,min(w*.36,.009),rotz(t)@rotx(tilt))
def pads(k,z,where,lenz=.3):
 for j,(x,y) in enumerate(where):
  k.box((x,y,z+.044),(.199,.155,.094),pom,.014)
  k.box((x,y,z-lenz*.5),(.065,.036,lenz),brass,.006)
  k.box((x,y,z-lenz*.82),(.069,.04,.023),nick,.003)
def cubic(t,*pairs):
 a=list(zip(pairs[::2],pairs[1::2]))
 if t<=a[0][0]:return a[0][1]
 for i in range(1,len(a)):
  if t<=a[i][0]:
   x0,y0=a[i-1];x1,y1=a[i];h=x1-x0;u=(t-x0)/h
   m0=0 if i==1 else (y1-a[i-2][1])/(x1-a[i-2][0])
   m1=0 if i==len(a)-1 else (a[i+1][1]-y0)/(a[i+1][0]-x0)
   return y0+(y1-y0)*u*u*(3-2*u)+h*u*(1-u)*((1-u)*m0-u*m1)
 return a[-1][1]
def join(t,start,end,overshoot=.017):
 q=ramp(start,end,t)
 return 1.-q-overshoot*(sin(pi*sat((t-end+.044)/.166))**2)
