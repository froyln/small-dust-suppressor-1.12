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





// For many builds where detectors turn forever under pokes: which normal rails turned them, and does a detector's own update ever reach a normal rail that then turns?
int main(int c,char**a){V13=atoi(a[1]);mt19937_64 R(atoll(a[2])+5);double sec=atof(a[3]);int X=atoi(a[4]),Z=atoi(a[5]),lev=atoi(a[6]),mix=atoi(a[7]);auto r=[&](int m){return (int)(R()%m);};auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  long b=0,dosc=0,follow=0,dt=0,loops=0,b2=0,maxc=0;map<int,long> cas;int small=99;B bs;double bestf=0;B bf;bool file=c>8;B fb;if(file){FILE*f=fopen(a[8],"r");fscanf(f,"%d %d",&fb.n,&fb.trg);for(int i=0;i<fb.n;i++){int x,y,z,k,s,p;fscanf(f,"%d%d%d%d%d%d",&x,&y,&z,&k,&s,&p);fb.pos[i]=P{(int8_t)x,(int8_t)y,(int8_t)z};fb.kind[i]=k;fb.sh[i]=s;fb.pw[i]=p;}}
  while((b&63)||el()<sec){b++;B q;q.n=0;int hole=r(45);if(file)q=fb;else for(int x=0;x<X;x++)for(int z=0;z<Z;z++){int y=2+r(1+lev);for(int t=0;t<3&&y<=7&&q.n<48;t++){if(r(100)>=hole+(t?15:0)){int i=q.n;bool N=((x+z+y)&1)==0;if(r(100)<mix)N=!N;q.pos[i]=P{(int8_t)(x+1),(int8_t)y,(int8_t)(z+1)};q.kind[i]=N?0:1;q.pw[i]=N&&r(2);int s=r(N?6:2);q.sh[i]=s<2?s:s+4;q.n++;}y+=2+(r(3)==0);if(y>3+lev)break;}}
    if(q.n<5||!load(q))continue;int L[52],l=0;for(int i=0;i<n;i++)if(!kind[i]){int ad=0;for(int d=0;d<4;d++)ad+=Rail::find(o(pos[i],d))>=0;if(ad==3)L[l++]=i;}if(l<2)continue;ASY=true;
    // any normal rail may be poked (upper bound), bag then holds the updates that the detector turns really send
    auto run=[&](int K,bool cnt){long tn=0;for(int k=0;k<K;k++){int i=L[r(l)];bn=0;dep=tot=mx=0;nt=0;hit=0;long d0=dtc;nc(i);tn+=nt;if(cnt&&dtc>d0){dt++;int st=0;while(bn&&st<100){int j=r(bn),m=bag[j];bag[j]=bag[--bn];dep=tot=mx=0;nt=0;nc(m);if(nt)st++;}if(st)follow++;cas[min(st,9)]++;maxc=max(maxc,(long)st);}bn=0;}return tn;};
    if(!run(12*l,0)||!run(15*l,0)||!run(40*l,0))continue;dtc=0;run(80*l,0);if(!dtc)continue;run(150*l,0);dtc=0;run(200*l,0);if(!dtc)continue;dosc++;long f0=follow,dd=dt;run(200*l,1);if(follow>f0){b2++;double f=(follow-f0)/(double)(dt-dd);if(f>bestf){bestf=f;bf=q;}}}
  printf("rule %s %s%dx%d lev%d mix%d builds %ldk detectors-forever %ld, of these with a hand-over %ld | detector turns %ld, followed by a normal rail turning %ld, chain:",V13?"1.13":"1.12",file?a[8]:"",X,Z,lev,mix,b/1000,dosc,b2,dt,follow);for(auto&e:cas)printf(" %d:%ld",e.first,e.second);puts("");if(b2){printf("   hand-over rate %.2f",bestf);show(bf,"");}}
