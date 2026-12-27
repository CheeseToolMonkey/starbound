import json,os,sys
v=json.load(open("/mnt/user-data/uploads/Starbound/_storymod_tmp/vanilla_index.json"))
P="/home/user/osb/run/assets/packed"
n=0
for f in v["files"]:
    if f.endswith((".ogg",".wav")):
        p=P+f; os.makedirs(os.path.dirname(p),exist_ok=True)
        if not os.path.exists(p): os.link("/home/user/osb/silent.ogg",p) if n%60000 else open(p,"wb").write(open("/home/user/osb/silent.ogg","rb").read()); n+=1
json.dump(v["meta"],open(P+"/_metadata","w"))
print("audio stubs",n,"missing",sum(not os.path.exists(P+f) for f in v["files"]))
d=json.load(open("/mnt/user-data/uploads/Starbound/_storymod_tmp/fu_index.json"))
R="/home/user/sayterdarkwynd/frackinuniverse"; F="/home/user/osb/fupak"; m=0
for f in d["files"]:
    p=F+f
    if os.path.exists(p): continue
    s=R+f
    if os.path.exists(s):
        os.makedirs(os.path.dirname(p),exist_ok=True); os.link(s,p); m+=1
json.dump(d["meta"],open(F+"/_metadata","w"))
print("fu linked",m,"missing",[f for f in d["files"] if not os.path.exists(F+f)][:10])
