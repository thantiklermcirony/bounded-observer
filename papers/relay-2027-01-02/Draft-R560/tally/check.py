"""Exact signed and bit-carrying countermodels for a five-door fold."""
from itertools import permutations, product

K=5
start=(0,)*K
initial=(start,0)

def step(state,i):
    t,b=state
    sign=1 if sum(t)==0 else -1
    assert sum(t) in (0,1)
    return t[:i]+(t[i]+sign,)+t[i+1:], b^(sum(t[:i])&1)

def path(word):
    here=initial
    for i in word:
        here=step(here,i)
    return here

def permute(state,p):
    t,b=state
    u=[0]*K
    for i in range(K):
        u[p[i]]=t[i]
        for j in range(i):
            if p[j]>p[i]:
                b^=(t[i]*t[j])&1
    return tuple(u),b

def test():
    if not __debug__: raise ValueError("Assertions required")
    for p in permutations(range(K)):
        for bits in product(range(2),repeat=K):
            # Every parity pattern admits a representative of total 0 or 1.
            t=(bits[0]-2*(sum(bits)//2),)+bits[1:]
            for i in range(K):
                assert permute(step((t,0),i),p)==step(permute((t,0),p),p[i])
    print('All 120 relabellings, 32 parity patterns, 5 doors intertwine.')
    for i,j,k in permutations(range(K),3):
        a,b=path((i,j,k)),path((k,j,i))
        assert a[0]==b[0] and a[1]!=b[1]
        assert path((i,j,k,i,j,k))==(start,1)
    print('60 ordered triples have opposite signs. Each six-step loop writes 1.')
    front={initial}
    seen=set(front)
    volumes=[]
    print('r tally signed-rank doubled-rank lower-bound doubled/tally')
    for r in range(13):
        plain={t for t,b in seen}
        n=len(plain)
        volumes.append(n)
        lower=n+(volumes[r-3] if r>=3 else 0)
        assert lower <= len(seen) <= 2*n
        assert r<3 or len(seen)>n
        print(r,n,n,len(seen),lower,f'{len(seen)/n:.5f}')
        new=set()
        for s in front:
            for i in range(K):
                u=step(s,i)
                assert step(u,i)==s
                new.add(u)
        front=new-seen
        seen.update(front)
    assert volumes[:6]==[1,6,26,76,186,386]
    print('The sign changes coherent return, but signed basis vectors span one line per tally.')

if __name__=='__main__':test()
