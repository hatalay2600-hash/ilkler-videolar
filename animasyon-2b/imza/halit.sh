# sh halit.sh <konu> : kosedeki Halit'i cizer (<konu>/h.json -> <konu>/hal/h). 40 sn = 35-45 dk, arka planda calistir.
cd "$(dirname "$0")"; D=${DEPO:-/home/claude/ilkler-videolar}; python3 $D/animasyon-3d/halit3d.py "$PWD/$1/h.json" "$PWD/$1/hal" > $1/hal.log 2>&1; echo BITTI > $1/hal_bitti
