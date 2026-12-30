#!/bin/bash
# Imza tarzi (cizgi roman) bir kez kurar. Depo klasorunden: bash animasyon-2b/imza/kur.sh   Sonra /home/claude/imza icinde calis.
set -e; S=$(cd "$(dirname "$0")" && pwd); D=$(cd "$S/../.." && pwd); H=${IMZA:-/home/claude/imza}; X=${SFX:-/home/claude/sfx}
python3 -c "import skia,cv2,numpy" 2>/dev/null || pip install -q --break-system-packages skia-python opencv-python-headless numpy
mkdir -p $H $X; cp -r "$S"/. $H/
[ -d $X/sfx-kit ] || git clone -q --depth 1 https://github.com/wyzowl/sfx-kit $X/sfx-kit
[ -d $X/Meta-open-sound ] || git clone -q --depth 1 https://github.com/facebookincubator/Meta-open-sound $X/Meta-open-sound
[ "$1" = halitsiz ] || bash $D/animasyon-3d/kur.sh
cd $H && python3 film_ornek.py dene 0.5,2.5 2 && YON=yatay python3 film_ornek.py dene 0.5,2.5 1 && echo "Imza tarz hazir: $H (deneme karesi /tmp/a.jpg)"
