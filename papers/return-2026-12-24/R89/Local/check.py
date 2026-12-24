"""Local flip/clear. Exact finite checks, Python 3.10+ standard library."""
from itertools import product, permutations
from math import sqrt, log2

if not __debug__:
    raise RuntimeError("Enable assertions")

def fib(n):
    a,b=0,1
    for _ in range(n):
        a,b=b,a+b
    return a

def site_order(n):
    return [*range(0,n,2), *reversed(range(1,n,2))]

def shuffle(w):
    z=list(w)
    for start in (0,1):
        for j in range(start,len(w)-1,2):
            z[j],z[j+1]=z[j+1],z[j]
    return tuple(z)

def into_line(w):
    z=list(w)
    for i,j in enumerate(site_order(len(w))):
        z[j]=w[i]
    return tuple(z)

def from_line(w):
    return tuple(w[i] for i in site_order(len(w)))

def step(w,c):
    # The first pair combines the toggle and swap into one two-bit gate.
    y=w[1]^(c & (1-w[0]))
    return shuffle((w[0],y)+w[2:])

def legal(w):
    return not any(x and y for x,y in zip(w,w[1:]))

def cycle(w):
    return legal(w) and not (w[0] and w[-1])

def ring(w,c):
    y=w[-1]^(c & (1-w[0]) & (1-w[-2]))
    return (y,)+w[:-1]

for n in range(2,65):
    w=tuple(range(n))
    assert from_line(shuffle(into_line(w)))==w[-1:]+w[:-1]
print("PASS two staggered swap layers rotate every folded line of lengths 2 to 64")

def pipeline(values, commands):
    # Commands rotate on their own folded rail. The bit at port 0 controls
    # the only nonswap pair before both rails move in the same direction.
    return step(values,commands[0]),shuffle(commands)

for h in range(1,10):
    for word in product((0,1),repeat=h):
        for initial in (0,1):
            data=(initial,)+(0,)*h
            program=into_line((word[0],0)+word[:0:-1])
            x=initial
            for c in word:
                assert program[0]==c
                data,program=pipeline(data,program)
                x=c & (1-x)
                assert data[0]==x
print("PASS preloaded command rail for both starts and all command strings through length 9")

for h in range(1,13):
    n=h+1
    cube=set(product((0,1),repeat=n))
    for c in (0,1):
        assert {step(w,c) for w in cube}==cube
    run={(x,)+(0,)*h for x in (0,1)}
    for t in range(1,h+1):
        nxt=set()
        for w,c in product(run,(0,1)):
            z=step(w,c)
            assert w[1]==0
            assert z[0]==(c & (1-w[0]))
            assert from_line(z)==(z[0],)+from_line(w)[:-1]
            nxt.add(z)
        run=nxt
        assert len(run)==fib(t+3)
    assert {from_line(w) for w in run}=={w for w in cube if legal(w)}
    assert any(step(w,0)[0]==1 for w in run)
print("PASS all starts, commands, state sets, global bijections and first overflow through h=12")

bits=list(product((0,1),repeat=2))
for p in permutations(bits):
    for j in (0,1):
        assert p[0][j]^p[1][j]^p[2][j]^p[3][j]==0
print("PASS all 24 two-bit permutations are affine")

# Independent check of the sharp layer obstruction on one two-bit port.
# Prior to the first command pick one local state per possible visible value.
# Allow arbitrary flip gates and two unrelated clear permutations.
trials=0
for low,high in product((0,1), (2,3)):
    for clear in permutations(range(4)):
        if max(clear[low],clear[high])>=2:
            continue
        for flip in permutations(range(4)):
            if flip[low]<2 or flip[high]>=2:
                continue
            mids={clear[low],clear[high],flip[low],flip[high]}
            assert len(mids)>=3
            for clear2 in permutations(range(4)):
                assert any(clear2[y]>=2 for y in mids)
                trials+=1
assert trials==3072
print("PASS",trials,"local attempts to clear after a clear or flip without an intervening exit")

for n in range(3,16):
    words={w for w in product((0,1),repeat=n) if legal(w)}
    cyc={w for w in words if cycle(w)}
    assert len(cyc)==fib(n-1)+fib(n+1)
    # Population obstruction for any completion of the padded rule.
    marg=[sum(w[j] for w in words) for j in range(n)]
    for j in range(1,n):
        assert marg[j]==fib(j+1)*fib(n-j)
        assert (marg[j]==marg[j-1])==(2*j==n)
    for c in (0,1):
        assert {ring(w,c) for w in cyc}==cyc
        for w in cyc:
            if w[-2:]==(0,0):
                assert ring(w,c)==(c & (1-w[0]),)+w[:-1]
print("PASS legal-word marginal obstruction and cyclic guard at lengths 3 to 15")

class Block:
    # One explicit outgoing bit and a binary rank for a legal prefix.
    def __init__(self,d):
        self.d=d
        self.r=1+(fib(d+1)-1).bit_length()
        self.P=[w for w in product((0,1),repeat=d-1) if legal(w)]
        self.rank={w:i for i,w in enumerate(self.P)}
        rules={}
        for i,w in enumerate(self.P):
            for x in (0,1):
                if legal((x,)+w):
                    rules[2*i+x]=self.encode((x,)+w)
        assert len(rules)==len(set(rules.values()))==fib(d+2)
        cap=set(range(1<<self.r))
        rest=sorted(cap-set(rules.values()))
        rules.update(zip(sorted(cap-set(rules)),rest))
        self.perm=[rules[i] for i in range(1<<self.r)]
        assert sorted(self.perm)==sorted(cap)

    def encode(self,w):
        return 2*self.rank[w[:-1]]+w[-1]

    def mask(self,q,r,c):
        # q is block 0, r block 1 (the last logical block).
        if q//2>=len(self.P) or r//2>=len(self.P):
            return 0
        return c & (1-self.P[q//2][0]) & (1-self.P[r//2][-1])

    def tick(self,w,c):
        out=[s&1 for s in w]
        out[1]^=self.mask(w[0],w[1],c)
        return tuple(self.perm[(s&~1)+x] for s,x in zip(w,shuffle(out)))

    def pack(self,w):
        return into_line(tuple(self.encode(w[j:j+self.d])
                         for j in range(0,len(w),self.d)))

for d in range(2,10):
    C=Block(d)
    for x,y in product(range(1<<C.r),repeat=2):
        assert C.mask(x,y,1)==C.mask(x,y^1,1)
    for n in range(2*d,17,d):
        for w in product((0,1),repeat=n):
            if not cycle(w):continue
            for c in (0,1):
                assert C.tick(C.pack(w),c)==C.pack(ring(w,c))
for d,b in ((2,4),(3,3),(4,3),(5,2)):
    C=Block(d)
    for c in (0,1):
        states=product(range(1<<C.r),repeat=b)
        assert len({C.tick(q,c) for q in states})==2**(C.r*b)
print("PASS local block permutations d=2..9 and all cyclic layouts d>=2, 2d<=n<=16, d divides n")
print("PASS every binary code including unused slots for (d, blocks)=(2,4),(3,3),(4,3),(5,2)")
h=1022
print(f"h={h}, unrestricted minimum bits={(fib(h+3)-1).bit_length()}, two-bit gate minimum={h+1}")
print("d   block bits   whole store   with one helper per block")
for d in (4,8,16,32,64,128):
    size=1+(fib(d+1)-1).bit_length()
    b=(h+2)//d
    print(f"{d:3} {size:8} {b*size:13} {b*(size+1):16}")
print(f"limit per step {log2((1+sqrt(5))/2):.9f}")
