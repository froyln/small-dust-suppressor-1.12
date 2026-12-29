// Checks every connected build of a given number of rails for a loop, in any update order, with the rail model of search_rail_loop.cpp.
// args: RULE RAILS PART PARTS STARTS [file: only test this build, and report how many of 1000 tries see the loop] [any: try all kinds on its positions]
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
struct P{int8_t x,y,z;bool operator==(const P&o)const{return x==o.x&&y==o.y&&z==o.z;}};
enum{NS,EW,AE,AW,AN,AS,SE,SW,NW,NE};
static const int DX[4]={0,0,-1,1},DZ[4]={-1,1,0,0}; // N S W E
int V13=0; bool ASY=false;int bag[4000],bn=0; const int SX=12,SY=13,SZ=12,LIM=60;int cd=0,cm=0,nt=0;long dtc=0;int dl[52]; int8_t g[SY][SZ][SX]; // rail index+1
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
bool load(const B&b){memset(g,0,sizeof g);memset(sup,0,sizeof sup);n=b.n;for(int i=0;i<n;i++){P q=b.pos[i];if(q.x<1||q.x>10||q.z<1||q.z>10||q.y<2||q.y>11)return false;P d=q;d.y--;if(at(q)>=0||sup[q.y][q.z][q.x]||at(d)>=0)return false;g[q.y][q.z][q.x]=i+1;sup[d.y][d.z][d.x]=true;pos[i]=q;kind[i]=b.kind[i];sh[i]=b.sh[i];pw[i]=b.pw[i];}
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
double exact(const B&b,mt19937_64&R,int cap,int&real){real=0;if(!load(b))return -1;auto r=[&](int m){return (int)(R()%m);};Lx.clear();memset(sl,-1,sizeof sl);for(int i=0;i<n;i++)if(!kind[i]){int ad=0;for(int d=0;d<4;d++)ad+=Rail::find(o(pos[i],d))>=0;if(ad==3){sl[i]=Lx.size();Lx.push_back(i);}}int l=Lx.size();if(l<1||l>24)return 0;memo.clear();cyc=0;int best=0;
  int cur[52];for(int rs=0;rs<REST&&!cyc;rs++){load(b);if(rs){for(int i=0;i<n;i++)if(r(2)){Rail q(i);int t=r(kind[i]?2:6);if(t>=2)t+=4;sh[i]=q.asc(t);}}ASY=true;int len=rs?r(6*l):0;for(int k=0;k<len;k++){bn=0;dep=0;tot=0;hit=0;nc(Lx[r(l)]);}
   for(int j=0;j<l&&!cyc;j++){int c0[52];memcpy(c0,sh,sizeof c0);
    ASY=false;dep=tot=mx=0;hit=0;nc(Lx[j]);if(hit||tot>4000){real=1;B z=b;memcpy(z.sh,c0,sizeof c0);memcpy(sh,c0,sizeof c0);z.trg=Lx[j];if(!quietp){printf("REAL LOOP rule %d ",V13);show(z,"");}return 1e6;}ASY=true;memcpy(sh,c0,sizeof c0);
    string key(n+3,0);for(int i=0;i<n;i++)key[i]=c0[i];unsigned w=1u<<j;key[n]=w&255;key[n+1]=w>>8&255;key[n+2]=w>>16&255;best=max(best,dfs(key,cap));memcpy(sh,c0,sizeof c0);}}
  ASY=false;return cyc?1000:best;}

B W;mt19937_64 R(1);int STARTS=6;long geo=0,geo3=0,builds=0,unsettled=0,dkeeps=0,cycles=0,reals=0;int part=0,parts=1,top=0;
int rn(int m){return (int)((unsigned)(R()>>33)%m);}
// Graph of all states reached from the starts, when any candidate rail may be updated at any time. A loop must lie in a strongly connected part where a detector rail turns.
// 0 no way to keep turning, 1 normal rails can keep turning, 2 a detector rail can too, 3 its own updates can feed it forever, if all rails wait for an update at first.
unordered_map<u64,int> id;vector<u64> St;vector<int> low,num,Stk;vector<char> onS;int tim=0,flagN=0;long capped=0;vector<vector<pair<int,char>>> E_;vector<vector<int>> comps;
u64 pk(){u64 k=0;for(int i=0;i<n;i++)k|=(u64)sh[i]<<(4*i);return k;}void upk(u64 k){for(int i=0;i<n;i++)sh[i]=k>>(4*i)&15;}
int node(u64 k){auto it=id.find(k);if(it!=id.end())return it->second;int v=St.size();id[k]=v;St.push_back(k);low.push_back(0);num.push_back(0);onS.push_back(0);E_.push_back({});return v;}
void tarjan(int v,const vector<int>&C){num[v]=low[v]=++tim;Stk.push_back(v);onS[v]=1;if(St.size()>30000){capped++;}else for(int j:C){upk(St[v]);ASY=true;bn=0;dep=tot=0;hit=0;nt=0;dtc=0;nc(j);if(!nt&&!dtc)continue;char d=dtc>0;int w=node(pk());E_[v].push_back({w,d});if(!num[w]){tarjan(w,C);low[v]=min(low[v],low[w]);}else if(onS[w])low[v]=min(low[v],num[w]);}
  if(low[v]==num[v]){vector<int> c;int w;do{w=Stk.back();Stk.pop_back();onS[w]=0;c.push_back(w);}while(w!=v);if(c.size()>1){flagN=1;set<int> in(c.begin(),c.end());bool d=false;for(int x:c)for(auto&e:E_[x])if(e.second&&in.count(e.first))d=true;if(d)comps.push_back(c);}}}
// Quick first look: is there any way to come back to an earlier state? If not, the build always settles.
const int HB=1<<17;u64 hk[HB];unsigned hs[HB],hg=0;char hc[HB];int hn;
int look(u64 k){unsigned h=(k*0x9E3779B97F4A7C15ull)>>47;while(hs[h]==hg&&hk[h]!=k)h=(h+1)&(HB-1);return h;}
bool back(u64 k,const vector<int>&C){int h=look(k);if(hs[h]==hg)return hc[h]==1;if(++hn>HB/2)return true;hs[h]=hg;hk[h]=k;hc[h]=1;
  for(int j:C){upk(k);bn=0;dep=tot=0;hit=0;nt=0;dtc=0;nc(j);if(!nt&&!dtc)continue;u64 w=pk();if(back(w,C))return true;}hc[h]=2;return false;}
int full(const vector<int>&C);
int filter(const vector<int>&C){hg++;hn=0;ASY=true;bool b=false;for(int t=0;t<STARTS&&!b;t++){for(int i=0;i<n;i++){Rail q(i);int w=rn(kind[i]?2:6);if(w>=2)w+=4;sh[i]=q.asc(w);}b=back(pk(),C);}return b?full(C):0;}
int full(const vector<int>&C){id.clear();St.clear();low.clear();num.clear();onS.clear();E_.clear();comps.clear();Stk.clear();tim=0;flagN=0;
  for(int t=0;t<STARTS;t++){for(int i=0;i<n;i++){Rail q(i);int w=rn(kind[i]?2:6);if(w>=2)w+=4;sh[i]=q.asc(w);}int v=node(pk());if(!num[v])tarjan(v,C);}
  if(comps.empty())return flagN;Lx=C;memset(sl,-1,sizeof sl);for(int j=0;j<(int)C.size();j++)sl[C[j]]=j;memo.clear();cyc=0;unsigned all=(1u<<C.size())-1;
  for(auto&c:comps)for(int x:c){string key(n+3,0);upk(St[x]);for(int i=0;i<n;i++)key[i]=sh[i];key[n]=all&255;key[n+1]=all>>8&255;key[n+2]=0;int b=dfs(key,200000);if(!cyc&&b>top)top=b;if(cyc)return 3;}
  if(memo.size()>200000)capped++;return 2;}
// Only rails that can turn forever matter. A detector rail has one shape for each axis, so it needs a turning normal rail on both axes.
// A turning normal rail has exactly 3 rails around it and is reached by the updates of a turning detector rail.
long tried=0;
void test(){int m=W.n;memset(g,0,sizeof g);n=m;for(int i=0;i<m;i++){pos[i]=W.pos[i];g[pos[i].y][pos[i].z][pos[i].x]=i+1;}
  unsigned three=0,near[16],ax[16][2],poke[16];for(int i=0;i<m;i++){near[i]=ax[i][0]=ax[i][1]=poke[i]=0;}
  for(int i=0;i<m;i++){int a=0;for(int d=0;d<4;d++){int k=Rail::find(o(pos[i],d));a+=k>=0;}if(a==3)three|=1u<<i;
    for(int j=0;j<m;j++)if(j!=i){int dx=abs(pos[i].x-pos[j].x),dz=abs(pos[i].z-pos[j].z),dy=pos[j].y-pos[i].y;if(dx+dz==1&&abs(dy)<2){near[i]|=1u<<j;ax[i][dz]|=1u<<j;}
      if(V13?(dx+dz==1&&abs(dy)<2)||(dx+dz==0&&abs(dy)==2):dx+dz==1&&!dy)poke[i]|=1u<<j;}}
  auto fix=[&](unsigned&N,unsigned&D){for(;;){unsigned N2=0,D2=0;for(int i=0;i<m;i++){if(D>>i&1&&ax[i][0]&N&&ax[i][1]&N)D2|=1u<<i;}for(int i=0;i<m;i++)if(N>>i&1&&poke[i]&D2)N2|=1u<<i;if(N2==N&&D2==D)return N!=0;N=N2;D=D2;}};
  unsigned full=(1u<<m)-1,N0=three,D0=full;if(!three||!fix(N0,D0))return;geo3++;
  for(unsigned D=1;D<=full;D++){unsigned N=three&~D,L=D;if(!fix(N,L))continue;unsigned r1=N,r2;for(int i=0;i<m;i++)if(N>>i&1)r1|=near[i];r2=r1;for(int i=0;i<m;i++)if(r1>>i&1)r2|=near[i];
    if(r2!=full||(D&~r1))continue; // a smaller build, or one with a normal rail there, does the same
    vector<int> C;for(int i=0;i<m;i++){if(N>>i&1)C.push_back(i);kind[i]=D>>i&1;pw[i]=false;}int l=C.size();
    for(int p=0;p<(1<<l);p++){for(int j=0;j<l;j++)pw[C[j]]=p>>j&1;builds++;int f=filter(C);if(f)unsettled++;if(f<2)continue;dkeeps++;if(f<3)continue;cycles++;B b=W;for(int i=0;i<m;i++){b.kind[i]=kind[i];b.pw[i]=pw[i];b.sh[i]=0;}if(cycles<=2)show(b,"cycle");load(b);}}}
// Redelmeier: every connected set once. Cell 0 is the lowest in (y,z,x) order.
const int O=12,S2=25;static bool seen[S2][S2][S2];static bool occ[S2][S2][S2];struct V{int x,y,z;};vector<V> cur;
void rec(vector<V> un,int N){while(!un.empty()){V c=un.back();un.pop_back();if(occ[c.y+1][c.z][c.x]||occ[c.y-1][c.z][c.x])continue;cur.push_back(c);occ[c.y][c.z][c.x]=true;
    if((int)cur.size()==N){if(geo++%parts==part){int a=99,b=99,d=99;for(V&v:cur){a=min(a,v.x);b=min(b,v.y);d=min(d,v.z);}W.n=N;for(int i=0;i<N;i++)W.pos[i]=P{(int8_t)(cur[i].x-a+1),(int8_t)(cur[i].y-b+2),(int8_t)(cur[i].z-d+1)};bool ok=true;for(int i=0;i<N;i++)if(W.pos[i].x>10||W.pos[i].y>11||W.pos[i].z>10)ok=false;if(!ok){fprintf(stderr,"too big\n");exit(1);}test();}}
    else{vector<V> u2=un,ad;for(int d=0;d<4;d++)for(int h=-1;h<=1;h++){V q{c.x+DX[d],c.y+h,c.z+DZ[d]};if(q.y<O||(q.y==O&&(q.z<O||(q.z==O&&q.x<=O))))continue;if(seen[q.y][q.z][q.x])continue;seen[q.y][q.z][q.x]=true;ad.push_back(q);u2.push_back(q);}
      rec(u2,N);for(V&q:ad)seen[q.y][q.z][q.x]=false;}
    occ[c.y][c.z][c.x]=false;cur.pop_back();}}
int main(int c,char**a){V13=atoi(a[1]);int N=atoi(a[2]);part=atoi(a[3]);parts=atoi(a[4]);STARTS=atoi(a[5]);R.seed(part+77);quietp=true;
  if(c>6){B b;FILE*f=fopen(a[6],"r");fscanf(f,"%d %d",&b.n,&b.trg);for(int i=0;i<b.n;i++){int x,y,z,k,s,p;fscanf(f,"%d%d%d%d%d%d",&x,&y,&z,&k,&s,&p);b.pos[i]=P{(int8_t)x,(int8_t)y,(int8_t)z};b.kind[i]=k;b.sh[i]=0;b.pw[i]=p;}
    if(c>7){W=b;test();printf("%s: rule %d, all kinds on these positions: builds %ld detectorkeepsturning %ld cycles %ld\n",a[6],V13,builds,dkeeps,cycles);return 0;}int f2=0,ex=0;for(int t=0;t<1000;t++){load(b);vector<int> C;for(int i=0;i<n;i++)if(!kind[i]){int q=0;for(int d=0;d<4;d++)q+=Rail::find(o(pos[i],d))>=0;if(q==3)C.push_back(i);}int f=filter(C);if(f>1)f2++;if(f>2)ex++;}printf("%s: filter passes %d, loop seen %d of 1000\n",a[6],f2,ex);return 0;}
  seen[O][O][O]=true;rec({V{O,O,O}},N);printf("rule %d rails %d part %d/%d shapes %ld (that could keep turning, here %ld) builds %ld neversettle %ld detectorkeepsturning %ld cycles %ld capped %ld longest %d\n",V13,N,part,parts,geo,geo3,builds,unsettled,dkeeps,cycles,capped,top);}
