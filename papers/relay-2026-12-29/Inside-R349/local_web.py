"""R349. Infer a local zero-mode block from one yes/no return detector.
Run python -B local_web.py with Python 3.11 and NumPy. No file/network access.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key]="1"
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb, pi
import numpy as np
if not __debug__:raise RuntimeError("Assertions required.")
EPS=1e-8

def check(a,b,tol=EPS):
    err=np.max(np.abs(np.asarray(a)-np.asarray(b)))
    assert err<tol,err

def lab(n,edges,weights,h,marked):
    B=np.zeros((len(edges),n))
    for j,(a,b) in enumerate(edges):
        B[j,a],B[j,b]=1.,-1.
    Q=np.sqrt(weights)[:,None]*B
    assert h*np.linalg.norm(Q,2)<pi/2
    H=np.zeros((len(B)+n,)*2)
    H[n:,:n]=Q
    H[:n,n:]=Q.T
    v,V=np.linalg.eigh(H)
    U=(V*np.exp(1j*(.731-h*v)))@V.T
    @lru_cache(None)
    def power(t):
        return np.linalg.matrix_power(U,t)
    e=n+marked[0]
    @lru_cache(None)
    def ask(*w):
        # Chronological programs (wait,) or (wait, label, wait, ...).
        # Only probability is returned. The preparation and detector are fixed.
        assert len(w) in (1,3,5) and all(t>0 for t in w[::2])
        x=power(w[0])[:,e].copy()
        for j,t in zip(w[1::2],w[2::2]):
            assert 0<j<len(marked)
            x[n+marked[j]]*=-1
            x=power(t)@x
        return float(abs(x[e])**2)
    return ask,Q

def relation(moment):
    """First singular Toeplitz matrix. A fixture guard limits accidental loops."""
    a=[1.]
    for r in range(1,48):
        a.append(moment(r))
        G=np.array([[a[abs(i-j)] for i in range(r+1)] for j in range(r+1)])
        if np.linalg.eigvalsh(G)[0]<1e-9:
            p=np.r_[np.linalg.solve(G[:-1,:-1],-G[:-1,-1]),1.]
            check(G@p,0)
            return p,np.array(a[:-1])
    raise RuntimeError("Fixture guard reached")

def bare_spectrum(ask):
    p,m=relation(ask)
    omega=np.sort(np.angle(np.roots(p[::-1])))
    K=len(omega)
    coeff=np.linalg.solve(np.exp(1j*np.outer(np.arange(K),omega)),m)
    check(coeff.imag,0)
    residue=coeff.real.copy()
    assert min(residue)>EPS
    # Positive atomic convolution square on the line. Peel off lowest sums.
    def subtract(x,w):
        j=np.argmin(abs(omega-x))
        check(omega[j],x)
        residue[j]-=w
    T=[]
    W=[]
    while max(residue)>EPS:
        j=np.flatnonzero(residue>EPS)[0]
        x=omega[j]/2 if not T else omega[j]-T[0]
        w=np.sqrt(residue[j]) if not T else residue[j]/(2*W[0])
        for y,u in zip(T,W):
            subtract(x+y,2*w*u)
        subtract(2*x,w*w)
        T.append(x)
        W.append(w)
        assert len(T)<=K and min(residue)>-EPS
    check(sum(W),1)
    check(residue,0)
    assert max(abs(np.array(T)))<pi/2
    # Fit all sum locations and exploit the exact even symmetry of this block.
    k=len(T)
    pairs=[(i,j) for i in range(k) for j in range(i,k)]
    matrix=[np.eye(k)[i]+np.eye(k)[j] for i,j in pairs]
    sums=[omega[np.argmin(abs(omega-(T[i]+T[j])))] for i,j in pairs]
    fit=np.linalg.lstsq(matrix,sums,rcond=None)[0]
    T=(fit-fit[::-1])/2
    design=np.exp(1j*np.outer(np.arange(K),T))
    W=np.linalg.lstsq(design,np.sign((design@W).real)*np.sqrt(m),rcond=None)[0].real
    return T,W,K

class Local:
    def __init__(self,ask):
        self.ask=ask
        self.T,self.W,self.K=bare_spectrum(ask)
        self.grid=range(1,self.K+1)
        self.coeff={}
    def basis(self,t):
        return np.exp(1j*t*self.T)
    def mu(self,t):
        return float((self.W@self.basis(t)).real)
    def v(self,j,t):
        return float((self.coeff[j]@self.basis(t)).real)
    def learn(self,j):
        k=len(self.T)
        E=np.array([self.basis(a) for a in self.grid])
        for c in self.grid:
            if abs(self.mu(c))<EPS:continue
            P=np.array([self.ask(a,j,c) for a in self.grid])
            # The first k signs specify a candidate. The remaining squares
            # and the known value at zero disambiguate the whole function.
            roots=[]
            for signs in product((1.,-1.),repeat=k):
                x=np.linalg.solve(E[:k],np.sqrt(P[:k])*signs)
                if abs(x.sum()-self.mu(c))>EPS:continue
                if np.max(abs((E@x)**2-P))<EPS:roots.append(x)
            assert roots
            for x in roots:check(x,roots[0])
            signed=np.sign((E@roots[0]).real)*np.sqrt(P)
            refined=np.linalg.lstsq(E,signed,rcond=None)[0]
            d=(self.W*self.basis(c)-refined)/2
            s=d@self.basis(c)
            check(s.imag,0)
            assert s.real>-EPS
            if s.real>EPS:
                self.coeff[j]=d/np.sqrt(s.real)
                return True
        return False
    @lru_cache(None)
    def transfer(self,f,g,b):
        if not b:return float(f==g)
        if not f and not g:return self.mu(b)
        if not f or not g:return self.v(f or g,b)
        A=[]
        rhs=[]
        for a,c in product(self.grid,repeat=2):
            u=self.v(f,a)
            v=self.v(g,c)
            d=self.mu(a+b+c)-2*u*self.v(f,b+c)-2*v*self.v(g,a+b)
            A.append([8*u*v*d,16*(u*v)**2])
            rhs.append(self.ask(a,f,b,g,c)-d*d)
        ans,_,rank,_=np.linalg.lstsq(A,rhs,rcond=None)
        assert rank==2
        check(ans[0]**2,ans[1])
        check(np.array(A)@ans,rhs)
        return float(ans[0])
    def projection(self,n):
        Z=np.zeros((n,n))
        for f in range(n):
            if f:assert self.learn(f)
        for f in range(n):
            p,_=relation(lambda t:self.transfer(f,f,t))
            if abs(sum(p))>EPS:continue
            q,rem=np.polynomial.polynomial.polydiv(p,[-1.,1.])
            check(rem,0)
            for g in range(n):
                Z[f,g]=sum(y*self.transfer(f,g,t) for t,y in enumerate(q))/sum(q)
        check(Z,Z.T)
        return np.eye(n)-Z

def check_inverse(ask,Q,marked,multipliers):
    m=len(marked)
    s=Local(ask)
    P=s.projection(m)
    actual=(Q@np.linalg.pinv(Q))[np.ix_(marked,marked)]
    check(abs(P),abs(actual))
    # All principal minors in the model, independently of the orientation.
    for r in range(1,m+1):
        for J in combinations(range(m),r):
            check(np.linalg.det(P[np.ix_(J,J)]),np.linalg.det(actual[np.ix_(J,J)]))
    pred=np.linalg.det(np.eye(m)+(np.array(multipliers)-1)[:,None]*P)
    Q1=Q.copy()
    Q1[list(marked)]*=np.sqrt(multipliers)[:,None]
    def trees(X):return np.linalg.det(X[:,1:].T@X[:,1:])
    check(pred,trees(Q1)/trees(Q))
    return len(s.T),s.K,pred

def exact(lags,sign):
    a,b,c=lags
    def d(t):return F((0,1,3,4,3,1)[t%6],2)
    fixed=1-d(a+b+c)/2-(d(a)*d(b+c)+d(c)*d(a+b))/8
    return (fixed-sign*d(a)*d(b)*d(c)/16)**2

def tetrahedron():
    edges=list(combinations(range(4),2))
    programs=list(product(range(1,7),repeat=3))
    gap=lambda t:abs(exact(t,1)-exact(t,-1))
    opt=max(map(gap,programs))
    assert opt==gap((2,3,2))==F(81,128)
    for name,marks,sign,count in (("Star",(0,1,2),1,50),("Triangle",(0,1,3),-1,49)):
        ask,Q=lab(4,edges,np.ones(6),pi/6,marks)
        for t in programs:
            a,b,c=t
            check(ask(a,1,b,2,c),float(exact(t,sign)))
        k,K,pred=check_inverse(ask,Q,marks,(2,2,2))
        check(pred,count/16)
        p=exact((2,3,2),sign)
        y=F(9 if sign==1 else 27,32)
        assert y*y==p and F(101,32)-y/9==F(count,16)
        print(name,"k, K =",k,K,"P111 =",exact((1,1,1),sign),
              "P223 =",exact((2,2,3),sign),"P232 =",p,"tree ratio =",F(count,16))
    print("Maximum two-flip gap",opt,"over 216 lag triples per marking.")
    # Under the two specified hypotheses only. Independent, ideal trials.
    def tail(p,r):
        return sum(comb(16,j)*p**j*(1-p)**(16-j) for j in r)
    es=tail(F(81,1024),range(6,17))
    et=tail(F(729,1024),range(6))
    print("16 trials, 6 or more returns choose triangle. Error given star %.7f, given triangle %.7f."%
          (float(es),float(et)))
    # Opposite bonds in K4 have no unforced transfer.
    a,Q=lab(4,edges,np.ones(6),pi/6,(0,5))
    b,R=lab(4,edges,np.array([1.]*5+[2.]),pi/6,(0,5))
    assert not Local(a).learn(1) and not Local(b).learn(1)
    for u,v,w in programs:check(a(u,1,v,1,w),b(u,1,v,1,w))
    for X,y in ((Q,1),(R,2)):
        check(1+(X@np.linalg.pinv(X))[-1,-1],(1+2*y)/(1+y))
    print("Opposite K4 bond invisible. Doubling gives 3/2 or 5/3 despite identical local records.")
    # The altered opposite bond changes a frequency that is absent at e
    # and still appears at an accessible adjacent bond.
    a,Q=lab(4,edges,np.array([1.]*5+[2.]),pi/6,(0,1,2))
    k,K,pred=check_inverse(a,Q,(0,1,2),(2.,2.,2.))
    print("K4 with hidden frequency k, K =",k,K,"tree ratio = %.8f"%pred)

def other():
    ask,Q=lab(3,[(0,1),(1,2),(0,2)],np.array([1.,1.,5.5]),2*pi/(9*np.sqrt(3)),(0,1,2))
    k,K,pred=check_inverse(ask,Q,(0,1,2),(2,.5,1.5))
    ratio=(1+F(11,2)*F(3,2)*F(5,2))/12
    check(pred,float(ratio))
    print("Nonuniform triangle k, K =",k,K,"tree ratio =",F(173,96))
    assert F(173,96)==ratio
    # A four-contact example with a different coupling at every marked bond.
    edges=list(combinations(range(5),2))
    ask,Q=lab(5,edges,np.ones(10),pi/(3*np.sqrt(5)),(0,1,2,3))
    k,K,pred=check_inverse(ask,Q,(0,1,2,3),(1.25,.5,2.,3.))
    print("Four marked K5 bonds k, K =",k,K,"tree ratio = %.8f"%pred)

if __name__=="__main__":
    tetrahedron()
    other()
    print("Synthetic probability inversion and determinant comparisons. Absolute tolerance 1e-8.")
