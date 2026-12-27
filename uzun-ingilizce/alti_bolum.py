import re
src=open('/home/claude/ilkler-videolar/uzun-ingilizce/proje_sure.py').read()
B=eval(re.search(r'B=(\{.*?\})\nw=',src,re.S).group(1))
P={}
for k,v in B.items(): P[int(k.split('.')[0])]=[i.strip().rsplit(' ',1) for i in v.split(';')]
def cut(c,ad): i=[a for a,_ in P[c]].index(ad); return P[c][:i],P[c][i:]
p7a,p7b=cut(7,'kedi tasması'); p9a,p9b=cut(9,'telgraf')
E={1:P[1]+P[2]+P[3],2:P[4]+P[5],3:P[6]+p7a,4:p7b+P[8]+p9a,5:p9b+P[10],6:P[11]+P[12]}
up={2:['yazar'],3:['bal'],5:['röntgen','kan nakli','kalp pili','dna','radyo'],6:['laika','kara delik','uzay teleskobu','webb']}
w={'M':45,'O':18,'H':7};T=0;n=0
for e,l in E.items():
    l=[(a,'M' if a in up.get(e,[]) else b) for a,b in l]
    s=sum(w[b] for _,b in l)+{1:24,2:24,3:24,4:36,5:24,6:60}[e]
    T+=s;n+=len(l);print(e,len(l),f'{s//60}:{s%60:02d}',[a for a,b in l])
print(n,T/60)
