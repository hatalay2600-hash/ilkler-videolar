import sys; sys.argv=['x']
from film import *
F='/home/claude/kapakis/node_modules/@fontsource/rubik-mono-one/files/rubik-mono-one-latin-400-normal.woff2'
yl=lambda cx,cy,R,rr,n,c:'<path d="M'+' L'.join(f'{cx+(R if i%2 else rr)*(1+.14*math.sin(i*2.7))*math.cos(i*math.pi/n):.0f} {cy+(R if i%2 else rr)*(1+.14*math.sin(i*2.7))*math.sin(i*math.pi/n):.0f}' for i in range(2*n))+f'Z" fill="{c}" stroke="#170d12" stroke-width="13" stroke-linejoin="round"/>'
T=lambda s,y,b:f'<text x="540" y="{y}" font-family="B" font-size="{b}" text-anchor="middle" fill="#fff" stroke="#4a0630" stroke-width="34" paint-order="stroke" stroke-linejoin="round">{s}</text>'
nk=''.join(f'<circle cx="{(i%9)*135+(68 if (i//9)%2 else 0)}" cy="{(i//9)*118}" r="{13+(i//9)*1.2:.0f}" fill="#ff86bd" opacity=".55"/>' for i in range(9*17))
open('kapak.html','w').write(f'''<meta charset=utf8><style>*{{margin:0}}@font-face{{font-family:B;src:url(file://{F})}}</style><svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><rect width="1080" height="1920" fill="#f0338a"/>{nk}<ellipse cx="540" cy="1760" rx="900" ry="300" fill="#a3125a"/>
{yl(800,1330,360,190,11,'#fff')}{yl(800,1330,255,130,11,'#30d6f0')}
<image href="c_a.png" x="235" y="1345" width="187" height="204"/><image href="c_a.png" x="450" y="1345" width="187" height="204"/>
<g transform="translate(430 1035) rotate(-7) scale(1.75)"><image href="c_k.png" x="-250" y="-230" width="500" height="460"/></g>
<g transform="translate(790 1300) rotate(-38)"><image href="bam0.png" x="-290" y="-62" width="300" height="64" transform="rotate(-9) scale(1.25)"/></g><g transform="translate(850 1360) rotate(24)"><image href="bam0.png" x="-10" y="-40" width="300" height="64" transform="scale(1.1)"/></g>
{T('TOO',420,180)}{T('LOUD!',578,180)}</svg>''')
subprocess.run(['google-chrome','--headless','--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--window-size=1080,1920','--virtual-time-budget=3000','--screenshot=kapak.png','kapak.html'],capture_output=True)
q=cv2.imread('kapak.png'); cv2.imwrite('Bambudan_Havai_Fisege_kapak.jpg',q,[1,93]); cv2.imwrite('/tmp/kp6.jpg',np.hstack([cv2.resize(q,(540,960)),cv2.copyMakeBorder(cv2.resize(q[240:1680],(405,540)),210,210,20,0,cv2.BORDER_CONSTANT)]))
