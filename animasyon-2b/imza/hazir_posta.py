import json,glob,subprocess
d=json.load(open(sorted(glob.glob('/tmp/claude-tool-results/*/toolu_01SAKyxbPGUtGq7JBYhSKT3G*'))[0])); m=d['media'][0]; Z=1.06
subprocess.run(['curl','-s','-o','posta/ses.mp3',m['url']]); subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i','posta/ses.mp3','-af',f'atempo={Z}','-ar','48000','posta/ses.wav'])
K=[[w['text'],round(w['start']/Z,3),round(w['end']/Z,3)] for w in m['words'] if w.get('type','word')=='word' and w['text'].strip()]
json.dump(K,open('posta/kelime.json','w')); print(m['duration_secs'],K[-1]); print(' '.join(f"{w}@{a:.1f}" for w,a,b in K))
b=lambda s,n=0:[K[i][1] for i in range(len(K)) if ' '.join(q[0] for q in K[i:i+len(s.split())])==s][n]
I=[('This','saskin'),('Those','duz'),('So does','merakli'),('The rule','duz'),('They sent','saskin'),('And she','duz'),('and insured','saskin'),('I wouldn\'t','gulen'),('May rode','duz'),('Then,','merakli'),('Special','duz'),('No people.','duz'),('Bees','gulen')]
J=[('This','isaret','bel'),('Those','anlat','sarkik'),('Idaho,','sarkik','bel'),('Her grandma','anlat','bel'),('So does','omuzsilk','omuzsilk'),('The rule','dur','sarkik'),('May weighed','say','bel'),('They sent','saskin','sarkik'),('And she','anlat','bel'),('A year','sarkik','bel'),('and insured','isaret','bel'),("I wouldn't",'omuzsilk','omuzsilk'),('May rode','sarkik','bel'),('A relative','anlat','sarkik'),('Then,','sarkik','bel'),('Special','anlat','anlat'),('Soon','sarkik','bel'),('No people.','dur','sarkik'),('Bees','omuzsilk','omuzsilk')]
json.dump(dict(fps=12,cekim=[dict(id='h',sure=round(K[-1][2]+.35,3),kelimeler=K,tisort='#2f8f6a',ifade=[[0 if i==0 else b(a),e] for i,(a,e) in enumerate(I)],jest=[[max(0,round(b(a)-.15,2)),x,y] for a,x,y in J])]),open('posta/h.json','w'))
