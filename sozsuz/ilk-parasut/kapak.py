import sys; sys.argv=['x']
from film import *
F='/home/claude/kapakis/node_modules/@fontsource/anton/files/anton-latin-400-normal.woff2'
cv2.imwrite('kp.png',kr('yut',7)); cv2.imwrite('kp_s.jpg',sehir(1.15,.5,.60))
T=lambda s,y,b,c:f'<text x="540" y="{y}" font-family="B" font-size="{b}" text-anchor="middle" fill="{c}" stroke="#fff" stroke-width="30" paint-order="stroke" stroke-linejoin="round" letter-spacing="4">{s}</text>'
isn=''.join(f'<path d="M540 1000L{540+1700*math.cos(a):.0f} {1000+1700*math.sin(a):.0f}L{540+1700*math.cos(a+.13):.0f} {1000+1700*math.sin(a+.13):.0f}Z" fill="#ffe14a"/>' for a in np.arange(0,6.28,.2618))
ip=lambda x,y0,y1:f'<path d="M{x} {y0}V{y1}" stroke="#170d12" stroke-width="62" stroke-linecap="round"/><path d="M{x} {y0}V{y1}" stroke="#c98d4a" stroke-width="42" stroke-linecap="round"/>'+''.join(f'<path d="M{x-18} {y}l36 26" stroke="#8a5a2a" stroke-width="7"/>' for y in range(y0+10,y1-20,46))
open('kapak.html','w').write(f'''<meta charset=utf8><style>*{{margin:0}}@font-face{{font-family:B;src:url(file://{F})}}</style><svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs><linearGradient id="m" x2="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset=".35" stop-color="#fff"/></linearGradient><mask id="k"><rect y="1080" width="1080" height="840" fill="url(#m)"/></mask></defs><rect width="1080" height="1920" fill="#ffc400"/>{isn}
<image href="kp_s.jpg" width="1080" height="1920" mask="url(#k)"/>
<image href="kp.png" x="-390" y="520" width="1290" height="1290"/>
<g transform="translate(-150 1450) scale(3.0 2.6)"><image href="sepet.png" width="280" height="200"/></g>
{ip(905,0,880)}{ip(915,1110,1900)}
<path d="M905 860l-40 60M905 860l0 84M905 860l42 58M915 1150l-42-66M915 1150l0-80M915 1150l40-62" stroke="#170d12" stroke-width="16" stroke-linecap="round"/><path d="M905 860l-40 60M905 860l0 84M905 860l42 58M915 1150l-42-66M915 1150l0-80M915 1150l40-62" stroke="#e0a860" stroke-width="7" stroke-linecap="round"/>
<g transform="translate(640 1130) rotate(-16) scale(.78)"><image href="bicak.png" x="-60" y="-100" width="620" height="200"/></g>
{T('NO BACKUP',490,230,'#d81e2c')}</svg>''')
subprocess.run(['google-chrome','--headless','--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--window-size=1080,1920','--virtual-time-budget=3000','--screenshot=kapak.png','kapak.html'],capture_output=True)
q=cv2.imread('kapak.png'); cv2.imwrite('Ilk_Parasut_kapak.jpg',q,[1,93]); cv2.imwrite('/tmp/kp5.jpg',np.hstack([cv2.resize(q,(540,960)),cv2.copyMakeBorder(cv2.resize(q[240:1680],(405,540)),210,210,20,0,cv2.BORDER_CONSTANT)]))
