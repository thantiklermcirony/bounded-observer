"""No-error conclusive comparisons, using Python 3.11 standard library."""
from collections import deque
from fractions import Fraction as Q
from itertools import permutations
from math import factorial

g=(-3,1,2)
D=[g[i:]+g[:i] for i in range(3)]
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def counts(n):
    return [(i,j,n-i-j) for i in range(n+1) for j in range(n-i+1)]
def charge(k):
    return tuple(sum(x*y for x,y in zip(row,k)) for row in zip(*D))
def totalzero(n):
    S={-3*n+4*a+5*b for a,b,_ in counts(n)}
    return {(x,y,-x-y) for x in S for y in S if -x-y in S}
def complete(V):
    return [tuple(sub(t,d) for d in D) for t in sorted({add(v,D[0]) for v in V})
            if all(sub(t,d) in V for d in D)]
def tri(j):return j*(j+1)//2
def cyclic(n):
    if n<2:return Q(0)
    a=n-1
    t=a//3
    v=tri(a)-3*tri(t)
    return Q(v,v+2*a-3*t)
def rows_test(n):
    # Verify row bound independently of the integer flow.
    a=n-1
    top=Q(0)
    for b in range(1,a+1):
        v=0
        for m in range(1,a+1):
            v+=min(b+m-1,a-m+1)
            top=max(top,Q(v,v+m+b))
    assert top==cyclic(n)
def witness(n):
    a=n-1
    t=a//3
    cap=a-t
    U={charge(k) for k in counts(n) if max(k)<=cap}
    W=complete(U)
    assert len(W)==tri(a)-3*tri(t)
    assert Q(len(W),len(U))==cyclic(n)
    if n>=12:
        # The opposite-order witness can be prolonged to every n>=12.
        i=min(cap,n+1-8)
        j=n+1-i
        assert 5<=i<=cap and 8<=j<=cap
        w=charge((i,-1,j))
        base=(0,-21,21)
        assert base==add(tuple(3*x for x in (-3,2,1)),tuple(9*x for x in (1,-3,2)))
        assert w==add(base,charge((i-5,0,j-8)))
        assert w not in U and w not in {charge(k) for k in counts(n)}
        tnew=charge((i,0,j))
        assert all(sub(tnew,d) in U|{w} for d in D)
        assert Q(len(W)+1,len(U)+1)>cyclic(n)
def copies(n):
    N=n+1
    p=factorial(N)
    return Q(sum(3*min(k)*(p//(factorial(k[0])*factorial(k[1])*factorial(k[2])))
                 for k in counts(N)),N*3**N)
def copy_check(n):
    p={charge(k):Q(factorial(n),3**n*factorial(k[0])*factorial(k[1])*factorial(k[2]))
       for k in counts(n)}
    assert copies(n)==sum((min(p[x] for x in e) for e in complete(set(p))),Q(0))

def solve(V,prior=Q(0)):
    # Densest induced three-sets by integer flows. Extract and verify
    # both an attaining subset and a load certificate on return.
    E=complete(V)
    if not E:
        assert prior==0
        return prior
    m=len(E)
    ix={v:i+m+2 for i,v in enumerate(sorted(V))}
    N=len(ix)+m+2
    src,sink=m,m+1
    r=prior
    while True:
        p,q=r.numerator,r.denominator
        graph=[[] for _ in range(N)]
        cap=[]
        to=[]
        def edge(i,j,c):
            a=len(cap)
            graph[i].append(a)
            graph[j].append(a+1)
            cap.extend((c,0))
            to.extend((j,i))
        for i,e in enumerate(E):
            edge(src,i,q)
            for v in e:edge(i,ix[v],q+1)
        for v in ix:edge(ix[v],sink,p)
        def send(i,x):
            if i==sink:return x
            while cur[i]<len(graph[i]):
                j=graph[i][cur[i]]
                if cap[j] and level[to[j]]==level[i]+1:
                    got=send(to[j],min(x,cap[j]))
                    if got:
                        cap[j]-=got
                        cap[j^1]+=got
                        return got
                cur[i]+=1
            return 0
        while True:
            level=[-1]*N
            level[src]=0
            todo=deque([src])
            while todo:
                i=todo.popleft()
                for j in graph[i]:
                    if cap[j] and level[to[j]]<0:
                        level[to[j]]=level[i]+1
                        todo.append(to[j])
            if level[sink]<0:break
            cur=[0]*N
            while send(src,q):pass
        W={v for v,i in ix.items() if level[i]>=0}
        if W:
            better=Q(sum(all(v in W for v in e) for e in E),len(W))
            assert better>r
            r=better
        else:
            load=dict.fromkeys(V,0)
            for i,e in enumerate(E):
                flow=[cap[j^1] for j in graph[i][1:]]
                assert min(flow)>=0 and sum(flow)==q
                for v,h in zip(e,flow):load[v]+=h
            assert max(load.values())<=p
            return r

def check():
    V={(0,0,0)}
    print("n    copies      cyclic      permutations      total zero")
    for n in range(13):
        if n:V={add(v,w) for v in V for w in permutations(g)}
        C={charge(k) for k in counts(n)}
        Z=totalzero(n)
        assert C<=V<=Z
        r=solve(C)
        s=solve(V,r)
        t=solve(Z,s)
        assert copies(n)<=r==cyclic(n)
        assert r<=s<=t<=Q(n,n+1)
        assert (s>r)==(n>=8)
        assert (t>s)==(n>=9)
        copy_check(n)
        print(f'{n:2}   {str(copies(n)):<11} {str(r):<11} {str(s):<17} {t}')
    for n in range(2,61):
        rows_test(n)
        witness(n)
    print("Integer flow certificates and subsets matched through n=12.")
    print("Row optimization and cyclic witnesses passed through n=60.")
    print("Extra charge checked from n=12 to n=60.")
    print("n   sqrt(n+1) times copy loss    n times cyclic loss")
    for n in [10,50,100,200]:
        print(f'{n:3} {float(1-copies(n))*(n+1)**.5:.8f} {float(1-cyclic(n))*n:.8f}')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    check()
