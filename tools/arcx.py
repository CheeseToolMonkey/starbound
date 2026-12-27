"""read-only unpack of the parts of Arcana used as design reference"""
import sys,os,re; sys.path.insert(0,"/mnt/project-files/story-mod/tools"); import sbpak
p=sbpak.Pak("/mnt/user-data/uploads/211820/2359135864/contents.pak"); out="/home/user/arc"; n=0
for k in p.files:
    if re.match(r"/(dungeons|tiles|tilesets|objects|parallax|monsters/boss|biomes|projectiles/boss|instance_worlds|vehicles|behaviors)",k) and ".." not in k:
        d=out+k; os.makedirs(os.path.dirname(d),exist_ok=True); open(d,"wb").write(p.read(k)); n+=1
print(n)
