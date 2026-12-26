"""Two colours, two signal bosons and two retained reference bosons.
Compute local zero-imbalance projectors directly, without a rank test oracle.
"""
import numpy as np
from scipy.linalg import expm,eigh
from math import sqrt
from itertools import combinations_with_replacement
kron=np.kron
def sym2(n):
    pairs=list(combinations_with_replacement(range(n),2))
    m=np.zeros((n*n,len(pairs)))
    for i,(a,b) in enumerate(pairs):
        m[n*a+b,i]=m[n*b+a,i]=1 if a==b else 1/sqrt(2)
    return m,pairs
def sector(A,S):
    return S.T@(kron(A,np.eye(4))+kron(np.eye(4),A))@S

def detectors(S):
    # Sufficient finite set of directions for the small test. Check the kernels.
    D=[np.zeros((k*10,k*10),complex) for k in [10,4,1]]
    for z in [0,1,1j,2-1j,-1,2j,.2-1.5j]:
        v=np.array([1,z])/np.sqrt(1+abs(z)**2)
        a=kron(np.eye(2),np.outer(v,v.conj()))
        b=sector(a,S)
        for j,f in enumerate([b,a,np.zeros((1,1))]):
            w,V=eigh(kron(f,np.eye(10))-kron(np.eye(len(f)),b.conj()))
            W=V[:,abs(w)<1e-10]
            D[j]+=W@W.conj().T
    out=[]
    for k,d in enumerate(D):
        w,V=eigh(d)
        Z=V[:,abs(w)<1e-9]
        assert Z.shape[1]==(k==2)
        out.append(Z@Z.conj().T)
    return out

def trial():
    S,pairs=sym2(4)
    sing=(np.eye(10)[pairs.index((0,3))]-np.eye(10)[pairs.index((1,2))])/sqrt(2)
    P=np.outer(sing,sing)
    pur=P/2+(np.eye(10)-P)/sqrt(12)
    assert abs(np.sum(pur**2)-1)<1e-13
    proj=detectors(S)
    assert np.linalg.norm(proj[2]-P)<1e-12
    print('Local kernel dimensions for k=0,1,2 are 0,0,1. Reference singlet identified.')
    def measure(u,v):
        U=kron(u[:,:2],np.diag([1,0]))+kron(v[:,:2],np.diag([0,1]))
        states=(kron(U,U)@S@pur).reshape(len(U),len(U),10)
        assert abs(np.linalg.norm(states)-1)<1e-12
        return np.linalg.norm(states[4:,4:]@proj[2].T)**2
    def evolve(t,h=1.,g=1.,d=0.,tail=0.):
        return expm(-1j*t*np.array([[0,h,g,0],[h,0,0,0],[g,0,d,tail],[0,0,tail,0]]))
    for t in (.4,.9,1.4):
        u=evolve(t,tail=1.)
        L=u[2:,:2]
        observed=measure(u,u)
        expected=np.linalg.det(L.conj().T@L).real/4
        assert abs(observed-expected)<2e-14
        w=evolve(t)
        assert measure(w,w)<1e-20
        print('t=%g two hidden p=%.9g  one hidden p=0'%(t,observed))
    u=np.eye(3)[[2,1,0]]
    v=np.eye(3)[[0,2,1]]
    assert abs(measure(u,v)-1/8)<2e-14
    print('Different inputs accepted, one hidden site, false certificate 0.125')
    for t in (.25,.1,.04,.01):
        u=evolve(t)
        v=evolve(t,h=2)
        w=evolve(t,d=1)
        for a in (v,w):
            det=np.linalg.det(np.vstack([u[2,:2],a[2,:2]]))
            assert abs(measure(u,a)/(abs(det)**2/8)-1)<1e-8
        r=measure(u,v)*32/t**6
        s=measure(u,w)*1152/t**8
        print('t=%g  false / leading, laboratory %.7f hidden %.7f'%(t,r,s))
    assert abs(r-1)<.001 and abs(s-1)<.001
if __name__=='__main__':trial()
