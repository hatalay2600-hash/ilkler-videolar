// Islak tas ova + firtina gogu + ates isigi. stdin: kare basina 24 sayi; stdout: rgb24
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>
#include <string.h>
typedef struct{float x,y,z;}V;
#define N1 2048
#define N2 2048
#define N3 4096
static float *H1,*H2,*H3,*NZ; static int W,H; static float P[24]; static unsigned char*O;
static inline V v(float a,float b,float c){V q={a,b,c};return q;} static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);} static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);} static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline V nor(V a){return mul(a,1/sqrtf(dot(a,a)+1e-12f));} static inline V cro(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;} static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static unsigned hsh(int x,int y,int s){unsigned h=x*374761393u+y*668265263u+s*2147483647u*7u+s*97531u;h=(h^(h>>13))*1274126177u;return h^(h>>16);} static float rn(int x,int y,int s){return (hsh(x,y,s)&0xffffff)/16777215.f;}
static float vn(float x,float y,int per,int s){int i=floorf(x),j=floorf(y);float u=x-i,w=y-j;u=u*u*u*(u*(u*6-15)+10);w=w*w*w*(w*(w*6-15)+10);
#define M(a) (((a)%per+per)%per)
 float a=rn(M(i),M(j),s),b=rn(M(i+1),M(j),s),c=rn(M(i),M(j+1),s),d=rn(M(i+1),M(j+1),s);return a+(b-a)*u+(c-a)*w+(a-b-c+d)*u*w;}
static float fb(float x,float y,int per,int o,int s,float g){float a=0,m=1,t=0;for(int k=0;k<o;k++){a+=m*vn(x,y,per,s+k);t+=m;m*=g;x*=2;y*=2;per*=2;}return a/t;}
static float tas(float x,float y,int per,int s,float sr){int i=floorf(x),j=floorf(y);float b=0;for(int a=-1;a<2;a++)for(int c=-1;c<2;c++){int p=i+a,q=j+c;float r=rn(M(p),M(q),s+3);if(r<sr)continue;float cx=p+.2f+.6f*rn(M(p),M(q),s),cy=q+.2f+.6f*rn(M(p),M(q),s+1),R=.16f+.34f*rn(M(p),M(q),s+2),t=6.28f*rn(M(p),M(q),s+5);float dx=x-cx,dy=y-cy,ex=dx*cosf(t)+dy*sinf(t),ey=(-dx*sinf(t)+dy*cosf(t))*1.35f;float ax=fabsf(ex),ay=fabsf(ey);float m=fmaxf(fmaxf(ax*1.05f,ay*1.1f),(ax*.83f+ay*.66f)*1.06f)/R;if(m<1){float ti=.85f+.32f*(ex*(rn(M(p),M(q),s+6)-.5f)+ey*(rn(M(p),M(q),s+7)-.5f))/R*4;float h=R*fminf(ti*.80f,(1-m)*2.3f);h=fminf(h,R*(1.15f-m*.9f+ex/R*.35f));if(h>b)b=h;}}return b;}
static inline float bil(const float*T,int n,float x,float y){int i=(int)floorf(x),j=(int)floorf(y);float u=x-i,w=y-j;int m=n-1,i1=(i+1)&m,j1=(j+1)&m;i&=m;j&=m;float a=T[j*n+i],b=T[j*n+i1],c=T[j1*n+i],d=T[j1*n+i1];return a+(b-a)*u+(c-a)*w+(a-b-c+d)*u*w;}
static float hg(float x,float z,float t){float d=sqrtf(x*x+z*z);float h=bil(H1,N1,x/4,z/4)*ss(150,2200,d)*300; h+=bil(H2,N2,x*4,z*4)*(1+2*ss(60,600,d)); if(t<60)h+=bil(H3,N3,x*112,z*112)*cl(1-t/60,0,1); return h;}
#define SU -.62f
static float yer(float x,float z,float t){float h=hg(x,z,t);return h<SU?SU:h;}
static float GN; static V gokg(V d,float T,V gd,float guc){float y=d.y<0?0:d.y;float k=1/(y+.10f);float u=d.x*k*30+T*1.6f,w=d.z*k*30;float n=.60f*bil(NZ,1024,u,w)+.27f*bil(NZ,1024,u*2.7f+90,w*2.7f)+.13f*bil(NZ,1024,u*6.3f,w*6.3f+40);float n2=.60f*bil(NZ,1024,u-gd.x*6,w-gd.z*6)+.27f*bil(NZ,1024,(u-gd.x*3)*2.7f+90,(w-gd.z*3)*2.7f)+.065f;float b=ss(.50f,.66f,n)*ss(.0f,.10f,y),li=cl((n2-n)*-2.6f+.55f,.15f,1.1f);V c=add(mul(v(.10f,.24f,.55f),1),mul(v(.62f,.60f,.52f),expf(-y*5.5f)));V cb=add(mul(v(.40f,.45f,.56f),1-li),mul(v(1.15f,1.02f,.84f),li));c=add(mul(c,1-b),mul(cb,b));float s=powf(cl(dot(nor(v(d.x,0,d.z)),gd),0,1),4)*expf(-y*5)*guc;return add(c,mul(v(.55f,.30f,.10f),s));}
static V gok(V d,float T,V gd,float guc,float ay){ if(GN>=1)return gokg(d,T,gd,guc); // firtina gogu
 float y=d.y<.0f?0:d.y; float k=1/(y+.12f); float u=d.x*k*34+T*2.2f,w=d.z*k*34+T*.7f; float n=.62f*bil(NZ,1024,u,w)+.28f*bil(NZ,1024,u*2.7f+90,w*2.7f)+.14f*bil(NZ,1024,u*6.3f,w*6.3f+40); float n2=.62f*bil(NZ,1024,u-gd.x*7,w-gd.z*7)+.28f*bil(NZ,1024,(u-gd.x*4)*2.7f+90,(w-gd.z*4)*2.7f)+.14f*.5f; float yg=ss(.30f,.62f,n), kab=cl((n2-n)*3.2f+.45f,0,1.2f);
 V a=v(.016f,.024f,.044f),b=v(.085f,.115f,.175f); V c=add(mul(a,1-yg*.55f),mul(b,kab*(.25f+.45f*yg))); float s=powf(cl(dot(nor(v(d.x,0,d.z)),gd),0,1),3)*expf(-y*7)*guc; c=add(c,mul(v(.62f,.27f,.11f),s*(.30f+.75f*(1-yg)+.35f*kab))); c=add(c,mul(v(.10f,.125f,.165f),expf(-y*9)*.6f)); (void)ay; if(GN>0){V g=gokg(d,T,gd,guc);c=add(mul(c,1-GN),mul(g,GN));} return c;}
static float *DP; static int DW,DH;
#define BL 8
static float yuru_(V cp,V d,float t,int*hit,float*pp){float pt=t*.98f;*hit=0;int i;for(i=0;i<220&&t<5200;i++){V p=add(cp,mul(d,t));float h=p.y-yer(p.x,p.z,t);if(h<.0008f*t){*hit=1;break;}pt=t;t+=cl(h*(.55f+fminf(t*.0035f,.9f)),.004f*t+.004f,120+t*.1f);if(p.y>330&&d.y>0)break;}if(!*hit&&i>=220&&d.y<.02f)*hit=1;*pp=pt;return t;}
static void satir(int y,int on){
 V cp=v(P[0],P[1],P[2]); V f=nor(sub(v(P[3],P[4],P[5]),cp)),r=nor(cro(f,v(0,1,0))),u=cro(r,f); float fov=P[6],T=P[7]; V F=v(P[8],P[9],P[10]); float FI=P[11]; V gd=nor(v(P[12],0,P[13])); float gg=P[14],sis=P[15],par=P[16],roll=P[17],yh=P[18]; GN=P[20]; float kz=P[21]; float cr=cosf(roll),sr=sinf(roll);
 for(int x=0;x<(on?DW:W);x++){float px_=on?x*BL:x+.5f,py_=on?y*BL:y+.5f;float a=(px_-W*.5f)/H*2*fov,b=-(py_-H*.5f)/H*2*fov;float a2=a*cr-b*sr,b2=a*sr+b*cr;V d=nor(add(f,add(mul(r,a2),mul(u,b2)))); float t=.15f,pt=0;int hit=0;
  if(on){float q=1e9f;if(d.y<.35f){q=yuru_(cp,d,.15f,&hit,&pt);if(!hit)q=1e9f;else q=pt;}DP[y*DW+x]=q;continue;}
  if(d.y<.35f){int gx=x/BL,gy=y/BL;float m=1e9f,mx=0;for(int q=-1;q<3;q++)for(int w=-1;w<3;w++){int A=gx+w,B=gy+q;A=A<0?0:A>=DW?DW-1:A;B=B<0?0:B>=DH?DH-1:B;float z=DP[B*DW+A];if(z<m)m=z;if(z>mx)mx=z;}
   if(m<1e8f){t=(mx<140&&mx<m*3.2f)?fmaxf(.15f,m*.86f):fmaxf(.15f,m*.55f);V p0=add(cp,mul(d,t));if(p0.y-yer(p0.x,p0.z,t)<0)t=.15f;t=yuru_(cp,d,t,&hit,&pt);}
   if(hit){float lo=pt,hi=t;for(int i=0;i<7;i++){float m=(lo+hi)/2;V p=add(cp,mul(d,m));if(p.y<yer(p.x,p.z,m))hi=m;else lo=m;}t=hi;}}
  V sk=gok(d,T,gd,gg,0),c;
  if(!hit)c=sk; else{V p=add(cp,mul(d,t));float e=.0016f*t+.010f;float h0=hg(p.x,p.z,t);int su=h0<SU;V n;
   if(su){float k=1/(1+t*.12f);float r1=bil(NZ,1024,p.x*22+T*21,p.z*22)-bil(NZ,1024,p.x*22+2+T*21,p.z*22),r2=bil(NZ,1024,p.x*22,p.z*22+T*23)-bil(NZ,1024,p.x*22,p.z*22+2+T*23);n=nor(v(r1*.5f*k,1,r2*.5f*k));}
   else n=nor(v(yer(p.x-e,p.z,t)-yer(p.x+e,p.z,t),2*e,yer(p.x,p.z-e,t)-yer(p.x,p.z+e,t)));
   if(!su&&t<40){float g=.55f*(1-t/40);n=nor(add(n,v((bil(NZ,1024,p.x*210,p.z*210)-bil(NZ,1024,p.x*210+1.5f,p.z*210))*g*2,0,(bil(NZ,1024,p.x*210,p.z*210)-bil(NZ,1024,p.x*210,p.z*210+1.5f))*g*2)));}
   float q=bil(NZ,1024,p.x*3.1f,p.z*3.1f),q2=bil(NZ,1024,p.x*37,p.z*37),q3=bil(NZ,1024,p.x*.21f,p.z*.21f); V al=v(.150f+.13f*q,.128f+.11f*q,.108f+.095f*q); al=mul(al,.55f+.75f*q2); al=add(mul(al,1-.35f*q3),mul(v(.085f,.095f,.060f),.35f*q3)); if(kz>0){V q_=v(.30f+.18f*q,.185f+.12f*q,.105f+.07f*q);q_=mul(q_,.6f+.65f*q2);al=add(mul(al,1-kz),mul(q_,kz));} if(su)al=mul(al,.25f);
   V am=add(mul(v(.070f,.098f,.150f),.5f+.5f*n.y),mul(v(.26f,.115f,.05f),gg*cl(dot(n,nor(v(gd.x,.22f,gd.z))),0,1)*1.3f)); float oc=su?1:cl(.45f+.9f*(yer(p.x,p.z,t)-SU)*1.2f,.4f,1); c=v(al.x*am.x*oc*2.6f,al.y*am.y*oc*2.6f,al.z*am.z*oc*2.6f);
   if(GN>0){V sd=nor(v(gd.x,.62f,gd.z));float gsh=1;if(t<90)for(int i=1;i<11;i++){float s_=i*i*.012f*(1+t*.05f);V g=add(p,mul(sd,s_));gsh=fminf(gsh,cl((g.y+.01f-yer(g.x,g.z,t))*10/s_+.5f,0,1));if(gsh<=0)break;}float bl=.55f+.45f*ss(.40f,.60f,bil(NZ,1024,p.x*.05f+T*1.5f,p.z*.05f));float df=cl(dot(n,sd),0,1)*gsh*bl;V am2=add(mul(v(.16f,.22f,.34f),.5f+.5f*n.y),mul(v(1.55f,1.28f,.92f),df));V c2=v(al.x*am2.x*1.5f,al.y*am2.y*1.5f,al.z*am2.z*1.5f);c=add(mul(c,1-GN),mul(c2,GN));}
   V hv=sub(v(0,0,0),d); V rf=sub(d,mul(n,2*dot(d,n))); if(rf.y<0.02f)rf.y=.02f; float fr=.03f+.97f*powf(1-cl(dot(hv,n),0,1),5); float wet=su?1:(1-GN*.95f)*par*(.06f+.55f*q2*q)/(1+t*.03f); V rs=gok(nor(rf),T,gd,gg,0); if(GN>0&&su){V m=v(1-.62f*GN,1-.44f*GN,1-.24f*GN);rs=v(rs.x*m.x,rs.y*m.y,rs.z*m.z);} c=add(c,mul(rs,fr*wet));
   if(FI>0){V l=sub(F,p);float d2=dot(l,l);if(d2<90000){float dl=sqrtf(d2);l=mul(l,1/dl);float sh=1;if(dl<45){for(int i=1;i<16;i++){float s=dl*(i/16.f)*.96f;V g=add(p,mul(l,s));float hh=g.y+.012f-yer(g.x,g.z,t);sh=fminf(sh,cl(hh*14/s+.55f,0,1));if(sh<=0)break;}} float at=FI/(d2+.35f)*sh; float df=cl(dot(n,l),0,1); V hh=nor(add(l,hv)); float sp=powf(cl(dot(n,hh),0,1),su?260:38)*(su?9:par*1.5f*(.3f+q2)); c=add(c,v((al.x*df*3.0f+sp*.25f)*at,(al.y*df*3.0f+sp*.25f)*.40f*at,(al.z*df*3.0f+sp*.25f)*.105f*at));}}
   float fg=1-expf(-t*sis-powf(t/2600,2)); V hz=add(v(.036f,.047f,.068f),mul(v(.34f,.155f,.07f),gg*.55f*powf(cl(dot(nor(v(d.x,0,d.z)),gd),0,1),3))); if(GN>0)hz=add(mul(hz,1-GN),mul(v(.50f,.56f,.62f),GN)); c=add(mul(c,1-fg),mul(hz,fg)); }
  if(FI>0&&yh>0){V l=sub(F,cp);float tb=dot(l,d);if(tb>0&&(!hit||tb<t+1)){V k=sub(l,mul(d,tb));float dd=dot(k,k);c=add(c,mul(v(1,.40f,.10f),yh*FI*.02f/(dd+.02f+tb*tb*.00002f)));}}
  float E=P[19]; float ch[3]={c.x*E,c.y*E,c.z*E}; for(int k=0;k<3;k++){float q=ch[k];q=(q*(2.51f*q+.03f))/(q*(2.43f*q+.59f)+.14f);q=powf(cl(q,0,1),1/2.2f)*255+rn(x,y,k+(int)(T*24))*1.2f-.1f;O[(y*W+x)*3+k]=cl(q,0,255);}
 }}
static int ns,asama; static pthread_mutex_t mu=PTHREAD_MUTEX_INITIALIZER; static void*is(void*_){for(;;){pthread_mutex_lock(&mu);int y=ns++;pthread_mutex_unlock(&mu);if(y>=(asama?DH:H))return 0;satir(y,asama);}}
int main(int c,char**a){W=atoi(a[1]);H=atoi(a[2]);O=malloc(W*H*3);DW=W/BL+2;DH=H/BL+2;DP=malloc(4*DW*DH);H1=malloc(4*N1*N1);H2=malloc(4*N2*N2);H3=malloc(4*N3*N3);NZ=malloc(4*1024*1024);
 FILE*ff=fopen("harita.bin","rb");if(ff){size_t z=fread(H1,4,N1*N1,ff)+fread(H2,4,N2*N2,ff)+fread(H3,4,(size_t)N3*N3,ff)+fread(NZ,4,1<<20,ff);(void)z;fclose(ff);}else{
 for(int j=0;j<N1;j++)for(int i=0;i<N1;i++){float x=i*8.f/N1,y=j*8.f/N1;float n=fb(x,y,8,9,11,.5f),r=1-fabsf(2*fb(x+3,y+5,8,8,31,.48f)-1);H1[j*N1+i]=cl((.55f*n+.75f*r*r-.42f),-.02f,1)*1.25f;}
 for(int j=0;j<N2;j++)for(int i=0;i<N2;i++){float x=i/(float)N2,y=j/(float)N2;H2[j*N2+i]=(fb(x*32,y*32,32,6,51,.5f)-.5f)*2.4f+.85f*tas(x*110,y*110,110,71,.80f)+.05f;}
 for(int j=0;j<N3;j++)for(int i=0;i<N3;i++){float x=i/(float)N3,y=j/(float)N3;H3[j*N3+i]=.19f*tas(x*52,y*52,52,91,.35f)+.085f*tas(x*150,y*150,150,95,.25f)+.035f*tas(x*420,y*420,420,98,.15f)+.05f*(fb(x*64,y*64,64,6,99,.55f)-.5f);}
 for(int j=0;j<1024;j++)for(int i=0;i<1024;i++)NZ[j*1024+i]=fb(i/32.f,j/32.f,32,6,7,.52f);
 ff=fopen("harita.bin","wb");fwrite(H1,4,N1*N1,ff);fwrite(H2,4,N2*N2,ff);fwrite(H3,4,(size_t)N3*N3,ff);fwrite(NZ,4,1<<20,ff);fclose(ff);}
 for(;;){for(int k=0;k<24;k++)if(scanf("%f",&P[k])!=1)return 0; if(c>3){fprintf(stderr,"%f\n",yer(P[0],P[2],1));} for(asama=1;asama>=0;asama--){ns=0;pthread_t t[2];for(int i=0;i<2;i++)pthread_create(t+i,0,is,0);for(int i=0;i<2;i++)pthread_join(t[i],0);}fwrite(O,3,W*H,stdout);fflush(stdout);}}
