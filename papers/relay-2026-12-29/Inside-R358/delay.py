"""One reversible update, no external timing source after launch."""
from itertools import product
import numpy as np

eye=np.eye(2)
X=eye[::-1]
H=np.array([[1,1],[1,-1]])/np.sqrt(2)
root=H[:,0]


def build(m,w):
    assert m>=1
    r=abs(w)
    assert r<=1
    R=np.diag([1,w/r if r else 1])
    U=np.zeros((m+1,2,m+1,2),complex)
    U[0,:,0,:]=np.sqrt(r)*R
    U[1,:,0,:]=np.sqrt(1-r)*H@R
    for j in range(1,m):U[j+1,:,j,:]=eye
    U[0,:,m,:]=-np.sqrt(1-r)*R
    U[1,:,m,:]=np.sqrt(r)*H@R
    V=U.reshape(2*m+2,-1)
    assert np.max(abs(V.conj().T@V-np.eye(len(V))))<1e-12
    P=np.kron(np.eye(m+1),np.outer(root,root))
    S=np.eye(len(V))-2*P
    initial=np.zeros(len(V),complex)
    initial[:2]=root
    return V,S,P,initial


def check(m,w):
    U,S,P,x=build(m,w)
    n=0
    for t in range(1,m+1):
        for instr in product((False,True),repeat=t-1):
            y=U@x
            z=w
            for s in instr:
                if s:
                    y=S@y
                    z=z.conjugate()
                y=U@y
                z=w*z
            p=np.linalg.norm(P@y)**2
            assert abs(p-(1+z.real)/2)<2.e-12
            n+=1
    # Read at the first step too, and keep that result.
    p=(1+w.real)/2
    q=np.linalg.norm(P@U@P@U@x)**2
    assert abs(q-p*p-(1-abs(w))*(1-p)/2)<2e-12
    return n


if __name__=='__main__':
    vals=[0,-1/3,-.53+.21j,.4-.2j,.3+.4j,-.7,1,-1,1j]
    assert sum(check(10,w) for w in vals)==9207
    print('9,207 full terminal words through ten steps, nine choices of w.')
    for w in (-1/3,-.53+.21j):
        m=20
        U,S,P,x=build(m,w)
        rng=np.random.default_rng(358)
        for _ in range(500):
            z=1
            y=x
            for s in rng.integers(2,size=m):
                if s:
                    z=z.conjugate()
                    y=S@y
                y=U@y
                z*=w
                assert abs(np.linalg.norm(P@y)**2-(1+z.real)/2)<2e-12
        p=(1+w.real)/2
        print('20 calls, 21 labels. Both yes, independent %.8f, finite device %.8f'%
              (p*p,np.linalg.norm(P@U@P@U@x)**2))
