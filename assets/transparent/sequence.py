"""Normalised phase timing for independent parts and camera animation. No Blender dependency."""
import math


def ease(t, start, end):
    u = min(1., max(0., (t - start) / (end - start)))
    return u**3 * (10. - 15.*u + 6.*u*u)


def mix(a, b, amount):
    return (1. - amount)*a + amount*b


def dimensions(fmt, aspect, width, preview):
    width = width if width is not None else fmt["preview"] if preview else fmt["widths"][1]
    a, b = map(int, aspect.split(":"))
    height, rem = divmod(width*b, a)
    if rem or min(width, height) < 64 or (width | height) % 2:
        raise ValueError("Choose an exact aspect with even pixel dimensions of at least 64.")
    return width, height


def separation(action, t, seat=(0., 0.44)):
    # Existing seat windows use the first .44 of the original assembly.
    if action.get("fixed"):
        return 0.
    lo, hi = (v/.44 for v in seat)
    start, end = action["seat"]
    out = 1.
    if "open" in action:
        # Late parts seat last, so they must come off first.
        a, b = action["open"]
        out = ease(t, mix(a,b,1.-hi), mix(a,b,1.-lo))
    return out*(1.-ease(t, mix(start,end,lo), mix(start,end,hi)))


def stroke(action, t):
    if "work" not in action:
        return 0.
    a,b,c,d = action["work"]
    return ease(t,a,b) - ease(t,c,d)


def inspect_time(action, t):
    left, right = action["inspect"]
    return max(0., min(1., (t-left)/(right-left)))


def stop_center(action, camera, count, index):
    k = camera["transition"]
    return mix(*action["inspect"], (index+(1.+k)*.5)/(count+k))


def camera_pose(camera, u, wide, close, stops):
    """Returns target, width, azimuth, elevation, roll, focus offset and f-stop."""
    def tween(a,b,v):
        return tuple(mix(x,y,v) for x,y in zip(a,b))
    if camera["path"] == "push":
        k = ease(u,0.,camera["approach"]) - ease(u,camera["return"],1.)
        pt,w,az,el,roll,fo,ap = close
        drift = ease(u,camera["approach"],camera["return"])
        close = pt,w*(1.-.06*drift),az+camera.get("drift",0.)*drift,el,roll,fo,ap
        return tween(wide,close,k)
    if camera["path"] != "stops" or len(stops)<2:
        raise ValueError("A multi-angle move needs at least two verified views.")
    k = camera["transition"]
    phase = u*(len(stops)+k)
    i = min(len(stops), math.floor(phase))
    def pose(j):
        if j<0 or j>=len(stops):
            return wide
        target,w,az,el,roll,fo,ap = stops[j]
        drift=ease(phase,j+k,j+1)
        return target,w*(1.-.04*drift),az+camera["drift"]*(drift-.5),el,roll,fo,ap
    a, b = pose(i-1), pose(i)
    v = ease(phase,i,i+k)
    # Across the ±180 seam take the short arc. Pull back just enough to follow the next part.
    target,w,az,el,roll,fo,ap = tween(a,b,v)
    az = a[2] + v*((b[2]-a[2]+180.)%360.-180.)
    if 0<i<len(stops):
        w += (b[0]-a[0]).length*.6*(4.*v*(1.-v))**2
    return target,w,az,el,roll,fo,ap
