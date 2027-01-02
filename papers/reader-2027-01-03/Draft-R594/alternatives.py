"""Coherent alternatives and physically balanced gas are different inputs."""
from itertools import combinations
from fractions import Fraction as F
from math import sqrt
import numpy as np

def test(m):
    I=np.eye(m)
    n=np.arange(m)
    # Fourier phases keep every population equal.
    basis=np.exp(2j*np.pi*np.outer(n,n)/m)/sqrt(m)
    assert np.allclose(basis.conj().T@basis,I)
    rng=np.random.default_rng(594+m)
    for step in range(101):
        t=F(step,100);p=1-t*t
        eta=(m-1+t)**2/m**2
        assert eta<=1 and p<=m*(1-eta)
        for i,x in enumerate(basis.T):
            P=np.outer(x,x.conj())
            W=I+(float(t)-1)*P
            effects=[np.outer(v,v.conj()) for v in W.T]+[float(p)*P]
            assert np.linalg.norm(sum(effects)-I)<1e-12
            assert max(abs(e[j,j]-float(eta)) for j,e in enumerate(effects[:-1]))<1e-12
            mid=np.diag(basis.conj().T@effects[-1]@basis)
            assert abs(mid[i]-float(p))<1e-12
            assert abs(mid.mean()-float(p)/m)<1e-12
        # Arbitrary rank-3 effects via isometry. Label m is the central mark.
        A=rng.normal(size=(3*(m+1),m))+1j*rng.normal(size=(3*(m+1),m))
        Q=np.linalg.qr(A)[0].reshape(m+1,3,m)
        score=sum(np.linalg.norm(Q[j,:,j])**2 for j in range(m))/m
        c=[np.linalg.norm(Q[-1]@x)**2 for x in basis.T]
        assert sum(c)/m<=1-score+1e-12
        assert all(score<=((m-1+sqrt(1-z))/m)**2+1e-12 for z in c)
    print(m,'outer codes, sharp constructions',101*m, 'random channels 101')
    print('99 percent correct, fixed phase central ceiling %.9f, phase mean ceiling 0.01'%(
         1-(m*sqrt(.99)-(m-1))**2))
def main():
    # Four equally weighted quartets, k of positive type and 4-k of negative.
    for ks in [[0,4],[0,1,3,4]]:
        assert sum(ks)==2*len(ks)
        assert len(set(ks))==len(ks) and 2 not in ks
        test(len(ks))
    print('Three-state example for the expectation shortcut: pure extremes never centre,')
    print('their mixture gives zero centre by affinity; an actual 2+2 sample gives one.')
if __name__=='__main__':main()
