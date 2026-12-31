"""Exact, three-level sources. Inspector uses only traces of signed tree outcomes.
The simulator uses integer-complex matrix numerators and rational weights."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from functools import lru_cache
import csv
from pathlib import Path


def plus(*args):
    return tuple(tuple(tuple(sum(c*v[i][j][k] for c,v in args)
                             for k in range(2)) for j in range(3)) for i in range(3))


def tr(x):
    return sum(x[i][i][0] for i in range(3))


def prod(x,y):
    rows=[]
    for row in x:
        line=[]
        for col in zip(*y):
            a=b=0
            for (u,v),(w,z) in zip(row,col):
                a+=u*w-v*z
                b+=u*z+v*w
            line.append((a,b))
        rows.append(line)
    return rows


def fork(x,y,s):
    return plus((2*tr(y)*(1-s),x),(2*tr(x)*(1-s),y),(2*s,prod(x,y)),(2*s,prod(y,x)))


def leaf(diag,edges):
    x=[[(d if i==j else 0,0) for j in range(3)] for i,d in enumerate(diag)]
    for i,j,u,v in edges:
        x[i][j]=(u,v)
        x[j][i]=(u,-v)
    return tuple(map(tuple,x))


A=leaf([1,2,3],[])
B=leaf([4]*3,[(0,1,1,0),(1,2,1,0),(2,0,0,1)])


def simulate(a=A,b=B):
    # Return a callable for measured means. A signed fork subtracts the two outputs. An unweighted fork sums them.
    @lru_cache(None)
    def run(w):
        if type(w)==str:
            x=a if w=="a" else b
            return x,tr(x)
        l,r,sign=w
        x,p=run(l)
        y,q=run(r)
        return fork(x,y,sign),4*p*q
    def mean(w):
        x,n=run(w)
        return Q(tr(x),n)
    return mean


def join(l,r,sign=True):
    return l,r,int(sign)


def notation(w):
    return w if type(w)==str else "("+notation(w[0])+notation(w[1])+")"


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def length(t):
    return 1 if type(t)==str else length(t[0])+length(t[1])


def find(mean):
    # No knowledge of the simulated matrices. Search by number of leaves.
    words=[]
    inv=[]
    offers=0
    def offer(w):
        nonlocal inv,offers
        offers+=1
        v=[mean(join(u,w)) for u in words]
        c=[dot(v,row) for row in inv]
        residual=mean(join(w,w))-dot(v,c)
        assert residual>=0
        if residual==0:
            return
        inv=[[z+x*y/residual for y,z in zip(c,row)]+[-x/residual] for x,row in zip(c,inv)]
        inv.append([-x/residual for x in c]+[1/residual])
        words.append(w)
    offer("a")
    offer("b")
    n=2
    while n<=2*max(map(length,words)):
        for x,y in combinations_with_replacement(words[:],2):
            if length(x)+length(y)==n:
                offer(join(x,y))
            if len(words)==9:
                return words,inv,offers
        n+=1
    return words,inv,offers




def basis_table(mean,words):
    # One setting grafts (i,j) against k. Averaging different products of its
    # reports supplies all six columns, including lower moments by marginalization.
    labels=list(map(notation,words))
    yield ['i','j','k','trace_i','trace_j','trace_k','pair_ij','signed','ignore_ij']
    for i,j in combinations_with_replacement(range(len(words)),2):
        for k in range(len(words)):
            x,y,z=words[i],words[j],words[k]
            yield [labels[i],labels[j],labels[k],mean(x),mean(y),mean(z),
                   mean(join(x,y)),mean(join(join(x,y),z)),mean(join(join(x,y,False),z))]


def inverse(G):
    n=len(G)
    rows=[list(row)+[Q(i==j) for j in range(n)] for i,row in enumerate(G)]
    for i in range(n):
        d=rows[i][i]
        assert d>0  # positive pivots of a symmetric matrix
        rows[i]=[v/d for v in rows[i]]
        for j in range(n):
            if j!=i:
                rows[j]=[a-rows[j][i]*b for a,b in zip(rows[j],rows[i])]
    return [row[n:] for row in rows]


def candidate(word):
    if word=='a' or word=='b':
        x=A if word=='a' else B
        return plus((Q(1,tr(x)),x))
    x,y=candidate(word[0]),candidate(word[1])
    return plus((Q(1,2),prod(x,y)),(Q(1,2),prod(y,x)))


def inspect_csv(path,words):
    labels=list(map(notation,words))
    n=len(words)
    I=range(n)
    with path.open(encoding="utf8",newline="") as stream:
        rows=list(csv.reader(stream))[1:]
    data={}
    t={}
    g={}
    for row in rows:
        i,j,k=[labels.index(a) for a in row[:3]]
        assert i<=j and (i,j,k) not in data
        v,w,z,p,c,d=map(Q,row[3:])
        for idx,b in [(i,v),(j,w),(k,z)]:
            assert t.setdefault(idx,b)==b
        assert g.setdefault((i,j),p)==p
        g[j,i]=p
        data[i,j,k]=data[j,i,k]=(c,d)
    assert len(data)==n**3 and len(t)==n and len(g)==n*n
    G=[[g[i,j] for j in I] for i in I]
    inv=inverse(G)
    # The only inputs to this calculation are the observed moments and labels.
    coords=lambda c:[dot(row,c) for row in inv]
    t=[t[i] for i in I]
    unit=coords(t)
    J={}
    for i,j in product(I,repeat=2):
        J[i,j]=coords([data[i,j,k][0] for k in I])
        assert dot(J[i,j],t)==g[i,j]
        for k in I:
            assert data[i,j,k][1]==(g[i,k]*t[j]+t[i]*g[j,k])/2
            assert data[i,j,k][0]==data[j,k,i][0]
    for i,j in product(I,repeat=2):
        assert sum(unit[k]*J[k,i][j] for k in I)==int(i==j)
    assert dot(t,unit)==3
    print("identity coordinates:",", ".join(map(str,unit)), " trace",dot(t,unit))
    print("trace of inverse Gram matrix:",sum(inv[i][i] for i in I))
    # Now verify one proposed chart, using matrix equalities on a full basis.
    # The candidate is a witness to the fit, not an assumption about the reader.
    M=[candidate(w) for w in words]
    assert list(map(tr,M))==t
    for i,j in product(I,repeat=2):
        assert tr(prod(M[i],M[j]))==g[i,j]
        assert plus(*zip(J[i,j],M))==candidate(join(words[i],words[j]))
    print("All 81 linearized product identities and all forgetful moments verified.")
    return G,inv


def highest_history(mean,word):
    # Enumerate *individual* branch histories for one largest setting by direct
    # recursion, rather than by using the signed expectation formula.
    @lru_cache(None)
    def recur(w):
        if type(w)==str:
            x = A if w=='a' else B
            return [(x,tr(x),1)]
        result=[]
        for x,p,i in recur(w[0]):
            for y,q,j in recur(w[1]):
                for s in (1,-1):
                    v=plus((tr(y),x),(tr(x),y),(s,prod(x,y)),(s,prod(y,x)))
                    result.append((v,4*p*q, i*j*(s if w[2] else 1)))
        return result
    histories=recur(word)
    ps=[Q(tr(x),p) for x,p,_ in histories]
    assert min(ps)>0 and sum(ps)==1
    assert sum(v*s for v,(_,_,s) in zip(ps,histories))==mean(word)
    return len(histories)


if __name__=="__main__":
    import sys
    path=Path(__file__).with_name("readings.csv")
    mean=simulate()
    words,inv,offers=find(mean)
    print("basis:",", ".join(map(notation,words)))
    print("greedy search offered",offers,"trees, retained",len(words))
    if sys.argv[1:]==["--make-table"]:
        with path.open("w",encoding="utf8",newline="") as stream:
            csv.writer(stream,lineterminator="\n").writerows(basis_table(mean,words))
    with path.open(encoding="utf8",newline="") as stream:
        saved=list(csv.reader(stream))
    assert saved==[list(map(str,row)) for row in basis_table(mean,words)]
    print(len(saved)-1,"synthetic settings. Maximum leaves",3*max(map(length,words)))
    G,inv2=inspect_csv(path,words)
    assert inv==inv2
    w=words[-1]
    for s in [True,False]:
        n=highest_history(mean,join(join(w,w,s),w))
        print(n,"nonzero histories checked with signed inner fork" if s else
              "nonzero histories checked with inner sign ignored")
    real=leaf([4]*3,[(0,1,1,0),(1,2,1,0),(2,0,1,0)])
    assert len(find(simulate(b=real))[0])==6
    print("Setting the twist to real stopped growth at rank 6.")
