# par.sh "world phase seconds mode" ...  -- one build, then up to 3 game instances side by side; results in /tmp/p<i>.txt and /tmp/p<i>.png
cd /home/user/story/build; for i in "" 1 2; do SBI=$i python3 /home/user/tools/sb.py stop; done; python3 build.py || exit 1
one(){ export SBI=$1; sleep $(( ${1:-0}*4 )); n=${1:-0}; set -- $2; S="python3 /home/user/tools/sb.py"; bash /home/user/tools/boot.sh >/dev/null 2>&1
 $S lua "player.stopLounging() player.warp('InstanceWorld:$1','beam') return 'ok'" >/dev/null; for k in $(seq 40); do sleep .3; [ "$(grep -c 'BRIDGE init world Inst' /tmp/client$SBI.out)" -gt 0 ] && break; done; sleep 3
 [ "${2:-0}" -gt 0 ] && $S lua "AUTO='${4:-kill}' world.sendEntityMessage('sfl_director','sfl_skip',$2) return 'skip'"
 rm -f /tmp/p$n-*.png; m=$(( ${3:-12}/4 )); for k in $(seq $m); do sleep 3.4; $S shot /tmp/p$n-$k.png; $S lua 'local h=world.sendEntityMessage(player.id(),"sfl_hudget"):result() or {} local s=h.ship or {hull=-1,shield=-1} local b=world.sendEntityMessage("sfl_director","sfl_battle"):result() return string.format("%s | hull %.0f sh %.0f | %s %.2f | x %.0f", player.worldId():sub(15,30), s.hull,s.shield,(h.objective or {}).text or "",(h.objective or {}).progress or -1, entity.position()[1])'; done
 $S log 15 "\[Error\]|xception|LuaE|\[Warn\]" | grep -v -i "discord\|steam" ; }
i=0; for a in "$@"; do k=$i; [ $k = 0 ] && k=""; one "$k" "$a" > /tmp/p$i.txt 2>&1 & i=$((i+1)); done; wait
for j in $(seq 0 $((i-1))); do echo "== $j"; cat /tmp/p$j.txt; ls /tmp/p$j-*.png | sort -V | awk 'NR%2==0' | head -4 | xargs -I{} echo {} ; done | grep -v "^/tmp"
montage $(for j in $(seq 0 $((i-1))); do ls /tmp/p$j-*.png | sort -V | awk -v n=$(ls /tmp/p$j-*.png | wc -l) 'NR==int(n/3)+1||NR==n'; done) -resize 640x360 -tile 2x -geometry +2+2 /tmp/par.png
