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
bool forb[52][52];int csrc=-1;
void nc(int i){int cs=csrc;csrc=-1;struct Rst{int v;~Rst(){csrc=v;}}rst{cs};if(cs>=0&&forb[cs][i])return;if(ASY&&dep>0){if(!kind[i]&&bn<3990){for(int k=0;k<bn;k++)if(bag[k]==i)return;bag[bn++]=i;}return;} // neighbour update from a power-source block
  tot++;if(hit||tot>1500||kind[i])return;if(++dep>mx)mx=dep;if(dep>LIM){hit=true;dep--;return;}
  int a=0;for(int d=0;d<4;d++){P q=o(pos[i],d),u=q,w=q;u.y++;w.y--;if(at(q)>=0||at(u)>=0||at(w)>=0)a++;}
  if(a==3){Rail r(i);int o0=sh[i];int c0=cd;cur_i=i;willturn(r,i);r.place(pw[i],false);cd=c0;}dep--;}
void ring(P p){static const int D[6][3]={{-1,0,0},{1,0,0},{0,-1,0},{0,1,0},{0,0,-1},{0,0,1}};for(auto&d:D){int k=at(P{(int8_t)(p.x+d[0]),(int8_t)(p.y+d[1]),(int8_t)(p.z+d[2])});if(k>=0)nc(k);}}
void setS(int i,int s){int old=sh[i];if(old==s)return;sh[i]=s;if(hit)return;if(!kind[i]){cd++;nt++;if(cd>cm)cm=cd;}else if(kind[i]==1){dtc++;dl[i]++;}
  if(V13&&kind[i]==1){P p=pos[i];csrc=i;if(old>=AE&&old<=AS){P u=p;u.y++;ring(u);}P w=p;w.y--;ring(w);csrc=-1;ring(p);if(sh[i]!=s)return;}
  if(kind[i]==1)ring(pos[i]);}

struct B{int n;P pos[52];int kind[52],sh[52];bool pw[52];int trg;};
static bool sup[SY][SZ][SX];
bool load(const B&b){memset(g,0,sizeof g);memset(sup,0,sizeof sup);n=b.n;for(int i=0;i<n;i++){P q=b.pos[i];if(q.x<1||q.x>7||q.z<1||q.z>7||q.y<2||q.y>7)return false;P d=q;d.y--;if(at(q)>=0||sup[q.y][q.z][q.x]||at(d)>=0)return false;g[q.y][q.z][q.x]=i+1;sup[d.y][d.z][d.x]=true;pos[i]=q;kind[i]=b.kind[i];sh[i]=b.sh[i];pw[i]=b.pw[i];}
  for(int i=0;i<n;i++){Rail q(i);int s=sh[i];if(s>=AE&&s<=AS)s=(s<=AW)?EW:NS;if(kind[i]&&s>AS)s=NS;sh[i]=q.asc(s);}return true;}
double score(const B&b,int tr){dep=mx=tot=0;hit=false;nc(tr);return hit||tot>1500?1e6:mx*10+min(tot,300)*.1;}
void show(const B&b,const char*t){load(b);printf("%s n=%d trigger=%d |",t,b.n,b.trg);for(int j=0;j<n;j++)printf(" %d,%d,%d,%c%d%s",pos[j].x,pos[j].y,pos[j].z,"NDA"[kind[j]],sh[j],pw[j]?"p":"");puts("");}





#include <unordered_map>
// exact: explore (shapes, set of waiting pokes) from every long-run state; longest self-fed chain, or a cycle. Then try real order in all visited states.
struct G{int l;int L[52];int slot[52];};
int REST=10;bool quietp=false;int cyc,lng;long nodes;unordered_map<string,int> memo;vector<int> Lx;int sl[52];
int dfs(const string&key,int cap){ // returns longest number of turns; -1 while on stack
  auto it=memo.find(key);if(it!=memo.end()){if(it->second==-1){cyc=1;return 0;}return it->second;}if((long)memo.size()>cap||cyc)return 0;memo[key]=-1;int best=0;unsigned bag0=(unsigned char)key[n]|((unsigned char)key[n+1]<<8)|((unsigned char)key[n+2]<<16);
  for(int j=0;j<(int)Lx.size();j++)if(bag0>>j&1){for(int i=0;i<n;i++)sh[i]=key[i];bn=0;dep=tot=mx=0;nt=0;hit=0;ASY=true;nc(Lx[j]);int turned=nt>0;unsigned nb=bag0&~(1u<<j);for(int k=0;k<bn;k++)if(sl[bag[k]]>=0)nb|=1u<<sl[bag[k]];string k2(n+3,0);for(int i=0;i<n;i++)k2[i]=sh[i];k2[n]=nb&255;k2[n+1]=nb>>8&255;k2[n+2]=nb>>16&255;if(!nb){best=max(best,turned);continue;}best=max(best,turned+dfs(k2,cap));if(cyc)return best;}
  memo[key]=best;return best;}
double exact(const B&b,mt19937_64&R,int cap,int&real){real=0;if(!load(b))return -1;auto r=[&](int m){return (int)(R()%m);};Lx.clear();memset(sl,-1,sizeof sl);for(int i=0;i<n;i++)if(!kind[i]){int ad=0;for(int d=0;d<4;d++)ad+=Rail::find(o(pos[i],d))>=0;if(ad==3){sl[i]=Lx.size();Lx.push_back(i);}}int l=Lx.size();if(l<2||l>24)return 0;memo.clear();cyc=0;int best=0;
  int cur[52];for(int rs=0;rs<REST&&!cyc;rs++){load(b);if(rs){for(int i=0;i<n;i++)if(r(2)){Rail q(i);int t=r(kind[i]?2:6);if(t>=2)t+=4;sh[i]=q.asc(t);}}ASY=true;int len=rs?r(6*l):0;for(int k=0;k<len;k++){bn=0;dep=0;tot=0;hit=0;nc(Lx[r(l)]);}
   for(int j=0;j<l&&!cyc;j++){int c0[52];memcpy(c0,sh,sizeof c0);
    ASY=false;dep=tot=mx=0;hit=0;nc(Lx[j]);if(hit||tot>4000){real=1;B z=b;memcpy(z.sh,c0,sizeof c0);memcpy(sh,c0,sizeof c0);z.trg=Lx[j];if(!quietp){printf("REAL LOOP rule %d ",V13);show(z,"");}return 1e6;}ASY=true;memcpy(sh,c0,sizeof c0);
    string key(n+3,0);for(int i=0;i<n;i++)key[i]=c0[i];unsigned w=1u<<j;key[n]=w&255;key[n+1]=w>>8&255;key[n+2]=w>>16&255;best=max(best,dfs(key,cap));memcpy(sh,c0,sizeof c0);}}
  ASY=false;return cyc?1000:best;}
int minimise(const B&q,mt19937_64&R,vector<pair<int,int>>&keep){vector<pair<int,int>> pr;load(q);for(int i=0;i<n;i++)if(kind[i]==1)for(int j=0;j<n;j++)if(!kind[j]){int d=abs(pos[i].x-pos[j].x)+abs(pos[i].z-pos[j].z),y=pos[j].y-pos[i].y;if((d==1&&abs(y)==1)||(d==0&&abs(y)==2))pr.push_back({i,j});}
  shuffle(pr.begin(),pr.end(),R);int real;keep.clear();quietp=true;for(auto&e:pr){forb[e.first][e.second]=true;double s=exact(q,R,6000,real);if(s<1000){forb[e.first][e.second]=false;keep.push_back(e);}}memset(forb,0,sizeof forb);return keep.size();}
int main(int c,char**a){int mk=99;map<int,int> mh;V13=atoi(a[1]);mt19937_64 R(atoll(a[2])+5);double sec=atof(a[3]);int MAXN=atoi(a[4]);long IT=atol(a[5]);B sd;FILE*f=fopen(a[6],"r");fscanf(f,"%d %d",&sd.n,&sd.trg);for(int i=0;i<sd.n;i++){int x,y,z,k,s,p;fscanf(f,"%d%d%d%d%d%d",&x,&y,&z,&k,&s,&p);sd.pos[i]=P{(int8_t)x,(int8_t)y,(int8_t)z};sd.kind[i]=k;sd.sh[i]=s;sd.pw[i]=p;}
  int real;REST=200;double s0=exact(sd,R,200000,real);printf("start: longest self-fed chain %.0f%s states %zu\n",s0,cyc?" (CYCLE)":"",memo.size());if(sec<1)return 0;REST=6;
  auto r=[&](int m){return (int)(R()%m);};auto U=[&]{return (R()>>11)*0x1p-53;};auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  long ev=0,cycles=0,reals=0;double top=0;B bt=sd,bc;int cn=99,rn=99;map<int,int> ends;
  while(el()<sec){B b=sd;double cur=s0>=1000?20:s0;for(long it=0;it<IT&&el()<sec;it++){double T=2.*pow(.15,(double)it/IT);B q=b;for(int e=0,E=1+r(3);e<E;e++){int m=r(12);
      if(m<4&&q.n<MAXN){P z=q.pos[r(q.n)];if(r(3)==0)z.y+=r(2)?2:-2;else z=o(z,r(4),r(3)-1);q.pos[q.n]=z;q.kind[q.n]=r(2)?0:r(5)?1:2;q.sh[q.n]=r(2);q.pw[q.n]=r(2);q.n++;}
      else if(m<6&&q.n>1){int i=r(q.n);q.n--;q.pos[i]=q.pos[q.n];q.kind[i]=q.kind[q.n];q.sh[i]=q.sh[q.n];q.pw[i]=q.pw[q.n];}
      else if(m==6){int i=r(q.n);q.kind[i]=r(3);if(q.kind[i]&&q.sh[i]>5)q.sh[i]=0;} else if(m==7)q.pw[r(q.n)]^=1; else if(m==8){int i=r(q.n);int s=r(q.kind[i]?2:6);q.sh[i]=s<2?s:s+4;} else if(m==9)q.pos[r(q.n)].y+=r(2)*2-1; else {int i=r(q.n);q.pos[i]=o(q.pos[r(q.n)],r(4),r(3)-1);}}
      for(int i=0;i<q.n;i++)if(q.kind[i])q.pw[i]=0;double s=exact(q,R,4000,real);if(s<0)continue;ev++;if(real){if(1){reals++;vector<pair<int,int>> kp;int m=minimise(q,R,kp);mh[m]++;if(m<mk){mk=m;cn=q.n;bc=q;printf("needs %d extra (real):",m);load(q);for(auto&e:kp)printf(" D(%d,%d,%d)->N(%d,%d,%d)",pos[e.first].x,pos[e.first].y,pos[e.first].z,pos[e.second].x,pos[e.second].y,pos[e.second].z);show(q," ");fflush(stdout);}s=60-5*m;}else fflush(stdout);if(q.n<rn){rn=q.n;}quietp=true;}
      if(s>=1000&&!real){cycles++;vector<pair<int,int>> kp;int m=minimise(q,R,kp);mh[m]++;if(m<mk||(m==mk&&q.n<cn)){mk=m;cn=q.n;bc=q;printf("needs %d extra:",m);load(q);for(auto&e:kp)printf(" D(%d,%d,%d)->N(%d,%d,%d)",pos[e.first].x,pos[e.first].y,pos[e.first].z,pos[e.second].x,pos[e.second].y,pos[e.second].z);show(q," ");fflush(stdout);}s=60-5*m;}s-=q.n*.03;if(s>=cur||U()<exp((s-cur)/T)){b=q;cur=s;if(s>top){top=s;bt=q;}}}
    ends[(int)cur]++;}
  printf("%s %s evals %ldk any-order cycles %ld REAL loops %ld (%d rails) best %.1f ends:",V13?"1.13":"1.12",a[6],ev/1000,cycles,reals,rn,top);printf("\n   extra updates needed:");for(auto&e:mh)printf(" %d:%dx",e.first,e.second);puts("");if(cn<99)show(bc,"  smallest with a cycle");else show(bt,"  best");}
