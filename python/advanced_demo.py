from simulator import Renamer
from scoreboard import Scoreboard

r=Renamer(4,8)
s=Scoreboard(8,4)
p,src=r.rename(1,2,3)
s.allocate(p)
q,dependent=r.rename(2,1,3)
s.allocate(q)
assert not s.can_issue(dependent)
assert s.can_issue(src)
s.complete(p)
assert s.can_issue(dependent)
s.complete(q)
r.retire()
r.retire()
print("committed mappings",r.rrat)
