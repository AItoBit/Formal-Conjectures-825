#include <cassert>
#include <cstdint>
#include <iostream>
#include <algorithm>
#include <array>
using Row=std::array<int,32>;
bool unique(const Row& a,int n){
    for(int h=1;h<n;++h){
        std::uint64_t used=0;
        for(int i=h;i<n;++i){
            auto bit=std::uint64_t(1)<<(31+a[i]-a[i-h]);
            if(bit&used)return false;
            used|=bit;
        }
    }
    return true;
}
int main(){
    long long bases=0,grid=0,compatible=0,hits=0;
    for(int g=2;g<31;++g){
        int x=1,d=0;
        do{x=x*g%31;++d;}while(x!=1);
        if(d!=30)continue;
        for(int c=1;c<31;++c){
            Row a{};
            x=c;
            for(int i=0;i<30;++i){a[i]=x-1;x=x*g%31;}
            assert(unique(a,30));++bases;
            for(int u=0;u<31;++u)for(int v=u+1;v<32;++v){
                Row b{},p{};
                for(int i=0;i<30;++i){
                    int y=a[i]+(a[i]>=u);
                    b[i]=y+(y>=v);
                }
                for(int s=0;s<31;++s)for(int t=s+1;t<32;++t){
                    ++grid;
                    for(int i=0,j=0;i<32;++i)if(i!=s&&i!=t)p[i]=b[j++];
                    bool good=true;
                    for(int h=1;h<32&&good;++h){
                        std::uint64_t used=0;
                        for(int i=h;i<32;++i){
                            if(i==s||i==t||i-h==s||i-h==t)continue;
                            auto bit=std::uint64_t(1)<<(31+p[i]-p[i-h]);
                            if(used&bit){good=false;break;}
                            used|=bit;
                        }
                    }
                    if(!good)continue;
                    ++compatible;
                    for(int k=0;k<2;++k){
                        p[s]=k?u:v;p[t]=k?v:u;
                        if(unique(p,32)){
                            ++hits;
                            for(auto y:p)std::cout<<y<<" ";
                            std::cout<<"\n";
                        }
                    }
                }
            }
        }
    }
    std::cout<<"701 bases "<<bases<<" grids "<<grid<<" compatible "<<compatible<<" hits "<<hits<<"\n";
    assert(bases==240 && grid==240LL*496*496 && hits==0);
}
