"""Story characters: one table drives both the NPC types and the portraits."""
import glob,re,json,os
import numpy as np
from PIL import Image, ImageDraw
V="/home/user/osb/run/assets/packed"
def rj(p):
    t=open(p,encoding="utf8").read()
    try: return json.loads(t)
    except Exception:
        t=re.sub(r"/\*.*?\*/","",t,flags=re.S); t=re.sub(r'^(\s*)//.*$',"",t,flags=re.M); t=re.sub(r'(?<=[,\[\]{}\d"el])\s*//[^\n"]*$',"",t,flags=re.M); return json.loads(t)
ITEMS={}
def items():
    if not ITEMS:
        for ext in("chest","legs","head","back"):
            for f in glob.glob(V+"/items/armors/**/*."+ext,recursive=True):
                try: d=rj(f); ITEMS[d["itemName"]]=(ext,os.path.dirname(f),d)
                except Exception as e: pass
    return ITEMS
SP={}
def species(s):
    if s not in SP: SP[s]=rj(f"{V}/species/{s}.species")
    return SP[s]
def rep(d): return "?replace;"+";".join(f"{a}={b}" for a,b in d.items()) if d else ""
def recolor(im,d):
    if not d: return im
    a=np.array(im)
    src=a.copy()
    for k,v in d.items():
        k=[int(k[i:i+2],16) for i in(0,2,4)]; v=[int(v[i:i+2],16) for i in(0,2,4)]; a[(src[...,:3]==k).all(-1)&(src[...,3]>0),:3]=v
    return Image.fromarray(a)
# name, species, gender, body colour, hair colour, hair, facial, outfit {slot:(item,colour)}
C={
 "hawk":dict(name="雷恩·霍克",species="human",gender="male",body=3,hair=("hair","male12"),hc={"d9c189":"b9bcc4","a38d59":"8a8f9c","735e3a":"5a5f6d"},wear={"chest":("apexcommanderjacket",0),"legs":("apexofficerpants",1)},title="晨星号舰长"),
 "yiluo":dict(name="伊洛",species="hylotl",gender="female",body=4,hair=("hair","5"),wear={"chest":("traditionalchest",8),"legs":("traditionallegs",8)},title="先驱者文字学者"),
 "siya":dict(name="嘶牙",species="floran",gender="male",body=0,hair=("hair","6"),wear={"chest":("floranhunterchest",7),"legs":("floranhunterlegs",11)},title="猎手兼厨师"),
 "wrench":dict(name="扳手",species="glitch",gender="male",body=1,hair=("hair","4"),wear={"chest":("craftsmenchest",2),"legs":("craftsmenlegs",2)},title="机械师"),
 "yeduo":dict(name="叶铎",species="avian",gender="male",body=3,hair=("hair","7"),wear={"chest":("aviantier5schest",0),"legs":("aviantier5spants",0)},title="副官，前教团祭司"),
 "saimi":dict(name="赛弥",species="novakid",gender="female",body=5,hair=("hair","fem6"),wear={"chest":("novakidfancychest",1),"legs":("novakidfancypants",1)},title="领航员"),
 "vilga":dict(name="维尔嘉",species="apex",gender="female",body=0,hair=("hair","3"),wear={"chest":("apexofficerjacket",2),"legs":("apexofficerpants",2)},title="赤环元帅"),
 "raider":dict(name="赤环突击队长",species="apex",gender="male",body=2,hair=("hair","5"),wear={"head":("humantier3head",2),"chest":("humantier3chest",2),"legs":("humantier3pants",2)},title="第七突击队",tint=(1.25,.5,.45)),
 "redsoldier":dict(name="赤环士兵",species="human",gender="male",body=2,hair=("hair","male1"),wear={"head":("humantier2head",2),"chest":("humantier2chest",2),"legs":("humantier2pants",2)},title="赤环霸权"),
 "allysoldier":dict(name="同盟士兵",species="human",gender="male",body=1,hair=("hair","male3"),wear={"head":("soldierhead",0),"chest":("soldierchest",0),"legs":("soldierpants",0)},title="自由同盟"),
 "sande":dict(name="涸泉",species="avian",gender="female",body=5,hair=("hair","12"),wear={"head":("bedouinhead",0),"chest":("bedouinchest",0),"legs":("bedouinlegs",0)},title="砂民的记井人"),
 "sandman":dict(name="砂民",species="avian",gender="male",body=8,hair=("hair","2"),wear={"head":("bedouinhead",3),"chest":("bedouinchest",3),"legs":("bedouinlegs",3)},title="灰垩砂民"),
 "colonel":dict(name="罗莎·简",species="human",gender="female",body=4,hair=("hair","fem12"),wear={"chest":("camochest",0),"legs":("camolegs",0)},title="同盟第三团团长"),
 "refugee":dict(name="阿娣",species="human",gender="female",body=6,hair=("hair","fem4"),wear={"chest":("peasantchest",3),"legs":("peasantlegs",3)},title="难民代表"),
 "watcher":dict(name="守夜人",species="human",gender="male",body=0,hair=("hair","male5"),hc={"d9c189":"e6e8ee","a38d59":"b4b8c4","735e3a":"7d8292"},wear={"chest":("cultistchest",0),"legs":("cultistlegs",0)},title="沉睡甲板的首领"),
 "envoy":dict(name="珀西瓦",species="novakid",gender="male",body=2,hair=("hair","male3"),wear={"chest":("premierchest",0),"legs":("premierpants",0)},title="领航会特使"),
 "curator":dict(name="泷",species="hylotl",gender="female",body=2,hair=("hair","8"),wear={"chest":("kimonochest",4),"legs":("kimonolegs",4)},title="海底城档案总管"),
 "elder":dict(name="老刺",species="floran",gender="male",body=3,hair=("hair","2"),wear={"chest":("floranfurnivourchest",0),"legs":("floranfurnivourlegs",0)},title="青冠部落的族长"),
 "smith":dict(name="榫头",species="glitch",gender="male",body=4,hair=("hair","2"),wear={"chest":("glitchtier2chest",3),"legs":("glitchtier2pants",3)},title="王国城防官"),
 "king":dict(name="无名王",species="glitch",gender="male",body=0,hair=("hair","6"),wear={"chest":("noblechest",3),"legs":("noblelegs",3)},title="第一千零一个王国的国王"),
 "baker":dict(name="面包师",species="glitch",gender="male",body=2,hair=("hair","8"),wear={"chest":("chefchest",0),"legs":("cheflegs",0)},title="烤最后一炉的人"),
 "bakerboy":dict(name="小徒弟",species="glitch",gender="male",body=5,hair=("hair","1"),wear={"chest":("peasantchest",3),"legs":("peasantlegs",3)},title="面包店学徒"),
 "bakergirl":dict(name="面包师的女儿",species="glitch",gender="female",body=2,hair=("hair","5"),wear={"chest":("glitchtier3chest",3),"legs":("glitchtier3pants",3)},title="桥头守军"),
 "alu":dict(name="阿鹭",species="hylotl",gender="female",body=3,hair=("hair","5"),wear={"chest":("chefchest",0),"legs":("cheflegs",0)},title="夜市餐车车主"),
 "tong":dict(name="佟婶",species="human",gender="female",body=1,hair=("hair","fem5"),wear={"chest":("craftsmenchest",2),"legs":("craftsmenlegs",2)},title="夜班焊工"),
 "sweeper":dict(name="老梁",species="human",gender="male",body=4,hair=("hair","male12"),wear={"chest":("shirtchest",5),"legs":("jeans1legs",3)},title="船坞清扫员"),
 "bridgeguard":dict(name="桥头哨兵",species="glitch",gender="male",body=6,hair=("hair","3"),wear={"chest":("glitchtier3chest",3),"legs":("glitchtier3pants",3)},title="桥头守军"),
 "priest":dict(name="夷则",species="avian",gender="male",body=1,hair=("hair","3"),wear={"chest":("aviantier6schest",1),"legs":("aviantier6spants",1)},title="圣山大祭司"),
 "pilgrim":dict(name="小榆",species="avian",gender="female",body=6,hair=("hair","9"),wear={"chest":("aviancommonershirt",2),"legs":("aviancommonerlegs",2)},title="朝圣者"),
 "rebel":dict(name="柯拉",species="apex",gender="female",body=1,hair=("hair","6"),wear={"chest":("apextier1chest",4),"legs":("apextier1pants",4)},title="反抗军联络人"),
 "bigape":dict(name="大猿",species="apex",gender="male",body=3,hair=("hair","2"),wear={"chest":("apexofficerjacket",1),"legs":("apexofficerpants",1)},title="画面里的领袖"),
 "guild":dict(name="奥蕾",species="novakid",gender="female",body=0,hair=("hair","fem2"),wear={"chest":("novakidfancychest",3),"legs":("novakidfancypants",3)},title="领航会会长"),
 "judge":dict(name="法官",species="human",gender="male",body=0,hair=("hair","male9"),wear={"chest":("monkchest",0),"legs":("monklegs",0)},title="先驱者法庭",tint=(.5,.95,1.15)),
 "prisoner":dict(name="律算师",species="human",gender="male",body=0,hair=("hair","male7"),wear={"chest":("shirtchest",0),"legs":("peasantlegs",0)},title="牢里的囚徒",tint=(.6,1.0,1.15)),
 "heng":dict(name="衡律",species="human",gender="male",body=0,hair=("hair","male1"),wear={"head":("humantier6shead",0),"chest":("humantier6schest",0),"legs":("humantier6spants",0)},title="战争智能",tint=(.4,.9,1.3)),
}
# townspeople of the ark: figures for the crowds, never quest givers
for _i,(_n,_sp,_g,_b,_h,_w,_t) in enumerate((
 ("船民","human","female",2,("hair","fem3"),{"chest":("craftsmenchest",4),"legs":("craftsmenlegs",4)},"晨星号居民"),
 ("船民","hylotl","male",2,("hair","2"),{"chest":("traditionalchest",3),"legs":("traditionallegs",3)},"晨星号居民"),
 ("船民","floran","female",1,("hair","3"),{"chest":("floranhunterchest",3),"legs":("floranhunterlegs",3)},"晨星号居民"),
 ("船民","glitch","female",3,("hair","2"),{"chest":("craftsmenchest",7),"legs":("craftsmenlegs",7)},"晨星号居民"),
 ("船民","avian","male",1,("hair","4"),{"chest":("craftsmenchest",1),"legs":("craftsmenlegs",1)},"晨星号居民"),
 ("船民","apex","female",1,("hair","2"),{"chest":("apexofficerjacket",5),"legs":("apexofficerpants",5)},"晨星号居民"),
 ("船民","novakid","male",2,("hair","male3"),{"chest":("novakidfancychest",4),"legs":("novakidfancypants",4)},"晨星号居民"),
 ("船民","human","male",0,("hair","male5"),{"chest":("traditionalchest",6),"legs":("traditionallegs",6)},"晨星号居民"))):
    C["citizen%d"%(_i+1)]=dict(name=_n,species=_sp,gender=_g,body=_b,hair=_h,wear=_w,title=_t)
def cell(p,frame=(1,0),size=43):
    if not os.path.exists(p): return None
    im=Image.open(p).convert("RGBA"); 
    if im.width<size*2: x,y=0,0
    else: x,y=frame
    return im.crop((x*size,y*size,(x+1)*size,(y+1)*size))
def headcell(p):
    im=Image.open(p).convert("RGBA")
    return im.crop((43,0,86,43))
def identity(c):
    s=species(c["species"]); g=s["genders"][0 if c["gender"]=="male" else 1]
    bc=s.get("bodyColor",[""]); body=bc[c["body"]%len(bc)] or {}; hc=c.get("hc")
    if hc is None:
        opts=[x for x in s.get("hairColor",[]) if x]; hc=opts[c.get("hci",0)%len(opts)] if opts and s.get("headOptionAsHairColor") else {}
    grp,typ=c["hair"]; hd=rep(body)+rep(hc); bd=rep(body)
    if s.get("hairColorAsBodySubColor"): bd+=rep(hc)
    idn={"species":c["species"],"gender":c["gender"],"name":c["name"],"hairGroup":g.get("hairGroup") or "hair","hairType":typ,"hairDirectives":hd,"bodyDirectives":bd,"emoteDirectives":bd}
    fh=g.get("facialHair") or []; fm=g.get("facialMask") or []
    idn["facialHairGroup"]=g.get("facialHairGroup","") if fh else ""; idn["facialHairType"]=fh[c.get("fh",0)%len(fh)] if fh else ""; idn["facialHairDirectives"]=hd if fh else ""
    idn["facialMaskGroup"]=g.get("facialMaskGroup","") if fm else ""; idn["facialMaskType"]=fm[c.get("fm",0)%len(fm)] if fm else ""; idn["facialMaskDirectives"]=hd if fm else ""
    return idn,body,hc
def figure(c,bf=(1,0),af=(1,0),ba=None,arms=True):
    sp,g=c["species"],c["gender"]; H=f"{V}/humanoid/{sp}/"; idn,body,hc=identity(c); mix={**body,**hc}
    out=Image.new("RGBA",(43,43)); IT=items()
    def add(im,col=None):
        if im is not None: out.alpha_composite(recolor(im,col))
    def wear(slot,part,frame=(1,0)):
        if slot not in c["wear"]: return
        n,ci=c["wear"][slot]
        if n not in IT: print("missing item",n); return
        _,d,j=IT[n]; fr=j[g+"Frames"]; f=fr[part] if isinstance(fr,dict) else (fr if part in("body","head") else None)
        if not f: return
        f=f.split("?")[0]; p=(V+f) if f.startswith("/") else d+"/"+f
        co=j.get("colorOptions") or [{}]; co=co[ci%len(co)] or {}
        im=headcell(p) if slot=="head" else cell(p,frame); add(im,co if isinstance(co,dict) else None)
    if arms: add(cell(H+"backarm.png",ba or af),mix); wear("chest","backSleeve",ba or af)
    add(headcell(H+g+"head.png"),mix)
    add(cell(H+g+"body.png",bf),mix); wear("legs","body",bf); wear("chest","body",bf)
    hidden=False
    for grp,typ in((idn["hairGroup"],idn["hairType"]),(idn["facialHairGroup"],idn["facialHairType"]),(idn["facialMaskGroup"],idn["facialMaskType"])):
        p=f"{H}{grp}/{typ}.png"
        if grp and os.path.exists(p) and not("head" in c["wear"] and grp==idn["hairGroup"]): add(headcell(p),mix)
        elif grp and typ and not os.path.exists(p): print("missing",p)
    wear("head","head")
    if arms: add(cell(H+"frontarm.png",af),mix); wear("chest","frontSleeve",af)
    if c.get("tint"):
        a=np.array(out).astype(float); g=(a[...,:3].max(-1)-a[...,:3].min(-1)<46)&(a[...,3]>0); a[g,:3]*=c["tint"]; out=Image.fromarray(a.clip(0,255).astype("uint8"),"RGBA")
    return out
def portrait(c,tint=(40,92,120)):
    f=figure(c); a=np.array(f)[...,3]; ys=np.nonzero(a.any(1))[0]; top=max(0,ys[0]-1)
    b=f.crop((12,top,32,top+20)); W=Image.new("RGBA",(60,60),(*tint,255)); d=ImageDraw.Draw(W)
    for y in range(0,60,3): d.line([0,y,60,y],fill=(int(tint[0]*.8),int(tint[1]*.8),int(tint[2]*.8),255))
    b=b.resize((60,60),0); W.alpha_composite(b,(0,2)); d.rectangle([0,0,59,59],outline=(12,18,26,255)); d.rectangle([1,1,58,58],outline=tuple(min(255,int(t*2)) for t in tint)+(255,))
    O=Image.new("RGBA",(66,68)); O.paste(W,(3,4)); return O
if __name__=="__main__":
    S=Image.new("RGBA",(13*110,220),(60,60,70,255))
    for i,(k,c) in enumerate(C.items()): S.alpha_composite(portrait(c).resize((99,102),0),(i*110,0)); S.alpha_composite(figure(c).resize((108,108),0),(i*110,106))
    S.save("/tmp/ch.png")
