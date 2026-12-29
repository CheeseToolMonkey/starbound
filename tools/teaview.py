"""Draws both versions of house H2 in the homes district without starting the game: /tmp/h0.png, /tmp/h1.png"""
import sys,contextlib,io; sys.path.insert(0,'/home/user/story/build'); import ms,town
L=[]; o=town.Town.section
def f(s,x,y,d,*a,**k):
    if d.get("outside"): L.append((x,y,a[3]))
    return o(s,x,y,d,*a,**k)
town.Town.section=f
with contextlib.redirect_stdout(io.StringIO()): s=ms.D["homes"](); ms.finish(s)
print(L)
for i,(x,y,_) in enumerate(L[:2]): s.render('/tmp/h%d.png'%i,(x-12,y-6,x+58,y+30),scale=2)
