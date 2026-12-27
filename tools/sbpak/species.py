import re,sys,glob
sys.path.insert(0,'/home/user/tools/sbpak')
from sbpak import Pak
for p in sorted(glob.glob('/mnt/user-data/uploads/211820/*/contents.pak')):
    try: k=Pak(p)
    except Exception as e: print(p,'ERR',e); continue
    print('=====',p.split('/')[-2],k.meta.get('name'),k.meta.get('version'),len(k.files))
    sp=[n for n in k.files if re.match(r'/species/[^/]+\.species(\.patch)?$',n)]
    for n in sp:
        t=k.read(n).decode('utf-8','replace')
        if n.endswith('.species'):
            m=re.search(r'"kind"\s*:\s*"([^"]+)"',t); ti=re.search(r'"title"\s*:\s*"([^"]+)"',t)
            print('  SPECIES',n,m and m.group(1),ti and ti.group(1))
        else:
            ti=re.search(r'charCreationTooltip/title"\s*,\s*"value"\s*:\s*"([^"]+)"',t)
            print('  patch',n,ti.group(1) if ti else '')
    cc=[n for n in k.files if 'charcreation' in n.lower()]
    print('  cc',cc)
    q=[n for n in k.files if n.endswith('.questtemplate') or n.endswith('.questtemplate.patch')]
    print('  quests',len(q),q[:4])
