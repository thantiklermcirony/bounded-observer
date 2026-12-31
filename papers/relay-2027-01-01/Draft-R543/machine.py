"""Sequential record extraction, translated charges, sealed check and reversible age."""
from itertools import product
from math import sqrt,comb,pi
from fractions import Fraction as Q
from collections import Counter,defaultdict
import numpy as np

L=range(3)
omega=np.exp(2j*pi/3)
def compositions(m):return [(a,b,m-a-b) for a in range(m+1) for b in range(m+1-a)]
def count(m):return comb(m+2,2)
def ref(k):return tuple((i+r)%3 for i in L for _ in range(k[i]) for r in (1,2))
def after(k,i):return tuple(k[j]-int(j==i) for j in L)
def phase(k):return k[1]+2*k[2]
def close(x,y):assert np.max(abs(np.asarray(x)-np.asarray(y)))<1.e-9
def check_routing(m):
    old=compositions(m)
    seen=set()
    success=0
    for k,i in product(old,L):
        u=ref(k)+(i,)
        if k[i]:
            v=ref(after(k,i))+(i,(i+1)%3,(i+2)%3)
            flag=1
            success+=1
        else:
            v=u
            flag=0
        assert (v,flag) not in seen
        seen.add((v,flag))
        assert Counter(u)==Counter(v)
        for lab in L:
            for eng in [(-3,1,2),(0.1,sqrt(2),2.07)]:
                close(sum(eng[(x+lab)%3] for x in u),sum(eng[(x+lab)%3] for x in v))
    assert success==3*count(m-1)
    assert len(seen)==3*count(m)
def accepted(m,q,r):
    old=compositions(m)
    new=compositions(m-1)
    coeff=np.zeros((len(new),3),complex)
    failure=0
    for k,i in product(old,L):
        z=omega**(r*i-q*phase(k))/sqrt(3*len(old))
        if not k[i]:
            failure+=abs(z)**2
            continue
        coeff[new.index(after(k,i)),i]=z
    res=np.stack([coeff@(omega**(-sum(h)*np.arange(3)))/sqrt(27)
                  for h in product(L,repeat=3)])
    p=len(new)/len(old)
    close(failure,1-p)
    close(np.linalg.norm(res)**2,p)
    bank=np.array([omega**(-q*phase(k)) for k in new])/sqrt(len(new))
    for h,row in zip(product(L,repeat=3),res):
        close(row,bank*sqrt(p)/3 if (sum(h)-r+q)%3==0 else np.zeros_like(bank))
    return p
def clock(m):
    # Common initial launch, four gated steps per signal, then audit and late copy.
    n=4*m+3
    k=1/n
    y=k*np.array([sqrt((j+1)*(n-j)) for j in range(n)])
    H=np.diag(y,1)+np.diag(y,-1)
    E,V=np.linalg.eigh(H)
    close(max(abs(E)),1)
    for x in [0,.17,pi/4,pi/2,.99*pi,pi]:
        u=V@(np.exp(-1j*E*x/k)*V[0])
        ans=[sqrt(comb(n,j))*(-1j*np.sin(x))**j*np.cos(x)**(n-j) for j in range(n+1)]
        close(u,ans)
    close((V[0]**2)@(V[-1]**2),comb(2*n,n)/4**n)
def full_matrix():
    # Independent construction on a coherent multi-branch active subspace.
    # One round. Each stage has the same working space after zero padding.
    n=7
    size=30
    k=1/n
    F=omega**(-np.outer(np.arange(3),np.arange(3)))/sqrt(3)
    B=np.eye(size,dtype=complex)
    B[:27,:27]=np.kron(F,np.kron(F,F))
    # Active subspace on a successful sector, with phase preparation and Fourier read.
    # Identity padding represents the other stages only in the age calculation.
    phases=np.ones(size,complex)
    phases[[0,13,26]]=omega**np.arange(3)
    gates=[np.diag(phases),np.eye(size),B,np.eye(size),np.eye(size),np.eye(size),np.eye(size)]
    H=np.zeros((size*(n+1),)*2,complex)
    for j,A in enumerate(gates):
        H[(j+1)*size:(j+2)*size,j*size:(j+1)*size]=k*sqrt((j+1)*(n-j))*A
    H+=H.conj().T
    E,V=np.linalg.eigh(H)
    u=np.zeros(size*(n+1),complex)
    u[[0,13,26]]=1/sqrt(3)
    v=V@(np.exp(-1j*E*pi/(2*k))*(V.conj().T@u))
    out=np.array([(sum(x)%3==1)/9 for x in product(L,repeat=3)])
    close(abs(v[-size:-size+27])**2,out)
    close(abs(v[:n*size])**2,0)
    close(V@(np.exp(-1j*E*pi/k)*(V.conj().T@u)),(-1)**n*u)
def archive(m):
    sizes=[count(i) for i in range(m+1)]
    prob=[Q(sizes[m-j]-sizes[m-j-1],sizes[m]) for j in range(m)]+[Q(1,sizes[m])]
    assert sum(prob)==1
    assert sum(j*p for j,p in enumerate(prob))==Q(m,3)
    return prob

def records():
    paths=0
    for q,r,a,b,c in product(L,repeat=5):
        d=(r-q)%3
        if (a+b+c)%3!=d:continue
        for reported,source in product(L,repeat=2):
            check1=(reported-(a+b+c))%3
            check2=(reported-source)%3
            assert ((check1,check2)==(0,0))==(reported==d and source==d)
            paths+=1
    # A consistently relabelled source generates the same marginal ledger at uniform prior.
    def observed(bias):
        return Counter((q,(r+bias)%3,a,b,(r+bias-q-a-b)%3)
                       for q,r,a,b in product(L,repeat=4))
    assert observed(0)==observed(1)
    print(paths,'ledger and delayed tag comparisons, uniform relabelling control passed')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    for m in range(1,17):
        check_routing(m)
        clock(m)
        for q,r in product(L,repeat=2):accepted(m,q,r)
        if m in (1,2,4,8,16):
            probs=archive(m)
            print('questions',m,'bank',2*m,'all conclusive',probs[-1],
                  'mean certified prefix',Q(m,3),'ledger states',sum(27**j for j in range(m+1)))
    records()
    full_matrix()
    print('16 widths, 144 signal/reference pairs, 16 clocks, 240-dimensional reduced gate test passed')
