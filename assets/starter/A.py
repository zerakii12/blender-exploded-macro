# Thermal labeller. The side elevation is drawn in XZ. Web travels toward -X.
stage(-39,15,0,'mist',.81,54)
collection('10   /   Mouldings')
case=mat('Basalt / satin','292929',.24,.333,.051)
frame=mat('Mineral graphite','555956',.364,.347,.078)
flank=mat('Injection / black','18191b',.147,.359,.064)
switch=mat('Safety / vermilion','b41323',.314,.305,.055,.107)
polym=mat('Overmould / web guides','191b21',.19,.32,.094)
letter=mat('Tampography','acb1ba',.148,.425)
baseunit=group('01 / Case and grip')
mask=group('02 / Peel door')
rail=group('03 / Platen')
feed=group('04 / Drive roller')
shelf=group('05 / Print head')
spindle=group('06 / Supply hub')
glass=group('07 / Touch panel')
trim=group('08 / Control bezel')
pack=group('09 / Power cassette')
screws=[]
YS=rotx(pi/2)
def profile(k,pts,w,ma,b=.028,y=0):
 k.prism((0,y,0),pts,w,ma,b,YS)
def rodY(k,x,z,r,i,w,ma,y=0,b=.015,n=60):
 k.ring(z,r,i,w,ma,b,n,(x,y),YS)
def mould(k,sections,ma,expo=.6,n=48):
 v=[];f=[]
 for j,(z,x,y,a,b) in enumerate(sections):
  for i in range(n):
   t=tau*i/n
   v.append((x+a*math.copysign(abs(cos(t))**expo,cos(t)),y+b*math.copysign(abs(sin(t))**expo,sin(t)),z))
   if j>0:
    m=(j-1)*n;u=m+i;h=m+(i+1)%n;f.append((u,h,h+n,u+n))
 k.add(v,f,ma,0,True);k.add(v[:n],[tuple(reversed(range(n)))],ma);k.add(v[-n:],[tuple(range(n))],ma)
def plate(k,a,b,w,h,ma,edge=.01,y=0):
 dx=b[0]-a[0];dz=b[1]-a[1]
 k.box(((a[0]+b[0])*.5,y,(a[1]+b[1])*.5),(sqrt(dx*dx+dz*dz),w,h),ma,edge,roty(-atan2(dz,dx)))
def latch(k,x,y,z,r,ma,sign=1):
 k.local((x,y,z),rotx(sign*pi/2));k.screw(0,0,0,r,ma,.327);k.local()
def gear(k,x,y,z,r,count,w,ma):
 pts=[((r-f)*cos(tau*(j+a)/count),(r-f)*sin(tau*(j+a)/count)) for j in range(count) for a,f in [(0,.037),(.21,.037),(.309,0),(.704,0),(.808,.037)]]
 k.prism((x,y,z),pts,w,ma,.003,YS)
 rodY(k,x,z,r-.058,r-.086,w+.032,ma,y,.005)
 rodY(k,x,z,.083,.021,w+.113,ma,y,.009,32)
# Split outer shell with its continuous top ridge.
k=Kit(group('Handle / housing',baseunit))
outline=[(-2.976,2.235),(-2.742,2.35),(-.377,2.343),(-.21,2.465),(.06,2.526),(.273,2.495),(.58,2.319),(2.97,1.684),(3.069,1.566),(3.08,1.276),(2.972,1.11),(2.767,1.058),(.781,.716),(.529,.438),(.216,.301),(-.524,.214),(-.709,-.287),(-1.348,-.318),(-1.144,.308),(-1.128,1.372),(-1.347,1.468),(-2.194,1.501),(-2.529,1.701)]
for sign in (-1,1):
 y=sign*1.196
 profile(k,outline,.168,case,.045,y)
 profile(k,[(-2.778,2.267),(-2.643,2.363),(-.391,2.374),(-.342,2.251),(-2.671,2.222)],.174,frame,.015,y)
 profile(k,[(-.449,.327),(-.147,.335),(.492,.484),(.801,.764),(2.813,1.103),(2.869,1.048),(.849,.685),(.484,.423),(-.436,.208)],.177,flank,.014,y)
 rodY(k,.011,1.411,1.052,1.037,.016,flank,sign*1.283,.004,108)
 for j in range(4):
  k.box((-1.821+j*.139,sign*1.285,1.623),(.035,.012,.038+.024*j),letter,.003)
 # Fine ink mark, following the angle of the casing.
 for j in range(4):
  tri=[(-.25+.064*j,1.804-.033*j),(.185-.062*j,1.804-.033*j),(-.032,1.434+.059*j)]
  for r in range(3):plate(k,tri[r],tri[(r+1)%3],.008,.019,letter,.002,sign*1.286)
 for j in range(9):
  k.box((-.387+.028*j,sign*1.286,1.711-.048*j),(.035,.009,.032),letter,.002,roty(1.016))
 for x,z in [(1.012,1.552),(1.086,1.538)]:k.box((x,sign*1.284,z),(.03,.009,.197),letter,.002)
 k.box((1.048,sign*1.284,1.624),(.101,.012,.019),letter,.002)
 k.box((1.048,sign*1.284,1.454),(.101,.012,.019),letter,.002)
 k.box((.852,sign*1.284,1.567),(.041,.012,.045),letter,.003)
profile(k,[(-.47,.295),(.402,.511),(.675,.806),(2.984,1.133),(3.035,1.443),(.512,2.128),(-.42,1.993)],2.372,flank,.064)
profile(k,[(-1.179,-.326),(-1.104,1.26),(-.795,1.782),(.312,1.685),(.094,.393),(-.397,-.216),(-.543,-.343)],2.338,case,.055)
for j in range(7):
 plate(k,(-1.156,.009+j*.129),(-1.122,.054+j*.129),2.112,.026,flank,.006)
plate(k,(-2.751,2.236),(-.399,2.223),2.127,.125,polym,.033)
plate(k,(-2.632,2.315),(-.35,2.326),2.345,.114,frame,.042)
rodY(k,-.21,2.221,.223,.061,2.376,case)
# Front spar and oval soft grip with trigger.
mould(k,[(-3.03,-.57,0,.35,.706),(-2.92,-.53,0,.377,.691),(-2.585,-.664,0,.286,.505),(-2.309,-.647,0,.218,.483),(-.599,-.739,0,.22,.556),(-.248,-.691,0,.295,.61)],case,.391)
mould(k,[(-2.972,1.054,0,.72,.718),(-2.797,1.001,0,.707,.712),(-2.64,1.,0,.546,.619),(-2.51,.97,0,.519,.613),(-1.961,.948,0,.502,.554),(-.977,.947,0,.523,.572),(-.472,.923,0,.61,.64),(-.249,.917,0,.674,.678),(-.131,.894,0,.672,.743),(.19,.898,0,.527,.76),(.547,.972,0,.527,.795),(.897,1.117,0,.74,.974),(1.116,1.117,0,.829,.967)],case,.87)
mould(k,[(-2.571,.807,0,.35,.482),(-2.514,.78,0,.392,.55),(-2.39,.696,0,.384,.556),(-1.029,.681,0,.38,.543),(-.847,.687,0,.355,.521),(-.66,.721,0,.268,.41),(-.624,.717,0,.219,.295)],frame,.83)
for j in range(19):
 z=-2.374+j*.068
 x=.948+.023*max(0,(-1.96-z)/.55)
 sy=.557+.061*max(0,(-1.96-z)/.55)+.018*max(0,(z+1.96)/.983)
 sx=.51+.018*abs(z+1.96)
 mould(k,[(z+h,x,0,sx+p,sy+p) for h,p in [(-.026,-.009),(-.016,.011),(0,.013),(.016,.011),(.026,-.009)]],flank,.87)
# Polished finger paddle and a recessed quick-release switch.
mould(k,[(-2.47,.621,0,.216,.473),(-2.329,.535,0,.294,.536),(-1.021,.512,0,.248,.541),(-.84,.583,0,.095,.33)],ti,.741)
profile(k,[(.167,.136),(.326,-.471),(.162,-.82),(.082,-.884),(.03,-.789),(.106,-.444),(-.157,-.063)],.774,ink,.041)
for s in (-1,1):rodY(k,.876,-.326,.108,.023,.042,ink,s*.71,.009,36)
profile(k,[(-.913,-2.917),(-.797,-2.687),(1.547,-2.717),(1.709,-2.989),(1.565,-3.109),(-.618,-3.149)],1.756,case,.081)
for s in [-1,1]:k.box((.253,.611*s,-3.114),(1.671,.154,.14),gun,.023)
k.build()
k=Kit(group('Cassette / catch',baseunit))
for s in (-1,1):k.box((-.676,s*.224,-3.295),(.046,.043,.393),gun,.009)
k.box((-.676,0,-3.49),(.047,.487,.051),gun,.007)
k.build()
k=Kit(group('Battery / latch',pack))
mould(k,[(-3.889,.594,0,1.066,.746),(-3.866,.58,0,1.157,.837),(-3.785,.585,0,1.237,.931),(-3.63,.564,0,1.316,.972),(-3.212,.497,0,1.399,.984),(-3.031,.511,0,1.377,.98),(-2.988,.525,0,1.32,.971),(-2.947,.544,0,1.261,.937)],flank,.349)
mould(k,[(-3.723,.569,0,1.279,.95),(-3.7,.569,0,1.298,.965),(-3.676,.569,0,1.308,.968)],ink,.349)
for x in [1.821,1.842]:
 profile(k,[(x-.34,-3.819),(x-.254,-3.846),(x+.124,-3.278),(x+.064,-3.137),(x-.032,-3.136),(x-.173,-3.529)],1.722,case,.033)
for n in range(4):
 k.box((1.826-.036*n,0,-3.36-.059*n),(.076,1.346,.032),gun,.011,roty(-.46))
k.box((.941,0,-2.936),(1.558,1.702,.216),case,.085)
k.box((1.103,0,-2.806),(.985,1.485,.094),gun,.042)
k.box((-.827,0,-3.51),(.112,.701,.284),switch,.039)
k.box((-.894,0,-3.471),(.036,.56,.178),red,.013)
k.box((-.919,0,-3.473),(.042,.535,.094),switch,.017)
k.box((-.714,0,-2.959),(.391,.559,.111),switch,.026)
for s in [-1,1]:
 k.box((.541,s*.773,-2.856),(1.677,.162,.182),flank,.054)
 k.screw(-.517,s*.703,-2.91,.711,gun)
k.build()
# Control bezel and display, inclined as a single assembly on the saddle.
k=Kit(group('Touch housing',trim))
k.local((1.737,0,2.061),roty(.235))
for s in [-1,1]:
 k.box((0,s*1.041,0),(2.658,.38,.24),case,.068)
 k.box((-.151,s*1.042,-.165),(2.329,.068,.142),black,.016)
 for m in [-1,1]:k.box((m*.947,s*1.032,-.22),(.14,.131,.397),ink,.025)
k.box((-1.115,0,0),(.446,1.822,.239),case,.051)
k.box((1.072,0,.006),(.531,1.82,.248),case,.049)
k.box((1.234,0,-.127),(.218,2.314,.373),case,.057)
k.box((1.328,0,-.124),(.026,.268,.066),switch,.011)
for sx in (-1,1):
 for sy in (-1,1):
  k.ring(.12,.076,.023,.011,ink,.003,40,(sx*1.091,sy*.978))
  k.screw(sx*1.091,sy*.978,.131,.617,gun,1.4*sx*sy)
 k.box((-.035,sx*.862,-.061),(1.922,.042,.089),ti,.009)
k.build()
k=Kit(group('Display / ribbon',glass))
k.local((1.744,0,1.963),roty(.265))
k.box((0,0,-.152),(2.13,2.017,.153),gun,.043)
k.box((0,0,-.071),(2.102,1.988,.088),ink,.022)
k.box((0,0,.004),(1.902,1.786,.117),black,.035)
k.box((0,0,.059),(1.754,1.636,.025),gun,.009)
for m in [-1,1]:
 for n in [-1,1]:k.screw(.997*m,.919*n,-.024,.624)
k.box((.367,0,-.238),(.4,1.295,.054),cu,.011)
k.build()
collection('20   /   Front door')
k=Kit(group('Escutcheon',mask))
# Single formed sheet with a recessed, flared opening. Shared rim edges avoid panel seams.
u0,u1=-1.18,1.18
uv=(-1.18,-.412,.412,1.18)
tv=(0,.592,.739,.891,1.)
def doorpt(u,v,h):
 x=-3.176+1.562*v-.095*sin(pi*v)+.148*max(0,(v-.887)/.113)**2
 z=1.939-2.315*v+.044*max(0,(v-.887)/.113)**2
 return (x+.807*h+.022*u*u,u,z+.562*h)
v=[doorpt(x,t,h) for h in (0,.119) for t in tv for x in uv]
f=[]
for j in range(4):
 for i in range(3):
  if j==1 and i==1:continue
  a=j*4+i;face=(a,a+1,a+5,a+4)
  f.extend([face,tuple(20+p for p in face[::-1])])
for rim in [[0,1,2,3,7,11,15,19,18,17,16,12,8,4],[5,9,10,6]]:
 for a,b in zip(rim,rim[1:]+rim[:1]):f.append((a,a+20,b+20,b))
k.add(v,f,frame,.025)
outer=[doorpt(x,t,.016) for x,t in [(-.399,.595),(.399,.595),(.399,.734),(-.399,.734)]]
inner=[doorpt(x,t,.145) for x,t in [(-.333,.61),(.333,.61),(.333,.723),(-.333,.723)]]
k.add(outer+inner,[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)],gun)
k.add(inner,[(0,1,2,3)],ink)
for s in (-1,1):
 profile(k,[(-3.157,2.123),(-3.094,2.301),(-2.968,2.36),(-2.827,2.298),(-2.709,2.037),(-2.226,1.491),(-1.008,1.431),(-.968,1.352),(-1.011,1.235),(-1.377,1.282),(-1.782,1.318),(-1.821,1.217),(-1.747,.941),(-1.583,.668),(-1.305,.504),(-.973,.468),(-.961,.355),(-1.361,.073),(-1.435,-.161),(-1.118,-.227),(-1.149,-.345),(-1.561,-.308),(-1.756,-.189)],.178,frame,.029,1.22*s)
 profile(k,[(-1.095,.437),(-.961,.443),(-.918,1.387),(-1.04,1.434)],.166,frame,.024,1.224*s)
 profile(k,[(-1.43,-.066),(-1.193,.143),(-.963,.197),(-.902,.137),(-.941,-.011),(-1.321,-.098)],.221,switch,.029,s*1.222)
 profile(k,[(-3.157,2.148),(-3.129,1.857),(-2.901,1.626),(-2.809,1.89),(-2.773,2.122)],.238,frame,.036,1.061*s)
 profile(k,[(-1.683,-.268),(-1.521,-.357),(-1.133,-.37),(-1.132,-.233),(-1.478,-.194)],.223,frame,.032,1.159*s)
 rodY(k,-2.967,2.149,.229,.109,.388,frame,s*1.101,.032)
 rodY(k,-2.967,2.149,.127,.079,.419,steel,s*1.102,.012)
 rodY(k,-2.967,2.149,.078,.001,.422,flank,s*1.102,.012)
plate(k,(-1.453,-.294),(-1.056,-.212),2.341,.122,frame,.024)
plate(k,(-2.98,1.901),(-2.277,.876),2.087,.073,flank,.013)
for j in range(5):
 k.box((-3.117,-.671+.347*j,1.968),(.127,.193,.088),gun,.026)
k.build()
k=Kit(group('Peel knife & platen',rail))
rodY(k,-2.706,1.875,.163,.032,2.054,polym)
rodY(k,-2.706,1.875,.067,0,2.424,steel)
gear(k,-2.72,.874,1.898,.311,35,.093,polym)
for side in (-1,1):
 rodY(k,-2.706,1.875,.138,.062,.163,gun,1.003*side)
 rodY(k,-2.706,1.875,.091,.021,.052,bright,1.11*side)
 for j in range(7):
  k.box((-2.316+.123*j,.876*side,1.363-.19*j),(.078,.102,.089),gun,.009)
plate(k,(-2.55,1.551),(-2.237,1.119),1.878,.09,case,.013)
plate(k,(-2.69,1.841),(-1.464,-.081),2.114,.133,case,.032)
plate(k,(-2.597,1.884),(-1.91,.803),2.045,.049,gun,.017)
plate(k,(-2.647,1.822),(-2.593,1.749),2.17,.152,ti,.017)
for side in [-1,1]:
 y=side*1.018
 profile(k,[(-2.836,1.891),(-2.775,2.031),(-2.602,1.95),(-1.343,.033),(-1.436,-.053),(-2.746,1.643)],.116,polym,.022,y)
 for j in range(4):
  x=-2.655+j*.322;z=1.781-.49*j
  rodY(k,x,z,.094,.035,.054,black,1.081*side)
  latch(k,x,side*1.116,z,.547,ti,-side)
k.build()

collection('30   /   Feed and thermal head')
def spring(k,x,y,z,r,depth):
 v=[];f=[]
 for j in range(97):
  a=j*tau/16
  for b in range(7):
   ang=b*tau/7
   v.append((x+(r+.016*cos(ang))*cos(a),y+(r+.016*cos(ang))*sin(a),z+depth*j/96+.016*sin(ang)))
   if j:f.append(((j-1)*7+b,(j-1)*7+(b+1)%7,j*7+(b+1)%7,j*7+b))
 k.add(v,f,gun,0,True)
k=Kit(group('Pin roller / two springs',feed))
rodY(k,-2.967,2.149,.046,0,2.778,gun,0,.009)
rodY(k,-2.967,2.149,.158,.044,1.185,polym)
for i in [-1,1]:
 rodY(k,-2.967,2.149,.107,.047,.178,ink,i*.65)
 rodY(k,-2.967,2.149,.071,.033,.056,gun,i*1.383)
 profile(k,[(-3.083,2.18),(-3.01,2.29),(-2.774,2.253),(-2.664,2.162),(-2.417,2.162),(-2.153,1.993),(-2.268,1.823),(-2.725,2.007),(-3.015,2.035)],.151,polym,.019,i*.711)
 spring(k,-2.524,.538*i,2.067,.073,.132)
 k.screw(-2.363,i*.738,2.178,.699,polym)
 k.ring(2.168,.113,.071,.053,polym,.01,36,(-2.551,i*.583))
 k.ring(2.187,.072,.023,.052,ink,.011,36,(-2.551,i*.583))
 k.box((-2.363,i*.738,2.182),(.098,.019,.007),ink,.002)
 for x in [-2.788,-2.562,-2.337]: k.ring(2.178,.036,.014,.027,polym,.003,28,(x,i*.811))
for j in range(6):
 y=(j-2.5)*.18
 rodY(k,-2.967,2.149,.21,.13,.094,polym,y,.017,88)
 for a in range(27):
  k.local((-2.967,y,2.149),roty(a*tau/27+j*.076));k.ring(.208,.022,.0,.031,gun,.008,12)
 k.local()
plate(k,(-2.677,2.056),(-2.171,1.881),1.698,.088,flank,.014)
plate(k,(-2.267,1.911),(-1.536,1.638),1.864,.361,flank,.029)
for y in [-.584,-.322,0,.322,.584]:
 profile(k,[(-2.502,2.047),(-2.066,2.177),(-2.011,2.086),(-2.357,1.968)],.054,polym,.009,y)
k.build()
k=Kit(group('Print engine and shear',shelf))
plate(k,(-1.911,.274),(-.319,.381),1.992,.093,gun,.018)
for side in [-1,1]:
 k.local((-1.724,.44*side,1.119),roty(-.531))
 k.box((0,.06,.042),(.727,.523,.087),ti,.009)
 for f in range(6):
  k.box((-.267+f*.095,.085,.103),(.03,.491,.079),gun,.009)
 k.local()
 rodY(k,-1.907,.406,.124,.037,.344,ink,side*.941)
 k.box((-.415,side*.649,.221),(.19,.113,.416),gun,.01)
 k.ring(.038,.09,.021,.157,gun,.011,28,(-.411,side*.644))
 k.screw(-.411,side*.641,-.033,.612,ti)
 k.box((-1.115,.844*side,.319),(.996,.169,.175),case,.02)
 for f in range(3):
  k.box((-1.392+.261*f,.925*side,.447),(.14,.218,.165),gun,.017)
plate(k,(-1.43,.886),(-.051,1.672),1.769,.077,gun,.016)
for side in (-1,1):
 profile(k,[(-1.748,.5),(-1.635,.978),(-.468,1.674),(-.476,1.363),(-1.411,.566)],.053,case,.013,side*.879)
 for j in range(5):
  rodY(k,-1.499+j*.217,.961+j*.131,.082,.024,.073,ti,side*.931,.007,30)
for j in range(4):
 k.box((-1.035+.171*j,0,.549),(.046,1.642,.091),black,.006)
plate(k,(-1.825,.315),(-.352,.474),1.744,.053,steel,.009)
plate(k,(-2.327,1.38),(-1.783,.451),1.779,.129,case,.019)
plate(k,(-2.372,1.414),(-2.017,.832),1.694,.048,steel,.011)
rodY(k,-1.846,.539,.177,.012,2.122,ink)
rodY(k,-1.846,.539,.043,.005,2.457,steel)
for i in [-1,1]:
 for j in range(3):
  k.box((-1.421+j*.139,i*.633,.499),(.082,.287,.095),black,.013)
 k.box((-1.178,i*.897,.404),(1.372,.074,.165),polym,.017)
 k.screw(-.913,i*.839,.513,.67,bright)
 plate(k,(-1.868,.453),(-1.514,.824),.056,.099,gun,.008,i*.714)
 spring(k,-1.49,i*.767,.148,.092,.178)
for j in range(21):
 k.box((-1.847,(j-10)*.076,.725),(.063,.047,.201),brass,.005,roty(-.47))
for i in range(3):
 rodY(k,-1.603+i*.112,.106,.028,.0,1.97,steel)
k.build()
k=Kit(group('Label core / saddle',spindle))
rodY(k,-.843,1.348,.747,.03,1.814,frame)
rodY(k,-.843,1.348,.798,.723,1.798,steel)
for i in [-1,1]:
 rodY(k,-.843,1.348,.831,.712,.165,polym,i*.959)
 rodY(k,-.843,1.348,.34,.139,.262,flank,i*.978)
 rodY(k,-.843,1.348,.182,.0,.106,gun,i*1.057)
 rodY(k,-.843,1.348,.194,.174,.081,black,i*1.092,.004)
 rodY(k,-.843,1.348,.142,.089,.038,ti,i*1.111,.006)
 rodY(k,-.843,1.348,.772,.711,.054,flank,i*1.041,.006)
 rodY(k,-.843,1.348,.672,.367,.019,ink,i*.908,.005)
 for u in range(4):
  a=(u+.5)*pi/2
  rodY(k,-.843+.262*cos(a),1.348+.262*sin(a),.031,0,.023,ink,i*1.109,.002,16)
 for j in range(8):
  k.local((-.843,i*.997,1.348),roty(j*tau/8))
  k.prism((0,0,0),[(.282,-.083),(.755,-.071),(.749,.048),(.266,.069)],.143,case,.021,YS)
 k.local()
 profile(k,[(-1.396,.94),(-1.252,1.012),(-.963,.376),(-1.217,.081),(-1.352,.136),(-1.159,.37)],.092,flank,.021,i*.893)
 for z,x in [(1.95,-2.36),(2.13,-2.13),(1.758,-1.932)]:rodY(k,x,z,.124,.036,.191,polym,i*.814)
for i in [-1,1]:
 plate(k,(-2.192,1.129),(-1.481,1.996),.089,.106,black,.018,.916*i)
 plate(k,(-1.174,.172),(-1.452,.726),.101,.135,polym,.029,1.019*i)
 rodY(k,-1.149,.151,.107,.044,.134,gun,1.024*i)
 plate(k,(-2.381,1.809),(-.991,1.742),.048,.115,ti,.015,.843*i)
plate(k,(-2.382,2.088),(-.813,2.138),1.682,.066,ti,.014)
plate(k,(-2.18,2.159),(-1.647,2.169),1.633,.043,black,.008)
for i in [-1,1]:
 profile(k,[(-2.237,2.133),(-1.368,2.199),(-.943,2.119),(-.883,2.041),(-2.024,2.007)],.106,gun,.015,.925*i)
 k.screw(-1.52,i*.92,2.199,.673,steel)
k.build()
for j,(x,y,z) in enumerate([(-2.584,.747,2.023),(-2.25,.813,2.086),(-1.945,.803,1.91),(-1.771,.935,.566),(-1.63,-.974,.704)]):
 k=Kit(group('Transmission / idler %02d'%j))
 gear(k,0,0,0,.206 if j!=1 else .173,28,.085,polym)
 screws.append((k.build(),V((x,y,z)),V((-1.318+j*.198 if j<3 else -.126,.255 if y>0 else -.421,.056 if j<3 else .134))))
for j,(x,y,z) in enumerate([(-1.846,-1,.546),(-.75,-1,.516),(-.393,-1,1.632),(.841,-1,-.255),(.128,-.977,-2.871),(1.227,-.978,-2.883),(-1.827,1,.404),(-.124,1,.777),(-2.373,1,2.039),(1.98,-1,1.321)]):
 k=Kit(group('Tie screw %02d'%j))
 k.local(m=rotx(pi*.5 if y<0 else -pi*.5))
 k.screw(0,0,.008,.907,steel)
 k.ring(-.177,.039,.0,.294,ti,.004,28)
 for ii in range(9):k.tor(-.105-.024*ii,.041,.007,bright,16)
 screws.append((k.build(),V((x,y,z)),V((.0,-1.44-j*.064 if y<0 else 1.557,.0))))

# Continuous camera travelling from the front elevation to the floating drive.
focusmark={}
for t in range(-1,NFR+4):
 swing=ease(-14,43,t)
 split=ramp(33,46,t)
 drive=ramp(52,64,t)
 into=ramp(90,102,t)
 sweep=ease(99,133,t)
 keys(mask,t,(-5.614*ramp(35,44,t)+.201*drive,-1.927*(split-drive),-.262*split+.437*drive),(0,-.176*split+.144*drive,.057*(split-drive)),(1.,1.,1.))
 keys(rail,t,(-2.286*ramp(35,45,t)+1.584*into,-.214*(split-drive),-.135*split+.434*into),(0,-.264*split+.148*into,.032*(split-drive)),(1.,1.,1.))
 keys(feed,t,(.174*ramp(36,45,t)+.853*drive,0,-.581*split+.462*drive))
 keys(shelf,t,(1.139*ramp(36,46,t)+.52*drive,0,-.176*split+.278*drive))
 keys(spindle,t,(3.668*ramp(36,46,t),0,.051*split))
 keys(baseunit,t,(6.317*split,0,0))
 keys(glass,t,(6.62*split,0,.583*ramp(38,46,t)))
 keys(trim,t,(6.821*split,0,1.569*ramp(37,47,t)+.94*ramp(111,140,t)))
 keys(pack,t,(6.317*split+4.589*ramp(37,46,t),0,1.036*split))
 for j,(o,pt,travel) in enumerate(screws):
  lift=ramp(36+j*.242,47+j*.313,t)
  xshift=1.002+1.367*drive if j<7 else 6.317
  keys(o,t,pt+travel*lift+V((xshift*split-1.48*ramp(113,122,t)*(1.-ramp(134,143,t))*(j in (5,6)),0,.167*drive if j<3 else 0)),(0,1.807*lift,0))
 if t>168:
  for part,begin,end in [(mask,173,182),(rail,170,180),(feed,169,179),(shelf,169,179),(spindle,170,179),(baseunit,171,181),(glass,170,180),(trim,171,181),(pack,170,181)]:
   q=1-ramp(begin,end,t)
   keys(part,t,part.location*q,V(part.rotation_euler)*q)
  for j,(o,pt,travel) in enumerate(screws):
   q=1-ramp(170+j*.18,180+j*.13,t)
   keys(o,t,pt+(o.location-pt)*q,V(o.rotation_euler)*q)
 w=21.169+2.162*swing-3.138*split
 w=mix(w,7.532-.262*ease(56,92,t),drive)
 w=mix(w,3.464,into)-.282*sweep
 a=mix(-61.3+15.39*swing+4.89*split,-65.79+2.5*ease(57,94,t),drive)
 a=mix(a,-24.3,into)+32.81*sweep
 el=mix(10.72+1.78*swing+1.56*split,9.72,drive)
 el=mix(el,33.78,into)+11.4*sweep
 aim=V((.213-.681*split,0,-.637-.482*split))
 aim=aim.lerp(V((-6.44,-.23,1.227)),drive)
 aim=aim.lerp(V((-1.961,.028,2.097)),into)
 focal=aim.lerp(V((-7.976,-.854,1.347)),drive-into).lerp(V((-1.94,-.169,2.212)),into)
 lens=62.-26.2*split+13.1*drive+9*into
 roll=-1.68+1.94*split+1.33*drive-1.62*into
 stop=1.23-.956*drive-.105*into
 wheel=ease(119,138,t)
 cap=ease(139,158,t)
 cell=ease(157,174,t)
 end=ease(175,194,t)
 for u,optics,target,lock in [
  (ramp(113,123,t),(3.29-.377*wheel,-36.+27*wheel,-29+10*wheel,-9+7*wheel,48,.174),(2.144+.32*wheel,-.797,1.407),(2.794,-1.078,1.456)),
  (ramp(134,143,t),(9.21-.62*cap,66.7+3.8*cap,26+4*cap,-4.4,33,.597),(7.285+.235*cap,0,3.137),(8.56,0,4.525)),
  (ramp(152,161,t),(9.69-.54*cell,42-14*cell,-12.7+4.6*cell,5.4,49,.462),(10.14+.44*cell,0,-2.837),(11.46,0,-2.436)),
  (ramp(168,180,t),(19.64+.822*end,-38.6-4.93*end,-17.44+2.32*end,-.7,60,1.21),(.107,0,-.697),(-1.362,-.34,.316))]:
  w,a,el,roll,lens,stop=[mix(f,g,u) for f,g in zip((w,a,el,roll,lens,stop),optics)]
  aim=aim.lerp(V(target),u);focal=focal.lerp(V(lock),u)
 w+=3.33*ramp(168,176,t)*(1-ramp(176,184,t))
 cam.data.lens=lens
 camera(t,w,a,el,roll,aim)
 cam.data.keyframe_insert(data_path='lens',frame=t)
 focusmark[t]=(tuple(focal),stop)
for t,n in [(1,'Pathfinder / front'),(34,'Peel door'),(47,'All modules'),(65,'01 / Door'),(99,'02 / Pin roller'),(123,'03 / Supply hub'),(143,'04 / Bezel'),(161,'05 / Battery'),(170,'Return'),(182,'Hero / assembled')]:sc.timeline_markers.new(n,frame=t)
