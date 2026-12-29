import json,os,shutil,sys
OUT="/home/user/story/out/StarforgedLegacy"; SRC="/home/user/story/src"
shutil.rmtree(OUT,ignore_errors=True); shutil.copytree(SRC,OUT)
import gen_ships, battles
from battles import sky
dump=gen_ships.dump
gen_ships.ships(OUT)
# Codex 交付的成品图：docs/art/<主题>/ 下面按模组里的相对路径放，覆盖画图脚本的输出
import glob
from PIL import Image
ROOTS=sorted({os.path.realpath(p) for p in glob.glob(os.path.dirname(os.path.abspath(__file__))+"/../../docs/art/*/")+glob.glob("/home/user/starbound/docs/art/*/")})
def art(tell):
    """画完舰船后先盖一次，船坞里的船架要用新图；全部画完后再盖一次，这次才报缺少和尺寸不符"""
    for root in ROOTS:
        for f in glob.glob(root+"/*/**/*.png",recursive=True):
            q=OUT+"/"+os.path.relpath(f,root)
            if not os.path.exists(q):
                if tell: print("  ! art without a place in the mod:",os.path.relpath(f,root))
                continue
            a,b=Image.open(f).size,Image.open(q).size
            if a!=b:
                if tell: print("  ! art of another size:",os.path.relpath(f,root),a,"instead of",b)
                continue
            shutil.copy(f,q)
art(False)
# 裁定者：和赤冕、灰冕同一套部件，只换外观
for root in ROOTS:
    for f in glob.glob(root+"/arbiter_*.png"): shutil.copy(f,OUT+"/monsters/sfl/"+os.path.basename(f))
dump({"sflflat":["linear","clamp",[0,1],[100,1]],"sflnight":["linear","clamp",[0,0],[0.55,0],[0.63,1],[0.89,1],[0.97,0],[1,0]]},OUT,"/leveling/sfl.functions")
IW,DW=[],[]
def world(name,size,height,sk,music,center,gravity=80,space=False,**k):
    inst=k.pop("inst",{})
    IW.append({"op":"add","path":"/"+name,"value":{"type":"FloatingDungeon","dungeonWorld":name,"spawningEnabled":False,"beamUpRule":inst.pop("beamUpRule","Nowhere"),"disableDeathDrops":True,"skyParameters":sk,**inst}})
    d={"primaryDungeon":name,"threatLevel":k.pop("threat",3),"gravity":gravity,"worldSize":size,"dungeonBaseHeight":center[1],"dungeonSurfaceHeight":k.pop("surface",1),"ambientLightLevel":k.pop("light",[60,60,70]),"musicTrack":music,"environmentStatusEffects":["dontstarve"]}
    if space: d.update(airless=False,ambientNoises="/sfx/environmental/space_loop4.ogg",worldEdgeForceRegions="TopAndBottom")
    d.update(k); DW.append({"op":"add","path":"/"+name,"value":d})
c=battles.belt(OUT)
world("sflbelt",[3840,416],416,sky((90,140,200),light=205),"/music/ocean-battle1-loop.ogg",c,0,True,biome="sflwreckspace",light=[120,125,140])
c=battles.orbit(OUT)
world("sflorbit",[3840,416],416,sky((150,150,190),light=205,planet={"pos":[.6,.22],"layers":[{"scale":0.34,"image":"/celestial/system/terrestrial/liquids/water.png?saturation=-90?brightness=-10"}]+[{"scale":0.34,"image":"/celestial/system/terrestrial/biomes/desert/maskie%d.png?saturation=-75?brightness=18"%i} for i in(3,2,1)]+[{"scale":0.34,"image":"/celestial/system/terrestrial/shadows/3.png"}]}),"/music/crystal-battle1-loop.ogg",c,0,True,biome="sflfleetspace",light=[130,125,125])
import extra; extra.run(OUT,world,dump)
import scenery; scenery.run(OUT,DW,dump)
dump(IW,OUT,"/instance_worlds.config.patch"); dump(DW,OUT,"/dungeon_worlds.config.patch")

art(True)
def full():
    """道具的 _full（库存图标和放置预览）是底图加亮层：只交了底图和亮层的，用成品图重新合一张"""
    B={os.path.relpath(f,r) for r in ROOTS for f in glob.glob(r+"/objects/sfl/*.png")}; n=0
    for q in sorted(B):
        k=q[:-4]
        if k.endswith("_full") or k.endswith("_lit") or k+"_full.png" in B or not os.path.exists(OUT+"/"+k+"_full.png"): continue
        a=Image.open(OUT+"/"+q).convert("RGBA")
        if os.path.exists(OUT+"/"+k+"_lit.png"): a.alpha_composite(Image.open(OUT+"/"+k+"_lit.png").convert("RGBA"))
        a.save(OUT+"/"+k+"_full.png"); n+=1
    print("  full pictures made from the finished art",n)
full()
import maplib; dump(maplib.PLACES,OUT,"/scripts/sfl/places.config")
