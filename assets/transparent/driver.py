# A small electrodynamic loudspeaker. 1 unit = 10 mm. Custom ID and cut-away frame.
# Character of the materials: cold-drawn pole plates / smoked moulded basket / lacquered Cu.
sc.name="02    /    PULSE    •    52 mm"
sc.unit_settings.scale_length=.01
cd.dof.aperture_blades=11
sc.cycles.max_bounces=17;sc.cycles.transmission_bounces=14
sc.render.motion_blur_shutter=.317
sc.render.image_settings.color_depth='16'
sc.render.dither_intensity=0.
sc.cycles.adaptive_min_samples=min(spp,15)
sc.cycles.adaptive_threshold=.022
def texture(m,scale,amount,dist):
 nt=m.node_tree;l=nt.links.new;n=nt.nodes.new;b=nt.nodes['Principled BSDF']
 v=n('ShaderNodeTexCoord');matrix=n('ShaderNodeVectorMath');matrix.operation='MULTIPLY';matrix.inputs[1].default_value=(1,1,1)
 l(v.outputs['Object'],matrix.inputs[0])
 no=n('ShaderNodeTexNoise');no.inputs['Scale'].default_value=scale;no.inputs['Detail'].default_value=1.42;no.inputs['Roughness'].default_value=.55
 l(matrix.outputs[0],no.inputs['Vector']);bump=n('ShaderNodeBump');bump.inputs[0].default_value=amount;bump.inputs[1].default_value=dist
 l(no.outputs[0],bump.inputs['Height']);l(bump.outputs[0],b.inputs['Normal'])
 return m
soft=texture(mat('Elastomer  •  half roll','080809',.066,.44,.03),94,.107,.0024)
graphite=texture(mat('Pulp & carbon • black diaphragm','101014',.306,.313,.065,.021),146,.23,.0047)
silk=texture(mat('Dome  •  pressed silk','0f1011',.213,.322,.044,.029),163,.23,.0045)
label=mat('Lamp black','050608',.071,.395)
velvet=mat('Moulded nylon','101114',.36,.238,.045)
blackox=texture(mat('Black magnet assembly','080809',.68,.42,.038),90,.12,.002)
polemat=mat('Cut and turned','bdbebf',.991,.158,.018)
resin=mat('Winding varnish','e59b68',.944,.162,.021,.185)
paper=mat('Coil former • polyimide','381d12',.63,.267,.019)
cuw=mat('Tinsel wire','d79b5f',.88,.284,.061)
damper=texture(mat('Corrugated suspension','443930',.14,.486,.06),162,.174,.005)
flash=mat('Brushed silver','e1dedc',.928,.169,.04)
smoke=clear('Clear polycarbonate • light smoke','eceff0',.055,.221)
src('turning')
machined_finish(polemat,.18,.067,.34)
machined_finish(nick,.122,.039,.19)
machined_finish(jet,.215,.052,.27)
# The back iron and the annular magnet stay fixed during diaphragm excursion.
collection('01    /    Pole piece and cup')
k=kit('01.1   |   Return path')
k.lathe([(.259,.008),(1.238,.008),(1.293,.022),(1.373,.064),(1.399,.091),(1.399,.166),(1.387,.191),(.289,.191),(.271,.188),(.257,.171)],polemat,172)
k.ring(.633,.863,.245,.976,polemat,.037,168)
k.ring(1.128,.858,.282,.077,nick,.018)
k.tor(1.158,.812,.009,chrome);k.tor(1.164,.306,.01,jet)
k.ring(.042,.246,.002,.028,ink,.006)
k.ring(.006,1.144,.425,.014,cover,.006)
k.ring(.013,1.247,1.204,.042,flash,.008)
for j in range(6):
 a=(j+.25)*tau/6
 k.local(posr(.829,a,.006),rotx(pi));k.screw(0,0,.02,.63,jet)
plate=k.build()
k=kit('01.2   |   Ring magnet')
k.ring(.493,1.399,1.062,.606,blackox,.048,152)
k.ring(.24,1.403,1.088,.052,cover,.012)
k.ring(.747,1.406,1.104,.035,jet,.007)
k.ring(.685,1.402,1.285,.064,pom,.009)
k.ring(.272,1.402,1.197,.012,steel,.002)
k.ring(.699,1.405,1.194,.014,cover,.003)
# Short moulded indexing grooves and seam
for j in range(3):
 a=j*tau/3+.227
 for q0 in range(-2,3):
  t0=a+.042*q0
  k.box(posr(1.401,t0,.458),(.012,.023,.239 if q0==0 else .136),jet,.005,rotz(t0))
magnet=k.build()
k=kit('01.3   |   Top plate / flux gap')
k.ring(.918,1.459,1.018,.252,polemat,.029,176)
k.ring(.856,1.462,1.244,.036,chrome,.006)
k.ring(.905,1.465,1.39,.012,jet,.002)
k.ring(1.023,1.464,1.302,.045,jet,.007)
k.ring(1.045,1.072,1.022,.028,nick,.006)
k.tor(1.03,1.212,.016,nick)
for j in range(6):
 t0=tau*j/6+pi/6
 k.bolt(1.334,t0,1.055,.6,steel)
topPlate=k.build()
# The basket has real open windows. Its mounting flange has four bored metal inserts.
collection('02    /    Optical frame')
src('carrier')
k=kit('02.2   |   Four bezel fasteners')
for x,y in corners(2.038,2.038):
 k.ring(2.729,.101,0,.316,polemat,.013,60,(x,y))
 k.ring(2.869,.251,.115,.049,jet,.01,70,(x,y))
 k.ring(2.903,.197,.087,.068,nick,.014,70,(x,y))
 k.screw(x,y,2.956,1.767,cover,atan2(y,x)+.22)
fast=k.build()
# Terminal block and gold-plated solder tags on the back-left stay.
k=kit('02.3   |   Electrical contacts')
k.local(O,rotz(-2*pi/3))
rbox(k,(1.958,0,1.75),(.282,.807,.413),.072,pom,.025)
rbox(k,(2.106,0,1.783),(.065,.701,.283),.017,jet,.011)
for sig in [-1,1]:
 y0=sig*.207
 k.ring(1.82,.103,.047,.184,gold,.016,56,(2.13,y0),roty(pi/2))
 k.ring(1.82,.051,0,.047,ink,.005,40,(2.164,y0),roty(pi/2))
 k.box((2.165,y0,1.668),(.028,.151,.263),gold,.006)
 k.box((2.307,y0,1.535),(.314,.148,.027),gold,.006)
 k.box((2.439,y0,1.495),(.097,.148,.102),gold,.007)
 disk(k,(2.329,y0,1.55),.042,.009,ink,.003)
k.box((2.153,.032,1.758),(.024,.036,.099),cinnabar,.005)
k.local()
terminal=k.build()


collection('03    /    Moving coil')
k=kit('03.1   |   19 mm winding and former')
k.ring(1.152,.948,.922,1.358,paper,.006,176)
k.ring(.922,.949,.938,.868,paper,.004,176)
k.ring(.504,.957,.926,.028,gold,.004,160)
k.ring(1.808,.984,.925,.051,pom,.008)
k.ring(1.393,.959,.942,.056,paper,.006)
k.ring(1.457,.953,.933,.019,brz,.002,160)
k.ring(1.592,.99,.943,.081,jet,.009)
k.ring(1.68,.963,.932,.035,cu,.004,148)
# Real continuous winding with tight lacquered turns
turns=41
wire(k,[posr(.96,2*pi*i/144,.503+.897*i/(144*turns)) for i in range(144*turns+1)],.01071,resin,12)
for i in range(28):
 a=i*2*pi/28
 k.box(posr(.95,a,1.736),(.006,.113,.069),jet,.002,rotz(a))
for phi in [-2*pi/3-.119,-2*pi/3+.119]:
 wire(k,[posr(.967,phi,z)for z in (1.367,1.418,1.516,1.661,1.75)],.0093,cuw,8)
coil=k.build()
# The surround, corrugated spider and lead wires flex independently.
src('flex')
k=kit('03.2   |   Spider / inner suspension')
p=[(.966,1.592),(1.001,1.592)]
for j in range(121):
 u=j/120
 p.append((1.019+.587*u,1.591+.0425*sin(3.75*tau*u)*ease(0,.076,u)*(1-ease(.919,1,u))))
p.append((1.72,1.591))
k.lathe([(r,z-.014)for r,z in p]+list(reversed(p)),damper,132)
k.ring(1.594,1.04,.964,.042,label,.006)
k.tor(1.596,1.034,.012,jet,150)
k.ring(1.597,1.694,1.604,.029,jet,.004)
spider=k.build()
spKeys=flexGeometry(spider,'damping')
k=kit('03.3   |   Tinsel leads')
for sg in (-1,1):
 for j in range(3):
  path=[]
  for ii in range(85):
   u=ii/84
   p0=V((.955+.938*u,sg*(.119+.099*u+.06*sin(pi*u)),1.762+.043*u+.162*sin(u*pi)))
   ph=j*tau/3+u*tau*17
   path.append(rotz(-2*pi/3)@(p0+V((0,.0095*cos(ph),.0095*sin(ph)))))
  wire(k,path,.00895,cuw if j else nick,7)
leads=k.build()
leadKeys=flexGeometry(leads,'leads')
def fibre(m,den,contrast):
 nt=m.node_tree;l=nt.links.new;n=nt.nodes.new
 b0=nt.nodes['Principled BSDF']
 uv=n('ShaderNodeTexCoord');rot=n('ShaderNodeVectorRotate');rot.rotation_type='Z_AXIS';rot.inputs['Angle'].default_value=.65
 l(uv.outputs['Object'],rot.inputs['Vector'])
 a=n('ShaderNodeTexWave');a.bands_direction='X';a.inputs['Scale'].default_value=den
 m2=n('ShaderNodeTexWave');m2.bands_direction='Y';m2.inputs['Scale'].default_value=den
 l(rot.outputs[0],a.inputs[0]);l(rot.outputs[0],m2.inputs[0])
 prod=n('ShaderNodeMath');prod.operation='MULTIPLY';l(a.outputs[0],prod.inputs[0]);l(m2.outputs[0],prod.inputs[1])
 mix=n('ShaderNodeMixRGB');mix.inputs[1].default_value=col('111214');mix.inputs[2].default_value=col(contrast)
 l(prod.outputs[0],mix.inputs[0]);l(mix.outputs[0],b0.inputs['Base Color'])
 axial=n('ShaderNodeBump');axial.inputs[0].default_value=.19;axial.inputs[1].default_value=.00276
 l(prod.outputs[0],axial.inputs['Height']);l(b0.inputs['Normal'].links[0].from_socket,axial.inputs['Normal']);l(axial.outputs[0],b0.inputs['Normal'])
fibre(silk,12.17,'414347');fibre(graphite,16.0,'303034')
collection('04    /    Carbon diaphragm')
k=kit('04.1   |   Cone')
prof=[(.924,1.794),(.992,1.794)]
for j in range(67):
 u=j/66
 prof.append((1+.758*u,1.795+.952*(u+.179*u*(1-u))))
k.lathe(prof+[(r,z+.042)for r,z in prof[::-1]],graphite,196)
k.tor(1.819,.988,.027,label,172)
k.tor(2.775,1.744,.029,pom,184)
k.tor(2.77,1.761,.022,graphite,184)
k.ring(1.808,.997,.95,.08,jet,.007,136)
# Black silk dust cover. Its shadow line and annular crease define the joint.
# Close the diaphragm at a single vertex to keep its silk highlight uninterrupted.
def dome(k):
 n=212;count=78
 vv=[(0,0,2.268)];ff=[]
 for j in range(1,count+1):
  a=j/count
  r=.976*a;z=2.268-.398*(1.-sqrt(1.-.98*a*a))/.86
  for i in range(n):vv.append(posr(r,i*tau/n,z))
  for i in range(n):
   p=1+(j-1)*n+i;q=1+(j-1)*n+(i+1)%n
   ff.append((0,p,q) if j==1 else (p-n,p,q,q-n))
 N=len(vv)
 vv+=[(x,y,z-.031)for x,y,z in vv]
 ff+=[tuple(r+N for r in f[::-1])for f in ff]
 for i in range(n):
  p=N-n+i;q=N-n+(i+1)%n;ff.append((p,p+N,q+N,q))
 k.add(vv,ff,silk,0,True)
dome(k)
k.tor(1.896,.98,.034,cover,160)
k.tor(1.848,.98,.038,silk,160)
k.tor(1.908,.989,.014,jet,160)
k.tor(1.89,1.021,.007,steel,188)
for j in range(3):
 k.tor(2.675+j*.022,1.641+j*.02,.011,velvet,178)
cone=k.build()
k=kit('04.2   |   Rubber suspension')
profile=[(1.707,2.76),(1.721,2.746),(1.773,2.743)]
for j in range(61):
 u=j/60
 profile.append((1.779+.52*(1-cos(pi*u))*.5,2.755+.277*sin(pi*u)))
profile.extend([(2.323,2.758),(2.375,2.803),(2.39,2.857)])
k.lathe(profile+[(r,z+.039)for r,z in profile[::-1]],soft,196)
k.tor(2.782,1.741,.022,soft,172)
k.tor(2.802,1.785,.016,cover,166)
edge=k.build()
edgeKeys=flexGeometry(edge,'edge')
k=kit('04.3   |   Retaining bezel')
k.ring(2.849,2.481,2.312,.1,pom,.016,188)
k.ring(2.878,2.46,2.365,.086,cover,.017,188)
k.ring(2.907,2.35,2.306,.049,jet,.008,188)
k.ring(2.904,2.465,2.43,.023,steel,.005,190)
k.ring(2.92,2.403,2.356,.02,jet,.004,188)
k.tor(2.908,2.318,.012,soft,172)
for j in range(96):
 phi=j*tau/96
 k.box(posr(2.405,phi,2.921),(.045,.017,.008),label,.003,rotz(phi))
# Index in copper with no lettering
k.arc(2.922,2.431,2.354,.012,-pi/2-.066,-pi/2+.066,gold,.003,16)
rim=k.build()
src('motion')
