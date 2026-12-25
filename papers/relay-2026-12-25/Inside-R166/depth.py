"""Exact integer and Gaussian-integer tests for Depth.md."""
from collections import defaultdict
from fractions import Fraction as F
from collections import deque

def design(n):
    L = max(3,2*n)
    d,M = 1<<n,2*L+1
    extra = d*M
    dim = extra+1
    ident = list(range(dim))
    def permute(p):
        assert sorted(p)==ident
        return [(i,0) for i in p]
    def inverse(A):
        B = [None]*dim
        for i,(j,k) in enumerate(A):B[j] = (i,(-k)%4)
        return B
    def pair(i):return (i//M,i%M)
    def move(i):
        if i==extra:return L+1
        if i==L:return extra
        a,t = pair(i)
        return a*M+(t+1)%M
    S = permute([move(i) for i in ident])
    B = [[(i,(pair(i)[0]>>j)&1) for i in ident] for j in range(n)]
    V = [permute([((pair(i)[0]^(1<<j))*M+pair(i)[1]) if i!=extra else extra
                  for i in ident]) for j in range(n)]
    letters = [permute(ident),S,inverse(S),*B,*V]
    def scramble(count):
        new = defaultdict(int)
        for i,v in count.items():
            for A in letters:new[A[i][0]] += v
        return new
    def f(count,*word):
        a=b=0
        for v,w in count.items():
            j,k = v,0
            for A in reversed(word):
                j,t = A[j]
                k = (k+t)%4
            if v==j:
                a += w*[1,0,-1,0][k]
                b += w*[0,1,0,-1][k]
        return F(a*a+b*b,sum(count.values())**2)
    short = scramble({0:1})
    deep = short
    for _ in range(1,L):deep = scramble(deep)
    assert extra not in deep and extra in scramble(deep)
    reads = 0
    for j,(C,W) in enumerate(zip(B,V)):
        assert f(deep,C,C,C,C)==1 and 2*f(deep,C)==1+f(deep,C,C)
        assert f(short,C,C)<1
        assert f(deep,C,W,C,inverse(W))==1
        reads += 5
        for A in B[:j]:
            for T in (C,W):
                assert f(deep,A,T,inverse(A),inverse(T))==1
                reads += 1
    assert reads==n*n+4*n
    # The extra state violates a flip at larger depths.
    assert f(scramble(deep),C,W,C,inverse(W))<1
    frontier,reach = deque([0]),{0}
    while frontier:
        v = frontier.popleft()
        for A in letters:
            j=A[v][0]
            if j not in reach:
                frontier.append(j)
                reach.add(j)
    assert len(reach)==dim and dim%d==1
    assert all(a*M in deep for a in range(d))
    print(f"n={n}, length {L}, {reads} means pass. Lower bound {d}, reachable {dim}.")
    return L,dim

if __name__=='__main__':
    for n in range(1,6):design(n)
    print("PASS. Extra level changes a flip one step later in every case.")
