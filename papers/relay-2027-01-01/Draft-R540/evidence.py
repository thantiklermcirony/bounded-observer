"""Exact finite certificates for the 13-batch reader. Python 3.10+, standard library."""
from fractions import Fraction as F
from math import comb as C, prod, lcm, log, ceil

N, p = 13, F(27,128)
X = range(N+1)
supports = [
    [0,13], [0,3,4], [0,3,4,13], [0,2,3,5,6], [0,2,3,5,6,13],
    [0,1,2,4,5,6,7], [0,1,2,3,4,6,7,13], [0,1,2,3,4,5,6,8,9],
    [0,1,2,3,4,5,6,8,9,13], [*range(11)], [*range(11),13],
    [*range(13)], [*X]
]

def binomial(k):
    return [C(k,j)*p**j*(1-p)**(k-j) for j in range(k+1)]

def H(k,j,t):
    return F(C(t,j)*C(N-t,k-j), C(N,k))

def transform(k,weights):
    return [sum(H(k,j,t)*w for t,w in enumerate(weights)) for j in range(k+1)]

def basis(nodes, t, x):
    return prod(F(x-u,t-u) for u in nodes if u!=t)

def exact(nodes):
    k=len(nodes)-1
    b=binomial(N)
    weights=[sum(b[x]*basis(nodes,t,x) for x in X) if t in nodes else F(0) for t in X]
    assert min(weights)>=0 and sum(weights)==1
    assert all(transform(j,weights)==binomial(j) for j in range(1,k+1))
    # Dual score in observed-count coordinates. Solve H^T g = Q by triangularity.
    g=[]
    for x in range(k+1):
        g.append((basis(nodes,0,x)-sum(H(k,j,x)*s for j,s in enumerate(g)))/H(k,x,x))
    for x in X:
        q=sum(H(k,j,x)*s for j,s in enumerate(g))
        assert q==basis(nodes,0,x) and q>=int(x==0)
    assert sum(y*s for y,s in zip(binomial(k),g))==weights[0]
    return weights,g

def integers(values):
    d=lcm(*(z.denominator for z in values))
    return [int(v*d) for v in values],d

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable Python assertions.")
    assert sum(1 for z in range(256)
               if z.bit_count()==4 and max(abs(2*(z%(1<<j)).bit_count()-j)
                                          for j in range(9))<=2)==54
    assert F(54,256)==p
    prev=F(1,2)
    print('k   exact worst success   decimal   support of total hit count')
    for k,nodes in enumerate(supports,1):
        w,g=exact(nodes)
        score=1-w[0]/2
        assert score>=prev and (score>F(39,40))==(k>=8)
        print(k,score,f'{float(score):.12f}',nodes)
        if k in (7,8):
            print('  weights, denominator',integers(w))
            print('  dual, denominator',integers(g))
        prev=score
    assert prev==1-(1-p)**N/2
    print('13 matching lower and upper bounds. The first strict crossing is k=8.')
