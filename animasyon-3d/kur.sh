#!/bin/bash
# Karakter sistemini kurar (bir kez, ~2-4 dk). Depo klasöründen: bash animasyon-3d/kur.sh
set -e; S=$(cd "$(dirname "$0")" && pwd); M=/home/claude/makehumancommunity/makehuman
python3 -c "import bpy,cv2,OpenEXR,scipy" 2>/dev/null || pip install -q --break-system-packages bpy opencv-python-headless OpenEXR scipy pillow
mkdir -p /home/claude/toon /home/claude/canli; cp "$S"/*.py /home/claude/toon/; cp "$S"/insan.py /home/claude/canli/
[ -d $M/makehuman/data/targets ] || { mkdir -p $(dirname $M); git clone -q --depth 1 https://github.com/makehumancommunity/makehuman $M; }
echo "Hazır. Karakter adları: /home/claude/toon/karakterler.py"
