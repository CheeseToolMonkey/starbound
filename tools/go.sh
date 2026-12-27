# go.sh world flags : boot slot and enter a story world
S="python3 /home/user/tools/sb.py"; bash /home/user/tools/boot.sh >/tmp/boot$SBI.txt 2>&1 || { grep -m6 "aused by\|Fatal\|rror" /tmp/client$SBI.out | cut -c1-400; exit 1; }
sleep 1; $S x mousemove 981 98 click 1; sleep .5; $S x mousemove 981 98 click 1; $S lua "player.setProperty('sfl',{started=false,copilot='wrench',flags={$2},arms={levels={$3},salvage=300,main='pulse'}}) player.warp('InstanceWorld:$1','beam') return 1"; for t in $(seq 60); do sleep .4; $S lua "return player.worldId()" | grep -q ":$1:" && break; done; sleep 3
