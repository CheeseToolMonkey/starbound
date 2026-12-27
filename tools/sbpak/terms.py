import re,sys,collections
sys.path.insert(0,'/home/user/tools/sbpak')
from sbpak import Pak
B='/mnt/user-data/uploads/211820/%s/contents.pak'
terms='诺瓦人 诺瓦 星之子 先驱者 先驱 先行者 影裔 夜族 鼠人 蚁族 羊蹄人 费涅罗 耳廓狐 斯卡斯 斯卡 曼提兹 螳螂 辐光 拉迪恩 埃尔杜卡 法里图 维鲁 蛇人 萨杜恩 羽族 培育者 毁灭者 古人 远古 守护者 莱西亚 莱塞亚 莱瑟亚'.split()
for i in ['807695810','754350883','1103027918']:
    k=Pak(B%i); c=collections.Counter()
    for n in k.files:
        if n.endswith(('.png','.ogg','.wav')): continue
        t=k.read(n).decode('utf-8','ignore')
        for w in terms: c[w]+=t.count(w)
    print(i,dict((w,v) for w,v in c.most_common() if v))
k=Pak(B%'754350883')
for d in ['skath','radien','mantizi','nightar','elduukhar','veluuish','kirhos','shadow','pharitu','fupeglaci','thelusian']:
    ns=[n for n in sorted(k.files) if n.startswith('/codex/%s/'%d)][:2]
    for n in ns: print(n, re.sub(r'\s+',' ',k.read(n).decode('utf-8','ignore'))[:330])
for s in ['skath','radien','fumantizi','elduukhar','veluu','juux','saturn','saturn2']:
    t=k.read('/species/%s.species.patch'%s).decode('utf-8','ignore'); 
    m=re.search(r'"value"\s*:\s*"([^"]{25,160})',t); print(s,'|',m and m.group(1).replace('\\n',' ')[:150])
n=[n for n in k.files if 'letheiafleet' in n]; print(n)
for x in n[:2]: print(k.read(x).decode('utf-8','ignore')[:600])
print([n for n in k.files if 'mantizi' in n and 'race' in n][:5])
