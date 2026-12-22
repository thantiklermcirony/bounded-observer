"""Exact finite normal tests for an algebraic gravity law. See Eight.md."""
from itertools import combinations, combinations_with_replacement as comb
import numpy as np
ns=[[6,-3,4,-3],[6,2,5,0],[6,4,-2,2],[6,0,5,3],[6,2,-4,-2],[6,-4,0,3],[6,-4,0,-4],[6,3,-2,-4],[6,2,3,4],[6,-1,-3,-4]]
edges=list(combinations(range(4),2))
dual=list(comb(range(4),2))
curves=[(i,j) for i,j in comb(range(6),2) if (i,j)!=(0,5)]
def point(p,q):
    w=[p[i]*q[j]-p[j]*q[i] for i,j in edges]
    return [w[i]*w[j] for i,j in curves]
def rank(rows,prime=1009):
    a=np.asarray(rows,dtype=np.int64)%prime
    k=0
    for col in range(a.shape[1]):
        idx=np.flatnonzero(a[k:,col])
        if idx.size==0:continue
        j=k+idx[0]
        a[[k,j]]=a[[j,k]]
        a[k]=(a[k]*pow(int(a[k,col]),-1,prime))%prime
        a[k+1:] = (a[k+1:] - a[k+1:,col,None]*a[k])%prime
        k+=1
        if k==len(a):break
    return k
vlist=[[0]+[int(k==i)+int(k==j) for k in range(3)] for i,j in comb(range(3),2)]
def lines(p):
    for q in vlist:
        x=point(p,q)
        for i in range(4):
            yield [b*(p[k] if i==j else p[j] if i==k else 0) for j,k in dual for b in x]

def kernel(rows,prime=1009):
    a=np.asarray(rows,dtype=np.int64)%prime
    piv=[]
    for col in range(a.shape[1]):
        k=len(piv)
        idx=np.flatnonzero(a[k:,col])
        if idx.size==0:continue
        j=k+idx[0]
        a[[k,j]]=a[[j,k]]
        a[k]=(a[k]*pow(int(a[k,col]),-1,prime))%prime
        sub=np.flatnonzero(a[:,col])
        sub=sub[sub!=k]
        a[sub,col:]=(a[sub,col:]-a[sub,col,None]*a[k,col:])%prime
        piv.append(col)
    free=[c for c in range(a.shape[1]) if c not in piv]
    n=np.zeros((len(free),a.shape[1]),dtype=np.int64)
    n[:,free]=np.eye(len(free),dtype=np.int64)
    n[:,piv]=(-a[:len(piv),free].T)%prime
    return n
def prolong(n):
    p=kernel([l for x in ns[:n] for l in lines(x)])
    d=len(p)
    a=np.zeros((190*10,20*d),dtype=np.int64)
    p=p.reshape((d,10,20))
    for j,(k,l) in enumerate(combinations(range(20),2)):
        a[j*10:j*10+10,k*d:(k+1)*d]=p[:,:,l].T
        a[j*10:j*10+10,l*d:(l+1)*d]=-p[:,:,k].T
    return d,len(kernel(a))

def audit():
    assert all(n[0]**2>sum(j*j for j in n[1:]) for n in ns)
    assert len(curves)==20 and len(dual)==10
    print("n   normal-flux rank (mod 1009)   free coefficients")
    for n in (4,7,8,9,10):
        a=[l for p in ns[:n] for l in lines(p)]
        m=rank(a)
        assert m=={4:90,7:147,8:164,9:180,10:190}[n]
        print(n,m,200-m)
    d,h=prolong(8)
    assert (d,h)==(36,0)
    print("Reduced symmetric Hessian system:",1900,"by",20*d,"nullity",h)
    assert all(rank(A)==4 for A in combinations(ns[:9],4))
    assert all(rank([point(p,q) for p,q in combinations(s,2)])==20
               for s in combinations(ns[:9],7))
    print("All 126 quadruples independent and 36 seven-normal sets span curvature.")
    # A concrete obstruction with seven or fewer normal directions.
    E=np.array([point(p,q) for p in ns[:4] for q in vlist])
    assert rank(E)==18
    print("First four normals span only",rank(E),"curvature directions.")
    # A separate spanning check used by the finite rectangle proof.
    assert rank([point(p,q) for p,q in combinations(ns[:7],2)])==20

if __name__=='__main__':
    audit()
