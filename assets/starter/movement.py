def make_movement(lower,train,upper):
 # Three independently suspended decks, sharing a single escapement layout.
 plate=mat('Calibre / microblast ruthenium','68696c',.84,.314,.145)
 bevel=mat('Calibre / mirror anglage','e5e6e9',.962,.158,.024)
 rhodium=mat('Calibre / rhodium','c7c7c6',.916,.234,.075)
 gold=mat('Calibre / pale beryllium bronze','e3bd82',.931,.255,.051)
 jewel=mat('Calibre / synthetic ruby','630523',.325,.179,0,.728,.019)
 ruby=mat('Calibre / ruby table','a10932',.382,.172,.033,.528,.039)
 blue=mat('Calibre / tempered blue','213e72',.778,.223,.044)
 stripes=mat('Calibre / Geneva stripes','aaabac',.895,.262)
 nt=stripes.node_tree
 tc=nt.nodes.new('ShaderNodeTexCoord');tc.location=(-1249,38)
 wav=nt.nodes.new('ShaderNodeTexWave');wav.location=(-994,87)
 wav.wave_type='BANDS';wav.bands_direction='X';wav.inputs['Scale'].default_value=1.14
 rng=nt.nodes.new('ShaderNodeMapRange');rng.location=(-599,65)
 rng.inputs['To Min'].default_value=.213;rng.inputs['To Max'].default_value=.426
 nt.links.new(tc.outputs['Object'],wav.inputs['Vector']);nt.links.new(wav.outputs['Fac'],rng.inputs[0])
 nt.links.new(rng.outputs[0],nt.nodes.get('Principled BSDF').inputs['Roughness'])
 def rd(k,x,y,z,r,inner,h,ma,b=.006,n=56):
  k.ring(z,r,inner,h,ma,b,n,(x,y))
 def bar(k,p,q,z,w,th,ma,b=.012):
  x,y=p;u,v=q;dx=u-x;dy=v-y
  k.box(((x+u)*.5,(y+v)*.5,z),(sqrt(dx*dx+dy*dy),w,th),ma,b,rotz(atan2(dy,dx)))
 def fastener(k,p,z,r,a):
  x,y=p
  rd(k,x,y,z-.002,r*1.26,.0,.019,ink,.004)
  rd(k,x,y,z+.005,r*1.205,r*1.047,.016,bevel,.003)
  rd(k,x,y,z+.009,r,0,.024,steel,.008)
  # Diametral straight slot with light-catching flats
  k.box((x,y,z+.021),(r*1.83,r*.289,.004),ink,.001,rotz(a))
  for d in [-1,1]:
   k.box((x-d*r*.172*sin(a),y+d*r*.172*cos(a),z+.022),(r*1.78,r*.041,.002),bevel,0,rotz(a))
 def jewelset(k,p,z,r=.108):
  x,y=p
  rd(k,x,y,z-.009,r*1.47,r*.82,.042,ink)
  rd(k,x,y,z+.006,r*1.324,r*.827,.034,bevel)
  rd(k,x,y,z+.016,r*1.092,r*.712,.031,gold)
  k.lathe([(.009,-.008),(r*.865,-.008),(r*.852,.019),(r*.598,.038),(r*.246,.038),(.007,.021)],jewel,24,(x,y,z),smooth=False)
  rd(k,x,y,z+.036,r*.569,r*.266,.006,ruby,.001)
  rd(k,x,y,z+.033,r*.241,0,.014,bright,.003,32)
 def spindle(k,x,y,base,top,r=.039):
  rd(k,x,y,(base+top)*.5,r,.0,top-base,bevel,.003,36)
  for a in (base+.022,top-.022):
   rd(k,x,y,a,r*1.7,r*.9,.041,gun,.007,38)
   rd(k,x,y,a+.006,r*1.84,r*1.49,.016,rhodium,.003,40)
 def toothed(k,r,n,z,th,ma,ratio=.851,phase=0):
  # True annular toothed rim. Curved flanks, full root clearance and a
  # separate polished bevel on both lips of the teeth.
  module=2*r/n
  b=min(module*.115,th*.142)
  spec=[(0.,-1.185),(.154,-1.185),(.19,-1.05),(.227,-.396),(.282,.373),(.347,.899),(.381,1),(.619,1),(.653,.899),(.718,.373),(.773,-.396),(.81,-1.05),(.846,-1.185)]
  ringprof=[(0,-th*.5,-b),(0,-th*.5+b,0),(0,th*.5-b,0),(0,th*.5,-b),(1,th*.5,b),(1,th*.5-b,0),(1,-th*.5+b,0),(1,-th*.5,b)]
  v=[];f=[];nn=n*len(spec)
  for j,(inward,height,lip) in enumerate(ringprof):
   for i in range(n):
    for u,w in spec:
     angle=phase+(i+u)*tau/n
     radius=(r*ratio if inward else r+w*module)+lip
     v.append(posr(radius,angle,z+height))
   for i in range(nn):
    f.append((j*nn+i,j*nn+(i+1)%nn,(j+1)%8*nn+(i+1)%nn,(j+1)%8*nn+i))
  k.add(v,f,ma)
  if n>27:
   k.ring(z+th*.494,r*(ratio+.021),r*(ratio+.007),.003,bevel,.0006,112)
 def wheel(name,xy,r,n,z,ma,spokes,turns,phase=0,th=.071,drum=False):
  x,y=xy;o=group(name,train,(x,y,0));k=Kit(o)
  ratio=.869 if n>=45 else .803
  toothed(k,r,n,z,th,ma,ratio,phase)
  for j in range(spokes):
   a=tau*j/spokes
   k.local(m=rotz(a))
   # Scalloped and tapered spokes leave true open windows.
   outline=[(.118,-.123),(.276,-.059),(.69,-.05),(ratio+.013,-.13),(ratio+.013,.13),(.692,.051),(.295,.062),(.118,.124)]
   k.prism((0,0,z),[(u*r,v*r) for u,v in outline],th*.792,ma,min(.007,r*.009))
   if r>.524:
    k.box((r*.53,0,z+th*.398),(.441*r,.017*r,.003),bevel)
   if drum:
    k.ring(z+.015,r*.047,.001,.056,gun,.005,22,(r*.765,0))
    k.ring(z+.043,r*.036,.008,.015,bright,.003,20,(r*.765,0))
  k.local()
  k.ring(z,max(.104,r*.244),.038,th*1.29,ma,.009,75)
  k.ring(z+th*.588,max(.093,r*.217),max(.069,r*.159),.022,bevel,.004,70)
  if drum:
   k.ring(-.119,r*.928,.022,.189,plate,.024,144)
   for m in range(6):k.tor(-.191+m*.025,r*.927,.004,ti,150)
   k.ring(-.021,r*.897,.043,.021,gun,.006,157)
   for m in range(18):k.tor(-.009,r*(.295+.03*m),.0036,ti if m%3 else steel,104)
  spindle(k,0,0,-.272,.271,.038 if r>.45 else .027)
  k.ring(z+th*.66,.092 if r>.5 else .071,.037,.043,gun,.008,60)
  k.build()
  if turns:
   for f in range(-1,NFR+4):
    keys(o,f,rot=(0,0,tau*turns*(f-1)/120))
  return o
 # Pitch module .022. Matched wheels interlock at a 56:36:64 ratio.
 W1=(.833,-1.303);W2=(.833+1.012*cos(.862),-1.303+1.012*sin(.862))
 W3=(W2[0]+1.10*cos(2.744),W2[1]+1.10*sin(2.744))
 D=(-.716,.974);S=(D[0]+1.614*cos(.087),D[1]+1.614*sin(.087))
 R=(-1.719,.137);E=(-1.854,-.526)
 F=(-.713,-1.075)
 anchors=[W1,W2,W3,D,S,R,E,F]
 # Skeleton baseplate. A nickel inner reveal follows the bevel around windows.
 k=Kit(group('Mainplate • open webs',lower))
 k.ring(-.361,2.343,2.028,.164,plate,.029,242)
 k.ring(-.419,2.371,2.233,.059,rhodium,.012,238)
 k.ring(-.396,2.382,2.331,.022,bevel,.005,210)
 k.ring(-.282,2.323,2.237,.048,stripes,.009,216)
 k.tor(-.309,2.341,.008,bevel,199)
 k.ring(-.287,2.086,2.015,.037,bevel,.008,213)
 for j in range(12):
  a=j*tau/12+.121
  p=posr(2.16,a)[:2]
  fastener(k,p,-.28,.082,a*2.73)
 for j,p in enumerate(anchors):
  x,y=p
  rd(k,x,y,-.358,.217,.091,.156,plate,.021)
  rd(k,x,y,-.278,.159,.042,.039,rhodium,.012)
  rd(k,x,y,-.263,.089,.035,.039,gold,.006)
  rd(k,x,y,-.419,.136,.001,.04,blue,.005)
  if p!=W3:bar(k,p,posr(2.117,atan2(y,x))[:2],-.356,.296,.131,plate,.022)
 for i,j in [(0,1),(1,4),(4,3),(3,5),(5,6),(6,7),(7,0),(0,2),(3,2),(4,2),(7,2)]:
  bar(k,anchors[i],anchors[j],-.351,.211,.128,plate,.023)
  bar(k,anchors[i],anchors[j],-.292,.129,.021,stripes,.007)
 for j in range(4):
  a=.114+j*pi/2
  k.arc(-.349,2.051,1.847,.122,a+.23,a+.746,gun,.012,27)
  for i in range(6):
   p=posr(1.946,a+.279+i*.083)[:2]
   rd(k,*p,-.284,.074,.006,.013,ti,.002,26)
   rd(k,*p,-.28,.062,.047,.005,rhodium,.001,26)
 k.build()
 # Service side: countersunk brass jewel carriers and individual cap jewels.
 k=Kit(group('Cap stones / reverse',lower));k.local((0,0,-.024),m=rotx(pi))
 for j,(x,y) in enumerate(anchors):
  y=-y
  rd(k,x,y,.42,.205,.119,.028,rhodium,.006)
  rd(k,x,y,.437,.168,.091,.024,gold,.008)
  jewelset(k,(x,y),.448,.083)
  for i in range(3):
   a=(i+j*.139)*tau/3
   fastener(k,(x+.139*cos(a),y+.139*sin(a)),.452,.022,a+.189)
 for j in range(12):
  a=j*tau/12-.121
  fastener(k,posr(2.128,a)[:2],.453,.061,a*2.73)
 for i,j in [(0,1),(1,4),(4,3),(3,5),(5,6),(6,7),(7,0),(0,2),(3,2),(4,2),(7,2)]:
  la,lb=anchors[i],anchors[j]
  bar(k,(la[0],-la[1]),(lb[0],-lb[1]),.419,.181,.034,stripes,.012)
 k.build()
 # Lower transmission group, gently turning. Wheel symmetry closes the loop.
 a12=.862;a23=2.744
 ph1=a12
 ph2=a12+pi-pi/36
 ph3=a23+pi-(.5-((a23-ph2)*36/tau)%1)*tau/64
 o1=wheel('Fourth wheel / 56',W1,.616,56,-.111,gold,7,1/7,ph1)
 o2=wheel('Third wheel / 36',W2,.396,36,-.111,rhodium,9,-2/9,ph2)
 o3=wheel('Centre wheel / 64',W3,.704,64,-.111,rhodium,8,.125,ph3)
 wheel('Twin mainspring • barrel',D,.858,68,.037,rhodium,8,0,.087,.089,True)
 wheel('Great wheel',S,.756,60,.037,gold,6,0,.087+pi-pi/60,.079)
 wheel('Setting wheel',R,.398,36,.026,gold,6,0,.0)
 wheel('Intermediate',E,.277,25,.026,rhodium,5,0,.0)
 for j,(o,r,z,m) in enumerate([(o1,.209,.005,steel),(o2,.163,.042,gold),(o3,.198,-.013,gold)]):
  k=Kit(group('Pinion • %d'%(j+1),o))
  toothed(k,r,(14,18,16)[j],z,.089,m,.601)
  k.ring(z,.666*r,.043,.091,m,.008,49)
  k.ring(z+.049,r*.52,.037,.021,gun,.004,44)
  k.build()
 # Regulator. The hairspring has a fixed stud and a moving collet.
 k=Kit(group('Balance scaffold',train))
 spindle(k,*F,-.26,.257,.041)
 rd(k,*F,-.131,.169,.051,.079,blue)
 rd(k,*F,-.172,.298,.089,.055,rhodium,.011,88)
 k.build()
 b=group('Free sprung balance',train,(F[0],F[1],0))
 k=Kit(b)
 k.ring(.002,.898,.754,.112,gold,.014,168)
 k.ring(.046,.898,.863,.043,rhodium,.009,163)
 k.ring(.048,.829,.778,.027,gun,.005,164)
 k.tor(-.038,.898,.006,bevel,164)
 k.ring(.006,.19,.052,.076,rhodium,.01,72)
 k.ring(.022,.126,.035,.117,gold,.013,62)
 for j in range(4):
  t=tau*j/4;k.local(m=rotz(t))
  k.prism((0,0,.002),[(.124,-.108),(.271,-.048),(.652,-.047),(.798,-.129),(.812,.072),(.628,.036),(.267,.044),(.135,.129)],.056,rhodium,.011)
  k.ring(.012,.089,.024,.107,gun,.009,36,(.741,0))
  fastener(k,(.749,0),.064,.055,t+.427)
  for s in (-1,1):
   p=posr(.829,s*.358)[:2]
   rd(k,*p,.058,.048,.002,.023,gold,.004,24)
   k.box((p[0],p[1],.07),(.057,.011,.002),ink,0,rotz(t))
 k.build()
 for f in range(-1,NFR+4):
  keys(b,f,rot=(0,0,.932*sin(11*tau*(f-1)/120)))
 # Flat-wound tempered steel ribbon. The tips have independent angular motion.
 h=Kit(group('Regulator / coil',train,(F[0],F[1],0)))
 v=[];faces=[];states=[[],[]];n=641
 for j in range(n):
  u=j/(n-1);r=.117+.505*u
  a=u*tau*12-.837
  for dr,dz in ((-.0068,-.014),(.0068,-.014),(.0068,.014),(-.0068,.014)):
   v.append(posr(r+dr,a,.115+dz))
   for l,sign in enumerate((-1,1)):
    states[l].append(posr(r+dr,a+sign*.932*(1.-u),.115+dz))
  if j>0:
   for l in range(4):
    q=(l+1)%4
    faces.append(((j-1)*4+q,(j-1)*4+l,j*4+l,j*4+q))
 h.add(v,faces,blue,0,False)
 spring=h.build().children[0]
 spring.shape_key_add(name='Rest')
 for i,name in enumerate(['Inhale','Release']):
  key=spring.shape_key_add(name=name)
  for point,pos in zip(key.data,states[i]):point.co=pos
  for f in range(-1,NFR+4):
   key.value=max(0.,(2*i-1)*sin(11*tau*(f-1)/120))
   key.keyframe_insert(data_path='value',frame=f)
 k=Kit(group('Escapement / overcoil',train,(F[0],F[1],0)))
 k.ring(.119,.116,.042,.086,gun,.009)
 k.ring(.156,.104,.051,.04,bevel,.007)
 k.arc(.162,.741,.551,.054,-1.238,-.623,rhodium,.011,30)
 p=posr(.621,-.837)[:2]
 rd(k,*p,.146,.062,.017,.084,gold)
 rd(k,*p,.181,.034,.003,.016,gun)
 k.build()
 # The barrel wall, bearing pillars and case spacers remain visible edge-on.
 k=Kit(group('Standoffs / screw sleeves',train))
 piers=[-.092,.631,1.453,2.357,3.0,3.807,4.482,5.315]
 for j,a in enumerate(piers):
  x,y=posr(2.155,a)[:2]
  rd(k,x,y,-.016,.084,.031,.423,rhodium,.007,44)
  for off in [-.179,.138]:
   rd(k,x,y,off,.132,.031,.081,steel,.009,48)
   rd(k,x,y,off+.005,.142,.128,.02,bevel,.003,48)
  for h in [-.11,.069]:rd(k,x,y,h,.096,.068,.018,gun,.004,36)
  if j in (1,4,7):
   rd(k,x,y,.0,.111,.034,.163,blue,.01,38)
   for z in [-.059,.059]:rd(k,x,y,z,.118,.092,.011,gold,.002,46)
 k.build()
 # Top bridges follow the arbor locations, with relief between the active
 # wheels and the support keys. A narrow polished land borders each web.
 k=Kit(group('Open bridges / anglage',upper))
 k.ring(.261,2.346,2.017,.112,plate,.019,198)
 k.ring(.316,2.323,2.071,.035,stripes,.009,205)
 k.ring(.326,2.327,2.296,.019,bevel,.004,214)
 k.ring(.281,2.372,2.319,.048,rhodium,.012,216)
 k.ring(.254,2.063,1.998,.101,rhodium,.009,199)
 k.ring(.315,2.105,2.068,.041,gun,.007,194)
 for i,a in enumerate(piers):
  p=posr(2.155,a)[:2]
  rd(k,*p,.312,.157,.071,.079,plate,.012)
  fastener(k,p,.352,.103,a*4.31)
 for i,(a,b0) in enumerate([(.162,.358),(.799,1.343),(1.581,1.983),(2.584,2.871),(3.161,3.633),(4.042,4.287),(4.743,5.079),(5.543,5.953)]):
  k.arc(.343,2.261,2.102,.021,a,b0,ti if i%2 else plate,.006,27)
  if i in (1,3,7):
   for j in range(16):
    t=mix(a+.019,b0-.019,j/15)
    k.box(posr(2.191,t,.356),(.102,.014,.006),steel,.001,rotz(t))
 # Countersunk blue steel screws, screw-set gold chatons, broad ribbed bridges.
 def watchscrew(k,p,z,s=.1,theta=.35):
  x,y=p
  rd(k,x,y,z-.012,1.36*s,.7*s,.039,bevel,.005,66)
  rd(k,x,y,z+.003,1.146*s,.7*s,.026,ink,.004)
  rd(k,x,y,z+.018,s,.0001,.044,blue,.008,64)
  rot=rotz(theta)
  k.box((x,y,z+.039),(s*1.904,s*.261,.006),ink,.001,rot)
  for sign in (-1,1):
   k.box((x-sign*.14*s*sin(theta),y+sign*.14*s*cos(theta),z+.041),(s*1.867,s*.042,.003),rhodium,.0008,rot)
 def chaton(k,p,z,r,theta=0):
  x,y=p
  rd(k,x,y,z-.019,r*1.096,.17*r,.051,bevel,.008,97)
  rd(k,x,y,z+.005,r,.18*r,.042,gold,.008,97)
  for j in range(4):k.tor(z+.021,r*(.971-.048*j),.0023,gold,75,(x,y))
  jewelset(k,p,z+.039,r*.411)
  for j in range(3):
   a=theta+j*tau/3
   watchscrew(k,(x+.766*r*cos(a),y+.766*r*sin(a)),z+.026,r*.121,a+.452)
 def pear(k,ctrl,z,depth,m,bevelw):
  path=[]
  for a in range(len(ctrl)):
   p0,p1,p2=V((*ctrl[a-1],0)),V((*ctrl[a],0)),V((*ctrl[(a+1)%len(ctrl)],0))
   start=.5*(p0+p1);end=.5*(p1+p2)
   for j in range(7):
    t=j/7;v=(1.-t)**2*start+2*t*(1-t)*p1+t**2*end
    path.append((v.x,v.y))
  # Polished chamfer on both rims, with satin top & perimeter land.
  k.prism((0,0,z-.011),path,depth,bevel,bevelw)
  cx=sum(v[0] for v in path)/len(path);cy=sum(v[1] for v in path)/len(path)
  k.prism((0,0,z+depth*.5-.011),[(cx+(x-cx)*.971,cy+(y-cy)*.973) for x,y in path],.012,m,.0037)
 pear(k,[(-2.204,-.517),(-2.04,.232),(-1.774,1.49),(-.723,2.321),(.848,2.126),(1.527,1.687),(1.854,1.234),(1.62,1.),(1.101,.57),(.833,.624),(.752,.867),(.415,1.079),(.341,.98),(.227,.529),(-.27,.526),(-.657,.696),(-.96,.676),(-1.221,.276),(-1.331,-.157),(-1.638,-.336),(-1.758,-.874),(-2.077,-.858)],.269,.159,stripes,.021)
 pear(k,[(.319,-.011),(.426,-.33),(.846,-.422),(1.194,-.295),(1.381,-.905),(1.741,-1.47),(2.061,-1.108),(2.299,-.211),(2.016,.628),(1.727,.719),(1.384,.377),(.917,.219),(.588,.312)],.266,.136,stripes,.024)
 pear(k,[(.263,-1.989),(.36,-1.633),(.692,-1.104),(.968,-.993),(1.402,-1.368),(1.484,-1.748),(1.034,-2.017),(.604,-2.211)],.257,.145,stripes,.023)
 pear(k,[(-1.453,-1.777),(-.967,-1.251),(-.94,-.965),(-.721,-.831),(-.468,-.936),(-.461,-1.317),(-.411,-1.734),(-.012,-2.021),(.042,-2.239),(-.662,-2.252),(-1.429,-1.963)],.267,.16,stripes,.023)
 for j,pt in enumerate(anchors):
  z=.362 if j in (3,4,5,6,7) else .349
  r=[.247,.192,.231,.295,.214,.183,.137,.229][j]
  rd(k,*pt,.268,r*1.124,.093,.124,plate,.012,84)
  chaton(k,pt,z,r,j*.627)
 for j,p in enumerate([(-1.242,1.43),(-.056,1.901),(1.312,1.322),(-1.796,.65),(1.826,.011),(1.777,-.921),(-.481,-1.926),(.688,-1.84),(-1.094,-1.83)]):
  watchscrew(k,p,.349,.098 if j not in [3,4,6] else .122,j*.182+1.61)
 for i in range(12):
  a=-2.211+i*.032
  k.box(posr(2.079,a,.362),(.119 if i%5==0 else .051,.016,.007),gun,.001,rotz(a))
 # Polished curved regulator and scale.
 k.local((F[0],F[1],0))
 k.arc(.429,.348,.299,.043,-1.77,.044,rhodium,.006,36)
 k.arc(.429,.337,.325,.049,-1.71,.045,bevel,.003,31)
 k.prism((0,0,.413),[(.059,-.287),(.006,-.287),(-.187,-.84),(-.094,-.794)],.033,rhodium,.008)
 for i in range(7):
  k.box(posr(.391,-1.629+i*.073,.411),(.058,.012,.017),gold,.002,rotz(-1.629+i*.073))
 k.local()
 k.build()
 # Hairline scroll cut into the lower end of the balance cock.
 h=Kit(group('Balance cock / scrollwork',upper))
 def linework(points,z,ma,w):
  coords=[];f=[]
  for j,point in enumerate(points):
   diff=(V(points[min(len(points)-1,j+1)])-V(points[max(0,j-1)])).normalized()
   coords.extend([(point[0]+s*w*diff.y,point[1]-s*w*diff.x,z) for s in [-1,1]])
   if j:f.append((2*j-2,2*j-1,2*j+1,2*j))
  h.add(coords,f,ma)
 for sx,sy,r,dirn in [(-.861,-1.609,.097,1),(-.782,-1.841,.067,-1),(-1.071,-1.739,.063,1),(-.616,-1.649,.052,-1),(-.722,-2.056,.081,1)]:
  points=[]
  for j in range(90):
   u=j/89
   a=dirn*(u*tau*1.52+.71);l=.009+r*u
   points.append((sx+l*cos(a),sy+l*sin(a)))
  linework(points,.354,gun,.0036)
  linework([(x+.005,y+.003) for x,y in points],.3545,bevel,.0019)
 h.build()
 # Perlage on recessed lower seat. Small polished countersinks follow the pillars.
 k=Kit(group('Pearled lower plate',lower))
 k.ring(-.443,2.213,1.634,.041,plate,.014,208)
 for row in [7]:
  for j in range(6*row):
   ang=(j+.35*(row%2))*tau/(row*6)
   p=posr(.255*row,ang)[:2]
   rd(k,*p,-.42,.126,.007,.009,rhodium,.002,38)
   for c in range(5):k.tor(-.414,.114-.017*c,.0026,ti,28,p)
 k.build()
