"""Uniform game, error bounds and negative controls. No experimental data."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, sqrt
import numpy as np

edges = list(combinations(range(3),2))
eye = np.eye(3)


def game(kraus):
    d = np.array(kraus)
    assert np.allclose(sum(k.conj().T@k for k in d), eye)
    def fidelity(x):
        return np.linalg.norm([x.conj() @ k[:3] @ x for k in d])**2
    a = np.array([fidelity(x) for x in eye])
    b = []
    defect = np.linalg.norm(d[:,3:,:])**2
    for i,j in edges:
        b.extend(fidelity((eye[i]+s*eye[j])/sqrt(2)) for s in (1,-1))
        defect += (np.linalg.norm(d[:,i,i]-d[:,j,j])**2
                   +np.linalg.norm(d[:,i,j]-d[:,j,i])**2)/2
    s = (3-a.sum()+sum(b))/9
    assert abs(6-9*s-defect)<1e-12 and s<=2/3+1e-12
    return a, np.array(b), s


def tail(n,r,p):
    return sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(r,n+1))


def main():
    swaps = []
    for i,j in edges:
        k = np.outer(eye[i],eye[j])+np.outer(eye[j],eye[i])
        swaps.append(k/sqrt(2))
        a,b,s = game([k+np.diag(1-eye[i]-eye[j])])
        assert abs(s-5/9)<1e-12
        assert abs(a[i]+a[j])<1e-12
        assert np.allclose(b[2*edges.index((i,j)):][:2],1)
    a,b,s = game(swaps)
    assert np.allclose(a,0) and np.allclose(b,0.5)
    assert abs(game([eye])[2]-2/3)<1e-12 and abs(s-2/3)<1e-12
    print('Each pair separately wins perfectly. Shared identity and a shared noisy channel reach 2/3.')
    assert abs((3*(3-sum(a))+2*sum(b))/21-5/7)<1e-12
    print('Discarded nonuniform claim 4/7 refuted by score 5/7.')
    rng = np.random.default_rng(419)
    for out in [3,4,7]:
        for count in [1,2,5]:
            for r in range(60):
                shape = (out*count,3)
                k = np.linalg.qr(rng.normal(size=shape)+1j*rng.normal(size=shape))[0]
                game(k.reshape(count,out,3))
    print('Checked deficit formula numerically for 540 random channels, including leakage.')
    for n,r,p in [(12,12,F(2,3)),(50,43,F(2,3)),(50,43,F(2,3)+F(1,50)),
                  (50,43,F(19,20))]:
        print('At least',r,'of',n,'per-trial bound',p,'binomial tail',f'{float(tail(n,r,p)):.9f}')
    high = (13+2*F(141422,100000))/18
    low = (4+F(173205,100000))/6
    for n, r in [(300,278),(400,370)]:
        p0,p1=tail(n,r,high),tail(n,r,low)
        print('At least',r,'of',n,'bit upper tail',f'{float(p0):.8f}',
              'ideal trine probability lower bound',f'{float(p1):.8f}')


if __name__ == '__main__':
    main()
