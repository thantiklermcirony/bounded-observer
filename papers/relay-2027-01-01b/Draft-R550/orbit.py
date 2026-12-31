"""Two exact record-only reconstructions. Python 3.11+, no external packages."""
from fractions import Fraction as R
from itertools import product
from collections import deque
from math import comb

# A = one turn of the first dial. B exchanges the two dials.
# The solver receives only the alphabet, the inverse rule and real readings.
letters = (1,-1,2)
def rev(w):
    return tuple(2 if a==2 else -a for a in w[::-1])

def instrument(period):
    cosines={3:(1,R(-1,2),R(-1,2)),4:(1,0,-1,0)}[period]
    def mul(g,h):
        u,v,b=g
        x,y,a=h
        if b:
            x,y=y,x
        return ((u+x)%period,(v+y)%period,b^a)
    def state(w):
        ans=(0,0,0)
        for j in w:
            ans=mul(ans,(0,0,1) if j==2 else (j,0,0))
        return ans
    def c(p): return R(cosines[p%period])
    def read(*words):
        slots=[state(w) for w in words]
        if any(g[2] for g in slots):
            return R(0)
        return sum(c(sum(phase)) for phase in product(*[g[:2] for g in slots]))/(2**len(words))
    return state, read

def dot(u,v):
    return sum(a*b for a,b in zip(u,v,strict=True))
def matvec(M,u):
    return tuple(dot(row,u) for row in M)
def solve(M,b):
    """Gauss-Jordan on a square nonsingular rational system."""
    n=len(M)
    S=[list(map(R,row))+[R(t)] for row,t in zip(M,b,strict=True)]
    for i in range(n):
        j=next(z for z in range(i,n) if S[z][i])
        S[i],S[j]=S[j],S[i]
        S[i]=[x/S[i][i] for x in S[i]]
        for j in range(n):
            if j!=i and S[j][i]:
                S[j]=[v-S[j][i]*u for u,v in zip(S[i],S[j],strict=True)]
    return tuple(row[-1] for row in S)

def reconstruct(read):
    singles={}
    def gram(u,v):
        w=rev(u)+v
        if w not in singles: singles[w]=read(w)
        return singles[w]
    basis=[()]
    edges=[]
    for w in basis:   # breadth first, every newly independent word expanded once
        for a in letters:
            v=w+(a,)
            G=[[gram(x,y) for y in basis] for x in basis]
            b=[gram(x,v) for x in basis]
            res=1-dot(b,solve(G,b))
            assert res>=0
            if res: basis.append(v)
            edges.append(v)
    r=len(basis)
    G=[[gram(x,y) for y in basis] for x in basis]
    columns={v:solve(G,[gram(x,v) for x in basis]) for v in edges}
    ops={a:tuple(zip(*(columns[w+(a,)] for w in basis))) for a in letters}
    e=(R(1),)+(R(0),)*(r-1)
    pair={(i,j):read(basis[i],basis[j]) for i in range(r) for j in range(i,r)}
    B=[[pair[min(i,j),max(i,j)] for j in range(r)] for i in range(r)]
    def coords(w):
        v=e
        for a in w:
            v=matvec(ops[a],v)
        return v
    def F(w):
        v=coords(w)
        return dot(v,matvec(B,v))
    assert len(edges)==r*len(letters)
    assert max(map(len,singles))<=2*r-1
    print("Basis rank",r,"single requests",len(singles),"pair requests",len(pair),
          "max single length",max(map(len,singles)))
    return coords,F,r

def finite_orbit(coords,limit):
    """Only used on finite examples. Fail if the promised limit is exceeded."""
    seen=set()
    words=[]
    pending=deque([()])
    while pending:
        w=pending.popleft()
        v=coords(w)
        if v in seen: continue
        seen.add(v)
        words.append(w)
        assert len(words)<=limit
        for a in letters: pending.append(w+(a,))
    return words

def affine_distance(K):
    """Squared distance of zero from affine span of feature vectors."""
    basis=[]
    for i,row in enumerate(K):
        G=[[K[a][b] for b in basis] for a in basis]
        b=[row[a] for a in basis]
        res=row[i]-dot(b,solve(G,b))
        assert res>=0
        if res: basis.append(i)
    G=[[K[a][b] for b in basis] for a in basis]
    h=solve(G,[R(1)]*len(G))
    if any(dot(h,[row[j] for j in basis])!=1 for row in K):
        return R(0)
    return 1/sum(h)

def check(n):
    print("Period",n)
    state,read=instrument(n)
    coords,F,r=reconstruct(read)
    W=finite_orbit(coords,40)
    # Only for independent verification of the learned model.
    assert len(W)==len(set(map(state,W)))==2*n*n
    for u in W:
        for v in W:
            x=rev(u)+v
            assert F(x)==read(x,x)
    best=min(map(F,W))
    word=next(w for w in W if F(w)==best)
    print("States",len(W),"best repeated-pair score",best,"shortest word",word)
    assert (best,len(word))==({3:(R(-1,2),4),4:(-1,4)}[n])
    K=[[F(rev(u)+v) for v in W] for u in W]
    assert all(row[i]==1 for i,row in enumerate(K))
    for k in (1,3,5):
        power=[[a**k for a in row] for row in K]
        m=affine_distance(power)
        assert all(sum(row)/len(W)==m for row in power)
        assert (m==0)==(n==4 or k==1)
        assert best**k>=2*m-1
        print("Odd order",k,"squared affine distance",m)
    for k in (1,3,9,33,101):
        average=sum(((1-F(w))/2)**k for w in W)/len(W)
        peak=((1-best)/2)**k
        assert average<=peak<=comb(r+2*k,2*k)*average
    print("Five moment enclosures verified")

if __name__=="__main__":
    check(3)
    check(4)
