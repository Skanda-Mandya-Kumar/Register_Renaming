from simulator import Renamer
from scoreboard import Scoreboard

class Engine:
    def __init__(self,a=32,p=64,width=4):
        if width<1: raise ValueError("width")
        self.r=Renamer(a,p); self.s=Scoreboard(p,a)
        self.values=[0]*p; self.width=width
        self.queue=[]; self.serial=0; self.checkpoints={}
        self.peak=0; self.stalls=0
    def dispatch(self,instructions):
        accepted=[]
        for dst,src in instructions[:self.width]:
            try: tag,operands=self.r.rename(dst,*src)
            except BufferError:
                self.stalls+=1; break
            if dst: self.s.allocate(tag)
            self.serial+=1
            self.queue.append([self.serial,dst,tag,operands,False])
            accepted.append(self.serial)
            self.peak=max(self.peak,len(self.queue))
        return accepted
    def checkpoint(self):
        self.checkpoints[self.serial]=self.serial
        return self.serial
    def complete(self,ident,value):
        e=next(e for e in self.queue if e[0]==ident)
        if e[4] or not self.s.can_issue(e[3]): raise ValueError("not issuable")
        if e[1]: self.values[e[2]]=value; self.s.complete(e[2])
        e[4]=True
    def retire(self):
        count=0
        while self.queue and self.queue[0][4] and count<self.width:
            self.r.retire(); self.queue.pop(0); count+=1
        return count
    def recover(self,checkpoint):
        if checkpoint not in self.checkpoints: raise ValueError("checkpoint")
        keep=sum(e[0]<=checkpoint for e in self.queue)
        self.r.squash_after(keep); del self.queue[keep:]
        self.checkpoints={k:v for k,v in self.checkpoints.items() if k<checkpoint}
