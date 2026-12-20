"""World-space blocking for rigid root empties. Angles in degrees, time in frames."""
from typing import NamedTuple
from math import isfinite

parts = []
focusmark = {}
ORIGIN = (0, 0, 0)

def split(obj, travel, start=(34,46), end=(169,181), turn=ORIGIN):
    """Animate a root from its assembled pose. Children keep their local transforms."""
    if obj.parent or obj.rotation_mode != 'XYZ' or obj.constraints or obj.animation_data:
        raise ValueError(f"{obj.name}: use a fresh XYZ root empty, with the mesh as child")
    if not (1 < start[0] < start[1] <= end[0] < end[1] <= NFR):
        raise ValueError("Order split and return windows inside the take")
    if any(row[0] == obj for row in parts):
        raise ValueError(f"{obj.name} already has a path")
    obj["check_home"] = True
    parts.append((obj, obj.location.copy(), V(obj.rotation_euler), V(travel),
                  V(tuple(map(radians, turn))), start, end))
    return obj

def anchor(obj, point=ORIGIN):
    """World point on one of the split roots, evaluated after its pose is set."""
    if obj.parent:
        raise ValueError("Anchor a root, not its nested child")
    def resolve():
        v = V(tuple(x*y for x,y in zip(point,obj.scale)))
        return obj.location + obj.rotation_euler.to_matrix() @ v
    return resolve

class View(NamedTuple):
    title: str
    transition: tuple
    optics: tuple   # frame width, azimuth, elevation, roll, lens mm, f-stop
    aim: object
    focus: object = None
    drift: tuple = (0, 0, 0, 0, 0, 0)
    pan: tuple = ORIGIN

def point_at(x):
    return V(x() if callable(x) else x)

def plan(views, tweak=None, widen=()):
    """Blend view targets separately from focus. A fast transition settles into a slow drift."""
    if not views or views[0].transition != (0,1):
        raise ValueError("First view transition must be (0,1)")
    last = -1
    for v in views:
        a,b = v.transition
        if not (last <= a < b <= NFR and len(v.optics)==len(v.drift)==6):
            raise ValueError(f"Invalid window or optics: {v.title}")
        last = b
        sc.timeline_markers.new(v.title, frame=b)

    for t in range(-1,NFR+4):
        for ob,home,rot,step,spin,start,end in parts:
            u = ramp(*start,t)*(1.0-ramp(*end,t))
            keys(ob,t,home+step*u,rot+spin*u)
        if tweak:
            tweak(t)
        for j,v in enumerate(views):
            first,arrive = v.transition
            if j and t<=first:
                break
            leave = views[j+1].transition[0] if j+1<len(views) else NFR
            glide = ease(arrive-2,leave+2,t)
            values = [a+b*glide for a,b in zip(v.optics,v.drift)]
            pt = point_at(v.aim)+V(v.pan)*glide
            lock = point_at(v.focus) if v.focus is not None else pt
            if j:
                u = ramp(first,arrive,t)
                values = [mix(x,y,u) for x,y in zip(prev,values)]
                pt = aim.lerp(pt,u)
                lock = focal.lerp(lock,u)
            prev,aim,focal = values,pt,lock
        width,az,el,roll,lens,stop = prev
        for start,peak,finish,amount in widen:
            width += amount*ramp(start,peak,t)*(1-ramp(peak,finish,t))
        if not all(map(isfinite, prev)) or width<=0 or lens<31 or stop<=0:
            raise ValueError(f"Check lens, width and stop at {t}")
        cam.data.lens = lens
        cam.data.keyframe_insert(data_path="lens",frame=t)
        camera(t,width,az,el,roll,aim)
        eye = camera_points[t]
        # Distance measured along the optical axis, even when the subject is off-center.
        axis = (aim-eye).normalized()
        depth = (focal-eye).dot(axis)
        if depth <= cam.data.clip_start:
            raise ValueError(f"Focus behind the front clip at frame {t}")
        focusmark[t]=(eye+axis*depth,stop)
