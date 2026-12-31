"""Independent finite checks for the phase-source support arguments. No experimental data."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import pi, sqrt
import numpy as np

def check(x,y):
    np.testing.assert_allclose(x,y,rtol=0,atol=3e-11)

def bins(d,k):
    ans=[1]
    for _ in range(k):
        nxt=[0]*(len(ans)+d-1)
        for i,x in enumerate(ans):
            for j in range(d):
                nxt[i+j]+=x
        ans=nxt
    return ans

for d in range(2,81):
    a=d//2
    b=d-a
    M=a*a+a*b+b*b
    assert M==max(bins(d,3))==(3*d*d+3)//4
    # (x,y) in lattice iff inverse numerator vanishes modulo M.
    for x,y in product(range(1-d,d),repeat=2):
        if abs(x+y)<d:
            assert ((b*x-a*y)%M==0 and (a*x+d*y)%M==0)==(x==y==0)
    if d<=12:
        # Generate the dual group from the rows of the adjugate.
        dual={((b*i+a*j)%M,(-a*i+d*j)%M) for i,j in product(range(M),repeat=2)}
        assert len(dual)==M
        w=np.array(sorted(dual))
        pts=np.array([(x,y) for x,y in product(range(d),repeat=2)
                      if 0<=(3*(d-1))//2-x-y<d])
        U=np.exp(2j*pi*(w@pts.T)/M)/sqrt(M)
        check(U.conj().T@U,np.eye(M))
print("79 exact triple lattices and 11 square complex character matrices checked.")

for d,weights,N in [(3,(0,1,3,8),19),(4,(0,1,4,14),46),(5,(0,1,5,56),89)]:
    keys={(sum(x),sum(t*v for t,v in zip(x,weights))%N) for x in product(range(d),repeat=4)}
    assert len(keys)==d**4
    print("Four records. Levels",d,"lower",max(bins(d,4)),"constructed",N)

# Pair and triple spectra of four qutrits with the optimal nine labels.
d=3
z=np.array(list(product(range(d),repeat=4)))
powers=np.array([[0,i,j,i+j] for i,j in product(range(d),repeat=2)])
records=np.exp(2j*pi*(powers@z.T)/d)/9
rho=records.T@records.conj()/9
total=z.sum(axis=1)
visible=rho*(total[:,None]==total)
for axis in range(4):
    marginal=np.trace(visible.reshape([d]*8),axis1=axis,axis2=axis+4).reshape(27,27)
    check(marginal,np.eye(27)/27)
keys=Counter((x.sum(),(x[1]+x[3])%d,(x[2]+x[3])%d) for x in z)
assert Counter(keys.values())=={1:30,2:18,3:5}
eig=np.linalg.eigvalsh(visible)
check(eig,np.sort(np.array([0]*(81-len(keys))+list(keys.values())))/81)
check(np.maximum(eig-1/81,0).sum(),28/81)
print("Every visible triple is fully dephased. Four-record optimal probability difference 28/81.")

# The weighted Gram argument on mixtures of three different parallelograms.
for a in range(9):
    for b in range(9-a):
        c=8-a-b
        launches=np.vstack([powers,powers[:,[0,1,3,2]],powers[:,[0,3,2,1]]])
        probs=np.repeat(np.array([a,b,c])/72,9)
        U=np.exp(2j*pi*launches/3)
        cols=[np.ones(len(U),complex)]
        W=1.
        for i,j,k,l in [(0,1,2,3),(0,2,1,3),(0,3,1,2)]:
            f=U[:,i]*U[:,j].conj()
            g=U[:,k]*U[:,l].conj()
            x,y=abs(probs@(f*g)),abs(probs@(f*g.conj()))
            assert x+y<=1+1e-12
            w=1/(1+x*x+y*y)
            W+=4*w
            cols.extend([sqrt(w)*t for t in (f,f.conj(),g,g.conj())])
        mat=np.column_stack(cols)*np.sqrt(probs[:,None])
        gram=mat.conj().T@mat
        check(np.trace(gram),W)
        check(np.trace(gram@gram),W)
        assert W>=9-1e-12
        check((mat@mat.conj().T).diagonal(),W*probs)
for i in range(101):
    y=F(i,200)
    D=1-y+y*y
    T=1+2*y*y
    assert D+T-2*D*T==y*(1-2*y)*(1-y+2*y*y)>=0
print("45 source mixtures reproduce the weighted Gram identity. 101 rational envelope checks.")

# k+1 records. All k-coordinate marginals uniform with a surviving invariant mode.
cases=0
for d in range(3,8):
    for k in range(2,6):
        inp=np.array(list(product(range(d),repeat=k)))
        if k%2:
            n=np.array([1,-1]*((k+1)//2))
            out=inp@n[:-1]%d
        else:
            n=np.array([1,-1]*((k-2)//2)+[1,1,-2])
            # Swap phases 0 and 1 in the final coordinate.
            t=inp@n[:-1]%d
            out=np.where(t==0,1,np.where(t==1,0,t))
        Y=np.column_stack((inp,out))
        assert sum(n)==0 and max(abs(n))<d
        for omit in range(k+1):
            assert len(set(map(tuple,np.delete(Y,omit,axis=1))))==d**k
        coeff=np.mean(np.exp(2j*pi*(Y@n)/d))
        assert abs(coeff)>1e-9
        cases+=1
print(cases,"all-subsets designs with a visible higher-order correlation checked.")
