"""R561. Exact rational checks of the change-point targets and a noiseless test family.

Python standard library. The tested one-block oracle has two opposite phases
and a unit eigenvalue on every other direction. It has the same spectrum at
every stage. A stage-specific conjugation moves the rotating two-plane.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, prod
if not __debug__:
    raise RuntimeError("Enable assertions")

def one_block(K,t):
    # z=t^2, s=sin(delta), c=cos(delta). End weights differ from the interior.
    z=t*t
    s=(1-z)/(1+z)
    c=2*t/(1+z)
    assert c*c+s*s==1 and 0<s<=1
    n=K+1
    weight=[1/(1+z) if k in (0,K) else s for k in range(n)]
    target=[[t**abs(k-j) for k in range(n)] for j in range(n)]
    def dot(x,y):
        return sum(w*a*b for w,a,b in zip(weight,x,y))
    def prob(x):
        return [w*a*a for w,a in zip(weight,x)]
    assert all(dot(v,v)==1 for v in target)
    assert all(dot(x,y)==c for x,y in zip(target,target[1:]))
    basis=[[F(i==j) for j in range(n)] for i in range(n)]
    def pulse(j,v):
        x,y=target[j-1:j+1]
        u=[(b-c*a)/s for a,b in zip(x,y)]
        assert dot(x,u)==0 and dot(u,u)==1
        a,b=dot(v,x),dot(v,u)
        return [w+((c-1)*a-s*b)*xk+(s*a+(c-1)*b)*uk for w,xk,uk in zip(v,x,u)]
    for j in range(1,n):
        op=[pulse(j,v) for v in basis]
        assert all(dot(a,b)==(weight[i] if i==k else 0)
                   for i,a in enumerate(op) for k,b in enumerate(op))
    rows=[]
    for hidden in range(n):
        v=target[0]
        for j in range(1,n):
            if j<=hidden:
                v=pulse(j,v)
        assert v==target[hidden]
        rows.append(prob(v))
    assert all(sum(row)==1 for row in rows)
    for j in range(1,n):
        assert sum(rows[j][j:])-sum(rows[j-1][j:])==s
    assert sum(row[j] for j,row in enumerate(rows))==1+K*s
    return rows

def balls(R):
    a={(0,0,0,0)}
    d=[tuple(int(k==i)-int(k==j) for k in range(4))
       for i,j in product(range(5),repeat=2) if i!=j]
    for _ in range(R):
        a={tuple(x+y for x,y in zip(t,u)) for t in a for u in d}
    return a

def tally_size(R):
    return sum(comb(4,k)**2*comb(R+4-k,4) for k in range(5))

if __name__=='__main__':
    for K in (1,2,4,7):
        for t in (F(0),F(1,4),F(1,2),F(4,5),F(99,100)):
            one_block(K,t)
    print("20 rational one-block tests passed, including rotation, saturation and terminal tails.")
    rows=[one_block(3,t) for t in (F(1,4),F(1,2),F(4,5),F(99,100))]
    joint=sum(prod(rows[i][j][j] for i,j in enumerate(h))
              for h in product(range(4),repeat=4))/4**4
    assert joint==prod(sum(p[j] for j,p in enumerate(a))/4 for a in rows)
    print("Four blocks with 256 equally likely routes, exact success",joint)
    for R in range(2,7):
        a=balls(R)
        assert len(a)==tally_size(R)
    print("Exact lengths 2 through 6, no idle moves, tally counts",*[tally_size(R) for R in range(2,7)])
    print("K, blind lower bound, four-block upper bound for sin(delta)=1/K")
    for K in (4,8,16,32,64):
        low=F(1,tally_size(4*K))
        high=F(2,K+1)**4
        assert low<=high
        print(K,low,high)
