# usage: boot.sh [slot]  -- starts the game and enters it with the first character
S="python3 /home/user/tools/sb.py"; $S stop; rm -f /tmp/client${SBI}.out; $S start; rm -f /tmp/dead${SBI}
for i in $(seq 400); do sleep .25; grep -q "Fatal\|FATAL" /tmp/client${SBI}.out 2>/dev/null && touch /tmp/dead${SBI} && { $S log 8 rror; exit 1; }; kill -0 $(cat /tmp/client${SBI}.pid) 2>/dev/null || { [ $i -gt 8 ] && { $S log 8 aused; exit 1; }; }; grep -q "atlasNumCells" /tmp/client${SBI}.out 2>/dev/null && break; done
for i in $(seq 40); do sleep .7; kill -0 $(cat /tmp/client${SBI}.pid) 2>/dev/null || { $S log 8 aused; exit 1; }; $S shot /tmp/_b${SBI}.png; c=$(convert /tmp/_b${SBI}.png -crop 1x1+40+498 -format '%[fx:int(255*(r+g+b)/3)]' info:); [ "$c" -gt 180 ] && break; c2=$(convert /tmp/_b${SBI}.png -crop 20x12+14+492 -format '%[fx:int(255*maxima)]' info:); [ "$c2" -gt 200 ] && break; done
[ "$SBI" = 3 ] && sleep 6; $S x mousemove 106 498; sleep .2; $S x click 1; sleep 1.5; $S x mousemove 640 $((225+100*${1:-0})) click 1
for i in $(seq 100); do sleep .25; grep -q "BRIDGE init" /tmp/client${SBI}.out && break; done; sleep 1.5
$S lua 'return {player.worldId(),player.species()}'
