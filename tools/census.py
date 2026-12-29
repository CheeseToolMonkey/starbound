"""Builds the mod and keeps the content of every map, so that tools/empty.py can measure and compare them without starting the game.
usage (in story/build): python3 ../../tools/census.py <label>           -> /tmp/census/<label>/<world>.pkl
                        python3 ../../tools/census.py <label> again     only the last pass (vignette.py) on the maps of the build before, a few seconds"""
import glob, os, pickle, sys
sys.path.insert(0, os.getcwd())
label, again, sys.argv = sys.argv[1], sys.argv[2:], ["build.py"]
D, RAW = "/tmp/census/%s/" % label, "/tmp/census_raw/"
os.makedirs(D, exist_ok=True); os.makedirs(RAW, exist_ok=True)
import maplib, vignette
save, run = maplib.Map.save, vignette.run


class Site: pass


def raw(m, world, place=None, s=None, ev=()):
    q = Site(); q.lifts, q.tops = getattr(s, "lifts", []), getattr(s, "tops", [])
    pickle.dump((m, world, place, q, ev), open(RAW + world + ".pkl", "wb")); return run(m, world, place, s, ev)


def redo(f):
    m, world, place, q, ev = pickle.load(open(f, "rb")); run(m, world, place, q, ev); m.clear_far()
    pickle.dump(dict(name=world, w=m.w, h=m.h, mats=m.mats, fg=m.fg, bg=m.bg, ents=m.ents, places=m.places), open(D + world + ".pkl", "wb"))


if again:
    from concurrent.futures import ProcessPoolExecutor
    want = again[1:]
    with ProcessPoolExecutor(4) as p: list(p.map(redo, [f for f in sorted(glob.glob(RAW + "*.pkl")) if not want or os.path.basename(f)[:-4] in want]))
    sys.exit()
vignette.run = raw


def logged(s, out, path, name, *a, **k):
    r = save(s, out, path, name, *a, **k)
    pickle.dump(dict(name=name, w=s.w, h=s.h, mats=s.mats, fg=s.fg, bg=s.bg, ents=s.ents, places=s.places), open(D + name + ".pkl", "wb"))
    return r


maplib.Map.save = logged
exec(compile(open("build.py", encoding="utf-8").read(), "build.py", "exec"), {"__name__": "__main__", "__file__": os.path.abspath("build.py")})
