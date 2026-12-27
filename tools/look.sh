# look.sh world flags points... : boot, then take pictures
W=$1; F=$2; shift 2; cd /home/user; bash /tmp/go.sh $W "$F" "pulse=1"; python3 /tmp/tour.py "$@"; python3 /home/user/tools/sb.py log 8 "Error|Failed to place" | cut -c1-260
