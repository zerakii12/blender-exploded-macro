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
    fixed=action_def.get('fixed',False)
    groups=cfg.get('groups') or [{'name':'Body','parts':cfg.get('parts',[])}]
    if not fixed and len(groups)<2:raise ValueError('Supply at least two distinct groups for assembly')
    if len({g['name'] for g in groups})!=len(groups):raise ValueError('Group names must be unique')
    if not fixed and not any(xyz(g.get('separate',O)).length for g in groups):
        raise ValueError('No assembly displacement supplied')
    materials={'clear':pc,'satin_pc':edg,'black':pom,'rubber':matt,'steel':nick,
               'graphite':jet,'bright':chrome,'brass':gold,'copper':brz}
    for role,kind in catalog['looks'][look_id]['roles'].items():
        materials[role]=materials[kind] if kind in materials else finishes.material(role,look_id)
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
        # Fit a conservative cylinder around the assembled or exploded pose.
        radius=max(math.hypot(*(q-mid)[:2]) for q in points)
        vertical=(regions[2][1]-regions[2][0])*.5
        span0=2.22*max(radius,aspect*math.hypot(radius,vertical))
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
    def marker(t):return 1+round((NFR-1)*t)
    if static:
        az,el=cfg.get('hero_angles',[24,29])
        for obj,p,*_ in rig:obj.location=p
        view(1,finite(az),finite(el),home,home_w*positive(cfg.get('hero_scale',1)),98,0,3.4)
        cam.animation_data_clear()
        cd.animation_data_clear()
        return [r[0] for r in rig],1

    home_w*=positive(cfg.get('wide_scale',1))
    anchors=[]
    lookup={g['name']:(ob,p) for g,(ob,p,*_) in zip(groups,rig)}
    tracking=camera_def['path']=='push' and cfg.get('focus_group')
    if tracking:
        subject,origin=lookup[tracking]
        focus_local=macro-origin
    if camera_def['path']=='stops':
        for shot in cfg.get('views',[]):
            obj,p=lookup[shot['group']]
            local=xyz(shot['at'])*unit_mm-p
            az,el=map(finite,shot['angles'])
            anchors.append((obj,local,positive(shot['width'])*unit_mm,az,el,
                            finite(shot.get('roll',0)),finite(shot.get('focus_offset',0))*unit_mm,
                            positive(shot.get('aperture',2.85))))
        if len(anchors)<2:raise ValueError('Provide at least two product-specific views for hover')
        for i,v in enumerate(cfg['views']):
            when=seq.stop_center(action_def,camera_def,len(anchors),i)
            sc.timeline_markers.new(f"{i+1:02} / {v['group']}",frame=marker(when))
    for f in range(0,NFR+2):
        t=(f-1)/(NFR-1)
        work=seq.stroke(action_def,t)
        for obj,p,delta,t0,t1,travel,turn in rig:
            amount=seq.separation(action_def,t,(t0,t1))
            if fixed:
                obj.location=p
            else:
                tr(obj,f,p+delta*amount+travel*work,tuple(turn*work))
        # Keep the camera on a moving part, in the part's local coordinates.
        u=seq.inspect_time(action_def,t)
        opened=seq.separation(action_def,t)
        w=blend(home_w,open_w,opened)
        aim=blend(home,open_target,opened)
        ab=blend(a0,a2,ease01(t,0,1))
        wide=(aim,w,ab[0],ab[1],0.,0.,2.9)
        if camera_def['path']=='orbit':
            az=ab[0]+camera_def['sweep']*(ease01(t,0,1)-.5)
            pose=aim,w,az,ab[1],0.,0.,3.3
        else:
            focus=subject.location+subject.rotation_euler.to_matrix()@focus_local if tracking else macro
            close=(focus,macro_w,a1[0],a1[1],0.,fo,3.6)
            stops=[(ob.location+ob.rotation_euler.to_matrix()@local,*lens)
                   for ob,local,*lens in anchors]
            pose=seq.camera_pose(camera_def,u,wide,close,stops)
        pt,width,az,el,roll,offset,aperture=pose
        view(f,az,el,pt,width,98,offset,aperture,roll)
    for i,t in enumerate(action_def['review']):
        sc.timeline_markers.new(f"Preview {i+1}",frame=marker(t))
    rest=2 if fixed or 'open' in action_def else marker(.48)
    return [r[0] for r in rig],rest
audit_roots,rest=make_product(spec)
