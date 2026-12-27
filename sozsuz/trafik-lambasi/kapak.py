import sys; sys.argv=['x']
from film import *
F='/home/claude/kapakis/node_modules/@fontsource/bangers/files/bangers-latin-400-normal.woff2'
import glob
cv2.imwrite('kp_pol.png',is_yuz(kr('isli',3)))
r=np.random.default_rng(4)
bul_=''.join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="{c}" stroke="#170d12" stroke-width="12"/>' for x,y,q,c in ((250,1240,190,'#ff9a2e'),(860,1230,200,'#ff7a1e'),(540,1180,220,'#ffb63e')))
yl=lambda R,rr,n,c:'<path d="M'+' L'.join(f'{540+(R if i%2 else rr)*(1+.12*math.sin(i*2.3))*math.cos(i*math.pi/n):.0f} {1180+(R if i%2 else rr)*(1+.12*math.sin(i*2.3))*math.sin(i*math.pi/n):.0f}' for i in range(2*n))+f'Z" fill="{c}" stroke="#170d12" stroke-width="12" stroke-linejoin="round"/>'
T=lambda s,y,b,c:f'<text x="540" y="{y}" font-family="B" font-size="{b}" text-anchor="middle" fill="{c}" stroke="#1c0f2c" stroke-width="34" paint-order="stroke" stroke-linejoin="round" letter-spacing="4">{s}</text>'
open('kapak.html','w').write(f'''<meta charset=utf8><style>*{{margin:0}}@font-face{{font-family:B;src:url(file://{F})}}</style><svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs><radialGradient id="g" cx=".5" cy=".55" r=".75"><stop offset="0" stop-color="#b58cff"/><stop offset=".5" stop-color="#6a3fc4"/><stop offset="1" stop-color="#2c1660"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#g)"/><image href="pano-gece.png" x="-1300" y="-20" width="3240" height="1000" opacity=".30"/>
{yl(820,470,15,'#8dff5a')}{yl(620,390,13,'#f4ffd0')}
<image href="kp_pol.png" x="-110" y="475" width="1300" height="1300"/>
<path d="M0 1500H1080V1920H0Z" fill="#1c0f2c"/>{''.join(f'<rect x="{-60+(j%2)*90+i*180}" y="{1512+j*104}" width="168" height="92" rx="20" fill="{["#4a3a78","#5a4690","#3f3068"][(i*2+j)%3]}"/>' for j in range(4) for i in range(7))}
<g transform="translate(240 1370) rotate(-24)"><image href="fenk.png" x="-200" y="-225" width="400" height="450"/></g><g transform="translate(830 1430) rotate(18)"><image href="kol.png" x="-235" y="-55" width="470" height="110"/></g>
{T('WHO DID THIS?!',430,168,'#8dff5a')}</svg>''')
subprocess.run(['google-chrome','--headless','--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--window-size=1080,1920','--virtual-time-budget=3000','--screenshot=kapak.png','kapak.html'],capture_output=True)
q=cv2.imread('kapak.png'); cv2.imwrite('Ilk_Trafik_Lambasi_kapak.jpg',q,[1,93]); cv2.imwrite('/tmp/kp4.jpg',np.hstack([cv2.resize(q,(540,960)),cv2.copyMakeBorder(cv2.resize(q[240:1680],(405,540)),210,210,20,0,cv2.BORDER_CONSTANT)]))
