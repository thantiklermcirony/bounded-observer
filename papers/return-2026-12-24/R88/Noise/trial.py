"""Reference controller for one randomly stopped flip-or-clear trial.
The controlled routine receives only the stipulated input on each call.
Isolation, dimension and unitarity must be justified separately.
"""
from random import SystemRandom
from functools import cache

@cache
def count(n,previous=0):
    if n==0:return 1
    return count(n-1,0)+(0 if previous else count(n-1,1))

def unrank(n,j):
    if not 0<=j<count(n):raise ValueError("rank")
    out=[]
    for k in range(n-1,-1,-1):
        left=count(k)
        b=int(j>=left)
        if b:j-=left
        out.append(b)
    return tuple(out)

def trial(device,rng=None,h=16):
    """Run on a trusted controller with a separately isolated device."""
    if rng is None:rng=SystemRandom()
    word=unrank(h+1,rng.randrange(count(h+1)))
    t=rng.randrange(h+1)
    device.prepare(word[0])
    for i in range(1,t+1):device.apply('flip' if word[i] else 'clear')
    report=device.inspect()
    return int(report in (0,1) and report==word[t])

if __name__=='__main__':
    from check import branches
    class PublicExample:
        # Ordinary irreversible baseline. It deliberately violates the tested model.
        def prepare(self,x): self.x=x
        def apply(self,c): self.x=1-self.x if c=='flip' else 0
        def inspect(self): return self.x
    class Exhaustive:
        def __init__(self,j,t): self.draw=iter([j,t])
        def randrange(self,n):
            q=next(self.draw)
            assert 0<=q<n
            return q
    data=list(branches(17))
    assert tuple(data)==tuple(unrank(17,j) for j in range(count(17)))
    score=sum(trial(PublicExample(),Exhaustive(j,t)) for j in range(count(17)) for t in range(17))
    assert score==71077
    print('PASS schedule 71077/71077 with an irreversible clear, outside the closed-device model')
