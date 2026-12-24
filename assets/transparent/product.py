"""Create the product described by Codex after inspecting the user's references.
All lengths in the input use the same unit, normally mm. No expressions or Python in product data.
"""
src('turning')
def make_product(cfg):
    def finite(x):
        x=float(x)
        if not math.isfinite(x):raise ValueError('Non-finite value in product')
        return x
    def weight(x):
        x=finite(x)
        if not 0<=x<=1:raise ValueError('Expected material weight in [0, 1]')
        return x
    def positive(x):
        x=finite(x)
        if x<=0:raise ValueError('Expected a positive dimension')
        return x
    def xyz(a):
        if len(a)!=3:raise ValueError('Expected [x, y, z]')
        return V(tuple(finite(v) for v in a))
    def angle(a):
        return Euler(tuple(v*D for v in xyz(a)),'XYZ').to_matrix()
    def ease01(t,a,b):
        k=max(0.,min(1.,(t-a)/(b-a)))
        return k*k*k*(10.+k*(-15.+6.*k))
    def blend(x,y,v):return (1.-v)*x+v*y
    span=positive(cfg['span_mm'])
    unit_mm=5.2/span
    sc.unit_settings.scale_length=.001/unit_mm
    sc.name=str(cfg['name'])
    groups=cfg['groups']
    if len(groups)<2:raise ValueError('Supply at least two distinct groups for assembly')
    if len({g['name'] for g in groups})!=len(groups):raise ValueError('Group names must be unique')
    if not any(xyz(g.get('separate',O)).length for g in groups):
        raise ValueError('No assembly displacement supplied')
    materials={'clear':pc,'satin_pc':edg,'black':pom,'rubber':matt,'steel':nick,
               'graphite':jet,'bright':chrome,'brass':gold,'copper':brz}
    for label,d in cfg.get('materials',{}).items():
        tint=d['color'].lstrip('#')
        if len(tint)!=6:raise ValueError('Expected six hex digits in color')
        rough=weight(d.get('roughness',.24))
        if d.get('transmission'):
            m=clear(label,tint,rough,0)
            m.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=positive(d.get('ior',1.55))
        else:
            finish=d.get('finish')
            grain=weight(d.get('grain',.04 if finish else 0.))
            m=mat(label,tint,weight(d.get('metallic',0)),rough,0 if finish else grain)
            if finish:
                if finish not in ('turned','brush_x','brush_y','brush_z'):
                    raise ValueError('Use turned or brush_x, brush_y, brush_z')
                machined_finish(m,rough,grain,weight(d.get('anisotropy',.27)),finish)
        materials[label]=m
    def add(k,item,origin):
        ma=materials[item['mat']]
        copies=int(item.get('repeat',1))
        if copies<1:raise ValueError('Expected a non-empty radial array')
        for j in range(copies):
            orb=rotz(tau*j/copies)
            offset=(orb@xyz(item.get('at',O))-origin)*unit_mm
            typ=item['shape']
            k.local(offset,orb@angle(item.get('rotate',O)))
            bevel=max(0.,finite(item.get('bevel',span*.002))*unit_mm)
            if typ=='box':
                size=xyz(item['size'])*unit_mm
                if min(size)<=0:raise ValueError('Box sizes must be positive')
                bevel=min(bevel,min(size)*.42)
                corner=min(min(size[:2])*.48,finite(item.get('corner',0))*unit_mm)
                if corner>0:rbox(k,O,size,corner,ma,min(bevel,corner*.7))
                else:k.box(O,size,ma,bevel)
            elif typ in ('disk','ring'):
                r=positive(item['radius'])*unit_mm
                inside=positive(item['inner'])*unit_mm if typ=='ring' else .0002
                if inside>=r:raise ValueError('Ring needs a positive wall thickness')
                k.ring(0,r,inside,positive(item['height'])*unit_mm,ma,bevel,n=144)
            elif typ=='torus':
                k.tor(0,positive(item['radius'])*unit_mm,positive(item['wire'])*unit_mm,ma,n=144)
            elif typ=='lathe':
                p=[(positive(r)*unit_mm,finite(z)*unit_mm) for r,z in item['profile']]
                if len(p)<3:raise ValueError('A closed revolved section needs three or more vertices')
                if sum(r*b-z*a for (r,z),(a,b) in zip(p,p[1:]+p[:1]))<0:p.reverse()
                k.lathe(p,ma,n=168)
            elif typ=='path':
                p=[xyz(v)*unit_mm for v in item['path']]
                if len(p)<2:raise ValueError('A path needs two endpoints')
                wire(k,p,positive(item['wire'])*unit_mm,ma,n=18,closed=bool(item.get('closed')))
            else:raise ValueError('Unsupported part shape '+str(typ))
        k.local()
    rig=[]
    for i,g in enumerate(groups):
        tag=f"{i+1:02d} / {g['name']}"
        collection(tag)
        pivot=xyz(g.get('pivot',O))
        k=kit(tag)
        if not g['parts']:raise ValueError('Empty assembly '+tag)
        for item in g['parts']:add(k,item,pivot)
        ob=k.build()
        lo,hi=map(finite,g.get('seat',[.06+.12*i/len(groups),.27+.13*i/len(groups)]))
        if not 0<=lo<hi<=.44:raise ValueError('Join times must lie between 0 and 0.44')
        rig.append((ob,pivot*unit_mm,xyz(g.get('separate',O))*unit_mm,lo,hi,
                    xyz(g.get('travel',O))*unit_mm,xyz(g.get('turn',O))*D))
    # Use actual assembly envelopes in the first and last compositions.
    def framing(opened):
        points=[V(corner)+p+(delta if opened else V(O)) for obj,p,delta,*_ in rig
                for child in obj.children for corner in child.bound_box]
        regions=[(min(q[j] for q in points),max(q[j] for q in points)) for j in range(3)]
        mid=V([(a+b)*.5 for a,b in regions])
        span0=max(2.49*(q-mid).length for q in points)
        return mid,span0
    bpy.context.view_layer.update()
    open_target,open_w=framing(True)
    home,home_w=framing(False)
    macro=xyz(cfg.get('focus_mm',home/unit_mm))*unit_mm
    macro_w=positive(cfg.get('macro_width_mm',span*.57))*unit_mm
    fo=finite(cfg.get('focus_adjust_mm',0))*unit_mm
    angles=cfg.get('angles',[[12,11],[-8,9],[23,28]])
    if len(angles)!=3 or any(len(p)!=2 for p in angles):
        raise ValueError('Use three [azimuth,elevation] pairs')
    a0,a1,a2=[V([finite(v) for v in p]) for p in angles]
    for f in range(0,NFR+2):
        t=(f-1)/(NFR-1)
        # All dependent components share a stroke and return to the same datum.
        work=ease01(t,.568,.66)-ease01(t,.68,.782)
        for obj,p,delta,t0,t1,travel,turn in rig:
            tr(obj,f,p+delta*(1-ease01(t,t0,t1))+travel*work,tuple(turn*work))
        approach=ease01(t,.09,.446)
        push=ease01(t,.437,.599)-ease01(t,.777,.963)
        width=blend(blend(open_w,home_w,approach),macro_w,push)
        aim=blend(blend(open_target,home,approach),macro,push)
        angles0=blend(blend(a0,a1,ease01(t,0,.59)),a2,ease01(t,.68,1))
        view(f,angles0[0],angles0[1],aim,width,98,fo*push,blend(2.25,3.6,push))
    for lbl,t in [('Layers',0),('Seat',.44),('Inspect',.595),('Drive',.67),('Return',.782),('Complete',.968)]:
        sc.timeline_markers.new(lbl,frame=1+round((NFR-1)*t))
    return [r[0] for r in rig],1+round(.48*(NFR-1))
audit_roots,rest=make_product(spec)
