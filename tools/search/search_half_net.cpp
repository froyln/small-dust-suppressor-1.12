// shared net for the CCE recipe. fixed: B(0,0,0) C(0,1,0) K(-1,1,0)+lever J(-2,1,0) X(1,1,0) a(2,1,0) Q(3,1,0) r(3,0,0) d0(0,-1,0) e(1,-2,0) f(2,-1,0)
#include <bits/stdc++.h>
using namespace std;typedef unsigned char u8;
int X0,X1,Y0,Y1,R,W,L,H,P;int OX,OY=getenv("Y")?atoi(getenv("Y")):60,OZ;vector<u8> ty,fx;
inline int id(int x,int y,int z){return ((y-Y0)*L+z+R)*W+x-X0;}
inline bool in(int x,int y,int z){return x>=X0&&x<=X1&&abs(z)<=R&&y>=Y0&&y<=Y1;}
int NX[6]={-1,1,0,0,0,0},NY[6]={0,0,-1,1,0,0},NZ[6]={0,0,0,0,-1,1},FX[7]={0,0,0,0,0,-1,1},FY[7]={0,-1,1,0,0,0,0},FZ[7]={0,0,0,-1,1,0,0};
static const int HX[4]={0,1,0,-1},HZ[4]={-1,0,1,0};
int S=getenv("S")?atoi(getenv("S")):1,ZC=0;inline int zf(int z){return S*z+ZC;}inline int lz(int z){return S*(z-ZC);}
int man(int x,int y,int z,int a,int b,int c){return abs(x-a)+abs(y-b)+abs(z-c);}
bool link(int x,int y,int z,int a,int b,int c){return abs(x-a)+abs(z-c)==1&&abs(y-b)<=1;}
// C(0,0,0) out south; B(0,-1,0); L(1,-1,0); a(0,0,1) Q(1,0,1) r(1,-1,1) K(0,0,-1) lever(0,1,-1) J(0,0,-2)
map<array<int,3>,int> F={{{0,0,0},0},{{0,-1,0},0},{{1,-1,0},0},{{0,0,1},2},{{0,-1,1},1},{{1,0,1},0},{{1,-1,1},2},{{1,-2,1},1},{{1,0,2},1},{{2,0,1},1},{{0,0,-1},1},{{0,1,-1},0},{{0,0,-2},0}};
extern int EN;const int FR=getenv("FRONT")?atoi(getenv("FRONT")):0,LEN=getenv("LEN")?atoi(getenv("LEN")):99;bool WK=getenv("WK")!=0;bool walk(int x,int y,int z){return x>=1&&z==-1&&y>=0&&y<=1;}
bool open_(int x,int y,int z){z=lz(z);if(z+FR>=LEN)return true;if(FR&&z<0&&((x==1&&(y==-1||y==2))))return true;return z<=0&&y>=0&&y<=1&&x>=0&&x<=1;}
bool noDust(int x,int y,int z){z=lz(z);if(getenv("UPS")&&x==0&&y==2&&z==1)return true;return man(x,y,z,0,0,0)<=2||link(x,y,z,0,0,1)||man(x,y,z,0,0,-1)==1||man(x,y,z,0,1,-1)==1||man(x,y,z,0,-1,0)==1||man(x,y,z,0,0,-2)==1;}
vector<u8> sb_,sc_,dst;vector<int> tg[3];const int NM=getenv("TWIN")?3:2;/* TWIN: also measure the strip 8 further, 8 low bits further */struct Q{int nb[8],n,b[3],rb[16],m;};vector<u8> un;vector<Q> q_;vector<int> pw,lst,tb,tw;long tot,t12,vis;const int DP[]={800,1000,1200,1400,1600,1800,2000,2200};long at_[8];inline long met(){return max(vis,tot/6);}const int TD=getenv("TD")?atoi(getenv("TD")):1150;int on;int dep,mx;long st;bool over;
struct Dz{size_t n=0;size_t size()const{return n;}} d;
inline u8 T(int x,int y,int z){return in(x,y,z)?ty[id(x,y,z)]:0;}
inline int DI(int x,int y,int z){if(!in(x,y,z))return -1;int i=id(x,y,z);return dst[i]?i:-1;}
void init(){sb_.assign(P,0);sc_.assign(P,0);dst.assign(P,0);q_.resize(P);pw.assign(P,0);un.assign(P,0);for(int m=0;m<3;m++){int msk=m?31:15;tg[m].assign(P*42,-1);for(int y=Y0;y<=Y1;y++)for(int z=-R;z<=R;z++)for(int x=X0;x<=X1;x++){int c=id(x,y,z);sb_[c]=man(x,y,lz(z),1,-1,0)==1;sc_[c]=man(x,y,lz(z),0,0,1)==0;int o[7],h[7];for(int f=0;f<7;f++){o[f]=f;unsigned X=x+FX[f]+OX,Y=y+FY[f]+OY,Z=z+FZ[f]+OZ;unsigned v=(Y+Z*31)*31+X;h[f]=(m==2?(v+8)^(v>>16)^8:v^(v>>16))&msk;}stable_sort(o,o+7,[&](int a,int b){return h[a]<h[b];});int k0=0;for(int a=0;a<7;a++)for(int k=0;k<6;k++){int p=x+FX[o[a]]+NX[k],r=y+FY[o[a]]+NY[k],s=z+FZ[o[a]]+NZ[k];tg[m][c*42+k0++]=in(p,r,s)?id(p,r,s):-1;}}}}
void build(bool m32,bool full){if(full){lst.clear();for(int y=Y0,i=0;y<=Y1;y++)for(int z=-R;z<=R;z++)for(int x=X0;x<=X1;x++,i++){u8 v=0;if(ty[i]==2&&y>Y0){u8 u=ty[i-W*L];v=u==1||u==3;}dst[i]=v;if(v)lst.push_back(i);}d.n=lst.size();fill(pw.begin(),pw.end(),0);tb.clear();tw.clear();}
 for(int c:lst)q_[c].m=0;for(int c:lst){Q&q=q_[c];q.n=0;int x=c%W+X0,z=c/W%L-R,y=c/(W*L)+Y0;bool up=T(x,y+1,z)==1;for(int k=0;k<4;k++){int a=x+HX[k],e=z+HZ[k];int j=DI(a,y,e);if(j>=0)q.nb[q.n++]=j;if(T(a,y,e)==1){if(!up){j=DI(a,y+1,e);if(j>=0)q.nb[q.n++]=j;}}else{j=DI(a,y-1,e);if(j>=0)q.nb[q.n++]=j;}}
  for(int k=0;k<q.n;k++){Q&o=q_[q.nb[k]];o.rb[o.m++]=c;}
  if(full)for(int m=0;m<(m32?NM:1);m++){q.b[m]=tb.size();const int*t=&tg[m][c*42];for(int k=0;k<42;k++)if(t[k]>=0&&dst[t[k]]){tb.push_back(t[k]);tw.push_back(k);}tb.push_back(-1);tw.push_back(42);}}}
int a32;bool hold;
inline int nx(int i){const Q&q=q_[i];int own=pw[i],l=0;for(int k=0;k<q.n;k++)if(pw[q.nb[k]]>l)l=pw[q.nb[k]];int k=((on==1&&sb_[i])||((on==2)&&sc_[i]))||(sc_[i]&&hold)?15:0;int j=own;if(k>0&&k>j-1)j=k;if(l>j)j=l-1;else if(j>0)--j;if(k>j-1)j=k;return j;}
// un[i]: an update would change dust i. Updates that change nothing are only counted for depth.
bool TR=false;/* TRACE=1: print every dust change of the block shot */void nc(int i){if(++dep>mx){mx=dep;if(mx==TD)t12=met();if(mx%200==0&&mx>=800&&mx<=2200)at_[mx/200-4]=met();}if(un[i]){if(over||++st>400000||dep>20000){over=true;dep--;return;}pw[i]=nx(i);if(TR)printf("T %d %d %d\n",dep,i,pw[i]);const Q&q=q_[i];un[i]=nx(i)!=pw[i];for(int k=0;k<q.m;k++){int c=q.rb[k];un[c]=nx(c)!=pw[c];}const int*p=&tb[q.b[a32]];if(*p>=0&&dep+1>mx){mx=dep+1;if(mx==TD)t12=met();if(mx%200==0&&mx>=800&&mx<=2200)at_[mx/200-4]=met();}int k=0;const int*w=&tw[p-&tb[0]];for(;*p>=0;p++,w++){vis++;tot+=*w+1-k;k=*w+1;if(un[*p])nc(*p);}tot+=42-k;}dep--;}
void at(int x,int y,int z){int j=DI(x,y,z);if(j>=0)nc(j);}
void rs(){dep=mx=0;tot=0;vis=0;fill(at_,at_+8,0);t12=99999;st=0;over=false;}
void ru(){for(int c:lst)un[c]=nx(c)!=pw[c];}
int res[4],up,sumB,sumC;long tt[4];double PT=getenv("PT")?atof(getenv("PT")):0;int CB=getenv("CB")?atoi(getenv("CB")):99999;
int EN=getenv("EN")?atoi(getenv("EN")):1;const bool UPS=getenv("UPS")!=0;/* UPS: the switch block is above the first dust, and opens three links */const int UX[3]={-1,1,0},UZ[3]={1,1,2};void qs(int v){if(UPS){ty[id(0,1,zf(1))]=v;return;}ty[id(1,0,zf(1))]=v;if(EN>1)ty[id(0,0,2)]=v;if(EN>2)ty[id(-1,0,1)]=v;}
void lev(){for(int k=0;k<6;k++)at(1+NX[k],-1+NY[k],ZC+NZ[k]);}
int both=0;bool S2=getenv("BOTH")!=0;double thr=-1e9,curB=1e9;unsigned long long hs,chs=0;vector<int> uf;int fnd(int a){while(uf[a]!=a)a=uf[a]=uf[uf[a]];return a;}
inline unsigned long long mixh(unsigned long long a){a^=a>>31;a*=0x9E3779B97F4A7C15ull;a^=a>>29;a*=0xBF58476D1CE4E5B9ull;return a^(a>>32);}
void hsh(int A,int r_,int salt){for(int c:lst)uf[c]=c;for(int c:lst){Q&q=q_[c];for(int k=0;k<q.n;k++)uf[fnd(c)]=fnd(q.nb[k]);}
 // cells reached by any source; everything else never changes power
 static vector<char> live;live.assign(P,0);live[fnd(A)]=live[fnd(r_)]=1;if(EN>1&&DI(0,-1,2)>=0)live[fnd(DI(0,-1,2))]=1;if(EN>2&&DI(-1,-1,1)>=0)live[fnd(DI(-1,-1,1))]=1;for(int c:lst)if(sb_[c])live[fnd(c)]=1;if(UPS)for(int k=0;k<3;k++){int j=DI(UX[k],1,zf(UZ[k]));if(j>=0)live[fnd(j)]=1;}
 for(int c:lst)if(live[fnd(c)]){unsigned long long h=c*8+salt+1;Q&q=q_[c];for(int k=0;k<q.n;k++)h=mixh(h)+q.nb[k]+1;hs+=mixh(h);}}
double LA=getenv("LA")?atof(getenv("LA")):0;double curS=1e9;double WB=getenv("WB")?atof(getenv("WB")):1,WC=getenv("WC")?atof(getenv("WC")):1;double score(){return WB*min(CB,min(res[0],res[1]))+WC*min(CB,min(res[2],res[3]))+LA*sumB-PT*(getenv("BOTHT")?max(tt[0],tt[1])+max(tt[2],tt[3]):max(tt[2],tt[3]))/1000.;}
const double BAD=-1e7;void keep(int i,int m){if(m<2){res[i+m]=mx;tt[i+m]=t12;}else{res[i+1]=min(res[i+1],mx);tt[i+1]=max(tt[i+1],t12);}}
double run(){static int UL=getenv("UP")?atoi(getenv("UP")):900;hs=0;qs(1);build(both||S2,true);int A=DI(0,0,zf(1)),r_=DI(1,-1,zf(1));if(A<0||r_<0)return BAD;uf.resize(P);if(!both)hsh(A,r_,1);
 qs(0);build(false,false);if(!both){hsh(A,r_,3);if(hs==chs)return -1;}
 hold=true;pw[A]=15;rs();a32=false;on=0;ru();if(UPS)for(int k=0;k<3;k++)at(UX[k],1,zf(UZ[k]));else nc(r_);if(EN>1)at(0,-1,2);if(EN>2)at(-1,-1,1);if(over)return BAD;up=mx;if(up>UL)return BAD;vector<int> s=pw;sumC=0;for(int p:s)sumC+=p;hold=false;for(int m=0;m<(both||S2?NM:1);m++){pw=s;a32=m;rs();ru();nc(A);if(over)return BAD;keep(2,m);}if(!both&&!S2){res[3]=res[2];tt[3]=tt[2];}
 if(!both){double b=curB*1.1;if(WB*b+WC*min(res[2],res[3])+LA*curS*1.1<thr)return BAD;}
 qs(1);build(false,false);qs(0);fill(pw.begin(),pw.end(),0);hold=true;pw[A]=15;rs();a32=false;on=1;ru();lev();if(over)return BAD;up=max(up,mx);if(up>UL)return BAD;s=pw;sumB=0;for(int p:s)sumB+=p;
 for(int m=0;m<(both||S2?NM:1);m++){pw=s;a32=m;rs();on=0;ru();TR=m==0&&getenv("TRACE");if(TR)for(int c:lst)printf("D %d %d %d %d %d\n",c,c%W+X0,c/(W*L)+Y0,c/W%L-R,s[c]);lev();if(TR){printf("E %d\n",mx);exit(0);}if(over)return BAD;keep(0,m);}if(!both&&!S2){res[1]=res[0];tt[1]=tt[0];}return score();}
int main(int c,char**a){X0=atoi(a[1]);X1=atoi(a[2]);Y0=atoi(a[3]);Y1=atoi(a[4]);R=atoi(a[5]);OX=atoi(a[6]);OZ=atoi(a[7]);ZC=-S*(R-FR);if(FR){F[{-1,1,-2}]=1;F[{0,2,-2}]=0;/* a block here would hold the button, which then never looks at the shulker */}if(UPS){F.erase({1,0,2});F.erase({2,0,1});F[{1,0,1}]=F[{-1,0,1}]=F[{0,0,2}]=1;F[{0,1,1}]=0;for(int k=0;k<3;k++)F[{UX[k],1,UZ[k]}]=2;}OZ-=ZC;unsigned sd=atoi(a[8]);double secs=atof(a[9]);W=X1-X0+1;L=2*R+1;H=Y1-Y0+1;P=W*L*H;ty.assign(P,0);fx.assign(P,0);init();mt19937 r(sd);if(EN>1){F[{0,-1,2}]=2;F[{0,-2,2}]=1;F[{0,0,2}]=0;}if(EN>2){F[{-1,-1,1}]=2;F[{-1,-2,1}]=1;F[{-1,0,1}]=0;}
 if(a[10][0]!='-'){if(getenv("FILL"))for(int y=Y0;y<=Y1;y++)for(int z=-R;z<=R;z++)for(int x=X0;x<=X1;x++)ty[id(x,y,z)]=(y+100)%2==0?(r()%10<6?1:0):(r()%10<7?2:0);ifstream f(a[10]);int x0,x1,y0,y1,r0;string g;f>>x0>>x1>>y0>>y1>>r0>>g;int w=x1-x0+1,l=2*r0+1;for(size_t i=0;i<g.size();i++){int x=x0+i%w,z=(int)(i/w%l)-r0+(getenv("FF")?r0-R:getenv("CEN")?ZC:ZC+S*r0),y=y0+i/(w*l);if(in(x,y,z))ty[id(x,y,z)]=g[i]-'0';}}
 else for(int y=Y0;y<=Y1;y++)for(int z=-R;z<=R;z++)for(int x=X0;x<=X1;x++)ty[id(x,y,z)]=(y+100)%2==0?(r()%10<6?1:0):(r()%10<7?2:0);
 for(int y=Y0;y<=Y1;y++)for(int z=-R;z<=R;z++)for(int x=X0;x<=X1;x++){int i=id(x,y,z);auto f=F.find({x,y,lz(z)});if(f!=F.end()){ty[i]=f->second;fx[i]=1;}else if(open_(x,y,z)){ty[i]=0;fx[i]=1;}else if(noDust(x,y,z)){if(ty[i]==2)ty[i]=0;fx[i]=2;}}
 chs=0;double cur=run();
 if(getenv("PRUNE")){both=1;thr=-1e18;run();int b0=min(res[0],res[1]),c0=min(res[2],res[3]),u0=up;qs(0);auto cnt=[&](int t){return (int)count(ty.begin(),ty.end(),t);};printf("before: block %d comparator %d up %d | full %d dust %d slab %d\n",b0,c0,u0,cnt(1),cnt(2),cnt(3));
  auto good=[&]{double v=run();qs(0);return v>BAD&&min(res[0],res[1])>=b0&&min(res[2],res[3])>=c0&&up<=u0;};auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  vector<int> o(P);iota(o.begin(),o.end(),0);bool ch=true;while(ch&&el()<secs){ch=false;shuffle(o.begin(),o.end(),r);for(int t=0;t<2;t++)for(int q:o){if(el()>secs)break;if(fx[q]||!ty[q]||(t==0)!=(ty[q]==2))continue;if(ty[q]!=2&&q+W*L<P&&ty[q+W*L]==2)continue;u8 old=ty[q];ty[q]=0;if(good())ch=true;else ty[q]=old;}}
  bool g=good();printf("after %.0fs %s: block %d comparator %d up %d | full %d dust %d slab %d%s\n",el(),g?"ok":"BAD",min(res[0],res[1]),min(res[2],res[3]),up,cnt(1),cnt(2),cnt(3),ch?" (time ran out)":"");ofstream f("pr_"+to_string(sd));f<<X0<<" "<<X1<<" "<<Y0<<" "<<Y1<<" "<<R<<"\n";for(int q=0;q<P;q++)f<<char('0'+ty[q]);f<<"\n";return 0;}
 if(getenv("SHOW")){both=1;thr=-1e18;run();printf("%s comparator %d/%d block %d/%d | calls when depth reached (comparator, low bits 32):",a[10],res[2],res[3],res[0],res[1]);qs(1);build(true,true);int A=DI(0,0,zf(1)),r_=DI(1,-1,zf(1));for(int m=0;m<NM;m++){qs(0);build(false,false);fill(pw.begin(),pw.end(),0);hold=true;pw[A]=15;rs();a32=false;on=0;ru();nc(r_);hold=false;a32=m;rs();ru();nc(A);printf("\n  m%d ",m);for(int k=0;k<8;k++)printf(" %d:%ld",DP[k],at_[k]);}puts("");return 0;}
 if(getenv("CLS")){both=1;thr=-1e18;for(int k=0;k<32;k++)for(int lo=0;lo<32;lo++){int x=2000;long z=((long)k*65536+32768-x-OY*31L)/961;while(((x+OY*31+z*961)&31)!=lo)x++;OX=x;OZ=z-(S<0?4:0)-ZC;init();fill(res,res+4,0);tt[0]=tt[1]=tt[2]=tt[3]=0;if(run()>BAD)printf("%d %d %d %d %ld %ld\n",k,lo,min(res[0],res[1]),min(res[2],res[3]),max(tt[0],tt[1]),max(tt[2],tt[3]));}return 0;}
 vector<u8> best=ty;double bs=cur,T0=atof(getenv("T0"));auto t0=chrono::steady_clock::now();long ev=0,neu=0;chs=hs;curB=res[0];curS=sumB;double el=0;
 while(true){if(ev%8==0){el=chrono::duration<double>(chrono::steady_clock::now()-t0).count();if(el>secs)break;}ev++;double TT=T0*pow(.04,el/secs);int n=1+r()%4;int ix[4];u8 ol[4];int m=0;int bx=r()%P;for(int k=0;k<n;k++){int i=k?bx+((int[]){1,-1,W,-W,W*L,-W*L})[r()%6]:bx;if(i<0||i>=P||fx[i]==1)continue;ix[m]=i;ol[m]=ty[i];m++;int q=r()%10;u8 v=q<4?2:q<7?1:q<9?3:0;if(v==2&&fx[i]==2)v=0;if(fx[i]==3)v=ty[i]==1?3:1;ty[i]=v;}
  thr=cur+TT*log((r()%1000000+1)/1e6);double s=run();if(s==-1){neu++;continue;}if(s>=thr){cur=s;chs=hs;curB=res[0];curS=sumB;if(s>bs){bs=s;best=ty;}}else for(int k=m-1;k>=0;k--)ty[ix[k]]=ol[k];}
 ty=best;both=1;thr=-1e9;run();qs(0);printf("%dx%dx%d off %d,%d seed %u evals %ld neutral %ld block shot %d/%d comparator shot %d/%d dust %zu sums %d %d up %d  updates to depth: block %ld comparator %ld\n",W,H,L,OX,OZ,sd,ev,neu,res[0],res[1],res[2],res[3],d.size(),sumB,sumC,up,max(tt[0],tt[1]),max(tt[2],tt[3]));
 ofstream o("w_"+to_string(sd));o<<X0<<" "<<X1<<" "<<Y0<<" "<<Y1<<" "<<R<<"\n";for(int i=0;i<P;i++){int x=X0+i%W,z=i/W%L-R,y=Y0+i/(W*L);o<<char('0'+((ty[i]==2&&DI(x,y,z)<0)?0:ty[i]));}o<<"\n";}
