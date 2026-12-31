"""Matched gate counts and independent order choices. Exact examples only."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
from orbit import solve, dot

def route(u,v,bit):
    assert Counter(u)==Counter(v)
    data=[]
    spare={a:[] for a in set(u)}
    for half,seq in enumerate((u,v)):
        for letter in seq:
            if half==bit: data.append(letter)
            else: spare[letter].append(letter)
    return tuple(data),spare

def schedules():
    count=0
    for n in range(6):
        W=list(product(range(3),repeat=n))
        for u,v in product(W,repeat=2):
            if Counter(u)!=Counter(v):continue
            a,p=route(u,v,0)
            b,q=route(u,v,1)
            assert a==u and b==v and p==q
            count+=1
    print("Matched three-letter pairs through length 5",count)

def from_prefix(x,D):
    """Recover the limit of a convergent real recurrence of order at most D."""
    assert len(x)==2*D
    if not any(x):return F(0)
    for d in range(1,D+1):
        try:
            c=solve([x[i:i+d] for i in range(d)],x[d:2*d])
        except StopIteration:
            continue
        if not all(dot(c,x[i:i+d])==x[i+d] for i in range(len(x)-d)):
            continue
        if sum(c)!=1:return F(0)
        # Divide t^d-sum c_i t^i by t-1.
        q=[sum(c[:i+1]) for i in range(d)]
        assert q[-1]==1 and sum(q)!=0
        return dot(q,x[:d])/sum(q)
    raise AssertionError("violated dimension promise")

def scores(n):
    assert 12%n==0
    c={3:[1,F(-1,2),F(-1,2)],4:[1,0,-1,0]}[n]
    # Operators are scalar * Z^a X^b. ZX=omega XZ.
    def append(g,u):
        phase,a,b=g
        for gate in u:
            if gate=="Z":
                phase-=b
                a+=1
            else:
                assert gate=="X"
                b+=1
        return (phase%n,a%n,b%n)
    def reading(u,v):
        p,a,b=append((0,0,0),u)
        q,h,k=append((0,0,0),v)
        assert (a,b)==(h,k)
        return F(c[2*(q-p)%n])
    blocks=[("","",F(1,4)),("X","X",F(1,8)),("Z","Z",F(1,8))]
    blocks+=[(u,v,F(1,8)) for u,v in product(("ZX","XZ"),repeat=2)]
    assert sum(p for u,v,p in blocks)==1
    hist=Counter({0:F(1)})
    out={k:[] for k in (1,3,5)}
    for depth in range(25):
        for k in out:
            mean=sum(p*F(c[2*t%n])**k for t,p in hist.items())
            out[k].append(mean)
            if depth<5:
                explicit=sum(prod_weight * reading("".join(a),"".join(b))**k
                             for a,b,prod_weight in direct(blocks,depth))
                assert mean==explicit
        nxt=Counter()
        for t,p in hist.items():
            for u,v,q in blocks:
                x=append((0,0,0),u)
                y=append((0,0,0),v)
                nxt[(t+y[0]-x[0])%n]+=p*q
        hist=nxt
    for k,seq in out.items():
        assert all(a>=b>=0 for a,b in zip(seq,seq[1:]))
        true=sum(F(c[2*t%n])**k for t in range(n))/n
        got=from_prefix(seq[:2*n],n)
        assert true==got
        print("Levels 12, period",n,"power",k,"limit",got,"after 4",seq[4])
    for j,s in enumerate(out[1]):
        assert s==({3:F(5,8),4:F(1,2)}[n])**j
        assert out[3][j]==((1+3*s)/4 if n==3 else s)
    assert reading("ZX","XZ")==min(c)

def direct(blocks,n):
    for path in product(blocks,repeat=n):
        yield ([k[0] for k in path],[k[1] for k in path],prod(k[2] for k in path))

if __name__=="__main__":
    schedules()
    for n in (3,4):scores(n)
