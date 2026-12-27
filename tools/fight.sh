# fight.sh phase seconds mode -- autoplay from a phase; prints status, keeps screenshots
S="python3 /home/user/tools/sb.py"
$S lua "AUTO='${3:-kill}' world.sendEntityMessage('sfl_director','sfl_skip',$1) return 'go'"
n=$(( $2/4 )); for i in $(seq $n); do sleep 3.6; $S shot /tmp/f$i.png; $S lua 'local h=world.sendEntityMessage(player.id(),"sfl_hudget"):result() local s=h.ship or {hull=-1,shield=-1} return string.format("hull %.0f shield %.0f | %s %.2f | x %.0f", s.hull,s.shield,(h.objective or {}).text or "",(h.objective or {}).progress or -1, entity.position()[1])'; done
