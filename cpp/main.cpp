#include <iostream>
#include <vector>
#include <deque>
#include <numeric>
#include <stdexcept>
struct Entry{int dst,old,phys;};
class Renamer{
 std::vector<int> rat,rrat; std::deque<int> free; std::deque<Entry> pending;
public:
 Renamer(int a=32,int p=64){if(a<1||p<=a)throw std::invalid_argument("counts");rat.resize(a);std::iota(rat.begin(),rat.end(),0);rrat=rat;for(int i=a;i<p;++i)free.push_back(i);}
 int rename(int d,const std::vector<int>& sources){int old=rat.at(d);for(int s:sources)std::cout<<"src P"<<rat.at(s)<<" ";if(!d){pending.push_back({0,0,0});return 0;}if(free.empty())throw std::runtime_error("stall");int n=free.front();free.pop_front();rat[d]=n;pending.push_back({d,old,n});return n;}
 void retire(){if(pending.empty())throw std::logic_error("empty");auto e=pending.front();pending.pop_front();if(e.dst){rrat[e.dst]=e.phys;free.push_back(e.old);}}
 void squash_after(std::size_t keep){if(keep>pending.size())throw std::invalid_argument("checkpoint");while(pending.size()>keep){auto e=pending.back();pending.pop_back();if(e.dst){rat[e.dst]=e.old;free.push_front(e.phys);}}}
};
int main(){Renamer r;std::cout<<r.rename(1,{2,3})<<"\n";std::cout<<r.rename(1,{1,4})<<"\n";r.squash_after(1);r.retire();}
