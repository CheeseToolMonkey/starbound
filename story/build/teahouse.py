"""H2“换班前的茶居”：Codex 的 docs/art/tea-house（剖面、14 件陈设）。陈设由 decor.run 写进美术包，房子由 town.section 照剖面搭"""
import json,os
from PIL import Image
D=next((p for p in(os.path.dirname(os.path.abspath(__file__))+"/../../docs/art/tea-house/","/home/user/starbound/docs/art/tea-house/") if os.path.isdir(p)),None)
NAME=dict(kettle=("铜壶和灶柜","壶刚离火，两只杯子扣在旁边。"),quilt=("拼布被的床","被角掀开一半。有人起得很急。"),coat=("黄外套","回舱穿的，左边口袋里有一卷红线。"),shoes=("换鞋架","上层空着一双的位置。"),thread=("线轴架","每种颜色都按班次排好。红的只剩两轴。"),banner=("补了一半的红帆","针还别在上面。"),leaf=("茶叶招牌","绿叶朝外：还有热茶。"),clothes=("晾着的工作服","三件，只有一件是夜班的。"),herbs=("吊着的干草药","闻起来像雨后的甲板。"),jar=("青花茶罐","封口的纸条写着：等她回来再开。"),hooks=("挂着的小杯","第三只有个缺口，没人舍得扔。"),key=("挂钥匙","楼上晒台的那把。"),trim=("木梁","磨得发亮。"),reel=("一卷红线","和帆上的颜色一样。"))
class Pic:
    """和 pix.Pix 一样能给 decor.write 用的现成图"""
    def __init__(s,f): s.a=Image.open(f).convert("RGBA")
    def im(s): return s.a
    def lit(s): return Image.new("RGBA",s.a.size)
def run(out,dump):
    import decor
    if not D: return
    for n,q in json.load(open(D+"sprites.json",encoding="utf-8")).items():
        t=NAME[n.split("_")[1]]; k={}
        if n.endswith("_quilt"): k=dict(objectType="loungeable",sitFlipDirection=False,sitPosition=[30,20],sitOrientation="lay",sitAngle=0,sitStatusEffects=["bed1"])
        decor.write(out,dump,n,[Pic(D+n+".png")],q["w"],q["h"],q["anchor"],None,*t,**k)
def house():
    """H2 的剖面，替换主表里同名的一条"""
    return json.load(open(D+"sections.json",encoding="utf-8")) if D else []
def style(base):
    return dict(base,shell="studio_tile2",back="lunar_tile8",skirt="lunar_tile9",edge="studio_tile2",slab="studio_tile7",frame="studio_tile2",trim2="studio_tile2",roof="bleuark_tile7")
def finish(s,x,y,d,S,fx,flip,put):
    """平台、檐口、晒台和定点陈设"""
    m=s.m; O=d["outside"]
    for a,b,h in d["platforms"]: a,b=fx(a,b); m.rect(a,y+h-1,b-a,1,S["plat"])
    for n,x0,y0,x1,y1 in O["spans"]:
        a,b=fx(x0,x1); w,h=b-a,y1-y0
        if n=="晒台": m.rect(a,y+y0,w,h,S["slab"])
        elif n=="栏杆背景": m.rect(a,y+y0,w,h,"exousia_tile25","bg")
        elif n=="檐下挂杆": m.rect(a,y+y0,w,h,S["edge"])                              # 前景，草药才挂得住
        else: m.rect(a,y+y0,w,h,S["slab"] if n=="铜檐" else S["roof"])
    for n,x0,y0,x1,y1 in O["trim"]: a,b=fx(x0,x1); m.rect(a,y+y0-1,b-a,1,S["edge"],"bg")
    for q in d["fixtures"]+O["objects"]:
        a,_=fx(q["x"],q["x"]+q["w"]); put(q["k"],a,y+q["y"],q)
