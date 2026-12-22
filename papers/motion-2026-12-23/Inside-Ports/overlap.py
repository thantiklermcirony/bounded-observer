"""Two overlapping preparations and one arbitrary three-qubit channel."""
import numpy as np
from math import sqrt,pi,sin,cos
from itertools import product
from parity import words,binom,Q
def p(a,h):
    return h if a==1 else 1-h

def certificate(h,t):
    theta=pi*t/2
    bias=cos(2*theta)
    s=1 if bias>=0 else -1
    r=lambda z:1 if z==1 else s
    m=sqrt(h*h+(1-h)**2+2*h*(1-h)*abs(bias))
    # Columns correspond to one matrix element of a Kraus operator,
    # with input controlling the cost. Rows include side, idle input and output.
    C=np.zeros((8,64),complex)
    d=[];U=[]
    for i,(x,y,z) in enumerate(words):
        a=x*y;b=y*z
        w=2*p(a,h) if x==z else m
        d.append((1+m)*w/16)
        U.append((r(z)*p(a,h)*np.exp(1j*theta*a)+r(x)*p(b,h)*np.exp(1j*theta*b))/w)
        for j,(X,Y,Z) in enumerate(words):
            if (x,y)==(X,Y):
                C[2*(z<0)+(Z<0),8*j+i]=p(a,h)*np.exp(-1j*theta*a)/4
            if (y,z)==(Y,Z):
                C[4+2*(x<0)+(X<0),8*j+i]=p(b,h)*np.exp(-1j*theta*b)/4
    opt=((1+m)/2)**2
    assert abs(sum(d)-opt)<1e-13 and np.max(np.abs(np.abs(U)-1))<1e-13
    U=np.diag(U)
    A=C/np.sqrt(np.tile(d,8))
    G=A@A.conj().T
    diag=(.5+(h*h+(1-h)**2)/m)/(1+m)
    assert np.max(abs(G.diagonal()-diag))<1e-12
    assert np.max(abs(G.imag))<1e-12
    assert abs(abs(G).sum(axis=1).max()-1)<1e-12
    assert np.max(np.linalg.eigvalsh(G))<=1+1e-12
    assert np.min(np.linalg.eigvalsh(np.diag(np.tile(d,8))-C.conj().T@C))>=-1e-12
    assert abs(np.linalg.norm(C@U.flatten())**2-opt)<1e-12
    return C,U,opt

def direct(K,h,t):
    # Independent preparation and projection on 3 live qubits plus 2 untouched references.
    ans=[]
    for side in [0,1]:
        score=0.
        ids=[(0,1),(1,2)][side]
        idle=[2,0][side]
        for z in [1,-1]:
            psi=np.zeros((8,4),complex)
            detector=np.zeros((8,4,2),complex)
            for j,w in enumerate(words):
                a,b=w[ids[0]],w[ids[1]]
                word=2*(a<0)+(b<0)
                c=sqrt(p(a*b,h)/2)
                if w[idle]==z:psi[j,word]=c
                detector[j,word,int(w[idle]<0)]=c*np.exp(1j*pi*t*a*b/2)
            assert abs(np.linalg.norm(psi)-1)<1e-13
            D=detector.reshape(32,2)
            for op in K:
                score+=np.linalg.norm(D.conj().T@(op@psi).flatten())**2/2
        ans.append(float(score))
    return np.array(ans)

def study():
    rng=np.random.default_rng(3991)
    checks=0
    for h in [.05,.25,.5,.75,.93]:
        for t in np.linspace(0,1,41):
            C,U,opt=certificate(h,t)
            assert np.max(abs(direct([U],h,t)-opt))<1e-12
            for rank in [1,2,5]:
                G=rng.normal(size=(rank*8,8))+1j*rng.normal(size=(rank*8,8))
                K=np.linalg.qr(G)[0].reshape(rank,8,8)
                val=direct(K,h,t).mean()
                assert abs(sum(np.linalg.norm(C@op.flatten())**2 for op in K)-val)<1e-12
                assert val<=opt+1e-12;checks+=1
    print('205 full matrix certificates and saturating gates.',checks,'independent noisy or unitary channel checks.')
    for t in [0,.25,.5,.75,1]:
        C,U,opt=certificate(.75,t)
        common=np.diag([np.exp(1j*pi*t*x*y*z/2) for x,y,z in words])
        print('Time %.2f joint optimum %.12f static three-sign score %.12f'%(t,opt,direct([common],.75,t).mean()))
    # If both controls can learn the setting, they can pass perfectly.
    for side in [0,1]:
        V=np.diag([np.exp(1j*pi*.5*(x*y if not side else y*z)/2) for x,y,z in words])
        assert abs(direct([V],.75,.5)[side]-1)<1e-12
    print('Disclosing the choice allows both tests to pass with probability one.')
    # A common fixed channel has failure probability at least .19846 at the midpoint.
    alpha=binom(128,9,Q(19,100))
    miss=1-binom(128,9,Q(2,100))
    print('At most 9 failures among 128 fair choices. Tails at .19 and .02 are %.10f and %.10f.'%(float(alpha),float(miss)))
    assert max(alpha,miss)<Q(1,1000)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    study()
