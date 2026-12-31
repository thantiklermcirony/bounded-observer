"""Numerical diagnostics using the physical three-bond matrix, independent
of Chebyshev formulas. The guarded wave vectors use the R475 two-sheet code.
"""
from pathlib import Path
import sys
import numpy as np
p=Path(__file__).resolve().parent
src=p.parent/'Draft-R475'
if not src.exists():
    src=p.parent/'R475-return'
sys.path.insert(0,str(src))
from prepare import packet
from direct import Lifted

v=np.array([2.,1,1,1,1])/np.sqrt(8)
X=np.array([[0.,1],[1,0]])
I=np.eye(2)
eye=np.eye(16)
R=np.kron(2*np.outer(v,v)-np.eye(5),eye)
S=np.zeros((80,80))
for i in range(5):
    matrix=eye
    if 1<=i<=3:
        matrix=X
        for j in [1,2,3]:
            matrix=np.kron(matrix,X if j==i else I)
    S[16*i:16*i+16,16*i:16*i+16]=(1 if i==0 else -1)*matrix
U=(np.eye(80)-1j*R)@(np.eye(80)+1j*S)/2
L=np.kron(np.kron(v,[1.,0.])[:,None],np.eye(8))
assert np.max(abs(U.conj().T@U-np.eye(80)))<1e-13


def waves(src):
    n=256
    d,N=5*n,10*n+37
    act=(d,d+1,d+3)+tuple(range(d+5,d+37))
    g,j=(x[0]+1j*x[1] for x in packet(n,2*N,3*n,1<<37,True))
    out=[]
    for q in (1,-1):
        for other in (1,-1):
            b=Lifted(N,act,q,src,g[:,:N],j[:,:N],1.,True)
            b.s[d+1]=other*np.sqrt(5)/3
            b.s[N+d+1]=-b.s[d+1]
            b.prepare()
            scale=np.linalg.norm(b.amplitudes())
            b.g/=scale
            b.j/=scale
            for _ in range(64*n):
                b.step()
            b.prepare()
            out.append(b.amplitudes())
    a=np.array(out)
    assert np.max(abs((abs(a)**2).sum(axis=(1,2,3))-1))<1.e-10
    return a[...,n//2+1:d-n//2-1].reshape(4,-1),a


def compare(t,sign,w):
    K=L.T@np.linalg.matrix_power(U,t)@L
    C=np.kron(K,I)
    D=C.reshape(4,2,2,4,2,2).transpose(0,2,1,3,5,4).reshape(16,16)
    assert np.max(abs(C@D-D@C))<1.e-9
    ready=4
    x=(D@C)[:,ready,None]*np.repeat(w,4,axis=0)
    output=D@C@x
    success=output[ready if sign==1 else ready+3]
    f=(4+np.arange(4))/8
    angle=np.arccos(f)
    z=np.cos(t*angle)+1j*(f-1)*np.sin(t*angle)/np.sin(angle)
    p,q=(z[0]+z[3])/2,(z[1]+z[2])/2
    u,v=(p+q)/2,(q-p)/2
    a,b,c=(w[1]+w[2])/2,(w[1]-w[2])/2,(w[0]+w[3])/2
    left=(q**4+u**4+v**4)*a/2+(u*q)**2*b+(u*v)**2*c
    right=(q*v)**2*b+(u*v)**2*(a+c)
    assert np.linalg.norm(left-output[ready])<1.e-8
    assert np.linalg.norm(right-output[ready+3])<1.e-8
    return np.linalg.norm(success)**2


def display(t,sign,arr):
    # Kraus channels for each independent probe, with no final projection.
    raw=(np.linalg.matrix_power(U,t)@L).reshape(10,8,8)
    C=np.stack([np.kron(a,I) for a in raw])
    D=C.reshape(10,4,2,2,4,2,2).transpose(0,1,3,2,4,6,5).reshape(10,16,16)
    def evolve(rho):
        for ch in (C,D):
            rho=(ch@rho@ch.conj().transpose(0,2,1)).sum(axis=0)
        return rho
    rho=evolve(np.outer(eye[4],eye[4]))
    # Source sign distinguishes sheets. Pair flips depend only on the arc.
    d,N=1280,2597
    out=np.zeros_like(rho)
    for sheet in range(2):
        for lo,hi,mask in ((0,d+1,0),(d+1,d+2,8),(d+2,N,12)):
            w=arr[...,sheet*N+lo:sheet*N+hi].reshape(4,-1)
            perm=np.arange(16)^(mask^(12*sheet))
            term=rho*np.kron(w@w.conj().T,np.ones((4,4)))
            out+=term[np.ix_(perm,perm)]
    r=evolve(out)
    assert abs(np.trace(r)-1)<1.e-8 and np.linalg.eigvalsh(r)[0]>-1.e-9
    result=np.diag(r).real.reshape(4,4).sum(axis=0)
    return result[0 if sign==1 else 3]


if __name__=='__main__':
    for sign in (1,-1):
        w,arr=waves(sign)
        for t in [765,24816,36260,36261,36262,158124]:
            p=compare(t,sign,w)
            a=display(t,sign,arr)
            assert a>=p-1.e-8
            print("source %+d    duration %d    projected %.7f   both signs %.7f"%(sign,t,p,a))
            if t==36261:
                assert p>.975
    print("Explicit projected loop and four wave-vector amplitudes passed.")
