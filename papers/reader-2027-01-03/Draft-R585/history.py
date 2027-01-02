"""Critical drift, exact histories, charge sectors and reversible-cycle checks."""
from math import log, cosh, sqrt, pi, exp, comb
from fractions import Fraction as F
from itertools import product
import numpy as np

def cap_law(t):
    terms=[]
    for j in range(200):
        rate=3*pi*pi*(2*j+1)**2/8
        terms.append(4*(-1)**j*exp(-rate*t)/(pi*(2*j+1)*rate))
    return 1/3-sum(terms)

def reserve(M):
    # Efficient example p=.75, b=4, c=3. Live states are deficits 0,...,M-3.
    P=np.zeros((M-2,M-2))
    for j in range(M-2):
        P[j,max(j-1,0)]+=.75
        if j+3<M-2:P[j,j+3]+=.25
    T=np.linalg.solve(np.eye(M-2)-P,np.ones(M-2))[0]
    z=exp(-1/M**2)
    L=z*np.linalg.solve(np.eye(M-2)-z*P,1-P.sum(axis=1))[0]
    k=M*M//3
    cur=np.zeros(M-2);cur[0]=1.
    E=0.
    for j in range(k):
        E+=cur.sum()
        nxt=np.zeros_like(cur)
        nxt[0]=.75*cur[0]
        nxt[:-1]+=.75*cur[1:]
        nxt[3:]+=.25*cur[:-3]
        cur=nxt
    return np.array([T/M**2,E/M**2,L])

def exact(M,L,Q,cap):
    # Private-seed-free policy, record capacity 2^cap leaves times fixed slack.
    # Voluntary stop once probability <= 2^(-cap).
    stack=[("",M,F(1))]
    leaves={}
    paid=F(0);hits=F(0);states=0
    while stack:
        path,R,w=stack.pop();states+=1
        k=path.count('1')
        if R<3 or len(path)>=L or k>=Q or w*2**cap<=1:
            leaves[path]=w
            assert k<=Q and 0<=R<=M and len(path)<=L
            assert w*2**(cap+2)>1
            continue
        paid+=w
        for x in (0,1):
            c=R-3
            W=M+4-c
            assert 0<=c<=M and 4<=W<=M+4
            spill=max(0,c+4*x-M)
            new=c+4*x-spill
            supplier=W-4*x+spill
            assert supplier+new==M+4 and supplier>=4
            wt=w*F((3 if x else 1),4)
            hits+=wt*x
            stack.append((path+str(x),new,wt))
    assert sum(leaves.values())==1
    assert states==2*len(leaves)-1
    assert paid==sum(len(s)*w for s,w in leaves.items())
    assert hits==sum(s.count('1')*w for s,w in leaves.items())==F(3,4)*paid
    assert len(leaves)<2**(cap+2)
    h=-.75*log(.75)-.25*log(.25)
    assert abs(h*float(paid)+sum(float(w)*log(float(w)) for w in leaves.values()))<1e-11
    slots={}
    for s in leaves:
        key=(len(s),s.count("1"))
        slots[key]=slots.get(key,0)+1
    for (length,k),count in slots.items():
        assert count<=comb(L,k)
    return len(leaves)

def recycle():
    # Independently implement service-only renewal through the purifier.
    # The two branch vectors have the same charge. The uncompute map
    # shown here includes the extra record space explicitly.
    rng=np.random.default_rng(585009)
    cases=0
    for D,r in product(range(2,8),(.21,.5,.89)):
        n=2*D*D
        ladder=np.arange(D)
        sig=r**ladder;sig/=sum(sig)
        inp=np.zeros((2,D,D),complex)
        inp[1,ladder,D-1-ladder]=np.sqrt(sig)
        charge=np.array([x+j+k for x,j,k in product((0,1),range(D),range(D))])
        for _ in range(7):
            a=rng.uniform(.07,.49);y=rng.uniform(1,3.1)
            V=np.sqrt([a,1-a])
            B=np.eye(2)+(np.exp(-1j*y)-1)*np.outer(V,V)
            wait=inp.copy()
            for j in range(1,D):
                wait[1,j-1],wait[0,j]=np.exp(-1j*y*(2*j-1))*B@np.stack((inp[1,j-1],inp[0,j]))
            wait[1,-1]=np.exp(-1j*y*(2*D-1))*inp[1,-1]
            A=np.zeros((2,n),complex)
            A[0,n//2:]=wait[1].ravel()
            A[1,:n//2]=wait[0].ravel()
            prob=(abs(A)**2).sum(axis=1)
            p=4*a*(1-a)*np.sin(y/2)**2*(1-sig[-1])
            assert max(abs(prob-[1-p,p]))<1.e-12
            assert np.linalg.norm(A*(charge-D))<1.e-12
            C=A.conj()/np.sqrt(prob[:,None])
            assert np.linalg.norm(C@C.conj().T-np.eye(2))<1.e-12
            assert np.linalg.norm(C@wait.ravel()-np.sqrt(prob))<1.e-12
            # Output columns designate distinct record addresses with
            # a reset empty switch and one charge returned or written.
            assert np.linalg.norm(C.conj().T@np.sqrt(prob)-wait.ravel())<1.e-12
            cases+=1
    print("Coherent reset and charge controls",cases)

if __name__=="__main__":
    target=np.array([1/3,cap_law(1/3),1/cosh(sqrt(2/3))])
    print("M    E[N]/M^2    E[min(N,M^2/3)]/M^2    E[exp(-N/M^2)]")
    prev=np.ones(3)
    for M in (12,24,48,96,192):
        obs=reserve(M)
        assert np.all(abs(obs-target)<prev)
        prev=abs(obs-target)
        print(M,*(f"{v:.8f}" for v in obs))
    print("Limit",*(f"{v:.8f}" for v in target))
    assert max(prev)<.01
    rows=[exact(*vals) for vals in product((6,9,12),(6,8,10),(3,5,9),(2,4,8))]
    print("Exact finite policies",len(rows),"terminal histories",sum(rows))
    recycle()
    print("PASS")
