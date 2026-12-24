# Damped impulses. The first four values in each row are rest, draw-in, release, rebound, in frames.
# Travel is intentionally exaggerated to show the mechanism at 24 fps.
beats=[(78,82,86,91,1.),(103,107,111,115,.87),(154,159,164,169,1.),(185,189,193,197,.92),(207,210,213,216,.76)]
def excursion(t):
 f=1+FPS*t
 def pulse(start,sink,crest,bottom,amount):
  q=bottom-crest
  if f<start or f>bottom+q*3:return 0.
  pts=[(start,0),(sink,-.219),(crest,.352),(bottom,-.234),
       (bottom+.89*q,.128),(bottom+1.64*q,-.062),(bottom+2.34*q,.022),(bottom+3*q,0.)]
  for (i,a),(j,b0) in zip(pts,pts[1:]):
   if i<=f<=j:
    k=(f-i)/(j-i)
    return (a+(b0-a)*.5*(1.-cos(k*pi)))*amount
  return 0.
 return sum(pulse(*v) for v in beats)
def motorOffsets(t):
 baseZ=-.131*join(t,1.134,1.794,0.)
 seat=baseZ-.578*join(t,1.124,1.772,0.)
 block=seat-.659*join(t,.972,1.604,0.)
 baseIron=block-.782*join(t,.842,1.398,0.)
 bobbin=3.122*join(t,1.322,2.038,0.)
 diag=3.636*join(t,1.52,2.292,0.)
 bezel=4.321*join(t,1.739,2.45,0.)
 return [baseIron,block,seat,baseZ,bobbin,diag,bezel]
def interp(t,*data):
 # Monotone cubic interpolation with stationary tangents where a move pauses.
 a=list(zip(data[::2],data[1::2]))
 if t<=a[0][0]:return a[0][1]
 def slope(i):
  if i==0 or i>=len(a)-1:return 0.
  u=(a[i][1]-a[i-1][1])/(a[i][0]-a[i-1][0])
  v=(a[i+1][1]-a[i][1])/(a[i+1][0]-a[i][0])
  return 0. if u*v<=0 else 2*u*v/(u+v)
 for i in range(1,len(a)):
  if t<=a[i][0]:
   x0,y0=a[i-1];x1,y1=a[i];h=x1-x0;u=(t-x0)/h
   return y0+(y1-y0)*u*u*(3-2*u)+h*u*(1-u)*((1-u)*slope(i-1)-u*slope(i))
 return a[-1][1]
for f in range(0,NFR+2):
 t=(f-1)*10/NFR
 dx=excursion(t)
 zp,zm,zt,zb,zc,zd,zr=motorOffsets(t)
 for obj,z0 in [(plate,zp),(magnet,zm),(topPlate,zt),(basket,zb),(terminal,zb),(coil,zc+dx),(spider,zc),(leads,zc),(cone,zd+dx),(edge,zd),(rim,zr),(fast,zr+.319*join(t,1.721,2.672,.002))]:
  tr(obj,f,(0,0,z0))
 for s,key in spKeys+leadKeys+edgeKeys:keys(key,'value',max(0,s*dx/(outside if s>0 else inside)),f)
 for key in waveKeys:keys(key,'value',max(-1.,min(1.,(excursion(t-.044)-dx)*3.91)),f)
 # Track the window for the first pair and settle on the front lip for the second pair.
 az=interp(t,0,13.7,1.568,19.2,2.48,13.5,3.23,3.08,4.84,-2.34,5.273,-3.09,6.34,8.5,7.37,11.07,8.09,20.07,9.05,23.55,9.934,30.78)
 el=interp(t,0,8.25,.91,7.42,1.675,6.96,2.478,11.87,3.271,3.69,4.91,-.33,5.24,1.53,6.385,35.1,7.377,35.56,7.978,54.42,8.594,56.67,9.83,32.4)
 wid=interp(t,0,14.31,.95,13.858,1.49,12.5,2.163,10.14,2.637,9.49,3.251,3.316,3.884,2.696,4.85,2.556,5.215,2.762,6.361,4.59,7.379,4.67,7.97,7.726,8.657,7.879,9.844,9.029)
 z=interp(t,0,2.638,1.03,2.759,1.541,3.492,1.766,3.485,2.42,1.719,3.292,1.382,4.963,1.326,5.35,1.661,6.282,2.636,7.398,2.636,8.052,2.206,8.712,2.104,9.84,1.826)
 slip=interp(t,0,-.071,1.44,-.032,2.711,.002,3.536,.077,4.98,-.083,6.352,0,7.31,0,8.234,.022,9.83,0)
 near0=interp(t,0,-.719,1.658,-.46,2.66,-1.204,3.223,-1.06,4.932,-1.025,5.869,-.938,6.303,-.394,7.354,-.411,8.18,-.398,9.863,-1.02)
 aperture=interp(t,0,1.46,1.327,1.581,2.36,2.19,3.312,3.5,4.853,4.06,5.833,1.65,6.353,1.822,7.515,2.276,8.429,1.885,9.85,1.721)
 roll=interp(t,0,0,1.425,-.62,3.455,-.305,5.34,.37,6.397,.15,7.34,.15,8.297,1.17,9.892,0)
 center=V((0,0,z))+V((cos(az*D),sin(az*D),0))*slip
 view(f,az,el,center,wid,100,near0,aperture,roll)
for n0,a0 in [('Floating',1),('Seat magnet',24),('Windings',36),('Cone',46),('Assembled',65),('Copper / compression',82),('Copper / release',86),('Reprise',111),('Dome',148),('Draw in',159),('Pistonic stroke',164),('Return',169),('Surround',193),('Last echo',213),('Complete',235)]:sc.timeline_markers.new(n0,frame=marker_frame(a0))
