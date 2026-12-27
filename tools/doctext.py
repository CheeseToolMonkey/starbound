import json,sys
raw=json.load(open(sys.argv[1]))
t="".join(x.get("text","") for x in raw) if isinstance(raw,list) else str(raw)
open("/home/user/outline_raw.txt","w").write(t)
try:
    d=json.loads(t); print({k:(type(v).__name__, len(str(v))) for k,v in d.items()})
except Exception as e: print("not json",e,len(t))
