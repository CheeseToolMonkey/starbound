# full.sh "PRE|world|steps" ...: runs each case one after another in the already running instance $SBI
S="python3 /home/user/tools/sb.py"; i=0; rm -f /tmp/fu-*.png
for a in "$@"; do IFS='|' read -r PRE w steps <<< "$a"; $S lua "$PRE" >/dev/null; $S lua "player.stopLounging() player.warp('InstanceWorld:$w','beam') return 'ok'"; for t in $(seq 40); do sleep .3; $S lua "return player.worldId()" | grep -q ":$w" && break; done; sleep 2.5
 n=0; while [ -n "$steps" ]; do s="${steps%%;;*}"; [ "$s" = "$steps" ] && steps="" || steps="${steps#*;;}"; case "$s" in sleep*) $s;; shot) $S shot /tmp/fu-$i$n.png; n=$((n+1));; x\ *) $S $s;; *) $S lua "$s";; esac; done; i=$((i+1)); done
montage /tmp/fu-*.png -resize 640x360 -tile 2x -geometry +2+2 /tmp/full.png
