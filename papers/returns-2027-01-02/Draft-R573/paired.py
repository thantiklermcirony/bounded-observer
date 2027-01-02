"""Bounded paired records on boundaries of simplices. Python 3.11 + NumPy."""
from itertools import combinations
from math import factorial, sqrt, log
import numpy as np


def measure(X):
    Y=X[1:]-X[0]
    return sqrt(np.linalg.det(Y@Y.T))/factorial(len(Y))


def background(d,stretched):
    # Boundary of a (d+1)-simplex. Realize it in R^(d+2) only to build lengths.
    X=np.eye(d+2)
    if stretched:
        X[0,0]=2.7
        X[1,1]=.6
    W=0.
    deficits={h:2*np.pi for h in combinations(range(d+2),d-1)}
    for cell in combinations(range(d+2),d+1):
        Y=X[list(cell)]
        W+=measure(Y)
        edges=Y[1:]-Y[0]
        grad=np.vstack((-np.ones(d),np.eye(d)))
        g=grad@np.linalg.inv(edges@edges.T)@grad.T
        for a,b in combinations(range(d+1),2):
            h=tuple(i for j,i in enumerate(cell) if j not in (a,b))
            deficits[h]-=np.arccos(-g[a,b]/sqrt(g[a,a]*g[b,b]))
    I=sum(measure(X[list(h)])*deficits[h] for h in deficits)
    if not stretched:
        n=d+2
        assert np.allclose(W,n*sqrt(d+1)/factorial(d))
        assert np.allclose(list(deficits.values()),2*np.pi-3*np.arccos(1/d))
    assert I>0
    return I/W**((d-2)/d)


A,B=1/128,1/8
L=log(B/A)
N=1_200_000
# Each simulated trial includes a finite binary comparison and phase readout.
def draw(d,meter,rng):
    delta=2*(d-2)/(d*meter)
    pair=np.array([background(d,False),background(d,True)])
    def sample(t,shuffle=False):
        a=pair[rng.integers(0,2,N)]
        y=rng.uniform(0,np.pi/2,N)
        bit=np.where(rng.random(N)<np.sin(y)**2,-1,1)
        phase=t*a*np.tan(y)**delta
        sign=np.where(rng.random(N)<(1+np.cos(phase))/2,1,-1)
        if shuffle: rng.shuffle(bit)
        return np.mean(sign),np.mean(bit*sign)
    f0=sample(A)[0]
    f1=sample(B)[0]
    s=sample(A*np.exp(L*rng.random(N)))[1]*L
    scrambled=sample(A*np.exp(L*rng.random(N)),True)[1]*L
    diff=f0-f1
    # Twelve independent sample means determine four simultaneous intervals.
    radius=sqrt(2*log(24/.01)/N)
    assert diff>2*radius
    lo=(s-L*radius)/(diff+2*radius)
    hi=(s+L*radius)/(diff-2*radius)
    candidates=[j for j in range(3,9) if lo<=2*(j-2)/j<=hi]
    assert lo<=delta<=hi
    assert candidates==[d if meter==1 else 4]
    assert abs(scrambled/diff)<.035
    print('d',d,'meter %.5f'%meter,'A(shape) %.4f %.4f'%tuple(pair),
          'drop %.5f integral %.5f'%(diff,s))
    print('estimate %.5f interval [%.5f, %.5f]'%(s/diff,lo,hi),
          'compatible d if additive',candidates,'shuffled %.5f'%(scrambled/diff))


if __name__=='__main__':
    print('trials per setting',N,'endpoint times',A,B,'aggregate confidence at least 99% under iid model')
    for d,r in [(3,1),(4,1),(5,1),(3,2/3)]:
        draw(d,r,np.random.default_rng(573000+d+(100 if r!=1 else 0)))
    print('Power meter in d=3 imitates d=4. Splitting two equal volumes detects the mismatch.')
