import re,sys,glob
sys.path.insert(0,'/home/user/tools/sbpak')
from sbpak import Pak
B='/mnt/user-data/uploads/211820/%s/contents.pak'
for i in ['1103027918','2611501999','754350883','729558042','779096734','807695810']:
    k=Pak(B%i); t=k.read('/interface/windowconfig/charcreation.config.patch').decode('utf-8','replace')
    print(i,k.meta.get('name'),re.findall(r'"path"\s*:\s*"(/speciesOrdering[^"]*)"[^}]*?"value"\s*:\s*("[^"]*"|\[[^\]]*\])',t))
k=Pak(B%'754350883')
for s in 'fenerox shadow skath fupeglaci thelusian fukirhos radien fumantizi nightar elduukhar slimeperson fuslimeperson veluu juux avali lamia saturn saturn2 satkyterran neko'.split():
    n='/species/%s.species.patch'%s
    if n not in k.files: print(s,'-'); continue
    t=k.read(n).decode('utf-8','replace')
    print('##',s,re.sub(r'\s+',' ',t)[:420])
a=Pak(B%'2997359288')
for s in 'spectwing gelsemis gilten arcanian'.split():
    print('##A',s,re.sub(r'\s+',' ',a.read('/species/%s.species.patch'%s).decode('utf-8','replace'))[:300])
print([n for n in a.files if 'charcreation' in n.lower()])
print('precursor terms'); 
c=[n for n in k.files if n.startswith('/codex/precursor')]
print(len(c)); 
for n in c[:3]: print(n, re.sub(r'\s+',' ',k.read(n).decode('utf-8','replace'))[:500])
