a=$1; shift; cd /home/claude/$a/video; rm -rf build; npx remotion bundle --log=error --out-dir=build >/dev/null 2>&1; rm -f /tmp/k_${a}_*.png
for k in "$@"; do npx remotion still build Video /tmp/k_${a}_$(printf %04d $k).png --frame=$k --scale=0.4 --log=error --browser-executable=/usr/bin/google-chrome 2>&1 | grep -iE "error" | head -2; done
python3 - $a <<'P'
import cv2,glob,numpy as np,sys
L=[cv2.imread(x) for x in sorted(glob.glob(f'/tmp/k_{sys.argv[1]}_*.png'))];n=8
while len(L)%n: L.append(np.zeros_like(L[0]))
cv2.imwrite(f'/tmp/{sys.argv[1]}.jpg',np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))
P
