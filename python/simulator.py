from collections import deque

class Renamer:
    def __init__(self, architectural=32, physical=64):
        if not 1 <= architectural < physical:
            raise ValueError("invalid register counts")
        self.rat=list(range(architectural))
        self.rrat=self.rat.copy()
        self.free=deque(range(architectural,physical))
        self.pending=[]
    def rename(self,dst,*sources):
        if not all(0<=r<len(self.rat) for r in (dst,*sources)):
            raise IndexError("architectural register")
        src=tuple(self.rat[r] for r in sources)
        if dst==0:
            self.pending.append((0,0,0))
            return 0,src
        if not self.free: raise BufferError("physical registers exhausted")
        old=self.rat[dst]; new=self.free.popleft()
        self.rat[dst]=new; self.pending.append((dst,old,new))
        return new,src
    def retire(self):
        dst,old,new=self.pending.pop(0)
        if dst:
            self.rrat[dst]=new; self.free.append(old)
    def squash_after(self,keep):
        if not 0<=keep<=len(self.pending): raise ValueError("invalid checkpoint")
        while len(self.pending)>keep:
            dst,old,new=self.pending.pop()
            if dst:
                self.rat[dst]=old; self.free.appendleft(new)

if __name__=="__main__":
    r=Renamer()
    print(r.rename(1,2,3))
    print(r.rename(1,1,4))
    r.squash_after(1)
    r.retire()
    print(r.rat,r.rrat)
