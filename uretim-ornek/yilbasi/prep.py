import json,re,subprocess,glob,os,shutil
T={
'samoa':["Samoa'da 30{1} Aralık 2011{4} hiç yaşanmadı!","Perşembe gecesi yattılar, cumartesi sabahı uyandılar.","Ada günü en son bitirenlerdendi, Avustralya'yla arası neredeyse bir gündü.","Biri cuma çalışırken öbürü cumartesi tatilinde.","Devlet de tarih çizgisini adanın öbür yanına aldı.","775{4} kişinin doğum günü yok oldu!","İşçiler de çalışmadıkları cumanın parasını aldı.","Bir gecede yeni yıla ilk girenlerden oldular.","Sen takvimden hangi günü silerdin?"],
'sezar':["Bu yıl tam 445{4} gün sürdü!","Milattan önce 46,{2} Roma.","Takvim öyle kaymış ki hasat bayramı hasada denk gelmiyor.","Rahipler araya ay eklemeyi unutmuş, bazen de işlerine gelmemiş.","Sezar, İskenderiyeli gökbilimci Sosigenes'e danışıyor, yıla 3{1} ay birden ekliyor.","Yıl bitmek bilmiyor!","Adı da karışıklık yılı kalıyor.","Sonra yeni takvim 1{1} Ocak'ta başlıyor.","Yılbaşını 1{1} Ocak'ta kutlamamız oradan geliyor.","Bu yıl 80{1} gün daha uzasa ne yapardın?"],
'tokat':["Babil'de yılbaşında kral tokat yiyordu!","Hem de başrahipten, tapınağın içinde.","Kutlama baharda, 11{2} gün sürüyor.","Beşinci gün kralın tacını, asasını alıyorlar.","Rahip yanağına vuruyor, kulağından çekip tanrı Marduk'un önünde diz çöktürüyor.","Kral, kötülük etmedim diye yemin ediyor.","Tacını geri veriyorlar, bir tokat daha!","Gözünden yaş gelirse yıl iyi geçecek.","Gelmezse tanrı kızgın demek.","Ben olsam ilk tokatta ağlardım.","Sen kral olsan o tokada dayanır mıydın?"],
'top':["O meşhur yılbaşı topu bir yasak yüzünden iniyor!","New York, 1907.{4}","Her yılbaşı havai fişek atıyorlar ama sıcak küller kalabalığın üstüne yağıyor.","Belediye fişeği yasaklıyor.","Gazete patronu Ochs da kulenin direğinden ışıklı bir top indirtiyor.","Demirden, tahtadan, 317{4} kilo!","Üstünde 100{1} ampul var.","Göçmen demirci Jacob Starr yapmış, halatla elle indiriyorlar.","Garsonların şapkasında bile 1908{4} yanıyor.","Sen bu gece geri sayımı kiminle yapacaksın?"]}
IPUCU={'samoa':'Samoa','sezar':'Sosigenes','tokat':'Marduk','top':'Starr'}
D={}
for p in sorted(glob.glob('/tmp/claude-tool-results/*/*.txt'),key=os.path.getmtime):
    try:d=json.load(open(p))
    except Exception:continue
    if d.get('transcripts'):
        for a,k in IPUCU.items():
            if k in d['transcripts'][0]['text']: D[a]=d
for a,L in T.items():
    d=D[a];r=f'/home/claude/{a}';os.makedirs(r+'/mix',exist_ok=True);os.makedirs(r+'/ses',exist_ok=True)
    if not os.path.exists(r+'/video'): shutil.copytree('/home/claude/otomat/video',r+'/video',symlinks=True,ignore=shutil.ignore_patterns('node_modules','build','cikti','onizleme','*.jpg'));os.symlink('/home/claude/otomat/video/node_modules',r+'/video/node_modules')
    if not os.path.exists(r+'/ses/ham.mp3'): subprocess.run(['curl','-sS','-f','-o',r+'/ses/ham.mp3',d['media'][0]['url']],check=True)
    W=[(w['text'],w['start'],w['end']) for w in d['transcripts'][0]['words'] if w.get('type','word')=='word' and not w['text'].startswith('[')]
    s=subprocess.run(['ffmpeg','-hide_banner','-i',r+'/ses/ham.mp3','-af','silencedetect=-36dB:d=0.26','-f','null','-'],capture_output=True,text=True).stderr
    b=[float(x) for x in re.findall(r'silence_start: ([-\d.]+)',s)];e=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',s)]
    dur=float(re.search(r'Duration: 00:00:([\d.]+)',s)[1]);KES=[];son=min(dur,W[-1][2]+.12)
    for x,y in zip(b,e+[dur]):
        x=max(x,0)
        if x>=W[-1][2]-.6: son=min(son,x+.12);continue
        if x<.05: KES.append((0,max(0,y-.05)))
        elif y-x>.24: KES.append((x+.1,y-.1))
    f=lambda t:t-sum(min(max(t-p,0),q-p) for p,q in KES)
    i=0;K=[];H=[]
    for k,c in enumerate(L):
        for w in c.split():
            m=re.match(r"(.+?)\{(\d)\}(.*)",w);n=int(m[2]) if m else 1;y=m[1]+m[3] if m else w
            K.append({'w':y,'s':round(f(W[i][1]),3),'satir':k})
            for q in W[i:i+n]: H.append([q[0],round(f(q[1]),3),round(f(q[2]),3)])
            i+=n
    assert i==len(W),(a,i,len(W),[w[0] for w in W])
    json.dump(K,open(r+'/mix/k.json','w'),ensure_ascii=False)
    open(r+'/video/src/kelimeler.ts','w').write("export type Kelime = {w: string; s: number; satir: number};\nexport const KELIMELER: Kelime[] = "+json.dumps(K,ensure_ascii=False)+";\nexport const KIM: string[] = "+json.dumps(['A']*len(L))+";\nexport const HKEL: [string, number, number][] = "+json.dumps(H,ensure_ascii=False)+";\n")
    sure=round(f(son),2);z=open(r+'/video/src/zaman.ts').read();open(r+'/video/src/zaman.ts','w').write(re.sub(r'SURE_SN = [\d.]+',f'SURE_SN = {sure}',z))
    p=[0]+[x for k in KES for x in k]+[son];seg=[(p[j],p[j+1]) for j in range(0,len(p),2) if p[j+1]-p[j]>.02]
    fl=';'.join(f"[0:a]atrim={x}:{y},asetpts=PTS-STARTPTS,afade=t=in:d=0.006,afade=t=out:st={y-x-.006}:d=0.006[s{j}]" for j,(x,y) in enumerate(seg))+';'+''.join(f'[s{j}]' for j in range(len(seg)))+f'concat=n={len(seg)}:v=0:a=1[o]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',r+'/ses/ham.mp3','-filter_complex',fl,'-map','[o]','-ar','48000','-ac','1',r+'/ses/ses.wav'],check=True)
    print(a,'ham',dur,'son',sure,'kesik',len(KES),'| satir baslari',[next(k['s'] for k in K if k['satir']==j) for j in range(len(L))])
