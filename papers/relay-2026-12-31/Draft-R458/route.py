"""Independent integer controls on the reversible construction and routing."""
from itertools import product
from collections import deque
from math import log, ceil, floor

def block(N,n,f):
    assert 0<=f<=min(n,N)
    M=1<<(N-f)
    cap=1<<(n-f)
    weights=[3**y.bit_count() for y in range(1<<N)]
    den=4**N
    assert sum(weights)==den
    # Finite demonstration: choose a set of most probable words whose
    # conditioned largest weight fits the preimage cap.
    chosen=[]
    total=0
    for y in sorted(range(len(weights)),key=lambda y:-weights[y]):
        chosen.append(y)
        total+=weights[y]
        if total*cap>=M*weights[chosen[0]]:
            break
    assert total*cap>=M*weights[chosen[0]]
    counts=[0]*len(weights)
    for y in chosen:
        counts[y]=M*weights[y]//total
    for y in sorted(chosen,key=lambda y:-(M*weights[y]%total))[:M-sum(counts)]:
        counts[y]+=1
    pairs=[(y,j) for y,k in enumerate(counts) for j in range(k)]
    assert len(set(pairs))==M and max(counts)<=cap
    # Reserve f low-order input bits. Active unitary's provisional low bits
    # replace them by final swaps. Old f bits go into private locations.
    images=set()
    freq=[0]*len(weights)
    for full in range(1<<N):
        y,j=pairs[full>>f]
        old=full % (1<<f)
        private=(j<<f)|old
        assert private < 1<<n
        images.add((y,private))
        freq[y]+=1
    assert len(images)==1<<N and freq==[k*(1<<f) for k in counts]
    num=sum(abs(M*w-den*k) for w,k in zip(weights,counts))
    assert num<=2*M*(den-total)+den*len(chosen)
    print(f"N={N:2d} n={n:2d} parked={f:2d} inputs={len(images):5d} "
          f"max labels={max(counts):4d} capacity={cap:4d} TV={num/(2*M*den):.6f}")


def path(adj,a,b):
    q=deque([[a]])
    seen={a}
    while q:
        p=q.popleft()
        if p[-1]==b:
            return p
        for y in sorted(adj[p[-1]]-seen):
            seen.add(y)
            q.append(p+[y])
    raise AssertionError


def route(label,edges):
    adj=[set() for _ in range(6)]
    for a,b in edges:
        adj[a].add(b)
        adj[b].add(a)
    ops=[(0,5),(4,1),(2,5),(3,0),(2,4)]
    paths=[path(adj,a,b) for a,b in ops]
    count=0
    for bits in product(range(2),repeat=6):
        ideal=list(bits)
        real=list(bits)
        for (a,b),p in zip(ops,paths):
            ideal[b]^=ideal[a]
            steps=list(zip(p[:-2],p[1:-1]))
            for i,j in steps:
                real[i],real[j]=real[j],real[i]
            real[p[-1]]^=real[p[-2]]
            for i,j in reversed(steps):
                real[i],real[j]=real[j],real[i]
            assert ideal==real
        count+=1
    print(label,count,"basis strings matched after each gate, contacts",sum(2*len(p)-3 for p in paths))

def limit():
    # For large N use counts only, without constructing 2^N input words.
    D=log(2)+.75*log(.75)+.25*log(.25)
    for N in [10**6,10**8,10**10,10**12]:
        xi=N**(-.25)
        n=ceil(N*(D+2*xi)/log(2))
        f=floor(N*(D-2*xi)/log(2))
        assert 0<f<n<N and n-f>=2
        assert 2*N*xi**2/log(3)**2>log(4) and N*xi>log(4)
        assert f*log(2)<=N*(D-2*xi) and n*log(2)>=N*(D+2*xi)
        print(f"N={N:13d} parked={f/N:.8f} private={n/N:.8f}")
    print(f"limit={D/log(2):.10f}")


if __name__=="__main__":
    for case in [(4,3,1),(6,4,1),(8,5,2),(10,6,1),(12,8,2)]:
        block(*case)
    route("path",[(i,i+1) for i in range(5)])
    route("star",[(0,i) for i in range(1,6)])
    route("grid",[(i,i+3) for i in range(3)]+[(i,i+1) for i in (0,1,3,4)])
    route("complete",[(i,j) for i in range(6) for j in range(i)])
    limit()
