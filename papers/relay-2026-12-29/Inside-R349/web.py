"""R349. Local echo inference, exact tree counts and a lapse control.
Run python -B web.py with Python 3.11 and NumPy. No network or file access.
"""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
from itertools import combinations, permutations, product
from functools import lru_cache
from fractions import Fraction as F
from math import prod, pi
import numpy as np
if not __debug__:raise RuntimeError("Assertions required.")
def adj(A):return A.conj().T
def check(x,y,tol=1e-8):
    err=np.max(np.abs(np.asarray(x)-np.asarray(y)))
    assert err<tol,err

def incidence(n,edges):
    B=np.zeros((len(edges),n))
    for i,(x,y) in enumerate(edges):B[i,x]=1;B[i,y]=-1
    return B

def lab(n,edges,rates,weights,dt,phase=0.):
    B=incidence(n,edges)
    Q=np.sqrt(weights)[:,None]*B*np.sqrt(rates)[None,:]
    H=np.zeros((n+len(edges),)*2)
    H[n:,:n]=Q; H[:n,n:]=Q.T
    values,V=np.linalg.eigh(H)
    U=(V*np.exp(1j*(phase-dt*values)))@V.T
    check(adj(U)@U,np.eye(len(U)))
    return U,Q

def oracle(U):
    """Projectors stand for (identity minus sign reflection)/2 in each slot.
    Both paths have the same number of steps. A None label denotes idle.
    """
    @lru_cache(None)
    def path(w):
        if not w:return np.eye(len(U))
        x=path(w[:-1])
        if w[-1] is not None:
            y=np.zeros_like(x)
            y[w[-1]]=x[w[-1]]
            x=y
        return U@x
    def ask(w,v):
        assert len(w)==len(v)
        return np.vdot(path(tuple(w)),path(tuple(v)))
    return ask

class Reader:
    """Input only the unnormalized equal-duration oracle and local labels."""
    def __init__(self,ask):
        self.ask=ask
        self.filters={}
        self.ranks={}
    @lru_cache(None)
    def loop(self,vertices,steps):
        i=vertices[0]
        c=np.sqrt(self.ask([i,i],[i,i]).real)
        assert c>0
        path=[i]
        for j,t in zip(vertices[1:]+(i,),steps):
            assert t>=1
            path.extend([None]*(t-1)+[j])
        overlap=self.ask([i]*len(path),path)
        val=overlap/c**sum(steps)
        check(val.imag,0)
        return val.real
    def learn(self,i):
        if i in self.filters:return self.filters[i]
        a=[1.]
        for r in range(1,40): # cap guards the small synthetic fixtures
            a.append(self.loop((i,),(r,)))
            G=np.array([[a[abs(t-s)] for t in range(r+1)] for s in range(r+1)])
            v=np.linalg.eigvalsh(G)
            assert min(v)>-1e-10
            if min(v)<1e-10:break
        else:raise RuntimeError("fixture cap reached")
        self.ranks[i]=r
        p=np.r_[np.linalg.solve(G[:-1,:-1],-G[:-1,-1]),1.]
        check(G@p,0)
        if abs(p.sum())<1e-8:
            f,rem=np.polynomial.polynomial.polydiv(p,[-1.,1.])
            check(rem,0)
            f=f/f.sum()
        else:f=np.zeros(1)
        self.filters[i]=f
        return f
    def diagonal(self,i):
        return sum(x*(1 if t==0 else self.loop((i,),(t,)))
                   for t,x in enumerate(self.learn(i)))
    def cycle(self,path):
        if len(path)==1:return 1-self.diagonal(path[0])
        # Off the diagonal, the complementary projector is minus the
        # zero-mode one. The zero lag cannot join distinct contact labels.
        terms=[tuple(enumerate(self.learn(i)))[1:] for i in path]
        return sum(prod(-a for _,a in combo)*self.loop(path,tuple(t for t,_ in combo))
                   for combo in product(*terms))
    def determinant(self,S):
        value=0.
        for p in permutations(S):
            jump=dict(zip(S,p))
            term=1.
            while jump:
                path=[]
                j=next(iter(jump))
                while j in jump:
                    path.append(j); j=jump.pop(j)
                term*=(-1)**(len(path)-1)*self.cycle(tuple(path))
            value+=term
        return value
    def ratio(self,a,b):
        # a and b map changed site and edge labels to positive multipliers.
        kinetic=prod(a.values())*(1+sum((1/v-1)*self.diagonal(i) for i,v in a.items()))
        spatial=sum(prod(b[j]-1 for j in S)*self.determinant(S)
                    for k in range(len(b)+1) for S in combinations(b,k))
        return kinetic*spatial

def trees(n,edges,edited):
    count=0
    for S in combinations(range(len(edges)),n-1):
        reached={0}
        for _ in range(n):
            for j in S:
                a,b=edges[j]
                if a in reached or b in reached:reached.update([a,b])
        if len(reached)==n:count+=2**len(set(S)&set(edited))
    return count

def raw_table(U,labels,t):
    # Direct comparison of all physical sign-reflection paths at depth t.
    gates=[U]
    for i in labels:
        X=U.copy()
        X[:,i]*=-1
        gates.append(X)
    words=[np.eye(len(U))]
    for _ in range(t):words=[A@X for X in words for A in gates]
    Z=np.column_stack([X.ravel() for X in words])
    return adj(Z)@Z

def tetra():
    edges=list(combinations(range(4),2))
    star=(0,1,2); triangle=(0,1,3)
    cases=(star,triangle)
    labels=[tuple(4+i for i in S) for S in cases]
    U,Q=lab(4,edges,np.ones(4),np.ones(6),pi/6,.731)
    assert trees(4,edges,())==16
    for I in combinations(range(3),2):
        T=[raw_table(U,[s[i] for i in I],4) for s in labels]
        check(T[0],T[1])
    for t in (1,2):
        T=[raw_table(U,s,t) for s in labels]
        check(T[0],T[1])
    print("Tetrahedron. Pair-only tables matched at depth 4 and all labels matched at depths 1 and 2.")
    for name,S,s,numerator,count in zip(('star','triangle'),cases,labels,(303,297),(50,49)):
        table=raw_table(U,s,3)
        # Base-4 column order. Identity is 000, use each label once in 123.
        contrast=table[0,27]
        check(contrast,numerator/64.)
        ask=oracle(U)
        r=Reader(ask)
        ratio=r.ratio({},dict.fromkeys(s,2))
        check(ratio,count/16)
        assert trees(4,edges,S)==count
        assert set(r.ranks.values())=={3}
        # Independent exact inverse on the chosen incidence rows.
        B=incidence(4,edges)[list(S)]
        M=(B@B.T).astype(int)
        C=F(int(prod(M[j,(j+1)%3] for j in range(3))),64)
        assert F(4)+F(11,16)+3*C==F(numerator,64)
        assert F(3,2)**3-3*F(3,2)*F(1,4)**2+2*C==F(count,16)
        print(name,"trace",F(numerator,64),"touching all three, trees",count,"ratio",F(count,16))

def trial(n,edges,rates,weights,dt,a,b):
    U,Q=lab(n,edges,rates,weights,dt,1.219)
    assert dt*np.linalg.norm(Q,2)<pi/2
    r=Reader(oracle(U))
    inferred=r.ratio(a,{n+j:x for j,x in b.items()})
    for i in a:check(r.diagonal(i),1/rates[i]/sum(1/rates))
    T=Q@np.linalg.pinv(Q)
    for e in b:check(1-r.diagonal(e+n),T[e,e])
    new_rates=rates.copy()
    new_weights=weights.copy()
    for i,v in a.items():new_rates[i]*=v
    for j,x in b.items():new_weights[j]*=x
    _,R=lab(n,edges,new_rates,new_weights,dt)
    def measure(X):return np.prod(np.linalg.eigvalsh(X.T@X)[1:])
    check(inferred,measure(R)/measure(Q))
    return inferred

def controls():
    edges=[(i,j) for i,j in combinations(range(6),2) if i//2!=j//2]
    star={j:1.5 for j,v in enumerate(edges) if 0 in v}
    s=trial(6,edges,np.ones(6),np.ones(12),.42,{0:2.},star)
    k=trial(6,edges,np.ones(6),np.ones(12),.42,{0:2.},{})
    check(k,11/6)
    check(s,3861/1024)
    print("Octahedron. One site doubles. Kinetic only 11/6, incident bonds averaged 3861/1024.")
    edges=[(0,1),(1,2),(2,0)]
    for rates in ([1.,2.,1.5],[1.,1.,1.],[1.,1.1,.9]):
        trial(3,edges,np.array(rates),np.array([.6,1.6,.9]),.49,{0:.7,2:1.3},{0:.6,1:1.4,2:1.8})
    print("Three nonuniform triangular fixtures. Local predictions match full spectral ratios.")
    for rates in ([1.,3.],[2.,2.]):
        U,Q=lab(2,[(0,1)],np.array(rates),[pi*pi],1.)
        check(U,np.eye(3))
    print("Aliasing. Two rate ratios give identical ticks at period 1.")

def rings():
    tested=0
    for n in range(4,21):
        base=np.eye(n)-np.roll(np.eye(n),1,axis=1)
        check(base@np.linalg.pinv(base),np.eye(n)-1/n)
        for q in (F(1,3),F(5,3),F(2)):
            b=(1+q)/2
            x=(1/q-1)/n
            y=2*(1/b-1)/n
            exact=(1+2*x)/(1+x)**2*(1+2*y)/(1+y)**2
            assert 0<exact<1
            def ratio(sites):
                rates=np.ones(n)
                rates[list(sites)]=float(q)
                w=(rates+np.roll(rates,-1))/2
                Q=np.sqrt(w)[:,None]*base*np.sqrt(rates)[None,:]
                return np.prod(np.linalg.eigvalsh(Q.T@Q)[1:])/(n*n)
            single=ratio([0])
            for j in range(2,n-1):
                check(ratio([0,j])/single**2,float(exact))
                tested+=1
            if n==8 and q==2:print("Eight-cycle, doubling two nonadjacent sites. Connected ratio at all distances",exact)
    print(tested,"nonadjacent clock pairs tested across 17 ring sizes and three changes.")

if __name__=='__main__':
    tetra()
    controls()
    rings()
    print("Synthetic unitary checks. Absolute tolerance 1e-8. Counts and quoted fractions exact.")
