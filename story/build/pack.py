"""pack.py: copies the built mod, squeezes the JSON, checks that nothing changed, and writes out/StarforgedLegacy.pak (must stay below 25 MB)"""
import os,shutil,json,subprocess,io
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
def png(p):
    """smallest lossless form of the same picture, still plain RGBA"""
    a=Image.open(p); b=io.BytesIO(); a.save(b,"PNG",optimize=True); q=Image.open(io.BytesIO(b.getvalue())); assert q.mode==a.mode and q.tobytes()==a.tobytes(),p
    if len(b.getvalue())<os.path.getsize(p): open(p,"wb").write(b.getvalue())
S="/home/user/story/out/StarforgedLegacy"; T="/tmp/sflpack"; P=S+".pak"; shutil.rmtree(T,ignore_errors=True); shutil.copytree(S,T); n=0
for d,_,F in os.walk(T):
    for f in F:
        if f.endswith((".png",".lua",".ogg",".wav")): continue
        p=d+"/"+f; t=open(p,encoding="utf8").read()
        try: o=json.loads(t)
        except ValueError: continue
        q=json.dumps(o,ensure_ascii=False,separators=(",",":")); assert json.loads(q)==o,p; open(p,"w",encoding="utf8").write(q); n+=1
L=[d+"/"+f for d,_,F in os.walk(T) for f in F if f.endswith(".png")]
with ProcessPoolExecutor(3) as e: list(e.map(png,L,chunksize=40))
r=subprocess.run(["./asset_packer",T,P],cwd="/home/user/osb/run/linux",env=dict(os.environ,LD_LIBRARY_PATH="."),capture_output=True,text=True); print(r.stdout[-200:],r.stderr[-200:]); print(n,"json files,",os.path.getsize(P),"bytes")
