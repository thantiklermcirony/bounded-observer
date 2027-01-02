"""Exact exterior relations and full five-mode checks."""
from itertools import combinations,product
from math import pi,comb
import numpy as np

def near(a,b):assert np.max(np.abs(a-b))<2.e-10
N=5
d=1<<N
I=np.eye(d,dtype=complex)
def ladder(i):
    C=np.zeros_like(I)
    for b in range(d):
        if (b>>i)&1:C[b^(1<<i),b]=(-1)**(b% (1<<i)).bit_count()
    return C
C=np.stack([ladder(i) for i in range(N)])
X=C+C.transpose(0,2,1)
Y=-1j*(C-C.transpose(0,2,1))
Z=np.diag([(-1.)**k.bit_count() for k in range(d)])
def mul(xs):
    M=I
    for x in xs:M=M@x
    return M
def row(t):
    return np.array([1]+[c for k in (1,2) for c in (2**.5*np.cos(t*k*2*pi/5),2**.5*np.sin(t*k*2*pi/5))])/np.sqrt(5)
def axis(t,arr):return np.tensordot(row(t),arr,axes=1)
def axes(t):
    a,b=axis(t,X),axis(t,Y)
    return [I,a,b,-1j*a@b]
def wedge(idx):
    M=np.zeros_like(I)
    for t in np.arange(9)*2*pi/9:
        M+=mul([np.cos(t)*X[j]+np.sin(t)*Y[j] for j in idx])/9
    return (1j)**(len(idx)//2)*M

def exact():
    # Exterior double contractions. Each linear relation sets one
    # coefficient to zero or equates two up to sign.
    count=[0]*(2*N+1)
    for size in range(2*N+1):
        vertices=set(combinations(range(2*N),size))
        graph={v:[] for v in vertices}
        zero=set()
        rows={}
        for v in vertices:
            for a,b in combinations(v,2):
                if (a%2)==(b%2):continue
                even,odd=(a,b) if a%2==0 else (b,a)
                h=v.index(even)
                w=list(v)
                w.pop(h)
                j=w.index(odd)
                w.pop(j)
                key=(tuple(sorted((even//2,odd//2))),tuple(w))
                rows.setdefault(key,[]).append((v,(-1)**(h+j)))
        for vals in rows.values():
            if len(vals)==1:zero.add(vals[0][0])
            else:
                assert len(vals)==2
                (a,x),(b,y)=vals
                graph[a].append((b,-x*y))
                graph[b].append((a,-x*y))
        while vertices:
            v=vertices.pop()
            signs={v:1}
            work=[v];ok=True
            while work:
                v=work.pop()
                if v in zero:ok=False
                for b,sg in graph[v]:
                    t=signs[v]*sg
                    if b in signs:
                        if signs[b]!=t:ok=False
                    else:
                        vertices.remove(b);signs[b]=t;work.append(b)
            if ok:count[size]+=1
    assert count==[(p+1)*comb(N,p) for p in range(11)]
    stat=[sum(sum(w)==0 for w in combinations(range(-2,3),p)) if p%2==0 else 0 for p in range(6)]
    assert sum(stat)==4
    print("Exact hidden dimensions by grade",count,"sum",sum(count))
    print("Stationary hidden dimensions",stat,"sum",sum(stat))

def main():
    exact()
    e0=1+4*pi/5
    A=np.eye(N,dtype=complex)*e0
    for k in [1,2]:
        A[2*k-1,2*k]=1j*2*pi*k/5
        A[2*k,2*k-1]=-1j*2*pi*k/5
    H=sum(A[i,j]*C[i].T@C[j] for i,j in product(range(N),repeat=2))
    near(np.linalg.eigvalsh(A),1+2*pi*np.arange(N)/5)
    D=[Z@wedge(idx) for idx in ([],[1,2],[3,4],[1,2,3,4])]
    for delta in D:
        near(delta,delta.conj().T);near(H@delta,delta@H)
        near(np.trace(delta),0);near(np.trace(H@delta),0)
        assert np.linalg.eigvalsh(I/d+delta*.01).min()>.02
    normals=[];checks=0
    dates=np.arange(6)*5/6
    for ts in combinations(dates,4):
        V=np.stack([row(t) for t in ts])
        u,s,w=np.linalg.svd(V,full_matrices=True)
        assert min(s)>.1
        normals.append(np.outer(w[-1],w[-1]).flatten())
        words=I[None,:,:]
        for t in ts:words=np.concatenate([q@words for q in axes(t)])
        vals=np.stack(D).reshape(4,-1)@words.transpose(0,2,1).reshape(256,-1).T
        near(vals,0);checks+=vals.size
    assert np.linalg.matrix_rank(normals)==15
    print("Schedules, normal projector rank, zero word contrasts",len(normals),15,checks)
    O=[Z,1j*Z@axis(0,X)@axis(1,X),1j*Z@axis(0,X)@axis(2,X),Z@mul([axis(k,X) for k in range(4)])]
    B=np.array([[np.trace(q@x)/d for x in D] for q in O])
    near(B.imag,0);assert np.linalg.matrix_rank(B)==4
    print("Four separating contrasts. Columns are the four stationary differences.")
    for r in B.real:print(" ".join(f"{v if abs(v)>1.e-12 else 0:.8f}" for v in r))
    for M,subst in zip(O,[(),(0,1),(0,2),(0,1,2,3)]):
        word=mul([axes(t)[2 if t in subst else 3] for t in range(4,-1,-1)])
        phase=np.trace(M@word)/d
        near(abs(phase),1);near(word,phase*M)
        print("substitute Y at",subst,"phase",int(round(phase.real)),int(round(phase.imag)))
    e,q=np.linalg.eigh(A)
    for t in np.arange(9)*.37:
        near(row(0)@(q*np.exp(-1j*t*e))@q.conj().T,row(t)*np.exp(-1j*t*e0))

if __name__=='__main__':main()
