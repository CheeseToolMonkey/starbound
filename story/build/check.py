"""Finds references to files that exist neither in the game, FU, nor the mod, plus Lua syntax errors."""
import os,re,sys,subprocess,json
O="/home/user/story/out/StarforgedLegacy"; B=["/home/user/osb/run/assets/packed","/home/user/sayterdarkwynd/frackinuniverse",O]; bad=set()
for r,_,fs in os.walk(O):
    for f in fs:
        p=os.path.join(r,f)
        if f.endswith((".png",".ogg")): continue
        t=open(p,encoding="utf8").read()
        if f.endswith(".lua"):
            q=subprocess.run(["luac","-p",p],capture_output=True,text=True) if subprocess.run(["which","luac"],capture_output=True).returncode==0 else None
            if q and q.returncode: bad.add(q.stderr.strip())
        elif not f.endswith("_metadata"):
            try: json.loads(t)
            except Exception as e:
                if f.endswith((".config",".patch",".object",".npctype",".monstertype")): bad.add("json "+p[len(O):]+" "+str(e)[:80])
        for m in re.findall(r'"([^"\s]+\.(?:png|ogg|lua|animation|config|cinematic|projectile))(?:[:?][^"]*)?"',t):
            if "<" in m or "addmask" in m: continue
            c=[b+m for b in B] if m.startswith("/") else [os.path.join(r,m)]
            if not any(os.path.exists(x) for x in c): bad.add(p[len(O):]+" -> "+m)
print("\n".join(sorted(bad)) or "check ok")
# names used by the maps
import glob
def names(ext,key,sub):
    s=set()
    for b in B:
        for f in glob.glob(b+sub+"/**/*."+ext,recursive=True):
            m=re.search(r'"%s"\s*:\s*"([^"]+)"'%key,open(f,encoding="utf8",errors="replace").read()); s.add(m.group(1)) if m else None
    return s
cache="/tmp/names.json"
if not os.path.exists(cache): json.dump({"m":sorted(names("material","materialName","/tiles")),"o":sorted(names("object","objectName","/objects")),"n":sorted(names("npctype","type","/npcs"))},open(cache,"w"))
N={k:set(v) for k,v in json.load(open(cache)).items()}; O2=[O]; B[:]=O2
import sys; sys.path.insert(0,"/home/user/tools"); import tiles,anchors; anchors.real("x"); N["m"]|=set(tiles.MATS()); N["o"]|=set(anchors.NAME)
B.append("/home/user/arc"); N["n"]|=names("npctype","type","/npcs"); B.remove("/home/user/arc"); N["m"]|=names("material","materialName","/tiles"); N["o"]|=names("object","objectName","/objects"); N["n"]|=names("npctype","type","/npcs"); mon=names("monstertype","type","/monsters")
mon|={l.strip() for l in open("/home/user/story/build/arcmon.txt")}
miss=set()
for f in glob.glob(O+"/dungeons/**/*.dungeon",recursive=True):
    for t in json.load(open(f))["tiles"]:
        for b in t.get("brush",[]):
            if b[0] in("front","back") and b[1] not in N["m"]: miss.add("material "+b[1])
            if b[0]=="object" and b[1] not in N["o"]: miss.add("object "+b[1])
            if b[0]=="npc" and b[1].get("typeName") not in N["n"]|mon: miss.add("npc "+str(b[1]))
for f in glob.glob(O+"/scripts/sfl/scene_*.config"):
    for e in json.load(open(f))["events"]:
        for a in e.get("act",[]):
            if a.get("spawn") in("npc","monster") and a["type"] not in N["n"]|mon: miss.add("spawn "+a["type"])
D=json.load(open(O+"/scripts/sfl/dialogs.config")); used=set()
for k,d in D.items():
    for e in d["entries"]:
        if e["node"] not in d["nodes"]: miss.add("dialog %s -> %s"%(k,e["node"]))
    for n,v in d["nodes"].items():
        for o in v.get("options",[])+[v]:
            if o.get("to") and o["to"] not in d["nodes"]: miss.add("dialog %s.%s -> %s"%(k,n,o["to"]))
for f in glob.glob(O+"/dungeons/**/*.dungeon",recursive=True)+glob.glob(O+"/scripts/sfl/scene_*.config"):
    for m in re.findall(r'"dialog(?:Id)?": ?"([^"]+)"',open(f).read()):
        if m not in D: miss.add("no dialog "+m)
print("\n".join(sorted(miss)) or "names ok")
