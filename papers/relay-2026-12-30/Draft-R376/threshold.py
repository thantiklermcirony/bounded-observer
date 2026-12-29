"""Exact finite Jacobians at the sharp local threshold. Standard library only."""
from fractions import Fraction as F
from clocks import mul,power
from stages import gaussian
assert __debug__

def inv(z):
    x,y=z
    return x/(x*x+y*y),-y/(x*x+y*y)

def P(s,k):
    return s[0]+k,s[1]

def col(K,s):
    # K-1 stages, then rate-1 tail. Raised tail weight and raised tail rate
    # give the two final columns when K>=2.
    v=inv(P(s,2))
    u=inv(P(s,1))
    if K==1:
        return [mul((-1,0),power(u,2))]
    front=[mul((2**n,0),power(v,n+1)) for n in range(1,K-1)]
    common=power(v,K-1)
    return front+[mul((2**(K-1),0),mul(common,u)),mul((-1,0),mul(common,power(u,2)))]

def check(K,osc):
    J=[]
    for m in range(1,K+2):
        s=(F(m-1),F(-1)) if osc else (F(m),F(0))
        row=[mul((F(0),F(m)) if osc else (F(-m),F(0)),z) for z in col(K,s)]
        J.append([z[0] for z in row])
        if osc:
            J.append([z[1] for z in row])
    t=(K-1)//2*2 if osc else K-1
    if t:
        assert len(gaussian(J[:t])[1])==t
    assert len(gaussian(J[:t+(2 if osc else 1)])[1])==K
    if K%2 or not osc:
        # The tangent null vector has nonzero response at the next size.
        if t:
            red,pivots=gaussian(J[:t])
            free=next(i for i in range(K) if i not in pivots)
            w=[F(0)]*K
            w[free]=F(1)
            for i,j in enumerate(pivots):
                w[j]=-red[i][free]
        else:
            w=[F(1)]
        assert any(sum(x*y for x,y in zip(row,w)) for row in J[t:t+2 if osc else t+1])
for K in range(1,23):
    check(K,True)
    check(K,False)
    print('K',K,'oscillatory sizes',(K+1)//2,'decay sizes',K,'rank and next size passed')
