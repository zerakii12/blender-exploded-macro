# Hand-wound small seconds / dihedral hands / channelled white gold case
stage(82,72,-81,'mist',1.,92)
collection('10   /   Movement')
deck=group('Watch datum')
lo=group('Main plate',deck);mid=group('Gear train',deck);hi=group('Screwed bridges',deck)
exec(compile((base/'movement.py').read_text(),str(base/'movement.py'),'exec'),globals())
make_movement(lo,mid,hi)
silver=mat('Pd / exterior polish','d4d0c9',.976,.161,.04)

frost=mat('Pd / flanks','aeadac',.91,.283,.09)
smoke=mat('Hardened / smoked recess','535255',.914,.263,.101)
gilt=mat('5N / soft gold','e7c195',.939,.248,.043)
ivory=mat('Argent / vertical brush','d9d7ce',.542,.396,.058)
track=mat('Argent / outer satin','c7c4bd',.648,.33,.045)
sub=mat('Seconds / azurage','c6c3bb',.616,.348,.047)
blue=mat('Thermal oxide / bright','223970',.934,.187,.032,.152)
deep=mat('Thermal oxide / shaded','0c1a39',.829,.233,.048)
typeink=mat('Midnight / pad print','222734',.079,.431)
thread=mat('Edge stitch / linen','747271',.01,.65,.129)
hide=mat('Ink dyed calf','1f2024',.035,.443,.122,.113)
seal=mat('Strap edge / burnish','17171b',.075,.369,.053)
collection('20   /   Concave case and soldered horns')
chassis=group('Scalloped case',deck)
k=Kit(chassis)
# An arc-sided midcase, concave groove and polished lands.
k.lathe([(2.412,-.367),(2.728,-.367),(2.826,-.357),(2.872,-.338),(2.939,-.289),(2.98,-.236),(3.012,-.161),(3.024,-.061),(3.023,.088),(3.003,.195),(2.977,.241),(2.941,.282),(2.884,.332),(2.84,.35),(2.446,.351),(2.407,.302)],frost,284)
k.lathe([(2.882,-.317),(2.968,-.317),(3.008,-.278),(3.029,-.232),(3.032,-.212),(3.027,-.178),(3.005,-.15),(2.947,-.148)],silver,288)
k.ring(-.35,2.93,2.542,.079,smoke,.021,264)
k.ring(.266,2.997,2.803,.062,silver,.018,277)
k.ring(.312,2.971,2.662,.038,smoke,.008,272)
k.ring(.323,2.811,2.372,.087,ti,.012,246)
k.ring(-.316,2.513,2.369,.089,silver,.011,218)
for i in range(12):
 a=(i+.5)*tau/12
 k.bolt(2.59,a,.371,.556,gun)
# Swept lugs with shifting cross-sections. The polished bevel follows both curves.
def horn(k,s,m):
 stations=[(2.094,1.673,.318,.268,-.039),(2.265,1.68,.347,.322,-.003),(2.469,1.691,.338,.328,.007),(2.679,1.686,.274,.329,-.012),(2.962,1.651,.248,.309,-.024),(3.188,1.635,.214,.267,-.059),(3.472,1.63,.195,.217,-.133),(3.682,1.62,.176,.189,-.213),(3.801,1.604,.161,.169,-.276),(3.862,1.598,.149,.124,-.324),(3.885,1.598,.121,.063,-.349),(3.897,1.596,.083,.021,-.352)]
 outline=[(-1,-.64),(-.973,-.828),(-.876,-.936),(-.702,-1),(.537,-1),(.726,-.96),(.89,-.801),(.986,-.557),(1,.31),(.968,.548),(.816,.796),(.633,.919),(.411,.976),(-.154,.999),(-.594,.947),(-.899,.812),(-.996,.656)]
 n=len(outline)
 v=[];f=[]
 for i,(y,xx,w,h,z) in enumerate(stations):
  for j,(a,b) in enumerate(outline):
   v.append((m*(xx+w*a),s*y,z+h*b))
   if i:
    l=(i-1)*n+j;r=(i-1)*n+(j+1)%n
    q=(l,l+n,r+n,r)
    f.append(q if m*s>0 else q[::-1])
 k.add(v,f,silver,0,True)
 k.add(v[-n:],[tuple(range(n))[::(-1 if m*s>0 else 1)]],silver)
for s in (-1,1):
 for m in (-1,1):
  horn(k,s,m)
  k.local((m*1.799,s*3.456,-.103),roty(m*pi/2))
  k.ring(0,.079,.017,.027,smoke,.009,48)
  k.ring(.013,.051,.002,.017,silver,.004,48)
  k.local()
k.build()
# Domed onion crown, separate winding stem and engine-turned grooves.
crown=group('Onion crown',deck)
k=Kit(crown);k.local(m=roty(pi/2))
k.ring(2.868,.071,.003,1.012,steel,.015,56)
for i in range(10):k.tor(2.514+i*.034,.068,.009,smoke,42)
k.ring(3.086,.157,.04,.224,smoke,.021,83)
k.ring(3.16,.214,.065,.112,silver,.024,97)
k.lathe([(.021,3.156),(.227,3.156),(.292,3.205),(.345,3.312),(.353,3.396),(.326,3.459),(.268,3.53),(.222,3.559),(.062,3.598),(.002,3.598)],frost,144)
v=[];faces=[]
sections=[(3.151,.192),(3.179,.266),(3.234,.332),(3.316,.368),(3.398,.375),(3.463,.348),(3.52,.293),(3.555,.228)]
for j,(z,r) in enumerate(sections):
 for i in range(44*6):
  a=i*tau/(44*6)
  v.append(posr(r+(.012*cos(a*44)),a,z))
  if j:
   u=i+(j-1)*264;w=(i+1)%264+(j-1)*264
   faces.append((u,w,w+264,u+264))
k.add(v,faces,silver,0,True)
k.ring(3.554,.246,.189,.054,silver,.015)
k.ring(3.583,.208,.01,.034,smoke,.012)
k.ring(3.603,.161,.003,.024,silver,.008)
k.build()
back=group('Exhibition back',deck)
k=Kit(back)
for z,r,i,h,m in [(-.426,2.88,2.401,.121,frost),(-.473,2.858,2.723,.046,silver),(-.517,2.779,2.088,.131,frost),(-.552,2.743,2.669,.067,silver),(-.578,2.238,2.087,.063,silver),(-.539,2.096,2.028,.072,smoke)]:
 k.ring(z,r,i,h,m,.015,252)
for j in range(8):k.bolt(2.604,(j+.5)*tau/8,-.345,.735,steel)
k.local(m=rotx(pi))
for j in range(6):
 a=j*tau/6
 k.ring(.583,.103,.028,.012,smoke,.003,62,posr(2.455,a)[:2])
 k.screw(*posr(2.455,a)[:2],.603,.937,silver,.33+a)
for r in [2.257,2.635]:k.tor(.582,r,.005,smoke,276)
k.local()
k.build()
collection('30   /   Leather')
# Softly padded leather formed around each bar, with stitched margins.
barlinks=[]
for s in (-1,1):
 tab=group('Band / '+('north' if s>0 else 'south'),chassis)
 k=Kit(tab)
 k.local(m=rotz(0 if s>0 else pi))
 def skinpath(u,v,d=0):
  t=v-3.075
  bend=max(0,t-.59);a=.294*bend
  y=3.075+t-bend+sin(a)/.294
  z=-.139-(1-cos(a))/.294
  w=1.411-.048*t-.12*max(0,t-4.51)**2*(s<0)
  cap=min(1.,sqrt(max(0.,1-(min(0.,t-.322)/.322)**2)))
  h=(.114+.133*exp(-(abs(u)*1.443)**5))*cap+d
  return V((u*w,y+sin(a)*h,z+cos(a)*h))
 vv=[];ff=[]
 for j in range(77):
  v=3.075+.013*j if j<25 else 3.4+(j-25)*.091
  for l in range(44):
   a=l*tau/44
   u=math.copysign(abs(cos(a))**.61,cos(a))
   d=(math.copysign(abs(sin(a))**.556,sin(a))-1)*(.126+.053*exp(-(abs(u)*1.42)**6))
   vv.append(skinpath(u,v,d))
   if j:
    g=(j-1)*44+l;h=(j-1)*44+(l+1)%44
    ff.append((g,g+44,h+44,h))
 k.add(vv,ff,hide,0,True)
 k.add(vv[-44:],[tuple(range(43,-1,-1))],seal)
 for m in (-1,1):
  for j in range(30):
   va=3.423+j*.151
   p=skinpath(.861*m,va,.001);q=skinpath(.861*m,va+.114,.006)
   v=(q-p).normalized()
   k.box((p+q)*.5,(.025,.113,.021),thread,.009,v.to_track_quat('Y','Z').to_matrix())
  for j in range(21):
   va=3.37+j*.221;p=skinpath(.955*m,va,.009);q=skinpath(.955*m,va+.222,.009)
   k.box((p+q)*.5,(.023,(q-p).length,.016),seal,.003,(q-p).to_track_quat('Y','Z').to_matrix())
 # Tang, keeper and a folded cap on the short end, sizing eyes on the long end.
 if s<0:
  for v in [5.47,6.076,6.682,7.288,7.894]:
   a=(v-3.665)*.294
   k.local(rotz(pi)@skinpath(0,v,0),rotz(pi)@rotx(-a))
   k.ring(.002,.084,.062,.016,seal,.007,36)
   k.ring(.002,.066,.0,.008,ink,.003,36)
  k.local(m=rotz(pi))
 else:
  k.local((0,6.924,-2.641),rotx(-1.343))
  k.ring(-.047,.123,.018,2.595,smoke,.009,50,(0,-.096),roty(pi/2))
  for u in [-1,1]:
   k.box((1.261*u,.344,-.031),(.145,1.13,.179),silver,.067,rotx(-.096))
   k.box((1.261*u,-.067,.028),(.173,.31,.234),frost,.066)
  k.box((0,.864,-.082),(2.664,.205,.202),silver,.068)
  k.box((0,.45,.038),(.142,1.051,.102),frost,.046)
  k.local((0,6.574,-1.915),rotx(-1.062))
  k.box((0,0,0),(2.624,.452,.512),seal,.107)
  k.local()
 k.ring(-.126,.192,.077,2.788,hide,.029,72,(0,3.317),roty(pi/2))
 k.build()
 k=Kit(group('Spring bar',chassis))
 k.ring(-.118,.071,.002,3.083,steel,.014,51,(0,s*3.447),roty(pi/2))
 barlinks.append((tab,k.build(),s))

collection('40   /   Vertical satin dial')
face=group('Silver dial',deck)
top=group('Crystal and bezel',deck)
k=Kit(top)
k.lathe([(2.686,.345),(2.894,.345),(2.965,.376),(2.983,.416),(2.947,.461),(2.895,.496),(2.844,.532),(2.793,.609),(2.763,.658),(2.718,.694),(2.691,.701),(2.674,.676),(2.674,.39)],silver,344)
k.ring(.396,2.966,2.922,.051,silver,.014,297)
k.ring(.564,2.739,2.66,.169,smoke,.017,298)
k.ring(.599,2.702,2.663,.098,bright,.008,298)
k.tor(.693,2.701,.012,silver,286)
k.build()
# Double AR optical surfaces with remaining grazing reflections
lens=mat('Sapphire / coated','e1f4ff',.01,.083)
nt=lens.node_tree;nt.nodes.clear()
def optic(kind,x):
 o=nt.nodes.new('ShaderNode'+kind);o.location=(x,75);return o
tr=optic('BsdfTransparent',-352);tr.inputs[0].default_value=(.991,.998,1.,1)
sp=optic('BsdfGlossy',-352);sp.location.y=-177;sp.inputs['Roughness'].default_value=.091
fr=optic('Fresnel',-756);fr.inputs['IOR'].default_value=1.484
mul=optic('Math',-494);mul.location.y=321;mul.operation='MULTIPLY';mul.inputs[1].default_value=.193;nt.links.new(fr.outputs[0],mul.inputs[0])
mx=optic('MixShader',-27);out=optic('OutputMaterial',211)
for a,b in [(mul.outputs[0],mx.inputs[0]),(tr.outputs[0],mx.inputs[1]),(sp.outputs[0],mx.inputs[2]),(mx.outputs[0],out.inputs[0])]:nt.links.new(a,b)
k=Kit(group('Sapphire / box section',top))
profile=[(.001,.756),(.02,.756),(.351,.756),(2.413,.756),(2.589,.756),(2.608,.755),(2.647,.737),(2.668,.671),(2.681,.67),(2.686,.739),(2.679,.789),(2.653,.811)]
for j in range(17):
 r=2.612*(16-j)/16
 profile.append((max(.001,r),.949-.129*(r/2.612)**2))
profile.extend([(.0009,.9489),(.0008,.919),(.0008,.792),(.0009,.756)])
k.lathe(profile,lens,288);k.build()
# Let the open back transmit the far side.
k=Kit(group('Rear sapphire',back))
k.lathe([(.0001,-.509),(.26,-.509),(1.906,-.509),(2.069,-.509),(2.074,-.491),(2.069,-.465),(1.908,-.465),(.25,-.465),(.0001,-.465)],lens,237,smooth=False)
k.build()
k=Kit(face)
# A pierced dial with a turned well cut for small seconds. Each radial ray
# intersects the outer dial and the small aperture centered at six o'clock.
x0=0;y0=-1.317;rd=.748;rdial=2.659
v=[];f=[]
for j in range(384):
 a=tau*j/384
 L=-y0*sin(a)+sqrt(rdial**2-y0**2*cos(a)**2)
 for r,z in [(L,.443),(L,.514),(rd,.514),(rd,.443)]:
  v.append((r*cos(a),y0+r*sin(a),z))
 for z in range(4):
  i=j*4+z;h=j*4+(z+1)%4
  f.append((i,(i+4)%1536,(h+4)%1536,h))
k.add(v,f,ivory,.004)
k.ring(.527,2.66,2.389,.055,track,.009,294)
k.ring(.55,2.648,2.615,.055,silver,.009,277)
k.ring(.551,2.413,2.397,.021,silver,.003,265)
k.ring(.552,2.566,2.554,.015,typeink,.002,286)
k.ring(.555,2.489,2.482,.012,typeink,.002,286)
# Fine chemin de fer
for j in range(60):
 a=pi/2-j*tau/60;k.local(m=rotz(a))
 k.box((2.52,0,.565),(.088,.015,.01),typeink,.002)
 if j%5==0:
  k.box((2.524,0,.567),(.143,.039,.017),typeink,.004)
  k.box((2.524,0,.577),(.106,.021,.012),gilt,.003)
k.local()
# A polished, stepped well set lower than the main dial.
for z,r,i,h,m in [(.469,.758,.722,.094,silver),(.477,.733,.693,.043,smoke),(.465,.699,.658,.038,track),(.461,.697,.006,.032,sub),(.474,.653,.642,.009,typeink),(.479,.611,.604,.009,silver)]:
 k.ring(z,r,i,h,m,.004,224,(0,y0))
for j in range(45):
 k.tor(.476,.147+.00971*j,.0019,track,144,(0,y0))
for j in range(60):
 a=pi/2-j*tau/60
 k.local((0,y0,0),rotz(a))
 l=.109 if j%5==0 else .047
 k.box((.624-l*.5,0,.486),(l,.015 if j%5 else .024,.009),typeink,.002)
k.local()
# Raised, diamond-cut applied markers. Their near and far facets catch opposite lights.
def baton(x1,x2,w,y=0):
 v=[(x,y+u,z) for x,width in ((x1,w*.475),(x2,w)) for u,z in [(-width,.516),(width,.516),(width,.588),(0,.632),(-width,.588)]]
 for i,(fac,ma) in enumerate([((0,1,6,5),smoke),((1,2,7,6),gilt),((2,3,8,7),silver),((3,4,9,8),smoke),((4,0,5,9),silver)]):
  k.add([v[l] for l in fac],[(0,1,2,3)],ma)
 k.add(v,[(0,4,3,2,1),(5,6,7,8,9)],silver)
for j in range(12):
 a=pi/2-j*tau/12
 k.local(m=rotz(a))
 if j==0:
  for sy in [-.102,.102]:baton(1.671,2.313,.067,sy)
 elif j==6:baton(2.134,2.315,.064)
 elif j%3==0:baton(1.651,2.315,.098)
 else:baton(1.773,2.313,.065)
k.local()
k.build()
# The lettering is converted to outlines before saving.
fontfile=Path('/System/Library/Fonts/Supplemental/Bodoni 72 Smallcaps Book.ttf')
font=bpy.data.fonts.load(str(fontfile)) if fontfile.is_file() else None
def textitem(s,position,size,tracking,ma,fontdata=None):
 d=bpy.data.curves.new('Printed characters','FONT');d.body=s;d.align_x='CENTER';d.align_y='CENTER'
 d.size=size;d.space_character=tracking;d.resolution_u=12;d.extrude=.0015
 if fontdata:d.font=fontdata
 o=put(bpy.data.objects.new('Dial lettering / '+s,d),face,position)
 d.materials.append(ma)
 bpy.context.view_layer.update()
 me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
 put(bpy.data.objects.new('Dial ink / '+s,me),face,position)
 bpy.data.objects.remove(o,do_unlink=True);bpy.data.curves.remove(d)
textitem('S E V R A',(0,1.091,.519),.309,1.023,typeink,font)
textitem('C A L I B R E   0 1',(0,.854,.519),.082,1.103,typeink)
for j,s in enumerate(['60','15','30','45']):
 a=pi/2-j*pi/2
 textitem(s,(.416*cos(a),y0+.416*sin(a),.486),.127,1.076,typeink)
if font:bpy.data.fonts.remove(font)
collection('50   /   Tempered hands')
# Two long roof facets, a honed edge, a pierced heel.
def dauphine(name,length,w,z):
 obj=group(name,face)
 k=Kit(obj)
 v=[(-.085,0,z),(.255,-w,z),(length,0,z),(.255,w,z),(.245,0,z+.047)]
 for ff,m in [((0,1,4),blue),((1,2,4),blue),((2,3,4),deep),((3,0,4),deep)]:
  k.add(v,[ff],m)
 k.prism((0,0,z-.014),[(-.09,0),(.255,-w*1.051),(length+.024,0),(.255,w*1.051)],.026,smoke,.007)
 for sign in (-1,1):
  a=atan2(sign*w,length-.255)
  k.box(((length+.255)*.5,sign*w*.5,z+.002),(length-.247,.011,.009),silver,.003,rotz(-a))
 k.ring(z+.009,.132,.051,.055,blue,.012,76)
 k.build()
 return obj
hour=dauphine('Hour / bevel hands',1.662,.132,.657)
minute=dauphine('Minute / bevel hands',2.41,.098,.734)
k=Kit(group('Pivot cap',face))
k.ring(.619,.154,.023,.199,gilt,.011,72)
k.ring(.786,.105,.007,.039,smoke,.011,72)
k.ring(.809,.078,.003,.038,silver,.009,72)
k.ring(.833,.038,.001,.023,gilt,.009,48);k.build()
k=Kit(group('Small seconds',face))
k.prism((0,0,.525),[(-.154,-.019),(.54,-.011),(.623,0),(.54,.011),(-.154,.019)],.022,deep,.003)
k.ring(.526,.071,.042,.023,blue,.004,42,(-.183,0))
k.ring(.536,.077,.012,.041,blue,.006,64)
k.ring(.56,.038,.001,.019,silver,.007,48)
second=k.build()

collection('60   /   Blocking')
focusmark={}
for t in range(-1,NFR+4):
 reveal=ramp(33,46,t)
 pivot=ramp(14,46,t)
 pause=ease(1,38,t)
 first=ramp(53,65,t)
 glide=ease(58,94,t)
 secondpush=ramp(89,104,t)
 finishmove=ease(101,131,t)
 keys(top,t,(0,0,8.962*ramp(33,44,t)),(0,0,.037*reveal))
 keys(face,t,(0,0,5.154*ramp(35,46,t)))
 keys(hour,t,rot=(0,0,radians(144.8)))
 keys(minute,t,rot=(0,0,radians(36.6)))
 keys(second,t,(0,y0,0),(0,0,radians(226.42-6*(t-1)/24)))
 keys(chassis,t,(0,0,-5.032*reveal))
 keys(back,t,(0,0,-9.235*ramp(34,46,t)),(0,0,-.093*reveal))
 keys(crown,t,(1.628*ramp(27,40,t),0,-5.032*reveal),(1.801*ramp(24,37,t),0,0))
 keys(lo,t,(0,0,-2.108*ramp(36,47,t)+1.959*ramp(72,100,t)))
 keys(hi,t,(0,0,2.237*ramp(36,46,t)-2.111*ramp(73,100,t)))
 for tab,bar,s in barlinks:
  keys(tab,t,(0,s*.196*ramp(34,46,t),0))
  keys(bar,t,(.39*ramp(27,38,t),0,0))
 if t>113:
  separate=ramp(113,123,t)*(1-ramp(135,146,t))
  keys(hi,t,(0,0,(.126+1.414*separate)*(1-ramp(169,179,t))))
  keys(lo,t,(0,0,(-.149-.543*separate)*(1-ramp(169,179,t))))
 # Key the home position before first travel. Otherwise the first nonzero
 # translation is held backwards for all preceding frames.
 if t==1:keys(mid,t,(0,0,0))
 if t>=134:
  fit=ramp(134,144,t)
  home=1-ramp(169,180,t)
  for plate in (mid,lo,hi):
   dz=0 if plate==mid else plate.location.z*(1-fit)
   keys(plate,t,(0,0,-5.032*fit*home+dz))
  keys(back,t,(0,0,-9.235+2.423*fit+1.78*ramp(152,161,t)),(0,0,-.093*(1-ramp(152,161,t))))
 if t>168:
  for part,beg,last in [(top,172,182),(face,171,180),(chassis,169,180),(back,169,180),(crown,169,180)]:
   v=1.-ramp(beg,last,t)
   keys(part,t,part.location*v,V(part.rotation_euler)*v)
  keys(crown,t,(1.628*(1-ramp(169,176,t)),0,-5.032*(1-ramp(169,180,t))),(1.801*(1-ramp(169,182,t)),0,0))
  for tab,bar,s in barlinks:
   keys(tab,t,(0,s*.196*(1-ramp(169,178,t)),0))
   keys(bar,t,(.39*(1-ramp(171,180,t)),0,0))
 W=14.016+3.419*pause+10.425*pivot
 W=mix(W,5.482-.757*glide,first)
 W=mix(W,4.834-.481*finishmove,secondpush)
 az=83-1.51*pause+1.74*pivot+5.5*first-11*glide+6*secondpush
 el=87.81-12.846*pause-49.5*pivot+40.242*first+6.35*glide-23.71*secondpush+12.46*finishmove
 roll=-84.66-13.68*pivot+13.45*first-5.4*glide-11.61*secondpush
 aim=V((.16-.2*pivot,.928*pivot,.161+.46*pivot))
 aim=aim.lerp(V((-.083-.141*glide,-.944-.213*glide,5.665)),first)
 aim=aim.lerp(V((.148-.363*finishmove,-.864-.198*finishmove,.184)),secondpush)
 focal=V((.0,0,.589)).lerp(V((0,0,.21)),pivot)
 focal=focal.lerp(V((.026,-1.066,5.679)),first)
 focal=focal.lerp(V((-.451,-.869,.291)),secondpush)
 stop=1.27+1.166*pivot-1.873*first-.023*secondpush
 lens=92.
 wheels=ease(118,138,t)
 caseglass=ease(140,155,t)
 wind=ease(158,173,t)
 hero=ease(175,194,t)
 for u,optics,center,lock in [
  (ramp(113,123,t),(3.796-.639*wheels,141+22*wheels,19+8*wheels,-13.+5*wheels,72.,.306),(.367-.399*wheels,1.16,.024),(.19,1.062,.091)),
  (ramp(134,143,t),(8.447-.664*caseglass,103.-13.*caseglass,-56.-9*caseglass,-68.,59.,1.41),(.526,0,-6.24),(.39,0,-5.729)),
  (ramp(152,161,t),(4.189-.645*wind,29.-17.*wind,30.-9.*wind,3.9-2*wind,68.,.262),(4.197+.031*wind,0,-5.04),(5.102,-.24,-5.03)),
  (ramp(168,180,t),(27.756-.378*hero,78.+4.*hero,60.+7.*hero,-45.2-2.09*hero,86.,2.256),(.368,.069,-1.16),(.16,.0,.566))]:
  W,az,el,roll,lens,stop=[mix(f,g,u) for f,g in zip((W,az,el,roll,lens,stop),optics)]
  aim=aim.lerp(V(center),u);focal=focal.lerp(V(lock),u)
 W+=4.16*ramp(168,175,t)*(1-ramp(175,184,t))
 cam.data.lens=lens
 camera(t,W,az,el,roll,aim)
 cam.data.keyframe_insert(data_path='lens',frame=t)
 focusmark[t]=(focal,stop)
for t,n in [(1,'SEVRA / argent'),(32,'Crown release'),(48,'All planes'),(68,'01 / Small seconds'),(90,'Fly through'),(105,'02 / Balance'),(123,'03 / Train'),(143,'04 / Exhibition back'),(161,'05 / Winding stem'),(169,'Lock'),(182,'Hero / front')]:sc.timeline_markers.new(n,frame=t)
