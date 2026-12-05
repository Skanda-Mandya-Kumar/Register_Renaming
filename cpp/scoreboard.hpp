#pragma once
#include <vector>
#include <stdexcept>
class Scoreboard{
 std::vector<bool> ready;
public:
 Scoreboard(unsigned p,unsigned a):ready(p,false){if(!a||a>p)throw std::invalid_argument("counts");for(unsigned i=0;i<a;++i)ready[i]=true;}
 void allocate(unsigned tag){ready.at(tag)=false;}
 void complete(unsigned tag){ready.at(tag)=true;}
 bool can_issue(const std::vector<unsigned>& src)const{for(auto t:src)if(!ready.at(t))return false;return true;}
};
