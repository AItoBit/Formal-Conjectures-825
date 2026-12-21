// g++ -O3 -std=c++17 discover.cpp && ./a.out
#include <vector>
#include <map>
#include <algorithm>
#include <iostream>
using namespace std;
int main(){
 const int N=15000000;
 vector<int> p(N),mark(N),depth(N);
 for(int i=2;i<N;i++) if(!p[i]) for(int j=i;j<N;j+=i)p[j]=i;
 int best=0;
 map<int,pair<int,int>> periods;
 for(int k=1;k<=6000000;k++){
  if(k>1300000 && k%6) continue;
  vector<int> roots;
  auto step=[&](int a){return p[a]==a?a+k:p[a];};
  for(int i=2;i<=3000;i++)if(p[i]==i && mark[i]!=k){
   int a=i,d=1;
   while(a<N && mark[a]!=k){
    mark[a]=k;depth[a]=d++;a=step(a);
   }
   if(a<N && depth[a]>0){
    int l=d-depth[a],r=a;
    for(int u=step(a);u!=a;u=step(u))r=min(r,u);
    periods.emplace(l,make_pair(k,r)); roots.push_back(r);
   }
   a=i;
   while(a<N && depth[a]>0){depth[a]=0;a=step(a);}
  }
  if((int)roots.size()>best){
   best=roots.size();cout<<"best "<<k;
   for(auto r:roots)cout<<" "<<r;
   cout<<endl;
  }
 }
 for(auto [l,kr]:periods)cout<<l<<" "<<kr.first<<" "<<kr.second<<"\n";
}
