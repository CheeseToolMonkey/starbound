"""Opens every shop of the ship in the running client with the real key: stand in front, pointer on the counter (or on the clerk), E, look whether the trade window is there, Esc.
usage: SBI=3 python3 shoptest.py <world key> [shop id ...] [--clerk] [--keep]     needs the test bridge (tools/sb.py) and a finished build
A trade window is recognised by the picture: the shop's window covers a fixed part of the screen. One shot per shop goes to /tmp/shop/<id>.png."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(1, "/home/user/tools")
from kill import lua, world
import sb
import numpy as np
from PIL import Image
OUT = "/home/user/iso/story/out/StarforgedLegacy/objects/sfl/shops/list.config"; KEYS = "engine dock forge homes market races garden cathedral farm academy archive bridge".split()
FLAGS = "started,p_belt,p_dock," + ",".join("see_" + k for k in KEYS); A = [a for a in sys.argv[1:] if not a.startswith("--")]; key = A[0]; W = "sflmorningstar" if key == "dock" else "sflms" + key; os.makedirs("/tmp/shop", exist_ok=True)
L = [r for r in json.load(open(OUT)).values() if r["world"] == key and (len(A) < 2 or r["id"] in A[1:])]
if (":%s:" % W) not in lua("return player.worldId()"): world(W, FLAGS); time.sleep(4)
lua("camera.setPixelRatio(2) status.setPersistentEffects('t',{{stat='invulnerable',amount=1}}) for _,e in ipairs({'mad','insanityblurstat','insanityblur'}) do status.removeEphemeralEffect(e) end return 1"); P = 16


def pic(p): sb.shot(p); return np.asarray(Image.open(p).convert("RGB")).astype(int)


bad = []
for r in L:
    a, b, c, d = r["box"]; q = r.get("clerk"); use = "--clerk" in sys.argv and q; tx, ty = (q[0] + .5, q[1] + .0) if use else ((a + c) / 2, (b + d) / 2); px = (q[0] - 3 if q else (a + c) / 2)
    lua("mcontroller.setPosition({%s,%s}) mcontroller.setVelocity({0,0}) return 1" % (px, b + 2.6)); time.sleep(1.6); x, y = map(float, lua("local p=mcontroller.position() return p[1]..' '..p[2]").split())
    cam = [float(v) for v in lua("local p=camera.position() return p[1]..' '..p[2]").split()]; sx, sy = 640 + (tx - cam[0]) * P, 360 - (ty - cam[1]) * P
    if "--dry" in sys.argv: print(r["id"], (x, y), cam, (sx, sy)); continue
    sb.x("mousemove", int(sx), int(sy)); time.sleep(.3); before = pic("/tmp/shop/_b.png"); sb.x("key", "e"); time.sleep(1.4); f = "/tmp/shop/%s%s.png" % (r["id"], "_clerk" if use else ""); after = pic(f)
    diff = float((abs(after - before).sum(2) > 40)[60:660].mean()); ok = diff > .16; print("%-10s %-8s %-26s player %.0f,%.0f changed %.2f %s" % (r["id"], r["name"], r["obj"], x, y, diff, "ok" if ok else "BAD"), flush=True); ok or bad.append(r["id"])
    if "--keep" in sys.argv: break
    sb.x("key", "Escape"); time.sleep(.5)
print("opened", len(L) - len(bad), "of", len(L), "not", bad)
