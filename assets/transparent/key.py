# REFRACTION   |   MX module
sc.name='SWITCH    /    05'
sc.unit_settings.scale_length=.01
sc.render.image_settings.color_depth='16';sc.render.dither_intensity=0.
sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.022
sc.cycles.adaptive_min_samples=min(spp,9)
sc.cycles.max_bounces=20;sc.cycles.transmission_bounces=16;sc.cycles.glossy_bounces=5
sc.cycles.sample_clamp_indirect=7;sc.cycles.sample_clamp_direct=22
sc.cycles.blur_glossy=.09
sc.render.filter_size=1.29
def nylon(name,tone,rough,reflect=.48):
 a=mat(name,tone,0,rough,.023)
 a.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=reflect
 return a
shell=nylon('PA66   /    housing','040405',.284,.27)
stemresin=nylon('POM   /    plunger','020203',.197,.293)
notch=nylon('Dark recess','010102',.471,.071)
blued=mat('Snapped contact • blackened','201d1c',.942,.234,.033)
bronze=mat('Leaf    /    manganese brass','a56532',.982,.218,.016)
contact=mat('Contact   /   gilt','cca15f',.958,.174,.027)
piano=mat('Piano steel   /   tinned','e4e6e6',1,.086,.012)
# A solid stepped profile with the same polygon topology at each level.
def skin(k,loops,ma,b=.005,smooth=False):
 v=sum(loops,[]);n=len(loops[0])
 assert all(len(r)==n for r in loops)
 ff=[tuple(range(n-1,-1,-1)),tuple(range(len(v)-n,len(v)))]
 for j in range(len(loops)-1):
  for i in range(n):
   a=j*n+i;q=j*n+(i+1)%n;ff.append((a,q,q+n,a+n))
 k.add(v,ff,ma,b,smooth)
def outline(w,h,r,z,x=0,y=0,n=4):
 return [(a,b,z)for a,b in polyRound(x,y,w,h,r,n)]
def aperture(k,outer,inner,ma,bevel=0):
 loops=outer+inner[::-1]
 n=len(loops[0]);v=sum(loops,[])
 assert all(len(r)==n for r in loops)
 ff=[]
 for j in range(len(loops)):
  for i in range(n):
   a=j*n+i;q=j*n+(i+1)%n;ff.append((a,q,(q+n)%len(v),(a+n)%len(v)))
 k.add(v,ff,ma,bevel)
def tuck(k,z,w,h,wi,hi,r,depth,ma,b=.004,x=0,y=0):
 a=z-.5*depth;c=z+.5*depth
 aperture(k,[outline(w,h,r,h0,x,y)for h0 in (a,c)],[outline(wi,hi,min(r,.032),h0,x,y)for h0 in (a,c)],ma,b)
def profile(k,at,plan,width,ma,b=.006):
 # x/z stamped strip with thickness along y
 k.prism(at,plan,width,ma,b,rotx(pi/2))
collection('01   /   Housing')
k=kit('01.1    •    socket & locating pins')
# Underside and lower cavity in the injection moulding
skin(k,[outline(1.58,1.54,.025,-.659),outline(1.622,1.607,.019,-.641),outline(1.716,1.690,.021,-.485),outline(1.726,1.692,.021,-.422)],shell,.009)
aperture(k,[outline(w,h,r,z)for w,h,r,z in [(1.733,1.69,.046,-.468),(1.867,1.827,.034,-.199),(1.867,1.827,.028,-.066)]],[outline(w,h,r,z)for w,h,r,z in [(1.426,1.411,.033,-.468),(1.631,1.607,.026,-.254),(1.631,1.607,.021,-.066)]],shell,.006)
tuck(k,-.046,2.,1.979,1.599,1.602,.039,.092,shell,.007)
tuck(k,-.095,1.882,1.867,1.666,1.654,.032,.032,shell,.005)
for side in [-1,1]:
 # Gate reliefs, clip lands and two injection ledges
 for sy in [-1,1]:
  x=.609*side;y=.881*sy
  rbox(k,(x,y,.001),(.369,.139,.009),.017,notch,.003)
  rbox(k,(x,y,.0065),(.253,.083,.005),.009,shell,.001)
  k.box((.935*side,.809*sy,.011),(.071,.267,.031),shell,.005)
  rbox(k,(side*.947,sy*.538,-.048),(.112,.188,.092),.009,shell,.006)
  k.box((.813*side,.646*sy,-.28),(.082,.169,.417),shell,.009,roty(.253*side))
  k.box((.69*side,sy*.693,-.226),(.165,.172,.406),shell,.009)
 rbox(k,(.912*side,0,-.148),(.093,.68,.176),.012,shell,.012)
 k.box((.858*side,0,-.312),(.067,.50,.116),shell,.008,roty(.254*side))
 k.box((.778*side,0,-.045),(.103,.628,.416),shell,.007)
 k.box((.712*side,0,-.035),(.10,.359,.314),shell,.007)
 k.box((.781*side,.339,.119),(.094,.093,.244),shell,.004)
 k.box((.781*side,-.339,.119),(.094,.093,.244),shell,.004)
 k.box((side*.294,-.93,.0),(.042,.117,.012),shell,.003)
 # Tapered guide foot
 k.lathe([(.0002,-1.031),(.056,-1.031),(.065,-1.021),(.082,-.924),(.086,-.732),(.107,-.669),(.107,-.581),(.001,-.581)],shell,72,(side*.648,0,0))
 k.ring(-.637,.148,.088,.064,shell,.009,64,(side*.648,0))
 for j in (-1,1):
  k.box((side*.648+.059*j,0,-.811),(.017,.167,.161),shell,.003)
# Central rail and spring guide.
k.lathe([(.0001,-1.04),(.135,-1.04),(.152,-1.025),(.225,-.928),(.225,-.73),(.253,-.699),(.253,-.595),(.001,-.595)],shell,92)
k.ring(-.626,.291,.227,.051,shell,.012)
k.ring(-.312,.259,.113,.246,shell,.016)
k.ring(-.185,.226,.121,.024,notch,.003)
k.ring(-.122,.129,.092,.218,shell,.005)
for j in (-1,1):
 k.box((0,j*.864,.001),(.276,.099,.014),notch,.003)
 k.box((0,j*.78,-.18),(.409,.163,.291),shell,.007)
for j in range(3): k.box((-.42+j*.117,.718,-.238),(.047,.235,.394),shell,.007)
# Upturned rear pockets
for i in [-1,1]:
 k.box((.647*i,.651,.045),(.122,.154,.192),shell,.009)
 k.box((.57*i,.739,.019),(.131,.049,.124),shell,.006)
# Stepped matt contact pads on a polished flange.
lid=nylon('PA    /    collar flats','090909',.15,.52)
for sg in [-1,1]:
 k.box((sg*.835,0,-.038),(.146,1.497,.073),lid,.004)
 for sy in [-1,1]:
  k.box((.883*sg,.845*sy,.012),(.233,.284,.033),lid,.005)
  k.box((.667*sg,.813*sy,.018),(.462,.298,.036),lid,.005)
  k.box((.609*sg,.81*sy,.038),(.299,.173,.011),notch,.003)
  k.box((.644*sg,.777*sy,.094),(.169,.123,.184),shell,.006)
  k.box((.44*sg,.891*sy,.05),(.052,.088,.071),shell,.003)
 k.box((0,.903*sg,.017),(.276,.104,.028),lid,.004)
 k.box((.559*sg,.27,-.162),(.053,.394,.567),shell,.005)
 k.box((.576*sg,.447,-.615),(.156,.244,.255),shell,.008)
for sg in [-1,1]:
 k.box((.604*sg,.163,.099),(.114,.254,.34),shell,.004)
 k.box((.583*sg,.111,-.056),(.133,.343,.228),shell,.005)
 k.box((.932*sg,.882,.054),(.279,.231,.109),shell,.006)
 k.box((.921*sg,.876,.111),(.284,.168,.017),lid,.003)
 k.box((.887*sg,.816,-.125),(.116,.122,.301),shell,.004)
 k.box((sg*.498,.756,-.654),(.099,.174,.092),shell,.005)
 k.box((.613*sg,-.796,-.136),(.069,.143,.275),shell,.003)
 k.box((.926*sg,-.806,.015),(.151,.277,.048),lid,.003)
 k.box((.596*sg,-.927,.02),(.407,.125,.046),lid,.004)
 k.box((.752*sg,-.818,.041),(.128,.298,.034),lid,.003)
 k.box((.512*sg,-.835,.045),(.097,.236,.039),lid,.003)
 k.box((sg*.625,.126,.276),(.073,.205,.205),shell,.004)
 k.box((sg*.629,.13,.384),(.081,.27,.04),lid,.003)
 k.box((sg*.602,.16,-.33),(.049,.102,.084),shell,.004)
 k.box((.518*sg,-.53,-.635),(.134,.239,.064),shell,.004)
 k.box((.47*sg,-.805,-.615),(.062,.025,.054),shell,.002)
 k.box((sg*.922,-.489,-.026),(.101,.226,.046),shell,.004)
 k.box((.549*sg,.128,.12),(.092,.342,.346),notch,.004)
basegroup=k.build()
collection('02   /   Slotted slider')
k=kit('02.1    •    MX stem')
# One-piece cruciform keycap mount with a tiny entrance bevel.
def crossplan(a,d,z):
 return [(x,y,z)for x,y in [(-d,-a),(d,-a),(d,-d),(a,-d),(a,d),(d,d),(d,a),(-d,a),(-d,d),(-a,d),(-a,-d),(-d,-d)]]
skin(k,[crossplan(.262,.072,.585),crossplan(.261,.071,1.296),crossplan(.247,.063,1.306)],stemresin,.003)
k.ring(.713,.261,.146,.088,stemresin,.007,92)
rbox(k,(0,0,.625),(.945,.57,.231),.041,stemresin,.009)
rbox(k,(0,0,.738),(.831,.454,.03),.044,stemresin,.006)
# Main post is narrow enough to travel through the coil into the central guide.
k.ring(.49,.168,.085,.09,stemresin,.009,80)
k.ring(.408,.128,.069,.142,stemresin,.009,80)
disk(k,(0,0,.231),.077,.458,stemresin,.008)
for sg in (-1,1):
 k.box((sg*.465,.007,.604),(.092,.348,.243),stemresin,.01)
 k.box((sg*.315,.045,.289),(.074,.343,.521),stemresin,.011)
 rbox(k,(sg*.385,-.093,.103),(.11,.177,.113),.012,stemresin,.009)
 k.box((sg*.344,.176,.31),(.071,.217,.246),stemresin,.008,rotx(-.27))
 k.box((sg*.365,.204,.168),(.091,.246,.11),stemresin,.008,rotx(.34))
 k.box((sg*.451,.139,.633),(.13,.102,.101),stemresin,.006)
k.ring(.229,.107,.079,.40,stemresin,.005)
k.box((0.,-.147,.563),(.178,.154,.109),stemresin,.006)
slider=k.build()

collection('03   /   Optical housing')
k=kit('03.1    •    Roof and guide channels')
# The top skin tapers on all four sides and has a real opening.
def contour(x,y,r,z):
 return [(a,b,z)for a,b in [(-x,-y+r),(-x+r,-y),(x-r,-y),(x,-y+r),(x,y-r),(x-r,y),(-x+r,y),(-x,y-r)]]
outer=[contour(x,y,r,z) for x,y,r,z in [
 (.915,.869,.033,.005),(.954,.896,.034,.018),(.954,.896,.033,.122),(.856,.799,.036,.142),(.703,.673,.034,.68),(.666,.633,.029,.794),(.646,.613,.025,.824)]]
inner=[contour(x,y,r,z) for x,y,r,z in [
 (.798,.747,.025,.005),(.776,.712,.024,.126),(.621,.587,.028,.628),(.592,.552,.026,.726),(.56,.522,.018,.774),(.43,.349,.012,.774),(.423,.342,.01,.787),(.423,.342,.01,.812),(.43,.349,.012,.824)]]
aperture(k,outer,inner,pc,.004)
# Broad straight window, four polished vertical light guides, and side latch jaws.
for sg in (-1,1):
 for sy in (-1,1):
  x=sg*.614;y=sy*.706
  # Injection corners and datum flats.
  skin(k,[outline(.167,.121,.016,.019,sg*.692,sy*.882),outline(.164,.106,.016,.132,sg*.688,sy*.829),outline(.097,.054,.011,.667,sg*.572,sy*.684)],pc,.004)
  k.box((sg*.787,sy*.769,.091),(.208,.181,.164),pc,.006)
  k.box((sg*.626,sy*.758,.101),(.177,.128,.073),acrylic,.004)
  # The narrow rails below the cover guide its closure over the base.
  k.box((sg*.70,sy*.497,-.098),(.072,.13,.206),pc,.008)
  k.box((sg*.804,sy*.548,.222),(.13,.208,.287),pc,.004,roty(-.258*sg))
  rbox(k,(sg*.847,sy*.586,.123),(.227,.244,.08),.017,acrylic,.004)
  k.box((sg*.466,sy*.436,.455),(.082,.145,.497),pc,.003)
  k.box((sg*.543,sy*.486,.73),(.101,.14,.071),pc,.006)
 # Side clasp with rectangular aperture and a return lip.
 k.local(O,rotz(pi if sg<0 else 0))
 profile(k,(0,0,0),[(.827,.079),(.868,.226),(.945,.146),(1.034,.105),(1.034,.052),(.942,.045)],.989,pc,.004)
 for sy in (-1,1):
  profile(k,(0,.426*sy,0),[(.967,.104),(1.03,.072),(.966,-.279),(.933,-.342),(.878,-.301),(.907,-.262)],.09,pc,.005)
 profile(k,O,[(.843,-.214),(.973,-.285),(.932,-.371),(.827,-.292)],.924,pc,.004)
 k.box((.786,0,.305),(.075,.633,.107),pc,.003,roty(-.28))
 profile(k,O,[(.734,.534),(.813,.387),(.846,.316),(.794,.321),(.719,.49)],.436,pc,.004)
 k.local()
# Light tunnel at the rear.
tuck(k,.149,.622,.201,.426,.108,.027,.236,pc,.004,0,.683)
for sg in (-1,1):
 k.local(O,rotz(pi if sg<0 else 0))
 profile(k,O,[(.763,.288),(.821,.33),(.945,.219),(1.035,.214),(1.035,.134),(.964,.105),(.805,.152)],.982,pc,.005)
 k.box((.671,-.334,.431),(.075,.225,.594),pc,.003)
 k.local()
for sg in [-1,1]:
 # Narrow chamfer on the locking lip
 k.local(O,rotz(pi if sg<0 else 0))
 profile(k,O,[(.811,.111),(.919,.15),(.938,.157),(.87,.226)],.715,acrylic,.002)
 k.local()
# Narrow lower sill and alignment keys at the front
for sg in (-1,1):
 k.box((sg*.545,-.875,.081),(.261,.049,.089),pc,.004)
 k.box((sg*.619,-.878,.144),(.077,.076,.163),pc,.004)
 k.box((sg*.885,-.575,.265),(.152,.179,.067),pc,.004)
 k.box((sg*.894,-.602,.242),(.146,.124,.042),pc,.003)
covergroup=k.build()
collection('04   /   Contacts')
k=kit('04.1    •    Return spring contact and fixed leaf')
k.local((0,.331,0))
profile(k,O,[(-.619,-.197),(.584,-.197),(.584,.039),(.521,.097),(.413,.085),(.393,-.089),(-.506,-.089),(-.523,.172),(-.619,.172)],.067,blued,.004)
k.box((-.499,.031,.047),(.114,.025,.236),bronze,.004)
k.box((-.334,.034,.015),(.274,.034,.088),bronze,.005)
k.box((-.484,-.014,-.542),(.086,.092,.855),blued,.007)
k.box((.422,.021,-.498),(.058,.078,.777),bronze,.007)
k.box((.422,.021,-.894),(.038,.035,.05),bronze,.008)
k.box((-.488,-.018,-.957),(.059,.061,.056),blued,.008)
k.box((.492,.033,.051),(.113,.052,.221),blued,.007)
for sg in (-1,1):
 # Paired bent-stamp guides.
 k.local((sg*.348,.302,.018),rotz(0 if sg==-1 else pi))
 path=[]
 for j in range(19):
  t=j*pi/18
  path.append((-.107*cos(t),.146+.109*sin(t)))
 path+= [( .107,.066),(.062,.066),(.062,.146)]
 for j in reversed(range(19)):
  t=j*pi/18
  path.append((-.069*cos(t),.144+.068*sin(t)))
 path+=[(-.069,.009),(-.107,.009)]
 profile(k,O,path,.16,bronze if sg==-1 else blued,.003)
 k.box((-.131,.018,.004),(.106,.113,.156),bronze,.005,roty(.19))
k.local()
k.box((-.229,.326,.167),(.108,.151,.06),contact,.005)
k.box((.241,.315,.151),(.102,.166,.085),bronze,.004)
k.local()
# Folded contact elbows and the forward return leaf sit behind the spring.
k.box((-.214,.417,.074),(.601,.104,.091),bronze,.003,roty(-.13))
k.box((.082,.421,.008),(.233,.058,.251),blued,.004)
k.box((-.024,.369,-.046),(.424,.118,.069),blued,.004)
k.box((-.006,.414,.182),(.317,.113,.061),bronze,.003)
k.box((-.47,.32,.063),(.129,.127,.278),bronze,.007,roty(.07))
k.box((.5,.258,.158),(.12,.152,.288),blued,.005,roty(.27))
for sg in [-1,1]:
 k.box((sg*.437,.312,.003),(.173,.154,.251),blued,.006)
 k.box((sg*.42,.379,.117),(.129,.122,.214),bronze,.004)
k.box((-.413,.216,-.015),(.104,.072,.317),bronze,.004,roty(.152)@rotz(-.47))
k.box((-.368,.237,.011),(.174,.066,.083),bronze,.005,rotx(.371))
k.box((.315,.092,-.033),(.219,.056,.05),contact,.005,rotx(.463))
k.box((.14,.181,.108),(.107,.075,.214),blued,.004)
# Paired folded tips over the rear rails. Both have a fixed bend radius and a dark back face.
for sg in [-1,1]:
 k.local((sg*.342,.391,.266))
 bend=[(-.107,.011),(-.107,.154)]
 for i in range(1,20):
  a=i*pi/20
  bend.append((-.107*cos(a),.154+.108*sin(a)))
 bend.extend([(.107,.154),(.107,.059),(.047,.059),(.047,.148)])
 for i in range(1,20):
  a=i*pi/20
  bend.append((.047*cos(a),.148+.05*sin(a)))
 bend.extend([(-.047,.148),(-.047,.011)])
 profile(k,O,bend,.169,blued,.003)
 k.local()
 k.box((sg*.281,.309,.267),(.068,.128,.267),bronze,.003)
 k.box((sg*.079,.332,.243),(.105,.092,.221),blued,.004)
 k.box((sg*.19,.363,.399),(.263,.145,.084),blued,.003)
 k.box((sg*.127,.273,.011),(.132,.073,.193),blued,.002)
 k.box((sg*.426,.431,.099),(.12,.077,.268),blued,.006)
# Spring contacts behind the neck. Front pressure faces remain visible.
k.box((-.461,.209,-.016),(.122,.072,.31),contact,.003,roty(-.037)@rotz(-.62))
k.box((-.36,.205,-.087),(.186,.084,.083),contact,.004,rotx(.35))
leaf=k.build()
# Wire is swept around a helix. Shape keys move the turns and keep the wire diameter constant.
collection('05   /   Compression')
k=kit('05.1    •    Helical return spring')
N=13*96;pitchR=.188;radius=.0123
def coilbody(length):
 v=[];fs=[];side=16
 for j in range(N+1):
  q=j/N;theta=tau*13*q+2.737
  u=min(1,max(0,(q-.07)/.86))
  z=radius+.027*q*13+(length-2*radius-.027*13)*u
  a=V((cos(theta),sin(theta),0));p=a*pitchR+Z*z
  grad=(.027+((length-2*radius-.027*13)/(.86*13) if 0<u<1 else 0))/(tau*pitchR)
  bi=V((sin(theta)*grad,-cos(theta)*grad,1)).normalized()
  for j2 in range(side):
   th=tau*j2/side
   v.append(p+radius*(cos(th)*a+sin(th)*bi))
   if j:
    ia=(j-1)*side+j2;ib=(j-1)*side+(j2+1)%side
    fs.append((ia,ia+side,ib+side,ib))
 return v,fs
v,fc=coilbody(1.472);k.add(v,fc,piano,0,True)
springgroup=k.build()
springbody=springgroup.children[0]
springbody.shape_key_add(name='Free length')
stroke=springbody.shape_key_add(name='Contact compression')
for vert,xyz0 in zip(stroke.data,coilbody(.372)[0]):vert.co=xyz0
src('action')
