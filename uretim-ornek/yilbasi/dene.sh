cd /home/claude/y; q=$1; o=$2; shift 2
for s in "$@"; do t=$SECONDS; timeout 2400 python3 s30.py $s $q $o 2>&1 | grep -E "Error|line " ; echo "$s $((SECONDS-t))s $(date +%T)"; done
