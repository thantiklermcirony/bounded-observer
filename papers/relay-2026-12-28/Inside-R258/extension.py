"""Exact charge characters, signed maps and a disjoint placement. Python integers."""
from itertools import combinations,product
from cochain import triangulation,torus

# First clock is the original site. Other clocks are neighbours.
BLOCKS=((0,2,6,8),(9,11),(12,14),(3,5),(4,7),(1,13),(10,15))
def multiply(u,v):
    out=[0]*(len(u)+len(v)-1)
    for i,a in enumerate(u):
        for j,b in enumerate(v):out[i+j]+=a*b
    return out
def quotient(poly):
    """Divide a character by 1+z^3 after shifting its lowest degree to 0."""
    buf=poly[:]
    ans=[]
    for i in range(len(buf)-3):
        ans.append(buf[i])
        buf[i+3]-=buf[i]
    return None if any(buf[-3:]) else ans

def character():
    for k in range(28):
        f=[1]
        for j in range(27):f=multiply(f,[1]*(24 if j<k else 25))
        g=f
        for i in range(k):
            y=quotient(g)
            assert y is not None and min(y)>=0 and multiply(y,[1,0,0,1])==g
            g=y
        assert quotient(g) is None
        assert sum(a*(-1)**j for j,a in enumerate(g))==4**k
    print("28 exact charge characters. Maximal charge-three factors 0 through 27.")
    for size in range(1,121):
        z=quotient([1]*size)
        assert (z is not None)==(size%6==0)
        if z is not None:assert min(z)>=0 and quotient(z) is None
    print("Single consecutive clock lengths 1 through 120, one factor iff divisible by six.")

def pairing(p):
    return ((p+11)//3)%2
def step(t,i,create):
    # t is a sign, a neutral word and the clock tuple in reference coordinates.
    if t is None:return None
    sign,x,clocks=t
    if pairing(clocks[i])==create:return None
    ps=list(clocks)
    ps[i]+=3 if create else -3
    assert -11<=ps[i]<=12
    return (sign*(-1)**((x%2**i).bit_count()),x^(1<<i),tuple(ps))

def exhaustive():
    count=0
    for x,p,q in product(range(4),range(-11,13),range(-11,13)):
        t=(1,x,(p,q))
        for i,j,a,b in product(range(2),repeat=4):
            y=step(step(t,i,a),j,b)
            z=step(step(t,j,b),i,a)
            if i==j and a!=b:
                assert (y,z) in ((t,None),(None,t))
            elif y is None:assert z is None
            else:assert z and y[0]==-z[0] and y[1:]==z[1:]
            count+=1
    print(count,"two-mode anticommutators on the full neutral and charge basis passed.")
def geometry():
    cells,edges,v=triangulation(torus())
    homes=[b[0] for b in BLOCKS]
    for j in range(1,7,2):
        for a,b in combinations([0,homes[j],homes[j+1]],2):
            assert tuple(sorted([a,b])) in edges
    chosen=[j for block in BLOCKS for j in block]
    assert len(set(chosen))==len(chosen)==16
    for block in BLOCKS:
        for j in block[1:]:assert tuple(sorted([block[0],j])) in edges
    print("Seven homes and nine helpers. All hopping and helper edges present. No clock reused.")
    print("Modified clock indices",sorted(chosen))
    # The two charge tuples are distinct. A controlled unitary on each word
    # can swap the original and reference states of identical total charge.
    for d in (2,4):
        for x in range(2**d):
            m=x.bit_count()
            src=(3*m,)+(0,)*(d-1)
            dst=tuple((-3 if i%2==0 else 3)+3*((x>>i)&1) for i in range(d))
            assert sum(src)==sum(dst) and src!=dst
            assert all(-11<=j<=12 for j in src+dst)
            assert all(pairing(p)==((x>>i)&1) for i,p in enumerate(dst))
    for x in range(65536):
        clocks=tuple((-3 if i%2==0 else 3)+3*((x>>i)&1) for i in range(16))
        assert sum(clocks)==3*x.bit_count()
        for i,p in enumerate(clocks):
            add=1-((x>>i)&1)
            assert step((1,x,clocks),i,1-add) is None
            s,y,out=step((1,x,clocks),i,add)
            assert y==x^(1<<i) and s==(-1)**((x & ((1<<i)-1)).bit_count())
            assert out[i]==(-3 if i%2==0 else 3)+3*((y>>i)&1)
            assert out[:i]==clocks[:i] and out[i+1:]==clocks[i+1:]
    print("All 65536 occupation words and 2097152 signed one-mode actions on reference words passed.")

if __name__=='__main__':
    character()
    exhaustive()
    geometry()
