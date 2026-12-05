from simulator import Renamer
r=Renamer(4,6); assert r.rename(1,2)==(4,(2,)); assert r.rename(1,1)==(5,(4,)); r.squash_after(1); assert r.rat[1]==4; r.retire(); assert r.rrat[1]==4 and set(r.free)=={1,5}
