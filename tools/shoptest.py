"""Opens every shop of the ship in the running client with the real key: stand in front, pointer on the counter (or on the clerk), E, look whether the trade window is there, Esc.
--buy also buys two of one line, which must cost the listed price each, land in the bag and leave the shop open for business; the test character gets the money first and gives the goods back.
usage: SBI=3 python3 shoptest.py <world key> [shop id ...] [--clerk] [--keep]     needs the test bridge (tools/sb.py) and a finished build
A trade window is recognised by the picture: the shop's window covers a fixed part of the screen. One shot per shop goes to /tmp/shop/<id>.png."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(1, "/home/user/tools")
from kill import lua, world
import sb
import numpy as np
from PIL import Image
OUT = "/home/user/iso/story/out/StarforgedLegacy/objects/sfl/shops/list.config"; KEYS = "engine dock forge homes market races garden cathedral farm academy archive bridge".split()
FLAGS = "started,p_belt,p_dock," + ",".join("see_" + k for k in KEYS); A = [a for a in sys.argv[1:] if not a.startswith("--")]; key = A[0]; W = "sflmorningstar" if key == "dock" else "sflms" + key; os.makedirs("/tmp/shop", exist_ok=True); T = "/tmp/shop/%s" % os.environ.get("SBI", "")
L = [r for r in json.load(open(OUT)).values() if r["world"] == key and (len(A) < 2 or r["id"] in A[1:])]
if (":%s:" % W) not in lua("return player.worldId()"): world(W, FLAGS); time.sleep(4)
lua("camera.setPixelRatio(2) status.setPersistentEffects('t',{{stat='invulnerable',amount=1}}) for _,e in ipairs({'mad','insanityblurstat','insanityblur'}) do status.removeEphemeralEffect(e) end return 1"); P = 16


def pic(p): sb.shot(p); return np.asarray(Image.open(p).convert("RGB")).astype(int)


def trade(a): q = a[108:146, 930:1170].mean((0, 1)); return q[2] > q[1] + 10       # the head of the trade window is blue, that of a chest green


def shut(): sb.x("mousemove", 1190, 125); time.sleep(.15); sb.x("click", 1); time.sleep(.6)       # the cross of the window; Esc with nothing open would pause the game


bad = []; OK = []
if "--buy" in sys.argv: lua("player.addCurrency('money', math.max(0, 60000 - player.currency('money'))) return 1")
for r in L:
    a, b, c, d = r["box"]; q = r.get("clerk"); use = "--clerk" in sys.argv and q; tx, ty = (q[0] + .5, q[1] + .0) if use else ((a + c) / 2, (b + d) / 2); px = (q[0] - 3 if q else (a + c) / 2)
    lua("mcontroller.setPosition({%s,%s}) mcontroller.setVelocity({0,0}) return 1" % (px, b + 2.6)); time.sleep(1.6); x, y = map(float, lua("local p=mcontroller.position() return p[1]..' '..p[2]").split())
    cam = [float(v) for v in lua("local p=camera.position() return p[1]..' '..p[2]").split()]; sx, sy = 640 + (tx - cam[0]) * P, 360 - (ty - cam[1]) * P
    if "--dry" in sys.argv: print(r["id"], (x, y), cam, (sx, sy)); continue
    tries = [("clerk", tx, ty)] if use else [("counter", tx, ty), ("counter, low right", c - .7, b + .6), ("counter, low left", a + .7, b + .6)] + ([("clerk", q[0] + .5, q[1])] if q else [])      # somebody may stand in front of the counter
    for how, u, v in tries:
        sx, sy = 640 + (u - cam[0]) * P, 360 - (v - cam[1]) * P; sb.x("mousemove", int(sx), int(sy)); time.sleep(.3); before = pic(T + "_b.png"); sb.x("key", "e"); time.sleep(1.3); f = "/tmp/shop/%s%s.png" % (r["id"], "_clerk" if use else ""); after = pic(f); diff = float((abs(after - before).sum(2) > 40)[60:660].mean()); ok = diff > .16 and trade(after)
        if ok: break
    print("%-10s %-8s %-26s player %.0f,%.0f by %s, changed %.2f %s" % (r["id"], r["name"], r["obj"], x, y, how, diff, "ok" if ok else "BAD"), flush=True); ok or bad.append(r["id"])
    if "--keep" in sys.argv: break
    if "--buy" in sys.argv and ok:
        k = int("".join(c for c in r["id"] if c.isdigit())) % min(7, len(r["items"])); n = r["items"][k]      # another line of the list in every shop, so that twins do not test the same thing
        have = lambda: [int(float(v)) for v in lua("return player.currency('money')..' '..player.hasCountOfItem({name='%s'})" % n).split()]; m0, c0 = have(); price = float(lua("return root.itemConfig('%s').config.price" % n))
        for q in ((1030, 207 + 42 * k), (975, 511), (1040, 547)): sb.x("mousemove", *q); time.sleep(.25); sb.x("click", 1); time.sleep(.35)
        time.sleep(.5); m1, c1 = have(); sb.shot("/tmp/shop/%s_bought.png" % r["id"]); fine = c1 > c0 and abs(m0 - m1 - price * (c1 - c0)) < .5; print("           bought %s x%d for %d (listed %d), pixels %d -> %d %s" % (n, c1 - c0, m0 - m1, price, m0, m1, "ok" if fine else "BAD"), flush=True); fine or bad.append(r["id"] + " buy")
        c1 > c0 and lua("return player.consumeItem({name='%s',count=%d})" % (n, c1 - c0))      # the test character's bag stays as it was
        shut(); again = 0
        for g in range(1, 4):      # a passer-by between the pointer and the counter takes the first E
            sb.x("mousemove", int(sx), int(sy)); time.sleep(.3); b4 = pic(T + "_b.png"); sb.x("key", "e"); time.sleep(1.2); f = pic(T + "_c.png"); win = float((abs(f - b4).sum(2) > 40)[60:660].mean())
            if win > .16 and trade(f): again = g; break
            os.replace(T + "_c.png", "/tmp/shop/%s_again%d.png" % (r["id"], g)); print("           E no %d opened nothing, changed %.2f, talking: %s" % (g, win, lua("return tostring(player.isLounging())")), flush=True); time.sleep(2)
        print("           opens again", "yes, E no %d" % again if again else "NO", flush=True); again or bad.append(r["id"] + " again"); OK.append((r["id"], r["name"], n, c1 - c0, price, m0 - m1, bool(fine), again))
    ok and shut()
if OK: json.dump(OK, open("/tmp/shop/buy_%s_%s.json" % (key, OK[0][0]), "w"), ensure_ascii=False); print("bought in", len(OK), "paid price x count, in the bag, open again:", sum(q[6] and q[7] for q in OK))
print("opened", len(L) - len(bad), "of", len(L), "not", bad)
