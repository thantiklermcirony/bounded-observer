"""Finite rate search. Positive coefficients of binary clock labels."""
from levels import counts,bound,gcd
from itertools import product
def ok(v):
    # T is the difference set of the pair-sum set.
    # Store it as a bit mask centred at twice the accumulated rate sum.
    T=1
    shift=0
    for x in v:
        if (T>>(shift+x))&1:return False
        T=T|(T<<x)|(T<<(2*x))|(T<<(3*x))|(T<<(4*x))
        shift+=2*x
    return True
def independent(v):
    T={0}
    for w in v:
        if w in T:return False
        T={t+c*w for c in range(-2,3) for t in T}
    return True
def cube(v):
    n=1<<len(v)
    a=[sum(x*b for x,b in zip(v,bits)) for bits in product([0,1],repeat=len(v))]
    return sorted(a,key=lambda x:x%n)
def solve(k):
    best=None;sol=[];attempts=0
    def rec(v,cost):
        nonlocal best,sol,attempts
        j=k-len(v)-1
        if j<0:
            if best is None or cost<best:best=cost;sol=[]
            if cost==best:sol.append(v)
            return
        x=1<<j
        while best is None or x*x+cost+(4**j-1)//3<=best:
            attempts+=1
            if ok((x,)+v):rec((x,)+v,cost+x*x)
            x+=2<<j
    rec((),0)
    return best,sol,attempts
def run():
    for k in range(1,8):
        best,sol,tries=solve(k)
        for v in sol:
            assert independent(v) and gcd(*v)==1
            assert counts(cube(v))[2]==bound(2**k)
        print('n=%3d   cost=%7d   tests=%8d    rates'%(2**k,best,tries),sol)
    print('Testing a tempting continuation of the first three rate lists:')
    for k in range(2,6):
        n=2**k
        v=tuple(n-2**j for j in range(k))
        print(v,'preserving',counts(cube(v))[2],'target',bound(n))
    trials=0
    for k in range(2,6):
        for raw in product(range(3),repeat=k):
            v=[(2*i+1)*2**j for j,i in enumerate(raw)]
            assert ok(v)==independent(v)==(counts(cube(v))[2]==bound(2**k))
            trials+=1
    print(trials,'binary tests matched the direct stabilizer count.')
if __name__=='__main__':run()
