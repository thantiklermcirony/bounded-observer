"""Six switches. Exact sectors, full matrices and pre-specified tests."""
import numpy as np
from fractions import Fraction as F
from itertools import combinations, product, permutations
from math import pi, comb, sqrt

EDGES=list(combinations(range(4),2))
def prob(d):
    if d==0:return F(139,200)
    if d==4:return F(31,200)
    assert d==2
    return F(5,200)

def stars(x):
    return tuple((-1)**sum((x>>i)&1 for i,e in enumerate(EDGES) if v in e) for v in range(4))
B=list(map(stars,range(64)))
weights=[prob(b.count(-1))/8 for b in B]
thermal=[F(2**(4-b.count(-1)),41*8) for b in B]
assert sum(weights)==sum(thermal)==1 and min(weights)>0
# Conditional active two-level block probabilities including the port bit.
def check_classes():
    for i,(v,w) in enumerate(EDGES):
        table={}
        for x,b in enumerate(B):
            key=(x>>i&1,b[v]+b[w])
            table[key]=table.get(key,F(0))+weights[x]
        for bit in [0,1]:
            assert table[bit,2]==F(9,25) and table[bit,-2]==F(9,100)
            assert table[bit,0]==F(1,20)
    print("Exact single-port classes",len(EDGES),"P(++, --, mixed) = 18/25, 9/50, 1/10")
    print("Energy from a controlled flip, unit J",4*(prob(4)-prob(2)))
def tail(n,k,p):
    a,b=p.numerator,p.denominator
    return F(sum(comb(n,j)*a**j*(b-a)**(n-j) for j in range(k,n+1)),b**n)

def near(A,B):
    assert np.max(np.abs(A-B))<3e-12
def run():
    check_classes()
    H=np.diag([-sum(b) for b in B])
    def free(t):return np.diag(np.exp(-1j*t*np.diag(H)))
    I=np.eye(64)
    W=free(pi/8)
    rho=np.diag([float(f) for f in weights])
    tau=np.diag([float(f) for f in thermal])
    changes=[]
    for v,w,c in permutations(range(4),3):
        i=EDGES.index(tuple(sorted((v,w))))
        j=EDGES.index(tuple(sorted((w,c))))
        flip=np.arange(64)^(1<<i)
        X=I[flip]
        Z=np.diag([1-2*((x>>i)&1) for x in range(64)])
        Had=(X+Z)/sqrt(2)
        CNOT=I[[x^(((x>>i)&1)<<j) for x in range(64)]]
        R=np.diag(np.exp(-1j*pi*np.diag(Z)/4))
        U=Had@R@CNOT@X@W@X@W@CNOT@Had
        near(U.conj().T@U,I)
        ideal=np.array([flip[x] if B[x][c]<0 else x for x in range(64)])
        near(abs(U),I[ideal])
        work=H-U.conj().T@H@U
        expected=np.diag([-(b[v]+b[w])*(1-b[c]) for b in B])
        near(work,expected)
        gain=np.trace(rho@work).real
        near(gain,.52)
        near(np.trace(tau@work),-12/41) # P(-- --)-P(++ --) times four
        changes.append(gain)
        # A single switch read before and after the wait in X.
        V=free(pi/4)
        for state,pred in [(rho,.9),(tau,25/41)]:
            p=sum(np.trace((I-a*X)/2@V@(I+a*X)/2@state@(I+a*X)/2@V.conj().T).real for a in [-1,1])
            near(p,pred)
            # Two quadratures of the autocorrelation at pi/8.
            corr=np.trace(state@W.conj().T@X@W@X)
            near(1-corr.real,pred)
            near(-corr.imag,.6*pred)
    print("64-state pulse checks",len(changes),"work for each",f"{min(changes):.9f}")
    # Predict work via separate one-port trials.
    X=I[np.arange(64)^(1<<EDGES.index((0,1)))]
    read=W.conj().T@X@W
    kick=np.zeros_like(W,dtype=complex)
    for sign in [-1,1]:
        K=(I-1j*sign*X)/sqrt(2)
        kick+=sign*(K.conj().T@read@K)/2
    outcomes=0
    for i in (EDGES.index((0,2)),EDGES.index((1,2))):
        X=I[np.arange(64)^(1<<i)]
        R=V.conj().T@X@V
        outcomes-=.25*(R@X+X@R)
    near(2*(outcomes+kick),np.diag([-(b[0]+b[1])*(1-b[2]) for b in B]))
    for err,n,k in [(0,1400,746),(1,3000,1598)]:
        q=F(1,2)+F(err,100)
        p=F(113,200)-F(err,100)
        def efficient(n,k,p):
            a,b=p.numerator,p.denominator
            j=n;term=a**n;S=term
            while j>k:
                term,rem=divmod(term*j*(b-a),a*(n-j+1))
                assert not rem
                S+=term;j-=1
            return F(S,b**n)
        print("Work test",q,p,n,k,f"{float(efficient(n,k,q)):.10f}",f"{float(1-efficient(n,k,p)):.10f}")
        assert efficient(n,k,q)<F(1,100) and 1-efficient(n,k,p)<F(1,100)
    for q,p in [(F(25,41),F(9,10)),(F(25,41)+F(1,100),F(89,100))]:
        for n in range(1,150):
            k=next((k for k in range(int(n*float(q)),n+1) if tail(n,k,q)<F(1,100) and 1-tail(n,k,p)<F(1,100)),None)
            if k is not None:
                print("First fixed count rule",q,p,n,k,f"{float(tail(n,k,q)):.9f}",f"{float(1-tail(n,k,p)):.9f}")
                break
if __name__=='__main__':run()
