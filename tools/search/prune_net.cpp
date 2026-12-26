// shared net for the CCE recipe. fixed: B(0,0,0) C(0,1,0) K(-1,1,0)+lever J(-2,1,0) X(1,1,0) a(2,1,0) Q(3,1,0) r(3,0,0) d0(0,-1,0) e(1,-2,0) f(2,-1,0)
#include <bits/stdc++.h>
using namespace std;typedef unsigned char u8;
int X0,X1,Y0,Y1,R,W,L,H,P;int OX,OY=getenv("Y")?atoi(getenv("Y")):60,OZ;vector<u8> ty,fx;
inline int id(int x,int y,int z){return ((y-Y0)*L+z+R)*W+x-X0;}
inline bool in(int x,int y,int z){return x>=X0&&x<=X1&&abs(z)<=R&&y>=Y0&&y<=Y1;}
int NX[6]={-1,1,0,0,0,0},NY[6]={0,0,-1,1,0,0},NZ[6]={0,0,0,0,-1,1},FX[7]={0,0,0,0,0,-1,1},FY[7]={0,-1,1,0,0,0,0},FZ[7]={0,0,0,-1,1,0,0};
static const int HX[4]={0,1,0,-1},HZ[4]={-1,0,1,0};
int man(int x,int y,int z,int a,int b,int c){return abs(x-a)+abs(y-b)+abs(z-c);}
bool link(int x,int y,int z,int a,int b,int c){return abs(x-a)+abs(z-c)==1&&abs(y-b)<=1;}
// C(0,0,0) out south; B(0,-1,0); L(1,-1,0); a(0,0,1) Q(1,0,1) r(1,-1,1) K(0,0,-1) lever(0,1,-1) J(0,0,-2)
map<array<int,3>,int> F={{{0,0,0},0},{{0,-1,0},0},{{1,-1,0},0},{{0,0,1},2},{{0,-1,1},1},{{1,0,1},0},{{1,-1,1},2},{{1,-2,1},1},{{1,0,2},1},{{2,0,1},1},{{0,0,-1},1},{{0,1,-1},0},{{0,0,-2},0}};
bool open_(int x,int y,int z){return y>=0&&x>=0&&x<=1&&z>=-2&&z<=1;}
bool noDust(int x,int y,int z){return man(x,y,z,0,0,0)<=2||link(x,y,z,0,0,1)||man(x,y,z,0,0,-1)==1||man(x,y,z,0,1,-1)==1||man(x,y,z,0,-1,0)==1||man(x,y,z,0,0,-2)==1;}
struct D{short x,y,z;u8 sb,sc,touch;vector<int> nb,t,tt;};
vector<D> d;vector<int> di,pw;int on;int dep,mx,tmC;long st;bool over;
inline u8 T(int x,int y,int z){return in(x,y,z)?ty[id(x,y,z)]:0;}
inline int DI(int x,int y,int z){return in(x,y,z)?di[id(x,y,z)]:-1;}
void build(bool alt,bool full){if(full){d.clear();fill(di.begin(),di.end(),-1);for(int y=Y0;y<=Y1;y++)for(int z=-R;z<=R;z++)for(int x=X0;x<=X1;x++)if(ty[id(x,y,z)]==2){u8 u=T(x,y-1,z);if(u!=1&&u!=3)continue;di[id(x,y,z)]=d.size();D q;q.x=x;q.y=y;q.z=z;q.sb=man(x,y,z,1,-1,0)==1;q.sc=man(x,y,z,0,0,1)==0;d.push_back(q);}pw.assign(d.size(),0);}
 for(auto&q:d){int x=q.x,y=q.y,z=q.z;q.nb.clear();bool up=T(x,y+1,z)==1;for(int k=0;k<4;k++){int a=x+HX[k],c=z+HZ[k];int j=DI(a,y,c);if(j>=0)q.nb.push_back(j);if(T(a,y,c)==1){if(!up){j=DI(a,y+1,c);if(j>=0)q.nb.push_back(j);}}else{j=DI(a,y-1,c);if(j>=0)q.nb.push_back(j);}}
  auto ord=[&](int msk,vector<int>&t){t.clear();int o[7],h[7];for(int f=0;f<7;f++){o[f]=f;unsigned X=x+FX[f]+OX,Y=y+FY[f]+OY,Z=z+FZ[f]+OZ;unsigned v=(Y+Z*31)*31+X;h[f]=(v^(v>>16))&msk;}stable_sort(o,o+7,[&](int a,int b){return h[a]<h[b];});
   for(int a=0;a<7;a++)for(int k=0;k<6;k++){int p=x+FX[o[a]]+NX[k],r=y+FY[o[a]]+NY[k],s=z+FZ[o[a]]+NZ[k];int j=DI(p,r,s);if(j>=0)t.push_back(j);}};
  if(full){ord(15,q.t);ord(31,q.tt);}}}
bool a32,hold;
void nc(int i){if(i<0){if(tmC<0)tmC=mx;return;}if(++dep>mx)mx=dep;if(over||++st>500000||dep>12000){over=true;dep--;return;}D&q=d[i];int own=pw[i],l=0;for(int j:q.nb)if(pw[j]>l)l=pw[j];int k=((on==1&&q.sb)||((on==2)&&q.sc))||(q.sc&&hold)?15:0;int j=own;if(k>0&&k>j-1)j=k;if(l>j)j=l-1;else if(j>0)--j;if(k>j-1)j=k;if(j!=own){pw[i]=j;auto&t=a32?q.tt:q.t;for(size_t m=0;m<t.size();m++)nc(t[m]);}dep--;}
void at(int x,int y,int z){int j=DI(x,y,z);if(j>=0)nc(j);}
void rs(){dep=mx=0;st=0;tmC=-1;over=false;}
int res[4],up,sumB,sumC;
int qi(){return id(1,0,1);}
void lev(){for(int k=0;k<6;k++)at(1+NX[k],-1+NY[k],NZ[k]);}
int both=0;double run(){ty[qi()]=1;build(false,true);int A=DI(0,0,1),r_=DI(1,-1,1);if(A<0||r_<0)return 0;hold=true;pw[A]=15;rs();a32=false;on=1;lev();if(over)return 0;up=mx;vector<int> s=pw;sumB=0;for(int p:s)sumB+=p;
 for(int m=0;m<=both;m++){pw=s;a32=m;rs();on=0;lev();if(over)return 0;res[m]=mx;}if(!both)res[1]=res[0];
 ty[qi()]=0;build(false,false);fill(pw.begin(),pw.end(),0);pw[A]=15;rs();a32=false;on=0;nc(r_);if(over)return 0;up=max(up,mx);s=pw;sumC=0;for(int p:s)sumC+=p;hold=false;for(int m=0;m<=both;m++){pw=s;a32=m;rs();nc(A);if(over)return 0;res[2+m]=mx;}if(!both)res[3]=res[2];
 if(up>900)return 0;static int M=getenv("M")?atoi(getenv("M")):0;if(M==1)return res[0];if(M==2)return res[2];int mn=*min_element(res,res+4);double av=(res[0]+res[1]+res[2]+res[3])/4.;return .6*mn+.4*av;}
int main(int c,char**a){X0=atoi(a[1]);X1=atoi(a[2]);Y0=atoi(a[3]);Y1=atoi(a[4]);R=atoi(a[5]);OX=atoi(a[6]);OZ=atoi(a[7]);unsigned sd=atoi(a[8]);double secs=atof(a[9]);W=X1-X0+1;L=2*R+1;H=Y1-Y0+1;P=W*L*H;ty.assign(P,0);fx.assign(P,0);di.assign(P,-1);mt19937 r(sd);
 if(a[10][0]!='-'){ifstream f(a[10]);int x0,x1,y0,y1,r0;string g;f>>x0>>x1>>y0>>y1>>r0>>g;int w=x1-x0+1,l=2*r0+1;for(size_t i=0;i<g.size();i++){int x=x0+i%w,z=(int)(i/w%l)-r0,y=y0+i/(w*l);if(in(x,y,z))ty[id(x,y,z)]=g[i]-'0';}}
 else for(int y=Y0;y<=Y1;y++)for(int z=-R;z<=R;z++)for(int x=X0;x<=X1;x++)ty[id(x,y,z)]=(y+100)%2==0?(r()%10<6?1:0):(r()%10<7?2:0);
 for(int y=Y0;y<=Y1;y++)for(int z=-R;z<=R;z++)for(int x=X0;x<=X1;x++){int i=id(x,y,z);auto f=F.find({x,y,z});if(f!=F.end()){ty[i]=f->second;fx[i]=1;}else if(open_(x,y,z)){ty[i]=0;fx[i]=1;}else if(noDust(x,y,z)){if(ty[i]==2)ty[i]=0;fx[i]=2;}}
 both=1;OY=60;int K=atoi(a[11]);
 // classes to protect: the strongest low value in strips K and K+8 (K+16 and K+24 behave the same)
 struct C{int x,z,mn[2],up;};vector<C> cs;
 for(int k=K;k<K+16;k+=8){C b{0,0,{0,0},0};for(int lo=0;lo<32;lo++){OX=2000;long z=((long)k*65536+32768-OX-OY*31L)/961;OZ=z;while(((OX+OY*31+OZ*961)&31)!=lo)OX++;run();int m=min(res[0],res[1]),n=min(res[2],res[3]);if(min(m,n)>min(b.mn[0],b.mn[1]))b={OX,OZ,{m,n},up};}cs.push_back(b);}
 auto ok=[&](){for(auto&q:cs){OX=q.x;OZ=q.z;fill(res,res+4,0);if(run()<=0)return false;int w=min(q.mn[0],q.mn[1]);if(*min_element(res,res+4)<w||up>q.up)return false;}return true;};
 auto cnt=[&](int t){return (int)count(ty.begin(),ty.end(),t);};
 ty[qi()]=0;int c0[4]={0,cnt(1),cnt(2),cnt(3)};
 auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 vector<int> o(P);iota(o.begin(),o.end(),0);bool ch=true;int pass=0;
 while(ch&&el()<secs){ch=false;pass++;shuffle(o.begin(),o.end(),r);
  // dust first, then blocks that hold no dust
  for(int t=0;t<2;t++)for(int i:o){if(el()>secs)break;if(fx[i]||!ty[i]||(t==0)!=(ty[i]==2))continue;int x=X0+i%W,y=Y0+i/(W*L),z=i/W%L-R;if(ty[i]!=2&&T(x,y+1,z)==2)continue;u8 old=ty[i];ty[i]=0;if(ok())ch=true;else ty[i]=old;}}
 bool good=ok();ty[qi()]=0;printf("type%d %s passes %d time %.0f | dust %d->%d full %d->%d slab %d->%d | class mins",K,good?"ok":"BAD",pass,el(),c0[2],cnt(2),c0[1],cnt(1),c0[3],cnt(3));for(auto&q:cs)printf(" %d(up %d)",min(q.mn[0],q.mn[1]),q.up);puts("");
 ofstream f(string("p")+a[11]+"_"+a[8]);f<<X0<<" "<<X1<<" "<<Y0<<" "<<Y1<<" "<<R<<"\n";for(int i=0;i<P;i++)f<<char('0'+ty[i]);f<<"\n";return 0;}
