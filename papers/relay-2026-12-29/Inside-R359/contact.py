"""R359. Full-rank replacement effect and a singular supply without contact.
Exact classical calculation plus quantum channel tests. Synthetic only."""
from fractions import Fraction as F
from itertools import product
from math import acos, sqrt
import numpy as np
from ceiling import states, joint, tables


def mean(law,k):
    return sum(p*k(x,y) for (x,y),p in law.items())


def moments(law):
    assert sum(law.values())==1
    a,b = mean(law,lambda x,y:x),mean(law,lambda x,y:y)
    cov = mean(law,lambda x,y:x*y)-a*b
    return a,b,cov/27


def global_protocol(uniform):
    h,p,n = (F(1,16),F(3,16),F(9,16)) if uniform else (F(77,144),F(33,144),F(1,144))
    law = {(1,1):h,(1,0):p,(0,1):p,(-2,-2):n}
    a,b,cov = moments(law)
    assert a==b
    tables((h,p,n,n,cov*27),a)
    return a,cov


def local_protocol(uniform):
    # The local action is a function only of the local label.
    size = {1:3,0:8,-2:1}
    score = [1]*3+[0]*8+[-2]
    weight = {(1,1):F(77,144),(0,1):F(33,144),(1,0):F(33,144),(-2,-2):F(1,144)}
    law = {}
    levels = []
    for x,y in product(score,repeat=2):
        z = F(1,144) if uniform else weight.get((x,y),F(0))/(size[x]*size[y])
        levels.append(z)
        law[x,y] = law.get((x,y),0)+z
    assert max(levels)*144==(1 if uniform else F(77,9))
    assert uniform or min(levels)==0
    a,b,cov = moments(law)
    assert a==b
    # Test each setting and product, arbitrary positive outcomes.
    for i,j in product((-1,1),repeat=2):
        def prob(x,s):
            return .5+s*(1+2*x)/(6*sqrt(3))
        joint_p = mean(law,lambda x,y: prob(x,i)*prob(y,j))
        assert abs(joint_p-prob(a,i)*prob(b,j)-i*j*float(cov))<1e-14
    return a,cov


def interaction():
    from ceiling import rotated, I
    from scipy.linalg import expm
    from math import pi
    keep,inv = rotated()
    zero = np.zeros((2,2),complex)
    states = [(I,zero)]
    for U in keep:
        G = U.conj().T @ inv
        if not np.allclose(G,G.conj().T):
            G = 1j*G
        assert np.allclose(G,G.conj().T) and np.allclose(G @ G,I)
        states.append((U,G))
    widths = []
    for i,j in product(range(4),repeat=2):
        V,A = states[i]
        W,B = states[j]
        h = np.kron(A,I)+np.kron(I,B)
        local = pi/3*h
        cross = ((pi/2 if i*j else 0)-pi/3)*h
        widths.append(max(abs(np.linalg.eigvalsh(cross))))
        actual = np.kron(V,W) @ expm(-1j*(local+cross))
        target = np.kron(inv,inv) if i*j else np.kron(V,W)
        assert abs(abs(np.trace(actual @ target.conj().T))-4)<1e-12
    assert abs(max(widths)-pi/3)<1e-12
    print('All 16 local rotation blocks verified. Explicit upper bound %.8f radians.'%max(widths))


if __name__=='__main__':
    survivors = set()
    for (f,x),(g,y) in joint:
        v = 9*f*g+4-4*(x+y)-5*x*y
        assert v>=0
        if v==0:
            survivors.add((x,y))
    assert survivors=={(1,1),(1,0),(0,1),(-2,-2)}
    print('Zero cases',sorted(survivors))
    for case in (global_protocol,local_protocol):
        original = case(False)
        repl = case(True)
        assert original==(F(3,4),0)
        print(case.__name__,'nominal covariance 0. Replaced mean score',repl[0],
              'replaced visible covariance',repl[1])
    assert global_protocol(True)==(F(-7,8),F(11,192))
    assert local_protocol(True)[1]==0
    h = F(77,144)
    assert h-F(110,144)**2==-F(253,5184)
    assert (F(3,4)**2+F(8,5)*F(3,4)-F(4,5)-(9-F(36,693))*h/5)/27==F(1,4860)
    print('Local lower bound at full rank 1/4860.')
    # Optimizing the three projection constraints is not an existence proof.
    t = (sqrt(5)-1)/2
    assert abs(min(t*t,1-t)-t*t)<1e-14
    grid = np.arange(1001)/1000
    u,v = grid[:,None],grid[None,:]
    assert np.minimum(1-np.maximum(u,v),u*v).max()<=t*t+1e-14
    print('Interaction lower bound %.8f radians. Attainment unproved.'%acos(t))
    interaction()
