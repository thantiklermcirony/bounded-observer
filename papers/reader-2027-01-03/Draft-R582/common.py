"""Exact rational word-table reconstruction and a numerical test on two qubits."""
from fractions import Fraction as F
import numpy as np
from math import pi,cos,sin
from itertools import product

E=np.eye(2,dtype=int).astype(object)*F(1)
I=np.kron(E,E)
J=I[[0,2,1,3]]
project={s:(I+s*J)*F(1,2) for s in [1,-1]}
def letters(bent=False):
    # Frequencies in half-units to keep the entire reduction integral.
    data=[]
    for lab,x,y in product(range(2),repeat=3):
        gen=np.outer(E[x],E[y])
        op=np.kron(E,gen) if lab else np.kron(gen,E)
        terms={}
        for a,b in product([1,-1],repeat=2):
            f=a-b if lab else 2*(a-b+(y-x if bent else 0))
            terms[f]=terms.get(f,0)+project[a]@op@project[b]
        assert np.array_equal(sum(terms.values()),op)
        for f,G in terms.items():
            if np.any(G):
                data.append((G,np.array([0,f] if lab else [f,0],dtype=int)))
    return data

def inverse(A):
    n=len(A)
    B=np.hstack((A,np.eye(n,dtype=int)*F(1)))
    for i in range(n):
        j=next(j for j in range(i,n) if B[j,i])
        B[[i,j]]=B[[j,i]]
        B[i]=B[i]*F(1,B[i,i])
        for j in range(n):
            if j!=i:B[j]=B[j]-B[j,i]*B[i]
    assert np.array_equal(B[:,:n],np.eye(n,dtype=int))
    return B[:,n:]

def table(bent):
    data=letters(bent)
    # A faithful nontracial weight. No stationarity assumption is used in the solution.
    rho=np.diag([F(i,10) for i in range(1,5)])
    def gram(A,B):return np.trace(rho@A.T@B)
    span=[]; piv=[]; basis=[]; labels=[]; sizes=[]
    def add(B,l,s):
        r=B.reshape(-1).copy()
        for p,u in zip(piv,span):r-=r[p]*u
        if not np.any(r):return
        p=next(k for k,c in enumerate(r) if c)
        span.append(r*F(1,r[p]));piv.append(p)
        basis.append(B);labels.append(l);sizes.append(s)
    add(I,np.array([0,0]),0)
    for B,l,s in zip(basis,labels,sizes):
        for G,f in data:add(G@B,l+f,s+1)
        if len(basis)==16:break
    assert len(basis)==16
    inv=inverse(np.array([[gram(x,y) for y in basis] for x in basis]))
    def coords(x):return inv@np.array([gram(y,x) for y in basis])
    rows=set()
    for G,f in data:
        for j,B in enumerate(basis):
            vec=coords(G@B)
            assert np.array_equal(sum(z*b for z,b in zip(vec,basis)),G@B)
            for k,z in enumerate(vec):
                if z and np.any(q:=labels[k]-labels[j]-f):rows.add(tuple(map(int,q)))
    rank=1+int(any(x*v!=y*u for (x,y),(u,v) in product(rows,repeat=2)))
    print('bent',bent,'letters',len(data),'basis',len(basis),'max length',max(sizes),'rank',rank)
    print('nontrivial constraints',sorted(rows))
    if bent:
        assert rank==2
        return
    assert rank==1 and all(u+2*v==0 for u,v in rows)
    # D is the degree map. Compress it onto one column.
    def D(x):return sum(z*b*F(int(u+2*v),2) for z,b,(u,v) in zip(coords(x),basis,labels))
    K=np.column_stack([D(np.outer(e,I[0]))[:,0] for e in I])
    H=(K+K.T)*F(1,2)
    H=H-I*F(np.trace(H),4)
    assert np.array_equal(H,J-I*F(1,2))
    for G,(u,v) in data:
        assert np.array_equal(H@G-G@H,G*F(int(u+2*v),2))
    print('generator recovered exactly: SWAP - I/2, rates 1:2')
    print('weight has nonzero commutator with recovered motion:',np.any(H@rho-rho@H))

def controls():
    Jc=J.astype(complex)
    Ic=I.astype(complex)
    P=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    X,Z=P[1],P[-1]
    def pair(s,t,drift):
        U=Ic*cos(s)+1j*Jc*sin(s)
        V=Ic*cos(t/2)+1j*Jc*sin(t/2)
        z=np.diag(np.exp([.5j*s,-.5j*s])) if drift else P[0]
        A=U@np.kron(z@X@z.conj().T,P[0])@U.conj().T
        B=[V@np.kron(P[0],b)@V.conj().T for b in P]
        c=sum(np.linalg.norm(A@b-b@A)**2/4 for b in B)/8
        r=np.trace(A@B[1]).real/4
        return c,r
    for s,t in np.random.default_rng(582).uniform(-5,5,(768,2)):
        for drift in [0,1]:
            c,r=pair(s,t,drift)
            assert abs(c-(1-cos(s-t/2)**4))<1e-12
            assert abs(r-cos(drift*s)*sin(s-t/2)**2)<1e-12
    print('1536 noncommutation and signed comparisons passed')
    for drift in [0,1]:
        print('bent',drift,'same-lag (C, signed) at (0,pi),(pi,3pi):',
              [tuple(round(float(x),6) for x in pair(s,t,drift)) for s,t in [(0,pi),(pi,3*pi)]])
    # Closed edge walks on a labelled ring, with no diagonal harmonics.
    for n in range(3,16):
        # Enumerate displacement and multiplicity at length k.
        a={0:1}
        for k in range(1,n+1):
            a={i:a.get(i-1,0)+a.get(i+1,0) for i in range(-k,k+1,2)}
            nonzero=[j for j in a if j and j%n==0]
            assert nonzero==([] if k<n else [-n,n])
    print('cycle obstruction first seen at full length for 3..15 levels')
if __name__=='__main__':
    table(False);table(True);controls()
