"""Relit Lisbon for screen 03: python3 screens/s03_city_render.py name "fill=1.6,pool=2.6"   -> out/s03/<name>.png + .pkl (camera, lights)"""
import sys, time, pickle; sys.path.insert(0, "/home/user/v2")
import skia
from scenes import city2
O = "/home/user/v2/out/s03/"
DEFAULT = dict(anchor_y=.535, pool=2.9, fill=1.6, reach_m=200., focus_gain=4.2, spp=4)


def main(name="city", kw=""):
    a = dict(DEFAULT); a.update(eval("dict(" + kw + ")")); minw = a.pop("minw", .24)
    L = [dict(l, weight=max(l["weight"], minw)) for l in city2.PLACES]      # the small places get a real pool too, so they read as places, not specks
    t = time.time(); q = a.pop("q", 2)
    s = city2.render_city2(1206 * q, 2622 * q, lights=L, **a)                    # rendered at 2x and averaged down: clean roof edges against the lit streets
    s.image.resize(1206, 2622, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kNearest)).save(O + name + ".png")
    for l in s.meta["lights"]:
        for k in ("px", "py", "r_px"): l[k] /= q
    pickle.dump(dict(cam=s.cam, W=1206, H=2622, lights=s.meta["lights"], args=a), open(O + name + ".pkl", "wb"))
    print(round(time.time() - t, 1), "s"); [print(l["name"], round(l["px"]), round(l["py"]), l["colour"], "OCC" if l["occluded"] else "") for l in s.meta["lights"] if l["in_frame"]]


if __name__ == "__main__": main(*sys.argv[1:])
