class Scoreboard:
    def __init__(self,physical,architectural):
        if not 1<=architectural<=physical: raise ValueError("register counts")
        self.ready=[i<architectural for i in range(physical)]
    def allocate(self,tag):
        self.ready[tag]=False
    def complete(self,tag):
        self.ready[tag]=True
    def can_issue(self,sources):
        return all(self.ready[tag] for tag in sources)
