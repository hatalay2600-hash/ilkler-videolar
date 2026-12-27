import os,subprocess,random,math
from PIL import Image
for n in os.listdir('k'):
    pass
S={n[:-4]:Image.open('k/'+n).size for n in os.listdir('k')}
F={'anton':'anton','lilita':'lilita-one','brush':'caveat-brush','slab':'alfa-slab-one','abril':'abril-fatface','bebas':'bebas-neue'}
css=''.join(f"@font-face{{font-family:{k};src:url(node_modules/@fontsource/{v}/files/{v}-{s}-400-normal.woff2);unicode-range:{r}}}" for k,v in F.items() for s,r in(('latin','U+0000-00FF,U+0131,U+2000-206F'),('latin-ext','U+0100-0130,U+0132-02FF')))
def im(n,x,y,h,ek=''): w=h*S[n][0]/S[n][1]; return f'<image href="k/{n}.png" x="{x}" y="{y}" width="{w:.0f}" height="{h}" {ek}/>'
def T(s,x,y,b,f,r,ek=''): return f'<text x="{x}" y="{y}" font-family="{f}" font-size="{b}" fill="{r}" {ek}>{s}</text>'
R=random.Random(4); P=math.pi
def yildiz(cx,cy,a,b,n,c,rr=.18):
    q=[]
    for i in range(2*n): r=(a if i%2==0 else b)*(1+R.uniform(-rr,rr)); t=i*P/n; q.append(f'{cx+r*math.cos(t):.0f},{cy+r*math.sin(t):.0f}')
    return f'<polygon points="{" ".join(q)}" fill="{c}"/>'
K={}
# 1 yakın plan nesne, siyah-kırmızı
b='<defs><radialGradient id="g" cx=".5" cy=".5"><stop offset="0" stop-color="#ff5a2a" stop-opacity=".95"/><stop offset="1" stop-color="#ff2a10" stop-opacity="0"/></radialGradient><linearGradient id="m"><stop offset="0" stop-color="#0c0a0b"/><stop offset=".35" stop-color="#4b4142"/><stop offset="1" stop-color="#0a0809"/></linearGradient></defs><rect width="1080" height="1920" fill="#120d10"/>'
for i in range(9): x=i*130-30; h=R.randint(260,620); b+=f'<rect x="{x}" y="{1920-h-260}" width="126" height="900" fill="#1d1519"/>'+''.join(f'<rect x="{x+20+40*c}" y="{1920-h-220+70*r}" width="18" height="30" fill="#6e4a24" opacity="{R.choice([0,.8,.4])}"/>' for r in range(6) for c in range(2))
b+='<circle cx="640" cy="620" r="900" fill="url(#g)"/>'+yildiz(640,620,560,330,15,'#ff7a1a')+yildiz(640,620,430,250,13,'#ffc53a')+yildiz(640,620,270,160,11,'#fff3c4')
b+='<g transform="rotate(9 640 1000)" stroke="#0b0809" stroke-width="10" stroke-linejoin="round"><rect x="592" y="900" width="100" height="1200" fill="url(#m)"/><path d="M540 1010h204l-22 60h-160z" fill="url(#m)"/><path d="M500 905h284l-46 60h-192z" fill="#2c2425"/><rect x="505" y="420" width="274" height="488" rx="26" fill="#2c2425"/><path d="M480 424L642 300 804 424Z" fill="#3a3031"/><circle cx="642" cy="286" r="24" fill="#c9a24a"/><circle cx="642" cy="548" r="98" fill="#ff2a1c"/><circle cx="642" cy="548" r="60" fill="#ff8a70" stroke="none"/><circle cx="642" cy="778" r="98" fill="#12351f"/><path d="M642 548l-70-66m70 66l80-46m-80 46l-34 84m34-84l66 66M600 720l44 60 60-40m-60 40l-20 80" stroke-width="7" fill="none"/><path d="M560 640l-90-20 60 60zM790 520l110-60-60 100z" fill="#ff2a1c"/></g>'
for i in range(26): a=R.uniform(0,2*P); d=R.uniform(420,760); x=640+d*math.cos(a); y=620+d*math.sin(a); r=R.uniform(16,46); b+=f'<polygon points="{x:.0f},{y-r:.0f} {x+r*.7:.0f},{y+r*.6:.0f} {x-r*.5:.0f},{y+r*.4:.0f}" fill="{R.choice(["#e01f1f","#2a8f4a","#241c1d"])}" stroke="#000" stroke-width="4"/>'
b+=T('BİR AY',60,1330,250,'anton','#fff')+T('DAYANDI',60,1560,250,'anton','#fff')
K['1-lamba']=b
# 2 kesit
b='<defs><linearGradient id="s" x2="0" y2="1"><stop offset="0" stop-color="#17b3b0"/><stop offset="1" stop-color="#b8efd9"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#s)"/><circle cx="860" cy="330" r="90" fill="#fff6d0"/>'
b+='<path d="M0 640C200 560 300 610 520 620S900 560 1080 630V1920H0Z" fill="#c98a45"/><path d="M0 720C300 660 700 740 1080 690V1920H0Z" fill="#a96c33"/><path d="M0 1050C300 990 700 1090 1080 1010V1920H0Z" fill="#8a5227"/><path d="M0 1420C300 1370 700 1470 1080 1390V1920H0Z" fill="#6b3c1d"/>'
for i in range(150): b+=f'<ellipse cx="{R.randint(0,1080)}" cy="{R.randint(730,1900)}" rx="{R.randint(4,16)}" ry="{R.randint(3,9)}" fill="{R.choice(["#d9a05c","#5a3016","#7d4a24"])}" opacity=".55"/>'
oda=[(250,930,330,190),(760,1010,360,200),(300,1290,390,200),(800,1390,330,190),(420,1610,420,170)]
yol='M560 610V800Q560 900 330 920M560 800Q600 960 760 990M330 1000Q340 1150 300 1260M760 1080Q820 1200 800 1350M360 1350Q560 1360 760 1390M330 1380Q330 1500 420 1580'
b+=f'<path d="{yol}" stroke="#2a1408" stroke-width="112" fill="none" stroke-linecap="round"/><path d="{yol}" stroke="#4a2610" stroke-width="84" fill="none" stroke-linecap="round"/>'
def tavuk(x,y,s,f=1): return f'<g transform="translate({x} {y}) scale({s*f} {s})" stroke="#2a1408" stroke-width="5" stroke-linejoin="round"><path d="M-10 60v34m0 0l-16 8m16-8l14 8M22 60v34m0 0l-16 8m16-8l14 8" fill="none" stroke="#e08a1a" stroke-width="7"/><path d="M-80-20Q-70 70 10 66 74 60 66-10 64-70 40-78 14-84 8-46 0-10-36-16-60-20-80-56-96-40-80-20Z" fill="#fff"/><path d="M-40 8Q-10 40 26 12" fill="none"/><path d="M22-80q-4-26 12-18 4-20 16-4 14-6 6 22Z" fill="#e0312a"/><path d="M62-56l34 12-32 12Z" fill="#f2a01c"/><circle cx="44" cy="-54" r="6" fill="#111"/></g>'
for x,y,w,h in oda: b+=f'<path d="M{x-w/2} {y+h/2}V{y}Q{x-w/2} {y-h/2} {x} {y-h/2}T{x+w/2} {y}V{y+h/2}Z" fill="#ffb84a" stroke="#2a1408" stroke-width="14"/><path d="M{x-w/2+30} {y+h/2}V{y+10}Q{x-w/2+30} {y-h/2+30} {x} {y-h/2+30}T{x+w/2-30} {y+10}V{y+h/2}Z" fill="#ffd98a"/>'
b+=tavuk(300,980,1.0)+tavuk(720,1062,1.0,-1)+tavuk(850,1072,.8)+tavuk(240,1345,1.0,-1)+tavuk(390,1650,.95)+tavuk(840,1440,.9,-1)
b+='<ellipse cx="560" cy="612" rx="92" ry="30" fill="#1b0c04"/>'+tavuk(400,538,1.0)
b+=T('Tavuklar nerede?',540,380,124,'lilita','#fff','text-anchor="middle" stroke="#0b5557" stroke-width="22" paint-order="stroke" stroke-linejoin="round"')
K['2-yeralti']=b
# 3 boydan, açık buz
b='<defs><linearGradient id="s" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cfeaf7"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#s)"/><path d="M0 760l170-210 130 130 210-260 200 250 130-120 240 240v200H0Z" fill="#dcebf3"/><path d="M0 930l240-150 220 110 260-170 360 210v200H0Z" fill="#bcd8e6"/><rect y="980" width="1080" height="940" fill="#a9dcf0"/>'
for i in range(26): y=1000+i*i*1.35; b+=f'<path d="M{R.randint(-200,700)} {y:.0f}l{R.randint(200,700)} {R.randint(-14,14)}" stroke="#fff" stroke-width="{3+i*.35:.1f}" opacity=".75"/>'
b+='<path d="M-20 1690Q500 1560 1100 1600M-20 1740Q500 1640 1100 1690" stroke="#5fb2d2" stroke-width="10" fill="none"/>'
kem=lambda x,y,a:f'<g transform="translate({x} {y}) rotate({a})" stroke="#4b3a2a" stroke-width="7"><path d="M-125-14Q0 4 125-14q42-26 46 8 26 22-6 38-18 20-44-4Q0 14-121 28q-26 24-44 4-32-16-6-38 4-34 46-8Z" fill="#fff8e6"/></g>'
for i in range(40): b+=f'<circle cx="{R.randint(0,1080)}" cy="{R.randint(0,1500)}" r="{R.randint(3,10)}" fill="#fff" stroke="#bfe0ee"/>'
h=1190; w=h*S['avci'][0]/S['avci'][1]
b+=f'<g transform="rotate(-9 700 1500)">'+im('avci',470,430,h)+'</g><g transform="translate(722 1622) rotate(-6) scale(.6)">'+kem(0,0,0)+'</g><g transform="translate(955 1588) rotate(-8) scale(.6)">'+kem(0,0,0)+'</g>'
b+=''.join(T(s,60,y,q,'brush','#0f3550') for s,y,q in(('Ayağına',400,120),('kemik',540,165),('bağladı',660,130)))
K['3-paten']=b
# 4 ikiye bölünmüş
b='<rect width="1080" height="1920" fill="#ff7fa8"/><path d="M640 0H1080V1920H440Z" fill="#118a84"/>'
b+=''.join(f'<circle cx="{x}" cy="{y}" r="16" fill="#ff9dbd"/>' for x in range(30,560,90) for y in range(60,1920,90) if x<620-y*.104)+''.join(f'<path d="M{x} {y}h40" stroke="#1da39b" stroke-width="12"/>' for x in range(560,1100,100) for y in range(40,1920,80) if x>680-y*.104)
b+='<clipPath id="a"><path d="M0 0H640L440 1920H0Z"/></clipPath><clipPath id="c"><path d="M640 0H1080V1920H440Z"/></clipPath>'
b+=f'<g clip-path="url(#a)">{im("comlekci",-170,300,1000)}</g><g clip-path="url(#c)">{im("tuccar",430,430,1000)}</g><path d="M640 0L440 1920" stroke="#fff" stroke-width="18"/>'
b+='<rect y="1290" width="1080" height="630" fill="#ffe14a"/><path d="M0 1290l70-34 60 40 80-46 70 44 90-38 70 36 80-44 70 46 90-40 80 38 70-44 90 42 60-36 100 40V1330H0Z" fill="#ffe14a"/>'
b+=T('kile yazıp',540,1440,84,'slab','#c2255c','text-anchor="middle"')+T('BOŞANDILAR',540,1590,122,'slab','#2b1230','text-anchor="middle"')
K['4-bosanma']=b
# 5 kuşbakışı
b='<rect width="1080" height="1920" fill="#1f5b3a"/>'+''.join(f'<g transform="translate({x+(90 if (y//180)%2 else 0)} {y})"><path d="M0-70L70 0 0 70-70 0Z" fill="#2a6f48"/><path d="M0-34L34 0 0 34-34 0Z" fill="#c9a24a" opacity=".55"/></g>' for x in range(0,1200,180) for y in range(0,2000,180))
b+='<ellipse cx="560" cy="1010" rx="500" ry="500" fill="#0c2a1a" opacity=".45"/><circle cx="540" cy="960" r="490" fill="#d9a441"/><circle cx="540" cy="960" r="462" fill="#f6e7c4"/>'+''.join(f'<g transform="rotate({a} 540 960)"><path d="M540 520q34 34 0 70-34-36 0-70Z" fill="#b3352c"/><circle cx="540" cy="612" r="9" fill="#1f5b3a"/></g>' for a in range(0,360,20))
b+='<path d="M840 860q190-20 170 100-20 110-180 90" fill="none" stroke="#fffaf0" stroke-width="44"/><circle cx="540" cy="960" r="335" fill="#fffaf0" stroke="#c9b48a" stroke-width="6"/><circle cx="540" cy="960" r="296" fill="#3a1d10"/><circle cx="540" cy="960" r="296" fill="none" stroke="#8a5a34" stroke-width="16"/><path d="M330 850q60-90 160-110" stroke="#a87246" stroke-width="12" fill="none" stroke-linecap="round" opacity=".7"/>'
b+=T('padişah',540,955,118,'abril','#f6e7c4','text-anchor="middle"')+T('yasakladı',540,1065,106,'abril','#ffb03a','text-anchor="middle"')
K['5-kahve']=b
# 6 dev yüz + ses dalgası
b='<rect width="1080" height="1920" fill="#5b2fc9"/>'+''.join(f'<circle cx="300" cy="1010" r="{r}" fill="none" stroke="{c}" stroke-width="46"/>' for r,c in zip(range(1500,100,-130),['#6b3fda','#7a4fe6']*9))
b+=im('sair',-40,560,1400)
b+='<rect x="-100" y="1330" width="1300" height="260" fill="#d7ff3e" transform="rotate(-4 540 1460)"/><rect x="-100" y="1585" width="1300" height="600" fill="#5b2fc9" transform="rotate(-4 540 1460)"/>'
b+=f'<g transform="rotate(-4 540 1460)">{T("KENDİNİ HİÇ DUYAMADI",540,1508,138,"bebas","#1c0b4a","text-anchor=middle textLength=980 lengthAdjust=spacingAndGlyphs".replace("=middle",chr(61)+chr(34)+"middle"+chr(34)).replace("=980","=\"980\"").replace("=spacingAndGlyphs","=\"spacingAndGlyphs\""))}</g>'
K['6-ses']=b
os.makedirs('c',exist_ok=True)
for n,b in K.items():
    open(n+'.html','w').write(f'<meta charset=utf8><style>*{{margin:0}}{css}</style><svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">{b}</svg>')
    subprocess.run(['google-chrome','--headless','--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--window-size=1080,1920','--virtual-time-budget=3000',f'--screenshot=c/{n}.png',f'{n}.html'],capture_output=True)
