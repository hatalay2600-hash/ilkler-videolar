import json,glob,re
D=glob.glob('/tmp/claude-tool-results/*/')[0]
V=[]
for k in ('d619046b','7f72a17f','522592e5','1dcafcc4','f48371f9'):
    V+=json.load(open(glob.glob(D+f'*{k}.txt')[0]))['videos']
def sn(d):
    h=re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?$',d).groups(); return sum(int(x or 0)*m for x,m in zip(h,(3600,60,1)))
S=[v for v in V if v['videoType']=='short' and 'toybox' not in v['title'].lower()]
L=[v for v in V if v['videoType']=='long' and v['publishedAt']>'2026-11-10' and 'yapıyorum' not in v['title']]
print('shorts',len(S),sum(sn(v['duration']) for v in S)/60,'uzun',len(L),sum(sn(v['duration']) for v in L)/60)
print('en eski',min(v['publishedAt'] for v in S))
# M ana durak 45sn, O orta 18sn, H hizli 7sn
B={
"1. One Stick":"taş alet H;el baltası O;ateş M;mızrak O;yapıştırıcı O;takı O;deniz yolculuğu H;ip H;ok yay O;mağara resmi M",
"2. Cold":"iğne M;kıyafet H;heykel H;flüt M;ameliyat M;köpek+hasta yavru M;çömlek O;bira O",
"3. Somebody Has to Stay":"göbeklitepe H;ekmek M;tarım O;sürü O;kedi O;tekne O;kapısız ev M;ayna O;dokuma H;dişe delik O;şarap H",
"4. The Stone That Melted":"metal M;peynir O;mumya H;yelken H;sulama H;altın O;şehir H;sakız O;ayakkabı O;matkap O",
"5. Wet Clay":"at M;tekerlek M;saban H;mühür H;yazı M;kuşim O;kılıç O;tunç H;cam O;okul M;kanun O;imparator H;yazar O;şaka M;şikayet M;reçete O;ur oyunu H;senet H;destan O;aşk şiiri H;yemek tarifi O;ninni O;lir H",
"6. Under the Sun":"elbise O;papirüs O;piramit M;diş hekimi H;kadın hekim H;bal O;makyaj O;saat H;yıldız yılbaşı H;barış M;grev M;bahane O;saç jölesi M;protez O;gülen surat H;sabun O;köprü H;tarak cümlesi O;nota H",
"7. In Your Pocket":"pantolon O;sikke M;dünya haritası O;babil yılbaşı O;biberon O;kemik paten O;445 gün O;otomat M;kedi tasması H;pompei duvarı M;doğum günü H;theon M;çorap H;diş macunu M;tuvalet kağıdı O;kağıt para O;tavşan reklam O;pusula O;şemsiye H;çatal bıçak H",
"8. The Copy Machine":"el cezeri robot O;onfim M;gözlük O;saat kulesi H;gutenberg M;leonardo cv O;çikolata H;dondurma H;gazete O",
"9. Fire in a Box":"buhar M;paratoner O;balon koyun M;aşı O;pil O;fotoğraf+ilk insan M;telgraf H;anestezi M;babbage O;telefon O;ampul+akımlar M;araba+bertha M;röntgen O;sinema O;hız cezası O;radyo H;kan nakli O;uçuş M;yılbaşı topu O",
"10. Opening the Body":"penisilin M;organ nakli O;kalp pili O;kalp nakli M;yapay kalp H;dna O;tüp bebek O;klon O;genom H;gen düzenleme O;kök hücre H;yapay hücre H;protein H",
"11. Small Lights":"televizyon O;lego O;mikroçip O;internet M;e-posta H;cep telefonu O;web sitesi H;yapay zeka O;sürücüsüz araba O;beyin çipi O;samoa O",
"12. Looking Back":"uydu O;laika O;gagarin M;uzay yürüyüşü O;ay M;mars H;uzay teleskobu O;dış gezegen H;kara delik O;çekim dalgası H;roket inişi O;webb O;karanlık madde H;karanlık enerji H;evren haritası H;şişme H;büyük patlama M"}
w={'M':45,'O':18,'H':7};T=0;N=0;c={'M':0,'O':0,'H':0}
for k,v in B.items():
    x=[i.strip().rsplit(' ',1) for i in v.split(';')]; s=sum(w[b] for _,b in x)+12
    for _,b in x:c[b]+=1
    T+=s;N+=len(x);print(k,len(x),f'{s//60}:{s%60:02d}')
T+=60; print('toplam',N,c,T/60,'dk','karakter ~',round(T*2.45*5.3))
a=json.load(open(glob.glob(D+'*7bd8d591.txt')[0]))
print([r for r in a['rows'] if r[0] in('pM1SPvgNSio','hQSy2oDg-io','i52M_ExhG2I')])
