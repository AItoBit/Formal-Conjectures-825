// Independent certificate by ordered enumeration with early termination.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>

int main() {
  constexpr int B = 15000;
  std::vector<int> primes, phi(B+1), stamp(B+1);
  std::iota(phi.begin(), phi.end(), 0);
  for (int p=2;p<=B;++p) if(phi[p]==p){
    primes.push_back(p);
    for(int q=p;q<=B;q+=p) phi[q]-=phi[q]/p;
  }
  std::int64_t total=0;
  int max_first=0, worst=0;
  for(int q=401;q<=B;++q){
    int need=phi[q];
    for(int p:primes){
      if(p>q) break;
      if(q%p==0) continue;
      for(int r:primes){
        if(r>q) break;
        if(q%r==0) continue;
        int a=(p*r)%q; // B^2 < 2^31
        if(stamp[a]!=q){
          stamp[a]=q;
          --need;
        }
      }
      if(need==0){
        if(p>max_first){max_first=p;worst=q;}
        break;
      }
    }
    if(q==401){
      assert(need==1 && stamp[385]!=q && std::gcd(385,q)==1);
    }else{
      assert(need==0);
      total+=phi[q];
    }
  }
  std::cout<<"800 all reduced classes 402.."<<B<<" count "<<total
           <<" max least first prime "<<max_first<<" at q="<<worst<<"\n";
}
