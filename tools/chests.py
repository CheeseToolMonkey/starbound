import glob,re,json,os
from PIL import Image,ImageDraw
L=[]
for f in sorted(glob.glob("items/armors/**/*.chest",recursive=True)):
    t=open(f).read()
    n=re.search(r'"itemName"\s*:\s*"([^"]+)"',t); m=re.search(r'"maleFrames"\s*:\s*\{[^}]*"body"\s*:\s*"([^"]+)"',t) or re.search(r'"maleFrames"\s*:\s*"([^"]+)"',t)
    if not n or not m: continue
    p=os.path.join(os.path.dirname(f),m[1].split("?")[0]) if not m[1].startswith("/") else m[1][1:]
    if not os.path.exists(p): continue
    im=Image.open(p).convert("RGBA").crop((43,0,86,43)); L.append((n[1],im))
C=13; W=Image.new("RGB",(C*115,(len(L)//C+1)*72),(70,80,100)); d=ImageDraw.Draw(W)
for i,(n,im) in enumerate(L):
    x,y=i%C*115,i//C*72; q=im.crop((8,12,36,40)).resize((56,56),0); W.paste(q,(x,y),q); d.text((x,y+56),n[:19],fill="white")
W.save("/tmp/chests.png"); print(len(L),W.size)
