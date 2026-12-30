"""Real keys in the running client: across the seam where the left and the right end of a district map meet, both ways, on every deck.
usage: SBI=3 LABEL=<maps of tools/census.py> python3 seamtest.py dock engine:46,206 ...      needs the test bridge (tools/sb.py)"""
import os, pickle, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kill import lua, world
import sb
DECK = dict(engine=[46, 29, 206], dock=[46, 29, 116, 186, 260], forge=[46, 29, 130], homes=[46, 29, 112, 178], market=[46, 29, 104, 158, 214], races=[46, 29], garden=[70], cathedral=[110, 194, 278],
            farm=[54, 37, 116, 178, 240], academy=[46, 29, 116, 186, 258], archive=[96, 174, 252, 324], bridge=[46, 29])
name = lambda k: "sflmorningstar" if k == "dock" else "sflms" + k
FLAGS = "started,p_belt,p_dock," + ",".join("see_" + k for k in DECK)


def pos():
    x, y, g, b = lua("local p=mcontroller.position() return p[1]..' '..p[2]..' '..tostring(mcontroller.onGround())..' '..mcontroller.boundBox()[2]").split(); return float(x), float(y) + float(b), g == "true"


def cross(x, y, key, W, far=42, sec=8):
    """hold one key for `far` cells; returns the feet positions on the way"""
    lua("mcontroller.setPosition({%s,%s}) mcontroller.setVelocity({0,0}) return 1" % (x, y + 2.6)); time.sleep(1); T = [pos()]; way = 0; t0 = time.time(); sb.x("keydown", key)
    try:
        while time.time() - t0 < sec and way < far:
            time.sleep(.09); q = pos(); d = abs(q[0] - T[-1][0]); way += min(d, W - d); T.append(q)
    finally: sb.x("keyup", key)
    return T


if __name__ == "__main__":
    bad = 0; [sb.x("keyup", c) for c in ("a", "d", "s", "w", "space")]
    for a in sys.argv[1:] or list(DECK):
        k, *r = a.split(":"); W = pickle.load(open("/tmp/census/%s/%s.pkl" % (os.environ["LABEL"], name(k)), "rb"))["w"]
        if ":%s:" % name(k) not in lua("return player.worldId()"): world(name(k), FLAGS); time.sleep(4)
        lua("status.setPersistentEffects('t',{{stat='invulnerable',amount=1}}) return 1")
        for y in map(int, r[0].split(",")) if r else DECK[k]:
            for key, x in (("a", 20), ("d", W - 22)):
                T = cross(x, y, key, W); f = [q[1] for q in T]; ok = (T[-1][0] > W / 2) == (key == "a") and min(f) > y - 2.5 and max(f) < y + 6; bad += not ok
                print("%-9s deck %3d %s  %4.0f -> %4.0f  feet %.1f to %.1f  %s" % (k, y, key, x, T[-1][0], min(f), max(f), "ok" if ok else "BAD"), flush=True)
    print("done, problems", bad)
