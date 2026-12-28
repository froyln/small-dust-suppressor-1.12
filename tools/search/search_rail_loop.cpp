// Fast model of 1.12 rail turning. Kinds: 0 normal, 1 detector, 2 activator (unpowered). args: v13 seed seconds dump(0=search, n=dump n cases) 
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
struct P{int8_t x,y,z;bool operator==(const P&o)const{return x==o.x&&y==o.y&&z==o.z;}};
enum{NS,EW,AE,AW,AN,AS,SE,SW,NW,NE};
static const int DX[4]={0,0,-1,1},DZ[4]={-1,1,0,0}; // N S W E
int V13=0; bool ASY=false;int bag[4000],bn=0; const int SX=9,SY=10,SZ=9,LIM=60;int cd=0,cm=0,nt=0;long dtc=0;int dl[52]; int8_t g[SY][SZ][SX]; // rail index+1
int n;P pos[52];int kind[52],sh[52];bool pw[52];int dep,mx,tot;bool hit;
inline int at(P p){if(p.x<0||p.x>=SX||p.y<0||p.y>=SY||p.z<0||p.z>=SZ)return -1;return g[p.y][p.z][p.x]-1;}
inline P o(P p,int d,int u=0){return P{(int8_t)(p.x+DX[d]),(int8_t)(p.y+u),(int8_t)(p.z+DZ[d])};}
struct Rail{int i;P p;int c;P con[4];int st;
  Rail(int k):i(k),p(pos[k]),st(sh[k]){upd(st);}
  void upd(int s){static const int A[10][4]={{0,0,1,0},{2,0,3,0},{2,0,3,1},{2,1,3,0},{0,1,1,0},{0,0,1,1},{3,0,1,0},{2,0,1,0},{2,0,0,0},{3,0,0,0}};c=2;con[0]=o(p,A[s][0],A[s][1]);con[1]=o(p,A[s][2],A[s][3]);}
  static int find(P q){int k=at(q);if(k>=0)return k;P u=q;u.y++;k=at(u);if(k>=0)return k;u.y-=2;return at(u);}
  bool ct(P q){for(int k=0;k<c;k++)if(con[k].x==q.x&&con[k].z==q.z)return true;return false;}
  void soft(){for(int k=0;k<c;k++){int f=find(con[k]);if(f>=0){Rail r(f);if(r.ct(p)){con[k]=r.p;continue;}}for(int j=k;j+1<c;j++)con[j]=con[j+1];c--;k--;}}
  bool can(Rail&r){return ct(r.p)||c!=2;}
  bool nb(int d){int f=find(o(p,d));if(f<0)return false;Rail r(f);r.soft();return r.can(*this);}
  int asc(int s){if(s==NS){if(at(o(p,0,1))>=0)s=AN;if(at(o(p,1,1))>=0)s=AS;}if(s==EW){if(at(o(p,3,1))>=0)s=AE;if(at(o(p,2,1))>=0)s=AW;}return s<0?NS:s;}
  void connect(Rail&r);void place(bool powered,bool force);};
void setS(int i,int s);
void Rail::connect(Rail&r){con[c++]=r.p;bool N=ct(o(p,0)),S=ct(o(p,1)),W=ct(o(p,2)),E=ct(o(p,3));int s=-1;if(N||S)s=NS;if(W||E)s=EW;if(!kind[i]){if(S&&E&&!N&&!W)s=SE;if(S&&W&&!N&&!E)s=SW;if(N&&W&&!S&&!E)s=NW;if(N&&E&&!S&&!W)s=NE;}st=asc(s);setS(i,st);}
void Rail::place(bool powered,bool force){bool N=nb(0),S=nb(1),W=nb(2),E=nb(3);int s=-1;if((N||S)&&!W&&!E)s=NS;if((W||E)&&!N&&!S)s=EW;
  if(!kind[i]){if(S&&E&&!N&&!W)s=SE;if(S&&W&&!N&&!E)s=SW;if(N&&W&&!S&&!E)s=NW;if(N&&E&&!S&&!W)s=NE;}
  if(s<0){if(N||S)s=NS;if(W||E)s=EW;if(!kind[i]){if(powered){if(S&&E)s=SE;if(W&&S)s=SW;if(E&&N)s=NE;if(N&&W)s=NW;}else{if(N&&W)s=NW;if(E&&N)s=NE;if(W&&S)s=SW;if(S&&E)s=SE;}}}
  s=asc(s);upd(s);st=s;if(force||sh[i]!=s){setS(i,s);for(int k=0;k<c;k++){int f=find(con[k]);if(f>=0){Rail r(f);r.soft();if(r.can(*this))r.connect(*this);}}}}
int cur_i=-1;
void willturn(Rail&r,int i){/* chain depth is counted in setS */}
void nc(int i){if(ASY&&dep>0){if(!kind[i]&&bn<3990){for(int k=0;k<bn;k++)if(bag[k]==i)return;bag[bn++]=i;}return;} // neighbour update from a power-source block
  tot++;if(hit||tot>1500||kind[i])return;if(++dep>mx)mx=dep;if(dep>LIM){hit=true;dep--;return;}
  int a=0;for(int d=0;d<4;d++){P q=o(pos[i],d),u=q,w=q;u.y++;w.y--;if(at(q)>=0||at(u)>=0||at(w)>=0)a++;}
  if(a==3){Rail r(i);int o0=sh[i];int c0=cd;cur_i=i;willturn(r,i);r.place(pw[i],false);cd=c0;}dep--;}
void ring(P p){static const int D[6][3]={{-1,0,0},{1,0,0},{0,-1,0},{0,1,0},{0,0,-1},{0,0,1}};for(auto&d:D){int k=at(P{(int8_t)(p.x+d[0]),(int8_t)(p.y+d[1]),(int8_t)(p.z+d[2])});if(k>=0)nc(k);}}
void setS(int i,int s){int old=sh[i];if(old==s)return;sh[i]=s;if(hit)return;if(!kind[i]){cd++;nt++;if(cd>cm)cm=cd;}else if(kind[i]==1){dtc++;dl[i]++;}
  if(V13&&kind[i]==1){P p=pos[i];if(old>=AE&&old<=AS){P u=p;u.y++;ring(u);}ring(p);P w=p;w.y--;ring(w);if(sh[i]!=s)return;}
  if(kind[i]==1)ring(pos[i]);}

struct B{int n;P pos[52];int kind[52],sh[52];bool pw[52];int trg;};
static bool sup[SY][SZ][SX];
bool load(const B&b){memset(g,0,sizeof g);memset(sup,0,sizeof sup);n=b.n;for(int i=0;i<n;i++){P q=b.pos[i];if(q.x<1||q.x>7||q.z<1||q.z>7||q.y<2||q.y>7)return false;P d=q;d.y--;if(at(q)>=0||sup[q.y][q.z][q.x]||at(d)>=0)return false;g[q.y][q.z][q.x]=i+1;sup[d.y][d.z][d.x]=true;pos[i]=q;kind[i]=b.kind[i];sh[i]=b.sh[i];pw[i]=b.pw[i];}
  for(int i=0;i<n;i++){Rail q(i);int s=sh[i];if(s>=AE&&s<=AS)s=(s<=AW)?EW:NS;if(kind[i]&&s>AS)s=NS;sh[i]=q.asc(s);}return true;}
double score(const B&b,int tr){dep=mx=tot=0;hit=false;nc(tr);return hit||tot>1500?1e6:mx*10+min(tot,300)*.1;}
void show(const B&b,const char*t){load(b);printf("%s n=%d trigger=%d |",t,b.n,b.trg);for(int j=0;j<n;j++)printf(" %d,%d,%d,%c%d%s",pos[j].x,pos[j].y,pos[j].z,"NDA"[kind[j]],sh[j],pw[j]?"p":"");puts("");}




// evolve builds whose detector turns keep feeding themselves. args: v13 seed sec maxn iters seedfile|-
int main(int c,char**a){V13=atoi(a[1]);mt19937_64 R(atoll(a[2])+5);double sec=atof(a[3]);int MAXN=atoi(a[4]);long IT=atol(a[5]);auto r=[&](int m){return (int)(R()%m);};auto U=[&]{return (R()>>11)*0x1p-53;};auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  B sd;sd.n=0;if(a[6][0]!='-'){FILE*f=fopen(a[6],"r");fscanf(f,"%d %d",&sd.n,&sd.trg);for(int i=0;i<sd.n;i++){int x,y,z,k,s,p;fscanf(f,"%d%d%d%d%d%d",&x,&y,&z,&k,&s,&p);sd.pos[i]=P{(int8_t)x,(int8_t)y,(int8_t)z};sd.kind[i]=k;sd.sh[i]=s;sd.pw[i]=p;}}
  long ev=0,rs=0,loops=0;int small=99;B bl,bt;double top=-1;map<int,int> ends;int lsh[52],ltr;
  auto fit=[&](const B&b)->double{if(!load(b))return -1;ev++;int L[52],l=0;for(int i=0;i<n;i++)if(!kind[i]){int ad=0;for(int d=0;d<4;d++)ad+=Rail::find(o(pos[i],d))>=0;if(ad==3)L[l++]=i;}if(l<2)return 0;
    
    
    ASY=true;auto step=[&](int i){dep=tot=mx=0;nt=0;hit=0;nc(i);return nt;};auto quiet=[&](int K){long t=0;for(int k=0;k<K;k++){bn=0;t+=step(L[r(l)]);}bn=0;return t;};
    if(!quiet(10*l)){ASY=false;return 0;}dtc=0;quiet(25*l);if(!dtc){ASY=false;return .2;}dtc=0;quiet(30*l);if(!dtc){ASY=false;return .3;}
    memset(dl,0,sizeof dl);long ns=0,fo=0,sum=0,ss=0;int big=0;int K=60*l;for(int k=0;k<K;k++){int i0=L[r(l)];
      if(k%4==0){int o1[52];memcpy(o1,sh,n*4);ASY=false;step(i0);bool h=hit||tot>4000;ASY=true;if(h){memcpy(lsh,o1,sizeof lsh);ltr=i0;ASY=false;return 1e6;}memcpy(sh,o1,n*4);}
      bn=0;long d0=dtc;step(i0);if(dtc==d0){bn=0;continue;}ns++;int st=0;while(bn&&st<60){int j=r(bn),m=bag[j];bag[j]=bag[--bn];if(step(m))st++;}bn=0;fo+=st>0;sum+=st;ss+=st*st;big=max(big,st);}
    ASY=false;hit=0;if(!ns)return .4;int nd=0;for(int i=0;i<n;i++)nd+=dl[i]>0;
    return 3+min(nd,5)*.5+10.*fo/ns+6*log(1+5.*ss/ns)+3*log(1+big)-n*.04;};
  while(el()<sec){rs++;B b;if(sd.n)b=sd;else{b.n=1;b.pos[0]=P{4,4,4};b.kind[0]=0;b.sh[0]=0;b.pw[0]=1;b.trg=0;}double cur=fit(b);
    for(long it=0;it<IT&&((it&63)||el()<sec);it++){double T=2.*pow(.1,(double)it/IT);B q=b;for(int e=0,E=1+r(3);e<E;e++){int m=r(12);
      if(m<4&&q.n<MAXN){P z=q.pos[r(q.n)];if(r(3)==0)z.y+=r(2)?2:-2;else z=o(z,r(4),r(3)-1);q.pos[q.n]=z;q.kind[q.n]=r(2)?0:r(5)?1:2;q.sh[q.n]=r(2);q.pw[q.n]=r(2);q.n++;}
      else if(m==4&&q.n>1){int i=r(q.n);q.n--;q.pos[i]=q.pos[q.n];q.kind[i]=q.kind[q.n];q.sh[i]=q.sh[q.n];q.pw[i]=q.pw[q.n];}
      else if(m==5){int i=r(q.n);q.kind[i]=r(3);if(q.kind[i]&&q.sh[i]>5)q.sh[i]=0;} else if(m==6)q.pw[r(q.n)]^=1; else if(m<9){int i=r(q.n);int s=r(q.kind[i]?2:6);q.sh[i]=s<2?s:s+4;} else if(m==9)q.pos[r(q.n)].y+=r(2)*2-1; else {int i=r(q.n);q.pos[i]=o(q.pos[r(q.n)],r(4),r(3)-1);}}
      for(int i=0;i<q.n;i++)if(q.kind[i])q.pw[i]=0;
      double s=fit(q);if(s<0)continue;if(s>=1e6){loops++;B z=q;memcpy(z.sh,lsh,sizeof lsh);z.trg=ltr;if(q.n<small){small=q.n;bl=z;show(bl,V13?"  1.13 LOOP":"  1.12 LOOP");fflush(stdout);}cur=999;break;}
      if(s>=cur||U()<exp((s-cur)/T)){b=q;cur=s;if(s>top){top=s;bt=q;}}}
    ends[min(99,(int)cur)]++;}
  printf("%s seed %s restarts %ld evals %ldk LOOPS %ld best %.1f ends:",V13?"1.13":"1.12",a[6],rs,ev/1000,loops,top);for(auto&e:ends)printf(" %d:%d",e.first,e.second);puts("");show(bt,"  best");}
