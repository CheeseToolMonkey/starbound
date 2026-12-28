"""全场景远景（Codex 画，docs/art/worlds/<世界>.png）：每个世界一张单幅远景，替换原来的背景层。船坞和夜市有自己的，见 kit.py。"""
import glob, json, os
from PIL import Image, ImageFilter
ART=[os.path.dirname(os.path.abspath(__file__))+"/../../docs/art/worlds/","/home/user/starbound/docs/art/worlds/"]
SCALE=3        # 和船坞、夜市的远景一样，放大三倍
PAD=(90,90)    # 上下各补多少行，左右各补多少列，防止看到图片边缘
SIDE=100
MID=100        # 地图半高处，屏幕中心对着图里的第几行（从下往上数）
DIM=dict(foot=.86,space=.72,sflyard=.5)   # 压暗一点：人物、弹幕和提示要比背景亮
SAME=dict(sflstation="sflape",sflscales="sflbalance",sflscalesout="sflbreakout")   # 试玩样板用同一处地方的远景
SKIP=set()     # 暂时不换远景的世界
def folder(): return next((p for p in ART if os.path.isdir(p)),None)
def extend(a,dim):
    """四边补边：上下从边上那一行慢慢过渡到平均色，左右淡到同一片雾色，横向重复时接得上"""
    a=a.convert("RGB").point(lambda v:round(v*dim)); w,h=a.size; up,dn=PAD
    haze=a.resize((1,h),Image.BOX).filter(ImageFilter.GaussianBlur(6)); c=Image.new("RGB",(w+2*SIDE,h)); c.paste(haze.resize(c.size),(0,0)); c.paste(a,(SIDE,0)); m=Image.new("L",c.size,0)
    side=a.transpose(Image.FLIP_LEFT_RIGHT); c2=c.copy(); c2.paste(side.crop((w-SIDE,0,w,h)),(0,0)); c2.paste(side.crop((0,0,SIDE,h)),(w+SIDE,0))
    for x in range(SIDE):
        v=round(255*(x+1)/SIDE); m.paste(v,(x,0,x+1,h)); m.paste(v,(w+2*SIDE-1-x,0,w+2*SIDE-x,h))
    m.paste(255,(SIDE,0,w+SIDE,h)); a=Image.composite(c2,c,m); w=a.width; b=Image.new("RGB",(w,h+up+dn)); b.paste(a,(0,up))
    for row,n,at in((0,up,lambda k:up-1-k),(h-1,dn,lambda k:up+h+k)):
        r=a.crop((0,row,w,row+1)); soft=r.resize((w,9)).filter(ImageFilter.GaussianBlur(4)).crop((0,4,w,5)); flat=r.resize((1,1),Image.BOX).resize((w,1))
        for k in range(n): b.paste(Image.blend(r if k<2 else soft,flat,min(1,k/36)),(0,at(k)))
    return b.quantize(256,dither=Image.Dither.NONE)
def layer(kind,W,H):
    """镜头从地图一头走到另一头，远景只挪一小段，刚好把整幅画看完"""
    f=max(20.,W*8/600.); return {"kind":kind,"parallax":[f,40.],"noRandomOffset":True,"nohueshift":True,"unlit":True,"directives":"?scalenearest=%d"%SCALE,"offset":[(300+SIDE)*SCALE-W/2*8/f,(PAD[1]+MID)*SCALE-H/2*8/40.]}
NIGHT={"sflloaf":"?saturation=-45?multiply=2c4478ff"}       # 会过夜的地图：同一张画再盖一层冷色的，跟着时辰显出来
def night(w,l): return [{**l,"directives":l["directives"]+NIGHT[w],"timeOfDayCorrelation":"sflnight"}] if w in NIGHT else []
def run(out,worlds,dump):
    """worlds: dungeon_worlds 的补丁。每个世界复制一份原来的环境，只换远景"""
    d=folder(); n=0
    B={}
    for p in glob.glob(out+"/biomes/*/*.biome"): q=json.load(open(p,encoding="utf8")); B[q["name"]]=q
    for e in worlds:
        w=e["path"][1:]; f=(d or "")+SAME.get(w,w)+".png"
        if not d or w in SKIP or not os.path.exists(f): continue
        v=e["value"]; b=B.get(v.get("biome"))
        if not b: print("  ! no biome of our own for",w,v.get("biome")); continue
        sp="space" in v["biome"] or "fleet" in v["biome"]; a=extend(Image.open(f),DIM.get(w,DIM["space" if sp else "foot"])); k="sflbg_"+w; p=out+"/parallax/images/%s/base/1.png"%k; os.makedirs(os.path.dirname(p),exist_ok=True); a.save(p,optimize=True)
        dump({"layers":[layer(k,*v["worldSize"])]+night(w,layer(k,*v["worldSize"]))},out,"/parallax/sfl/bg_%s.parallax"%w)
        dump({**b,"name":k,"parallax":"/parallax/sfl/bg_%s.parallax"%w},out,"/biomes/surface/%s.biome"%k); v["biome"]=k; n+=1
    print("  scenery",n,"worlds")
