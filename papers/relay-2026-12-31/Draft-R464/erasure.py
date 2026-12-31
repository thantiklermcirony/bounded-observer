"""R464. Exact small integer ranks and finite checks on calibrated traceless matrices."""
from itertools import combinations,product
from fractions import Fraction
from math import comb
import numpy as np
from finite import S, PARITY, symbol, examples, K

def rank(rows):
    a=[list(map(Fraction,r)) for r in rows]
    i=0
    for j in range(len(a[0])):
        k=next((t for t in range(i,len(a)) if a[t][j]),None)
        if k is None: continue
        a[i],a[k]=a[k],a[i]
        x=a[i][j]
        a[i]=[t/x for t in a[i]]
        for k in range(i+1,len(a)):
            if a[k][j]:
                a[k]=[x-a[k][j]*y for x,y in zip(a[k],a[i])]
        i+=1
        if i==len(a):break
    return i

def dimension(m):
    labels=range(m)
    sets=[s for s in product((0,1),repeat=m) if any(s)]
    H=[[s[i] for s in sets] for i in labels]
    H.extend([s[i]*s[j] for s in sets] for i,j in combinations(labels,2))
    pairs=[]
    for i,j in combinations(labels,2):
        for v in ((1,0),(0,1),(1,1)):
            pairs.append([int((s[i],s[j])==v) for s in sets])
    assert rank(H)==m+comb(m,2)
    if m>=2:
        assert rank(pairs+H)==rank(pairs)==len(H)
    print("labels",m,"steps",len(sets),"common form leaves",len(sets)-len(H))

def centered(M):
    return M-np.trace(M)*np.eye(len(M))/len(M)

def close(x,y):
    assert np.max(abs(x-y))<3.e-11

labels=[''.join(str(i+1) for i,v in enumerate(s) if v) for s in S]
tree=[('1','12'),('2','23'),('3','13'),('12','123'),('13','123'),('23','123')]

def columns(A):
    return np.array([centered(A[labels.index(x)]+A[labels.index(y)]) for x,y in tree])

def identity(A):
    v=columns(A)
    h=np.pi*np.ones(3)/2
    corner=centered(symbol(A,2*h))
    half=centered(symbol(A,h))
    res=corner+4*half
    close(res,12*v[:3].sum(axis=0)+4*v[3:].sum(axis=0))
    assert np.linalg.norm(res)<=48*max(map(np.linalg.norm,v))+1.e-11
    return np.linalg.norm(res), np.linalg.norm(half)

def run():
    for m in range(1,8):
        dimension(m)
    edges=[(x,y) for x in labels for y in labels if set(x)<set(y) and len(y)==len(x)+1]
    rows=[[int(z in edge) for z in labels] for edge in edges]
    spanning=0
    for choose in combinations(range(9),6):
        parts={x:{x} for x in labels}
        for i in choose:
            x,y=edges[i]
            join=parts[x]|parts[y]
            for u in join: parts[u]=join
        c=len(set(map(frozenset,parts.values())))
        assert rank([rows[i] for i in choose])==7-c
        spanning+=int(c==1)
    print("passing six-comparison designs",spanning,"of",comb(9,6))
    assert rank([rows[edges.index(e)] for e in tree])==6
    rng=np.random.default_rng(464)
    tested=0
    for d in range(2,8):
        for _ in range(60):
            z=rng.normal(size=(7,d,d))
            A=z@z.transpose(0,2,1)
            identity(A)
            H=centered(A[0])
            k=rng.uniform(-np.pi,np.pi,3)
            B=PARITY[:,None,None]*H+np.eye(d)*(1+np.linalg.norm(H))
            close(centered(symbol(B,k)),2*np.prod(1-np.exp(1j*k)).real*H)
            close(columns(B),0.)
            tested+=1
    print("random matrices and product identities",tested)
    H=np.diag([1.,-1.])/np.sqrt(2)
    A=np.array([2*np.eye(2)+(len(v)==2)*H for v in labels])
    close(identity(A)[0],48.)
    print("achieved residual with unit column tolerance %.6f"%identity(A)[0])
    for name,A in examples().items():
        res,half=identity(A)
        print(name,"residual / half-corner norm %.7f %.7f"%(res,half))
    # One unmodelled second neighbour on a side divisible by four and >= 8.
    W=np.diag([.015,.005])
    delta=lambda k:2*(1-np.cos(2*k[0]))*centered(W)
    miss=np.linalg.norm(delta(K[-1]*2)+4*delta(K[-1]))
    close(miss,16*np.linalg.norm(centered(W)))
    print("outside-family extra link, missed residual %.7f"%miss)

if __name__=="__main__":
    run()
