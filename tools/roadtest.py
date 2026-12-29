"""Walks the main road of the Morning Star in the running client with the real keys: hold D (or A), jump when something is in the way, E at the gate.
usage: SBI=3 python3 roadtest.py <there|back> <first district> <last district>      writes one line per district; needs the test bridge (tools/sb.py); LABEL = the maps of tools/census.py"""
import os, pickle, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kill import lua, world
import sb
KEYS = "engine dock forge homes market races garden cathedral farm academy archive bridge".split(); W = {k: "sflmorningstar" if k == "dock" else "sflms" + k for k in KEYS}
FLAGS = "started,p_belt,p_dock," + ",".join("see_" + k for k in KEYS)
pos = lambda: tuple(map(float, lua("local p=mcontroller.position() return p[1]..' '..p[2]").split()))
at = lambda: (lua("return player.worldId()") + "::").split(":")[1]
way, a, b = sys.argv[1:4]; d, uid, L = (1, "ark_gate_r", KEYS) if way == "there" else (-1, "ark_gate_l", KEYS[::-1]); L = L[L.index(a):L.index(b) + 1]; key = "d" if d > 0 else "a"
if at() != W[a]: world(W[a], FLAGS); time.sleep(3)
if a in ("engine", "bridge") and L[0] == a: lua("mcontroller.setPosition({%s,49}) return 1" % (12 if d > 0 else 1488)); time.sleep(2)
lua("status.setPersistentEffects('t',{{stat='invulnerable',amount=1}}) status.addEphemeralEffect('slow',0) return 1"); bad = 0
for k in L:
    if k == L[-1] and k in ("engine", "bridge"): goal = 1486 if d > 0 else 14
    else:
        m = pickle.load(open("/tmp/census/%s/%s.pkl" % (os.environ["LABEL"], W[k]), "rb"))
        goal = next(x for (x, y), l in m["ents"].items() for e in l if e[0] == "object" and e[2].get("parameters", {}).get("uniqueId") == uid) + 5
    p0 = p = pos(); t0 = time.time(); jumps = 0; sb.x("keydown", key); last = (p[0], time.time())
    while (goal - p[0]) * d > 1.5 and time.time() - t0 < 200:
        time.sleep(.12); p = pos()
        if abs(p[0] - last[0]) > .8: last = (p[0], time.time())
        elif time.time() - last[1] > .7: jumps += 1; sb.x("keydown", "space"); time.sleep(.45); sb.x("keyup", "space"); last = (p[0], time.time())
    sb.x("keyup", key); time.sleep(.6); p = pos(); ok = abs(p[0] - goal) < 8; line = "%-10s from %d to %d (gate %d) in %.0f s, %d jumps" % (k, p0[0], p[0], goal, time.time() - t0, jumps)
    if k != L[-1]:
        n = L[L.index(k) + 1]; sb.x("mousemove", 640, 350); sb.x("key", "e")
        for _ in range(40):
            time.sleep(.5)
            if at() == W[n]: break
        ok = ok and at() == W[n]; time.sleep(3); q = pos(); line += "; E -> %s at %d,%d" % (at(), *q)
    bad += not ok; print(line, "ok" if ok else "BAD", flush=True)
    if not ok: break
print("done, problems", bad)
