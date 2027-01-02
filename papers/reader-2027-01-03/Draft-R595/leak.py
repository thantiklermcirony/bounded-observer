"""Environment-assisted level information versus a material phase record."""
from fractions import Fraction as F
from pathlib import Path
from math import sqrt
import re
import numpy as np
def cap(G,m=6,d=31):
    a=1/m
    if G*G+(1-G)**2/(d-1)<=a:return 1.
    z=(a-(1-G)/(d-1))/(G-(1-G)/(d-1))
    return (sqrt(G*z)+sqrt((1-G)*(1-z)))**2
def start():
    # Exact core of two-input construction, tensor with three Fourier messages.
    w=[F(2,5)]+[F(1,5)]*3
    a=[F(1)]+[F(1,6)]*3
    for i,p in enumerate(w):
        assert p==sum(a[j]*((1-p)**2 if i==j else p*w[j]) for j in range(4))
    g=sum(x*(1-p)**2 for x,p in zip(a,w))
    assert g==F(17,25)
    print('Exact counterexample P=1, achievable G at least',(g+max(w))/6)
    for G in [.39,.4,.5,.75,.9,.99,.999,1]:
        print('G %.3f upper P %.9f'%(G,cap(G)))
    print('Threshold', (1+sqrt(30*(31/6-1)))/31)

def nominal():
    root=Path(__file__).resolve().parent
    if not (root/'spectrum.txt').exists():root=root.parent/'R595-interior'
    s=(root/'spectrum.txt').read_text(encoding='utf8')
    data=np.array([[float(z) for z in line.split()] for line in s.splitlines()[-16:]])
    p=np.r_[data[0,1],data[1:,1]/2,data[1:,1]/2]
    p=p/p.sum()
    f=np.r_[0,data[1:,0],-data[1:,0]]
    raw=(root/'fluid.txt').read_text(encoding='utf8')
    init=[int(b) for b in re.findall(r'(?m)^Fluid .*\[(\d+),\d+\]$',raw)]
    tau=np.array([(b-init[0])*1e-26 for b in init])
    V=np.exp(1j*np.outer(f,tau))*np.sqrt(p[:,None])
    assert np.linalg.norm(V.T.conj()@V-np.eye(6))<2e-12
    for j in range(6):
        u=np.delete(V,j,1)
        U=np.linalg.qr(u)[0]
        Q=np.eye(31)-U@U.conj().T
        w=np.linalg.solve(abs(Q)**2,p)
        assert w.min()>.003
        W=Q*np.sqrt(w)
        prob=np.sum(abs(W)**2,axis=1)
        assert np.max(abs(prob-p))<1e-12
        eta=(sum(abs(np.diag(U.conj().T@u))**2)+np.linalg.norm(Q@W)**2)/6
        g6=sum(abs(W.diagonal())**2)
        g=(5*p.max()+g6)/6
        assert abs(eta-1)<1e-12 and g>.187
        print('changed input',j,'min w %.8f P %.8f achieved G %.8f'%(w.min(),eta,g))
    print('Nominal weights only. Double precision, no endpoint correction assumed.')
def random_tests():
    # Pure conditional bound with arbitrary interference effects.
    r=np.random.default_rng(595)
    for i in range(500):
        d=31
        g=r.uniform(1/d,1)
        v=r.normal(size=d-1)+1j*r.normal(size=d-1)
        v=np.r_[sqrt(g),sqrt(1-g)*v/np.linalg.norm(v)]
        t=r.uniform(.0001,d-.001)
        A=np.outer(v,v.conj())-t*np.diag(abs(v)**2)
        a=(1-t)*g;b=(1-t/(d-1))*(1-g)
        upper=(a+b+sqrt((a-b)**2+4*g*(1-g)))/2
        assert np.linalg.eigvalsh(A)[-1]<=upper+1e-11
    print('500 conditional eigenvalue comparisons passed.')
if __name__=='__main__':
    start()
    nominal()
    random_tests()
