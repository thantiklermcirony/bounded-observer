"""R42. Verify the parity projection, clock scores and order-sensitive trial directly."""
import numpy as np
from math import pi,sqrt,prod,asin
from itertools import product,combinations
from fractions import Fraction as Q

W=list(product((1,-1),repeat=3))
x,y,z=np.array(W).T
sig=x*y*z
X=np.array([[0,1],[1,0]],complex)
Z=np.diag([1.,-1.])
Y=np.array([[0,-1j],[1j,0]])
I=np.eye(2)
def ev(F,t):
    e,V=np.linalg.eigh(F)
    return (V*np.exp(2j*pi*t*e))@V.conj().T
def width(F):
    return np.ptp(np.linalg.eigvalsh(F))
def trial(F,u=0,v=1,t=.5):
    # Fresh branch word, not an assumption of conditional diagonal dynamics.
    d=len(F)//8
    h=np.eye(d)
    V=ev(F,t)
    a,b=np.eye(8)[[u,v]]
    plus=np.kron(((a+b)/sqrt(2))[:,None],h)
    minus=np.kron(((a-b)/sqrt(2))[:,None],h)
    # The middle filter kills, not renormalizes, amplitude outside the word pair.
    swap=np.kron(np.outer(a,b)+np.outer(b,a),h)
    amp=minus.conj().T@V@swap@V@plus
    return np.linalg.eigvalsh(amp.conj().T@amp)
def block(F,u,v):
    d=len(F)//8
    return F.reshape(8,d,8,d)[u,:,v,:]
def clock(F,p=.75):
    d=len(F)//8
    V=ev(F,.5)
    score=[]
    for idle in [2,0]:
        C=np.zeros((d,d),complex)
        for s in [1,-1]:
            A=np.zeros((d,d),complex)
            for i,w in enumerate(W):
                if w[idle]!=s:continue
                a=w[1]*w[2-idle]
                A+=block(V,i,i)*np.exp(-1j*pi/4*a)*(p if a==1 else 1-p)/2
            C+=A.conj().T@A/2
        score.append(C)
    return np.array(score)

def core(lam=1):
    # Width two at lam=1. Conditional helper fields use exactly one data sign per term.
    return np.kron(np.diag((1+x+y*z)/4),I)+lam*(np.kron(np.diag(x),X)+np.kron(np.diag(z),Z))/(2*sqrt(2))
def diagF(pair):
    v=sig/4
    v[list(pair)]-=sig[list(pair)]
    return np.diag(v)
def exact(F,threshold):
    d=len(F)//8
    P=np.kron(np.diag(sig),np.eye(d))
    assert width(F)<threshold+1e-10
    assert np.max(abs(ev(F,1)-1j*P))<3e-12
    assert np.max(abs(sum(sig[i]*block(F,i,i) for i in range(8))))<1e-12
    for i,j in combinations(range(8),2):
        T=block(F,i,j)
        if sig[i]!=sig[j]:
            assert np.max(abs(T))<1e-12
        else:
            assert np.max(abs(T-T[0,0]*np.eye(d)))<1e-12
            k=next(k for k in range(3) if W[i][k]==W[j][k])
            bit=1<<(2-k)
            assert np.max(abs(T-block(F,i^bit,j^bit)))<1e-12
    for s in [x*y,y*z,x*z]:
        T=sum(s[i]*block(F,i,i) for i in range(8))
        assert np.max(abs(T-T[0,0]*np.eye(d)))<1e-12
    return P

def controlled(Fs,U):
    return sum(np.kron(F,np.outer(w,w.conj())) for F,w in zip(Fs,U.T))

def edge(a,probs):
    # One rank-one projection in either parity sector. Same pair of sites flip.
    h=np.sqrt(probs*(1-probs))
    d=len(probs)
    R=np.zeros((8,d,8,d),complex)
    for i,j,s in [(0,6,1),(1,7,-1)]:
        v=probs if s>0 else 1-probs
        R[i,:,i,:]=np.diag(v);R[j,:,j,:]=np.diag(1-v)
        R[i,:,j,:]=s*np.diag(h*np.exp(1j*a))
        R[j,:,i,:]=R[i,:,j,:].conj().T
    R=R.reshape(8*d,8*d)
    P=np.kron(np.diag(sig),np.eye(d))
    return P@(np.eye(8*d)/4-R)
def samples():
    rng=np.random.default_rng(4201)
    F=core()
    exact(F,2)
    assert abs(width(F)-2)<1e-12
    for t in np.linspace(0,1,13):
        assert np.max(abs(trial(F,t=t)-np.sin(pi*t)**4))<1e-11
    print('Two turns. Both eigenvalues of the order event on the helper.')
    for t in [0,.125,.25,.375,.5]:
        print('t %.3f   %.9f  %.9f'%(t,*trial(F,t=t)))
    n=0
    for d in [1,2,3,5,8]:
        for _ in range(6):
            U=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
            Fs=[diagF([a,7-a]) for a in rng.integers(0,4,d)]
            Hs=[diagF([1,7] if v else [3,5]) for v in rng.integers(0,2,d)]
            t=rng.uniform(.1,.9)
            E=edge(rng.uniform(-pi,pi),np.where(rng.integers(0,2,d),t,1-t))
            for F in [controlled(Fs,U),controlled(Hs,U),E]:
                exact(F,1.5)
                assert np.max(abs(trial(F)))<1e-20
                L,R=clock(F)
                g=np.linalg.eigvalsh((L+R)/2)
                assert np.max(g)<=9/16+1e-10 or (np.max(abs(g-21/32))<1e-10 and min(np.linalg.norm(L-np.eye(d)),np.linalg.norm(R-np.eye(d)))<1e-10)
                n+=1
    print(n,'finite families including non-diagonal double flips, up to eight helper levels.')
    # A single passage with maximally mixed helper is a mixture of three diagonal data controls.
    for t in [.07,.18,.33,.5]:
        c=np.cos(pi*t);s=np.sin(pi*t)
        phases=np.exp(2j*pi*t*(1+x+y*z)/4)
        V=ev(core(),t)
        vectors=np.column_stack([phases*c,phases*s*x/sqrt(2),phases*s*z/sqrt(2)])
        G=vectors@vectors.conj().T
        for i,j in product(range(8),repeat=2):
            assert abs(np.trace(block(V,i,i)@block(V,j,j).conj().T)/2-G[i,j])<1e-12
    print('All 64 channel coefficients matched a random-phase description at each of four single stops.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    samples()
