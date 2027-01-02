"""Independent constructions for the five-door kernel. Use NumPy, assertions on."""
import os, sys
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key]="1"
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/"reference"))
from itertools import product, combinations
from fractions import Fraction as R
import numpy as np
import far_spin as F
F.doors(5)
G=F.S.tables(5)
F.S.KIND.update(G=G,pairs=True)
def diag(z):
    B=np.einsum('ni,iab->nab',z,G)
    m=z.mean(1)
    w=1-abs(m)**2
    h=abs((z*z).mean(1)-m**2)
    s=np.linalg.svd(B,compute_uv=False)
    assert np.max(abs(np.linalg.det(B)-25/4*((z*z).mean(1)-m**2)))<2e-12
    assert np.max(abs((s*s).sum(1)-25/2*w))<2e-12
    assert np.all((2*abs(m)-1)*w <= (2-abs(m))*h+1e-12)
    gap=np.sqrt((3*w-1)**2+s[:,1]**2)
    assert gap.min()>=.30-1e-12
    return w,h,s,gap

def hidden(q,u):
    # The last q-3 phases are spectators. The three-record summand has an exact invariant sector.
    r,s=np.sqrt(1-u),np.sqrt(u)
    U=[]
    for j in range(5):
        z=np.exp(2j*np.pi*j/5)
        A=np.diag([1+0j,r,r]+[z**k for k in range(q-3)])
        A[1,2]=-s*z.conjugate()
        A[2,1]=s*z
        assert np.allclose(A@A.conj().T,np.eye(q))
        U.append(A)
    return np.array(U)

def qtest(n,u):
    U=hidden(n,u)
    # Compare to the original matrix eigensystem and its actual short tests.
    G,T,P,w,V,g,C,d,N,s=F.parts(U,.05)
    Z=np.exp(2j*np.pi*np.arange(5)/5)
    M=sum(np.kron(a,t) for a,t in zip(G,T))
    b=np.linalg.svd(np.einsum('i,ijk->jk',Z,G))[2][-1].conj()
    v=np.zeros(n*n,dtype=complex);v[n]=1
    spin=np.kron(b,v)
    psi=np.r_[np.zeros_like(spin),spin]
    want=1-3*u
    err=max(np.linalg.norm(M@spin),np.linalg.norm((P.conj().T@P)@v-25*(1-u)*v),
            np.linalg.norm(V@(w*(V.conj().T@psi))-want*psi))
    assert err<1e-10
    gap=min(abs(w))
    coeff=psi.conj()@C@psi
    if abs(want)>1e-8:
        assert abs(coeff-(2.05-2*np.sign(want)))<1e-8
    return F.look(U),gap,err,coeff.real

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    # Exact scalar check for the extremal vector (1,1,1,c+is,c-is).
    c=R(-1,4)
    m=(3+2*c)/5
    assert m==R(1,2) and (3+2*(2*c*c-1))/5==m*m and 1-m*m==R(3,4)
    z=np.array([[1,1,1,-.25+1j*np.sqrt(15)/4,-.25-1j*np.sqrt(15)/4]])
    w,h,s,gap=diag(z)
    print('Extremal width',1-m*m,'bare minimum below 1e-12',s[0,1]<1e-12,'shifted gap',round(gap[0],5))
    # An exhaustive grid modulo the common phase and an off-grid sample.
    grid=np.array(list(product(range(12),repeat=4)))*(2*np.pi/12)
    rng=np.random.default_rng(560)
    for name,ph in [('grid',grid),('random',rng.uniform(0,2*np.pi,(40000,4)))]:
        z=np.exp(1j*np.c_[np.zeros(len(ph)),ph])
        w,h,s,gap=diag(z)
        print(name,len(ph),'lowest observed absolute eigenvalue',round(gap.min(),7))
    for q in (8,10,13,23):
        stats,gap,err,coef=qtest(q,1/3)
        yes=bool(stats[0]>.9 and stats[1]<.2 and stats[3]<.25)
        assert gap<1e-10 and yes==(q>=10)
        print(q,'same near twice',*[round(stats[j],6) for j in (0,1,3)],'passes',yes,'kernel below 1e-10',gap<1e-10)
    for sign in [-1,1]:
        stats,gap,err,coef=qtest(10,1/3+sign*1e-5)
        assert stats[0]>.9 and stats[1]<.2 and stats[3]<.25
        print('offset',sign,'x 1e-5, chosen eigenvalue',-3*sign,'x 1e-5, regulated coefficient',round(coef,6))
