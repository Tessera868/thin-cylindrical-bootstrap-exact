#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <queue>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using U=uint64_t;
int m;const int MAX=12,INF=100000000;
using Row=array<unsigned,MAX>;
struct DSU{
 int p[2*MAX],r[2*MAX];
 DSU(){for(int i=0;i<2*m;i++)p[i]=i,r[i]=0;}
 int find(int a){while(a!=p[a])a=p[a];return a;}
 bool join(int a,int b){a=find(a),b=find(b);if(a==b||r[a]+r[b]>1)return false;p[b]=a;r[a]+=r[b];return true;}
};
Row decomp(U s){Row a={};for(int i=0;i<m;i++)a[i]=(s>>(5*i))&31;return a;}
U encode(const Row&a){U s=0;for(int i=0;i<m;i++)s|=(U)a[i]<<(5*i);return s;}
U canonical(const Row&a){
 U best=~U(0);for(int sign:{1,-1})for(int start=0;start<m;start++){
   int rem[32]={},cnt=0;U code=0;
   for(int i=0,pos=start;i<m;i++,pos=(pos+sign+m)%m){auto l=a[pos];if(!l)continue;if(!rem[l])rem[l]=++cnt+(l&16);code|=(U)rem[l]<<(5*i);}
   best=min(best,code);
 }return best;
}
bool trans(const Row&s,unsigned mask,bool end,Row&t){
 DSU d;int rp[32];fill(rp,rp+32,-1);
 for(int i=0;i<m;i++)if(s[i]){if(rp[s[i]]<0)rp[s[i]]=i,d.r[i]=!!(s[i]&16);else d.p[i]=rp[s[i]];}
 for(int i=0;i<m;i++)if(mask>>i&1)d.r[m+i]=end;
 for(int i=0;i<m;i++){int j=(i+1)%m;if((mask>>i&1)&&(mask>>j&1)&&!d.join(m+i,m+j))return false;}
 for(int i=0;i<m;i++)if(s[i]&&(mask>>i&1)&&!d.join(i,m+i))return false;
 int rem[2*MAX]={},cnt=0;
 for(int i=0;i<m;i++){if(!(mask>>i&1)){t[i]=0;continue;}int r=d.find(m+i);if(!rem[r])rem[r]=++cnt+16*d.r[r];t[i]=rem[r];}return true;
}
int gcd(int a,int b){return !b?a:gcd(b,a%b);}
struct E{int j,w;};
void run(int M){
 m=M;int a=m/gcd(m,3),b=3/gcd(m,3);if(m==4)a=3,b=2;
 int K=2*m+8;unordered_map<U,int> ids;vector<U> states;vector<vector<E>> T;vector<int> F,initial;
 auto add=[&](U c){auto [it,ok]=ids.emplace(c,states.size());if(ok){states.push_back(c);initial.push_back(INF);}return it->second;};
 Row z={},t;
 for(unsigned u=0;u<(1u<<m);u++)if(trans(z,u,true,t)){
  int i=add(canonical(t));initial[i]=min(initial[i],b*(m-__builtin_popcount(u))-a);
 }
 unsigned long long edges=0;
 for(size_t i=0;i<states.size();i++){
  Row s=decomp(states[i]);vector<E> ts;int f=m;unordered_map<int,int> dest;
  for(unsigned u=0;u<(1u<<m);u++){
   int w=m-__builtin_popcount(u);if(!trans(s,u,false,t))continue;
   int j=add(canonical(t));auto [it,newkey]=dest.emplace(j,w);if(!newkey)it->second=min(it->second,w);
   if(w<f&&trans(s,u,true,t))f=w;
  }
  for(auto [j,w]:dest)ts.push_back({j,w});edges+=ts.size();T.push_back(move(ts));F.push_back(f);
 }
 cout<<"M "<<m<<" states "<<states.size()<<" arcs "<<edges<<endl;
 int N=states.size();vector<int> d(N),v(N),w(N);for(int i=0;i<N;i++)d[i]=b*F[i]-a;
 int it=0;for(;it<N;it++){
  for(int i=0;i<N;i++){w[i]=d[i];for(auto e:T[i])w[i]=min(w[i],b*e.w-a+d[e.j]);}
  if(w==d)break;d.swap(w);
 }assert(it<N);
 for(int i=0;i<N;i++){assert(d[i]<=b*F[i]-a);for(auto e:T[i])assert(d[i]<=b*e.w-a+d[e.j]);}
 cout<<"DIST "<<it<<" "<<*min_element(d.begin(),d.end())<<" "<<*max_element(d.begin(),d.end())<<endl;
 v=initial;for(int i=0;i<N;i++)if(v[i]!=INF&&v[i]+d[i]>K)v[i]=INF;
 map<vector<int>,int> hist;vector<int> H;int start=-1,period=-1;
 for(int n=2;n<=500;n++){
  int h=INF;for(int i=0;i<N;i++)if(v[i]!=INF)h=min(h,v[i]+b*F[i]-a);
  assert(h<=K&&(h+a*n)%b==0);H.push_back(h);
  auto [p,f]=hist.emplace(v,n);if(!f){start=p->second;period=n-start;break;}
  fill(w.begin(),w.end(),INF);for(int i=0;i<N;i++)if(v[i]!=INF)for(auto e:T[i]){
   int r=v[i]+b*e.w-a;if(r+d[e.j]<=K)w[e.j]=min(w[e.j],r);
  }v.swap(w);
 }
 assert(start>=2);
 cout<<"PERIOD "<<start<<" "<<period<<" NORMAL";for(int h:H)cout<<" "<<h;cout<<endl;
}
int main(int argc,char**argv){for(int i=1;i<argc;i++)run(stoi(argv[i]));}
