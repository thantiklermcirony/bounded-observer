"""Four calls per setting. Exhaustive word check, no empirical observations."""
from itertools import product
from fractions import Fraction as F
from math import comb

def moment(counts,full):
    if any(n%2 for n in counts):return F(0)
    if full:return F(1,2**(sum(counts)//2))
    return F(sum(n==0 for n in counts),2)

def probability(axes,observed,full):
    n=len(axes)
    total=F(0)
    for mask in product([0,1],repeat=n):
        counts=[0,0]
        s=1
        for i,x in enumerate(mask):
            if x:
                counts[axes[i]]+=1
                s*=observed[i]
        total+=s*moment(counts,full)
    return total/(2**n)

def readout(full):
    table={p:F(0) for p in product([1,-1],repeat=2)}
    for v in product([1,-1],repeat=4):
        table[v[0]*v[1],v[2]*v[3]]+=probability([0,0,1,1],v,full)
    return table

def main():
    for n in range(1,4):
        checks=0
        for axes in product([0,1],repeat=n):
            tot=0
            for v in product([-1,1],repeat=n):
                p=probability(axes,v,False)
                assert p==probability(axes,v,True) and p>=0
                tot+=p
                checks+=1
            assert tot==1
        print(n,'calls, identical probabilities for',checks,'ordered setting/outcome paths')
    t,u=readout(False),readout(True)
    for key in t:print(key,str(t[key]),str(u[key]))
    assert t[-1,-1]==0 and u[-1,-1]==F(1,16)
    assert sum(t.values())==sum(u.values())==1
    assert F(15,16)**47<F(1,20)<F(15,16)**46
    print('47 blocks, missed event probability',round(float(F(15,16)**47),10))
    assert F(47,1000)<F(1,20)
    print('Independent symmetric output errors <= 0.001, false event bound 0.047')
    # Exact enumerated law if the setting is redrawn before each of four uses.
    for v in product([-1,1],repeat=4):
        for full in (False,True):
            p=F(1)
            for i,y in enumerate(v):p*=probability([i//2],[y],full)
            assert p==F(1,16)
    print('Broken block control, double mismatch probability 1/4 under both promises')
if __name__=='__main__':main()
