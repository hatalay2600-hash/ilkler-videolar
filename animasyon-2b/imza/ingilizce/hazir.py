import json,re
d=json.load(open('w.json')); L=d if isinstance(d,list) else d['words']; Z=1.08
K=[[x['text'],round(x['start']/Z,3),round(x['end']/Z,3)] for x in L if x.get('type','word')=='word' and x['text'].strip()]
json.dump(K,open('kelime.json','w')); print(len(K),K[0],K[-1])
M={'soba':'stove','ateş.':'fire.','mısırlar':'popped','Lambanın':'He held','iyice':'leaned','Sonra':'Then','görünmeyen':"can't",'Lambadan':'The tube','üç':'seven','İlk':'The first','İnsan':'As tall','O koca':'That giant','küçüldü,':'shrank,','üstüne':'hopped','Yıl':'Nineteen','Peki':'So what','Başkası':'Anyone','O,':'He sent','Yumurta':'The egg','Bu dalgalar':'Those waves','Dalgalar':'To trap','Ben olsam':"I couldn't",'Bugün':'Today','ısınıyor.':'heats'}
def cev(s):
    for a,b in M.items():
        for q in("bs('","b('"): s=s.replace(q+a+"'",q[:-1]+'"'+b+'"')
    return s
s=cev(open('film.py').read())
for a,b in [('ŞLAP!','SPLAT!'),("'1945','AMERİKA'","'1945','AMERICA'"),("'MÜHENDİS'","'ENGINEER'"),('FIŞ FIŞ','WIPE WIPE'),('KOŞ!','RUN!'),('PAT!','POP!'),('PIT!','PING!'),('TIK TIK','RATTLE'),('BUM!','BOOM!'),("'GÖRÜNMEZ','AMA ISITIYOR'","'INVISIBLE','BUT HOT'"),('TAK!','CLANG!'),("'İLK FIRIN'","'FIRST OVEN'"),('340 KİLO!','750 LB!'),('SIĞMIYOR!','WON\'T FIT!'),('1,80 m','6 FT'),('PUF!','POOF!'),('HOP!','HOP!'),('DİNG!','DING!'),("'ABONE OL','TAKİP ET'","'SUBSCRIBE','FOLLOW'"),("('ABONE OL'","('SUBSCRIBE'"),("('TAKİP ET'","('FOLLOW'")]: assert a in s,a; s=s.replace("'WON'T FIT!'","") ; s=s.replace(a,b)
s=s.replace("'WON'T FIT!'",'"WON\'T FIT!"')
s=re.sub(r"buyuk=lambda s:.*","buyuk=lambda s:s.upper().strip('.,?!')",s)
s=re.sub(r"SARI=\{.*?\}","SARI={'CHOCOLATE','MELTED','SPENCER','POPCORN','POPPED','BLEW','WAVES','HEATS','METAL','BOX','POUNDS','SHRANK','MICROWAVE',\"CAN'T\"}",s)
open('film.py','w').write(s)
s=cev(open('ses_film.py').read()); open('ses_film.py','w').write(s)
m=open('mekan2.py').read(); m=m.replace('RADAR FABRİKASI','RADAR FACTORY').replace("'MISIR'","'CORN'"); open('mekan2.py','w').write(m)
b=lambda s,n=0:[K[i][1] for i in range(len(K)) if ' '.join(q[0] for q in K[i:i+len(s.split())])==s][n]
I=[('The chocolate','saskin'),('But','duz'),('Percy','duz'),('So what','merakli'),('Anyone','duz'),('He held','merakli'),('Then','duz'),('A curious','merakli'),('The egg','saskin'),('The tube','duz'),('To trap','duz'),('The first','duz'),('seven','saskin'),("I couldn't",'gulen'),('That giant','duz')]
J=[('The chocolate','saskin','sarkik'),('But','omuzsilk','omuzsilk'),('Nineteen','sarkik','bel'),('Percy','isaret','bel'),('So what','omuzsilk','omuzsilk'),('Anyone','anlat','sarkik'),('He held','sarkik','bel'),('Then','say','bel'),('A curious','sarkik','bel'),('The egg','saskin','sarkik'),('The tube','isaret','sarkik'),('Those waves','anlat','bel'),('To trap','dur','sarkik'),('The first','sarkik','bel'),('seven','isaret','bel'),("I couldn't",'omuzsilk','omuzsilk'),('That giant','anlat','anlat'),('Today','sarkik','bel')]
json.dump(dict(fps=12,cekim=[dict(id='h',sure=round(K[-1][2]+.35,3),kelimeler=K,tisort='#2f6db5',ifade=[[0 if i==0 else b(a),e] for i,(a,e) in enumerate(I)],jest=[[max(0,round(b(a)-.15,2)),x,y] for a,x,y in J])]),open('h.json','w'),ensure_ascii=False)
