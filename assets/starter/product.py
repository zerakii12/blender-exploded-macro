"""Replace this demonstration with your product. Centimetre units. Optical axis +Z."""
stage(43,46,-16,lens=78)
collection('10  /  Variable iris')
sleeve=group('01  /  Focusing sleeve')
front=group('02  /  Retaining collar')
core=group('03  /  Iris carrier')
wheel=group('04  /  Cam ring')
rear=group('05  /  Contact plate')
pin=group('06  /  Radial lock')

# Barrel with separate machined lands, ribbed grip, index and anti-flare steps.
k=Kit(sleeve)
k.ring(.752,2.522,1.991,1.207,black,.048,192)
k.ring(.662,2.578,2.485,.643,rubber,.033,192)
for j in range(144):
    k.local(m=rotz(tau*j/144))
    k.box((2.576,0,.667),(.061,.054,.588),dark,.017)
k.local()
for z in [.206,.296,1.049,1.329]:
    k.ring(z,2.546,2.444,.032,ti if z==1.049 else gun,.009,200)
for j in range(8):
    k.ring(.305+.134*j,2.022,1.902,.056,ink,.011,176)
for j in range(72):
    k.local(m=rotz(j*tau/72))
    k.box((2.521,0,1.191),(.015,.015,.111 if j%6==0 else .041),pearl,.002)
k.local()
k.build()

# Retainer, bevel and a local vermilion witness mark.
k=Kit(front)
for z,outer,inner,height,m in [(1.432,2.539,1.861,.148,gun),(1.502,2.521,2.468,.048,bright),
                               (1.5,2.454,1.882,.063,black),(1.48,1.908,1.834,.081,ti)]:
    k.ring(z,outer,inner,height,m,.013,224)
for rr in [1.961,2.002,2.043]:
    k.tor(1.531,rr,.006,ti,176)
for j in range(6):
    a=(j+.5)*tau/6
    k.ring(1.53,.127,.043,.018,ink,.005,44,posr(2.286,a))
    k.bolt(2.286,a,1.555,.947,steel)
k.ring(1.531,.102,.022,.014,bright,.005,64,(0,-2.257))
k.ring(1.54,.082,0,.012,amber,.005,56,(0,-2.257))
for j in [-3,-2,-1,1,2,3]:
    k.local(m=rotz(-pi/2+j*.081))
    k.box((2.246,0,1.534),(.176 if j%3==0 else .084,.022,.012),ti,.004)
k.local()
k.build()

# Nine curved leaves with pivot heads and a fine brushed lip.
leaf=mat("Iris / oxide","393e46",.86,.367)
k=Kit(core)
k.ring(.012,2.528,1.789,.259,ti,.028,200)
k.ring(.132,2.401,1.84,.032,gun,.006,176)
for i in range(9):
    a=i*tau/9
    k.local(m=rotz(a))
    # Curved boundary is shared with the neighbouring blade in plan view.
    def edge(u,offset):
        return posr(.685+1.181*u,.713*(1-u)**1.4+offset)[:2]
    c=[edge(j/26,0) for j in range(27)]+[edge(j/26,tau/9) for j in reversed(range(27))]
    k.prism((0,0,.038),c,.052,leaf,.011)
    line=[edge(j/26,.018) for j in range(27)]+[edge(j/26,.03) for j in reversed(range(27))]
    k.prism((0,0,.065),line,.003,ti)
    k.ring(.151,.127,.016,.032,ink,.004,48,(2.11,0))
    k.screw(2.11,0,.181,.978,brass,.7*i)
k.local()
k.build()

# Scalloped drive ring below the blades. The cutouts are open.
k=Kit(wheel)
k.ring(-.249,2.261,2.033,.213,gun,.021,192)
k.ring(-.251,1.613,1.512,.205,ti,.015,192)
for j in range(108):
    k.local(m=rotz(j*tau/108))
    k.prism((0,0,-.259),[(2.231,-.049),(2.382,-.031),(2.382,.031),(2.231,.049)],.147,brass,.009)
for j in range(9):
    k.local(m=rotz(j*tau/9))
    k.prism((0,0,-.239),[(1.526,-.106),(2.11,-.237),(2.11,-.035),(1.532,.096)],.132,ti,.019)
    k.screw(2.153,0,-.132,.725,bright,j*.44)
k.local()
k.tor(-.146,2.206,.018,brass,192)
k.build()

# Rear mounting bayonet with insulated contact track.
k=Kit(rear)
for z,o,i,h,m in [(-.67,2.535,1.557,.598,black),(-.451,2.55,2.429,.091,bright),
                   (-.991,2.447,1.523,.138,ti),(-1.042,2.427,2.378,.093,bright),
                   (-1.073,1.698,1.496,.127,gun)]:
    k.ring(z,o,i,h,m,.019,208)
k.local(m=rotx(pi))
k.arc(1.087,2.272,1.816,.078,.29,1.62,ink,.012,80)
for j in range(10):
    k.local(m=rotx(pi)@rotz(.411+.121*j))
    k.box((2.036,0,1.135),(.317,.15,.051),brass,.022)
k.local(m=rotx(pi))
for j in range(3):
    a=tau*j/3
    k.arc(1.155,2.388,2.218,.088,a-.339,a+.279,bright,.015,38)
    k.bolt(1.982,a+.081,1.086,.914,gun)
k.local((0,0,-.702),roty(pi/2))
k.ring(2.527,.251,.098,.089,gun,.012,72)
k.ring(2.571,.183,.0,.027,ink,.004,72)
k.build()

k=Kit(pin)
k.local((0,0,-.702),roty(pi/2))
k.ring(2.418,.083,0,.446,steel,.008,54)
for j in range(8):
    k.tor(2.24+.029*j,.08,.007,bright,41)
k.ring(2.694,.209,.0,.161,bright,.026,94)
k.ring(2.777,.157,.0,.029,ink,.011,90)
k.ring(2.792,.099,.0,.011,amber,.006,74)
k.build()

# Travel relative to assembly. Stagger the inward path by mechanical dependency.
split(front,(0,0,5.16),(31,44),(172,182),(0,0,12))
split(sleeve,(0,0,2.48),(34,46),(170,180))
split(core,(0,0,0),(36,46),(170,179))
split(wheel,(0,0,-2.37),(35,46),(169,178),(0,0,-14))
split(rear,(0,0,-5.095),(34,47),(170,180))
split(pin,(1.979,0,0),(27,38),(173,182))
# This radial fastener follows its host in Z once the shaft has cleared the bore.
def carry(t):
    keys(pin,t,(pin.location.x,0,rear.location.z))
    clear = ramp(88,102,t)*(1-ramp(115,130,t))
    keys(sleeve,t,sleeve.location+V((-.47*clear,0,1.43*clear)))

def product_lighting():
    finish(leaf,'414750',.84,.364,'brush',.47)
    moving_card('Bayonet return',(3,-6,-10),(0,0,-6),5,8,12,[(133,0),(144,503),(152,364),(162,0)],ivory)
    moving_card('Lock edge',(8,-3,-4),(4,0,-5.8),1.4,4,0,[(152,0),(161,148),(169,218),(178,0)])

# Six optical fields: width, azimuth, elevation, roll, focal length, f-stop.
plan([
    View('Hero',(0,1),(13.67,40,54,-14,79,1.7),ORIGIN,drift=(-.7,12,6,4,0,0)),
    View('Hover',(32,46),(20.48,69,16,-76,60,2.4),(0,0,.193)),
    View('01 Index',(52,64),(4.73,20,51,-8,75,.42),anchor(front,(.24,-1.862,1.47)),
         anchor(front,(0,-2.257,1.544)),(-.963,12,7,3,0,0)),
    View('02 Iris',(90,102),(5.247,87,37,-31,62,.44),(.114,-.074,.065),(.622,0,.071),(-.483,14,6,-4,0,0)),
    View('03 Drive',(113,123),(3.892,18,19,-14,67,.34),anchor(wheel,(.58,-1.928,-.228)),
         anchor(wheel,(.517,-2.17,-.232)),(-.371,14,9,4,0,0)),
    View('04 Contacts',(134,143),(5.11,46,-54,-26,62,.494),anchor(rear,(.967,-1.468,-1.137)),
         anchor(rear,(1.247,-1.605,-1.15)),(-.728,9,-9,8,0,0)),
    View('05 Lock',(152,161),(4.233,35,21,6,67,.359),anchor(rear,(3.57,0,-.715)),
         anchor(pin,(2.677,-.191,-.702)),(-.582,-12,-6,-5,0,0)),
    View('Return',(168,181),(13.24,36,63,-9,82,1.7),ORIGIN,drift=(.408,-4,4,2,0,0))
],carry,widen=[(134,138,143,4.38),(168,174,182,7.4)])
