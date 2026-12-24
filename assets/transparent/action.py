# Timing at 24 fps. Retimed assembly followed by light and deep strokes.
def track(t,*keys_):
 # Monotone Hermite tangents prevent false bounce at the hard stops.
 a=list(zip(keys_[::2],keys_[1::2]))
 def tan(i):
  if i==0:return (a[1][1]-a[0][1])/(a[1][0]-a[0][0])
  if i==len(a)-1:return 0.
  v1=(a[i][1]-a[i-1][1])/(a[i][0]-a[i-1][0])
  v2=(a[i+1][1]-a[i][1])/(a[i+1][0]-a[i][0])
  return 0. if v1*v2<=0 else 2*v1*v2/(v1+v2)
 if t<=a[0][0]:return a[0][1]
 for j in range(1,len(a)):
  if t<=a[j][0]:
   x0,y0=a[j-1];x1,y1=a[j];h=x1-x0;u=(t-x0)/h
   return y0+(y1-y0)*u*u*(3-2*u)+h*u*(1-u)*((1-u)*tan(j-1)-u*tan(j))
 return a[-1][1]
for f in range(0,NFR+2):
 t=(f-1)*41./NFR
 # Every section is animated separately until the upper latches seat.
 socket=track(t,0,-.99,1,-.819,2,-.65,3,-.506,4,-.38,5,-.276,6,-.188,7,-.123,8,-.077,9,-.04,10,-.017,11.26,0,12,-.011,14,-.066,17.64,0,19,0,20,-.008,21,-.019,23.84,-.069,26,-.047,28,0,29,-.048,30,-.132,31,-.229,32.03,-.275,33,-.232,34,-.129,35,-.042,36.5,.003,38,0,41,0)
 over=track(t,0,.72,1,.714,2,.708,3,.693,4,.664,5,.617,6,.576,7,.554,8,.531,9,.505,10,.33,11,.251,12,.109,13.14,-.039,13.95,-.063,17.64,0)
 cap=over if t<13.94 else socket
 free=track(t,0,.599,1,.476,2,.351,3,.245,4,.203,5,.15,6,.088,7,.060,8,.039,9,.009,11.1,0)
 compression=track(t,0,0,18.16,0,19,.018,20,.069,21,.134,22,.189,23.16,.215,24,.198,25,.142,26,.056,27.45,0,28.02,.018,29,.177,30,.266,31.08,.296,32,.266,33,.168,34,.056,35,.009,36.1,0,41,0)
 stemZ=free if t<11.1 else socket-compression
 rise=track(t,0,1.002,1.741,.761,3.74,.29,7.11,0)
 tr(basegroup,f,(0,0,socket))
 tr(covergroup,f,(0,0,cap))
 tr(slider,f,(0,0,stemZ))
 tr(leaf,f,(0,0,socket+rise))
 tr(springgroup,f,(0,0,socket-.2))
 length=min(1.472,.675+stemZ-socket)
 keys(stroke,'value',(1.472-length)/1.1,f)
 az=track(t,0,5.82,6,4.26,11.3,2.8,18,1.39,23.9,-.38,29,-1.92,35,-3.27,41,-4.78)
 alt=track(t,0,10.38,10.6,10.43,21,10.48,31.5,10.91,41,11.54)
 drift=track(t,0,.077,7,.033,16,.016,23,.001,32,-.014,41,-.037)
 field=track(t,0,7.188,10,7.202,18,7.193,31,7.156,41,7.102)
 view(f,az,alt,(drift,0,.168),field,96,-.088,.198,0.)
for f,label0 in [(1,'01    /    Separated'),(22,'02    /    Spring preload'),(40,'03    /    Clip'),(54,'04    /    At rest'),(69,'05    /    First press'),(81,'06    /    Return'),(92,'07    /    Deep press'),(107,'08    /    Return'),(119,'09    /    Hold')]:sc.timeline_markers.new(label0,frame=marker_frame(f))
