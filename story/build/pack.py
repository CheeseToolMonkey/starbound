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
# 两个安装包：主包放规则、地图和文字，美术包放图片。传到玩家电脑的单个文件不能超过 25 MB，大图以后只会撑大美术包。
T2=T+"art"; P2=S+"Art.pak"; shutil.rmtree(T2,ignore_errors=True)
for d,_,F in os.walk(T):
    if d.startswith(T+"/dungeons"): continue
    for f in F:
        if f.endswith((".png",".frames")): q=T2+d[len(T):]; os.makedirs(q,exist_ok=True); os.replace(d+"/"+f,q+"/"+f)
meta=json.load(open(T+"/_metadata",encoding="utf8")); art=dict(meta,name=meta["name"]+"Art",friendlyName="铸星遗战：美术包",description="铸星遗战的图片。必须和主包一起安装，版本要一致。",requires=[])
meta["requires"]=meta["requires"]+[art["name"]]
for q,o in((T,meta),(T2,art)): json.dump(o,open(q+"/_metadata","w",encoding="utf8"),ensure_ascii=False)
for q,p in((T,P),(T2,P2)):
    r=subprocess.run(["./asset_packer",q,p],cwd="/home/user/osb/run/linux",env=dict(os.environ,LD_LIBRARY_PATH="."),capture_output=True,text=True); print(r.stdout[-200:],r.stderr[-200:]); b=os.path.getsize(p); print(os.path.basename(p),b,"bytes"); assert b<25e6,p+" 超过 25 MB"
