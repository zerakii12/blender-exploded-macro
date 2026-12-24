# Injection moulding. Closed manifold outer flange with tapped clearances, radiused webs.
from mathutils.geometry import tessellate_polygon
def flange(k):
 R=2.566;w=.441;c=2.038*sqrt(2);beta=.311
 out=[];holes=[]
 def bez(p,q,r,s,m=12):
  return [p*(1-i/m)**3+q*(3*i/m*(1-i/m)**2)+r*(3*(i/m)**2*(1-i/m))+s*(i/m)**3 for i in range(m+1)]
 launch=V(posr(R,-beta));end=V((c,-w,0))
 entry=bez(launch,launch+V(posr(.233,pi/2-beta)),end-V((.194,0,0)),end,13)
 curve=entry+[V(posr(w,-pi/2+pi*i/50))+V((c,0,0)) for i in range(1,50)]+[V((v.x,-v.y,0))for v in entry[::-1]]
 curve+=[V(posr(R,beta+i/53*(pi/2-beta*2)))for i in range(1,53)]
 for a0 in range(4):
  az=pi/4+a0*pi/2
  out.extend([rotz(az)@v for v in curve])
  holes.append([V(posr(c,az))+V(posr(.1878,-tau*j/64))for j in range(64)])
 loops=[out,[V(posr(2.283,-tau*j/248))for j in range(248)]]+holes
 # Bevel the walls with explicit contours. Keep the large optically flat faces planar.
 sizes=[len(x)for x in loops];N=sum(sizes)
 pairs=[];norms=[]
 for loop in loops:
  offs=len(pairs)
  for j,p in enumerate(loop):
   pairs.append((offs+j,offs+(j+1)%len(loop)))
   n0=((p-loop[j-1]).normalized()+(loop[(j+1)%len(loop)]-p).normalized()).normalized()
   norms.append(V((-n0.y,n0.x,0)))
 coords=sum(loops,[])
 def offset(d,z):
  return [pt+V((0,0,z))+norms[j]*d for j,pt in enumerate(coords)]
 bb=.021
 section=[(.024,2.57),(.018,2.571),(.002,2.588),(0.,2.595),(0.,2.791),(.003,2.800),(.018,2.816),(.024,2.818)]
 verts=sum([offset(d,z0)for d,z0 in section],[])
 edges=[];cap=offset(.024,0)
 for n0 in sizes:edges.append(cap[:n0]);cap=cap[n0:]
 tri=tessellate_polygon(edges)
 faces=[]
 for ids in tri:
  i,j,m=ids
  if (verts[j]-verts[i]).cross(verts[m]-verts[i]).z<0:j,m=m,j
  faces.extend([(i,m,j),tuple(t+N*(len(section)-1)for t in (i,j,m))])
 for ix in range(len(section)-1):
  for u,v0 in pairs:
   a=ix*N+u;q=ix*N+v0
   faces.append((a,q,q+N,a+N))
 print('ONE PIECE: aperture and screw pockets',N,len(tri),'triangles expected',N+8,flush=True)
 assert len(tri)==N+8
 k.add(verts,faces,pc)
k=kit('02.1   |   Transparent carrier')
# One profile per ring, no nested volumes.
k.lathe([(1.297,1.046),(1.509,1.046),(1.559,1.051),(1.584,1.075),(1.588,1.121),(1.566,1.15),(1.339,1.15),(1.297,1.129)],pc,204,smooth=False)
k.lathe([(1.596,1.495),(1.794,1.495),(1.848,1.516),(1.851,1.534),(1.851,1.591),(1.83,1.615),(1.761,1.615),(1.751,1.607),(1.599,1.605),(1.584,1.593),(1.584,1.517)],pc,216,smooth=False)
k.ring(1.569,1.609,1.568,.021,cover,.004)
# A flat centre, a 45 degree draft on either side, and two long integral catch lights.
def pillar(phi,levels):
 k.local(O,rotz(phi));vv=[]
 for z0,w,xc,t in levels:
  a=t*.5;b=w;cut=min(.046,t*.26)
  cross=[(-a,-b+cut),(-a+cut,-b),(a-cut,-b),(a,-b+cut),(a,b-cut),(a-cut,b),(-a+cut,b),(-a,b-cut)]
  vv.extend([(xc+x,y,z0) for x,y in cross])
 n=8
 ff=[tuple(range(n-1,-1,-1)),tuple(range(len(vv)-n,len(vv)))]
 for i in range(len(levels)-1):
  for j in range(n):
   a=i*n+j;b0=i*n+(j+1)%n
   ff.append((a,b0,b0+n,a+n))
 k.add(vv,ff,pc,.006)
 k.local()
for j in range(6):
 ph=j*tau/6
 pillar(ph,[(1.15,.253,1.473,.172),(1.187,.223,1.516,.168),(1.445,.183,1.691,.154),(1.495,.198,1.717,.168)])
 pillar(ph,[(1.615,.184,1.755,.152),(1.685,.181,1.798,.146),(2.402,.23,2.261,.156),(2.514,.286,2.334,.184),(2.57,.349,2.376,.186)])
 k.local(O,rotz(ph))
 k.ring(1.564,.113,.039,.038,edg,.008,56,(1.855,0),roty(pi/2))
 k.ring(1.564,.078,.034,.037,nick,.006,64,(1.874,0),roty(pi/2))
 k.ring(1.564,.043,0,.028,ink,.004,36,(1.875,0),roty(pi/2))
 k.local()
flange(k)
for x,y in corners(2.038,2.038):
 k.local((x,y,0),rotz(atan2(y,x)))
 k.ring(2.828,.345,.19,.018,acrylic,.003,84)
 k.ring(2.708,.187,.114,.278,steel,.009,80)
 k.ring(2.562,.209,.115,.035,jet,.006,64)
 k.ring(2.552,.178,.127,.039,nick,.005,64)
 k.local()
basket=k.build()
