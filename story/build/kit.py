"""晨星号船坞和夜市的美术包（Codex 画）：把 objects/sfl/morningstar/ 的贴图做成物件，按摆放表放进地图。"""
import csv, os
from PIL import Image
D="/objects/sfl/morningstar/"
ART=os.path.dirname(os.path.abspath(__file__))+"/../src"+D
CSV=[os.path.dirname(os.path.abspath(__file__))+"/../../docs/art/morningstar-kit/placement.csv","/home/user/starbound/docs/art/morningstar-kit/placement.csv"]
# 图层：大件在船和人后面，小件在它们前面，地板包边盖在地砖上
LAYER=dict(gantry="Object-12",diner="Object-12",loft="Object-12",sail="Object-13",bridge="Object-11",weld="Object+4",steam="Object+4",edge="ForegroundTile+2",pot="Object-3",bowls="Object-3",returnedbowls="Object-3",arkrib="Object-15",medramp="Object-14",**{"quay%d"%i:"ForegroundTile+2" for i in(7,10,28,33,40,48)})
CYCLE=dict(weld=.33,steam=1.0)
# 灯泡附近补一点局部暖光：相对左下角的格子
LIGHT=dict(gantry=((15,49),(34,49),(52,49),(3,17),(65,17)),diner=((28,15),(40,15),(56,15),(30,25),(44,25),(57,25),(11,46),(62,46)),loft=((38,36),(55,36)),bridge=((16,4),(43,2),(70,2),(90,4)),sail=((10,5),(26,3),(42,3),(58,5)),post=((2,5),),duck=((2,6),),supper=((4,5),),weld=((3,3),),pot=((2,2),))
# 能互动的物件要有自己的格子，其余只占一格，不挡别的东西
SPACE=dict(duck=(4,7),winch=(9,6),coupling=(4,3))
def size(n):
    w,h=Image.open(ART+n+".png").size; return (w//4 if n in CYCLE else w)//8,h//8
def names(): return sorted(f[:-4] for f in os.listdir(ART) if f.endswith(".png") and not f.endswith("_lit.png"))
def run(out,dump):
    for n in names():
        w,h=size(n); lit=os.path.exists(ART+n+"_lit.png"); c=CYCLE.get(n)
        def frames(img):
            return {s:{"properties":{"image":D+img},**({"frameProperties":{"image":[D+img+":%d"%i for i in range(4)]}} if c else {})} for s in("idle","used")}
        parts={"prop":{"properties":{"centered":False,"zLevel":0,"transformationGroups":["body"],"fullbright":n=="weld"},"partStates":{"prop":frames(n+".png")}}}
        if lit: parts["lit"]={"properties":{"centered":False,"zLevel":1,"transformationGroups":["body"],"fullbright":True},"partStates":{"prop":frames(n+"_lit.png")}}
        dump({"animatedParts":{"stateTypes":{"prop":{"default":"idle","states":{"off":{},**{s:({"frames":4,"cycle":c,"mode":"loop"} if c else {}) for s in("idle","used")}}}},"parts":parts},"transformationGroups":{"body":{"interpolated":True}},
          "sounds":{"move":["/sfx/objects/wooden_elevator_hit.ogg"]}},out,D+n+".animation")
        sw,sh=SPACE.get(n,(1,1))
        dump({"objectName":"sflk_"+n,"rarity":"Common","printable":False,"category":"decorative","price":0,"description":"","shortdescription":"晨星号","race":"generic","inventoryIcon":"/objects/sfl/sflblackbox_full.png:idle","unbreakable":True,"smashable":False,"interactive":False,
          "orientations":[{"image":n+".png"+(":0" if c else ""),"imagePosition":[0,0],"spaces":[[x,y] for x in range(sw) for y in range(sh)],"anchors":[],"metaBoundBox":[-w-2,-h-2,w+2,h+2],"renderLayer":LAYER.get(n,"Object-4")}],
          "animation":D+n+".animation","animationPosition":[0,0],"scripts":["/objects/sfl/morningstar/kit.lua"],"scriptDelta":10},out,D+n+".object")
    dump({"objectName":"sflk_glow","rarity":"Common","printable":False,"category":"decorative","price":0,"description":"","shortdescription":"晨星号","race":"generic","inventoryIcon":"/objects/sfl/sflblackbox_full.png:idle","unbreakable":True,"smashable":False,"interactive":False,
      "lightColor":[150,108,58],"orientations":[{"image":"/objects/sfl/sfllight_warm.png:default","imagePosition":[0,0],"spaces":[[0,0]],"anchors":[],"renderLayer":"Object-13"}]},out,D+"glow.object")
    # 两幅远景：放大三倍，上边淡出、下边补暗，防止大屏幕看到图片边缘
    for k in("dock","market"):
        a=Image.open(ART+"../../../parallax/images/morningstar/sflms_%s.png"%k).convert("RGBA"); w,h=a.size; b=Image.new("RGBA",(w,h+260),a.resize((1,1),Image.BOX).getpixel((0,0)))
        low=a.crop((0,h-1,w,h)).resize((w,140)); b.paste(low,(0,h+120)); b.paste(a,(0,120)); top=a.crop((0,0,w,1)).resize((w,120)); q=Image.new("L",(1,120)); [q.putpixel((0,y),255*y//120) for y in range(120)]; top.putalpha(q.resize((w,120))); b.paste(top,(0,0))
        p=out+"/parallax/images/sflkit%s/base/1.png"%k; os.makedirs(os.path.dirname(p),exist_ok=True); b.save(p)
def backdrop(key,cx):
    """parallax layer, centred on column cx of the map; feet of the main street near the lower third"""
    f=40.; w,h=896*3,(224+260)*3
    return {"kind":"sflkit"+key,"parallax":f,"noRandomOffset":True,"nohueshift":True,"unlit":True,"directives":"?scalenearest=3","offset":[w/2-cx*8/f,(140+80)*3-60*8/f]}
def table():
    for p in CSV:
        if os.path.exists(p): return [r for r in csv.DictReader(open(p,encoding="utf8"))]
    raise SystemExit("没有找到 docs/art/morningstar-kit/placement.csv")
# 摆放表里要额外带参数的行：(贴图, 左, 下) -> 参数
EXTRA={("winch",906,90):dict(uid="mk_winch",dialog="mk_winch"),("coupling",904,68):dict(uid="mk_bench",dialog="mk_bench"),("basket",931,75):dict(uid="mk_basket",track="mk_fed",shift=[-3,15]),
       ("pot",693,49):dict(uid="mk_pot"),("returnedbowls",916,90):dict(track="mk_fed",appear=True),("duck",932,46):dict(uid="dock_duck",dialog="dock_duck")}
# 跟着剧情标记出现的件，不写在摆放表里
LATER=[dict(world="sflmsmarket",texture="returnedbowls",left=916,bottom=90,width=4,height=3,variant="")]
def place(s,world):
    """只挑空格子放锚点，图按摆放表的位置画；灯另放。"""
    import anchors
    m=s.m; used=set(); n0=0
    for (x,y),l in m.ents.items():
        for e in l:
            if e[0]!="object": continue
            for o in anchors.orient(e[1])[:1]: used|={(x+i,y+j) for i,j in o[1]}
    def free(x,y,w=1,h=1): return all(0<=x+i<m.w and 0<=y+j<m.h and not m.fg[y+j,x+i] and (x+i,y+j) not in used for i in range(w) for j in range(h))
    for r in table()+LATER:
        if r["world"]!=world or r["variant"]=="repair": continue
        n=r["texture"]; x,y,w,h=(int(r[k]) for k in("left","bottom","width","height")); e=EXTRA.get((n,x,y),{}); sw,sh=SPACE.get(n,(1,1)) if e.get("dialog") else (1,1)
        c=[(abs(a-x-(w-sw)//2)+abs(b-y)*2,a,b) for a in range(x-3,x+w+3-sw+1) for b in range(y-3,y+h+4-sh) if free(a,b,*(SPACE.get(n,(1,1))))]
        if not c: print("  ! no room for",world,n,x,y); continue
        _,a,b=min(c); q=dict(e); u=q.pop("uid",None); used|={(a+i,b+j) for i in range(SPACE.get(n,(1,1))[0]) for j in range(SPACE.get(n,(1,1))[1])}
        m.obj(a,b,"sflk_"+n,"right",animationPosition=[(x-a)*8,(y-b)*8],**({"sfl":q} if q else {}),**({"uniqueId":u} if u else {})); n0+=1
        for i,j in LIGHT.get(n,()):
            if free(x+i,y+j) and (x+i,y+j) not in m.ents and m.bg[y+j,x+i]>=0: m.obj(x+i,y+j,"sflk_glow","right"); used.add((x+i,y+j))
    print("  kit",world,n0,"pieces")
