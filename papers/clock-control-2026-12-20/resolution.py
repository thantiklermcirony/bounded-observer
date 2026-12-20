"""Spatial averages of one stream, observed every q ticks.
Standard library only. All assertions are integer or rational.
"""
from fractions import Fraction as Q
from math import gcd, lcm
from functools import reduce

def row_system(q):
    # Rows are q*2^(n*q) times the output functional on (v,-v).
    row=[1]*q
    out=[]
    for _ in range(q):
        out.append(row)
        for k in range(q):
            row=[row[0]-row[-1]]+[row[i]+row[i-1] for i in range(1,q)]
    return out

def null_line(rows):
    m=[r[:] for r in rows]
    n=len(m[0])
    pivots=[]
    for j in range(n):
        k=len(pivots)
        i=next((i for i in range(k,len(m)) if m[i][j]),None)
        if i is None:
            continue
        m[k],m[i]=m[i],m[k]
        for i in range(k+1,len(m)):
            r=[m[k][j]*a-m[i][j]*b for a,b in zip(m[i],m[k])]
            d=reduce(gcd,r)
            assert d
            m[i]=[v//d for v in r]
        pivots.append(j)
    free,=set(range(n))-set(pivots)
    v=[Q(0)]*n
    v[free]=Q(1)
    for j,r in reversed(list(zip(pivots,m))):
        v[j]=-sum(x*y for x,y in zip(v,r))/r[j]
    scale=lcm(*(x.denominator for x in v))
    return [int(x*scale) for x in v]

def dot(r,v): return sum(a*b for a,b in zip(r,v))
def tick(z):
    # Physical update on the entire ring. A common factor of two is
    # carried separately in the denominator, to keep every entry integral.
    return [a+b for a,b in zip(z,z[1:]+z[:1])]

def maximum_gap(q):
    rows=row_system(q)
    w=null_line(rows[:-1])
    m=max(map(abs,w))
    assert all(dot(r,w)==0 for r in rows[:-1])
    gap=Q(abs(dot(rows[-1],w)),q*m*2**(q*(q-1)))
    assert 0<gap<=1 and gap<=Q(2**(q-1))*Q(q,2**(q-1))**q
    # Opposite preparations about 1/2. Independently evolve actual sites.
    u=w+[-a for a in w]
    a=[m+x for x in u]
    b=[m-x for x in u]
    den=2*m
    for n in range(q):
        assert min(a+b)>=0 and max(a+b)<=den
        assert sum(a)==sum(b)==q*den
        diffs=[Q(sum(a[j:j+q])-sum(b[j:j+q]),q*den) for j in (0,q)]
        assert diffs[0]==-diffs[1] and abs(diffs[0])==(gap if n==q-1 else 0)
        for _ in range(q):
            a,b,den=tick(a),tick(b),den*2
    return gap,w

def predict(q):
    # Newton identities for the q by q one-step matrix B=(1+S)^q/2^q,
    # S^q=E, where E is a shift by one coarse cell. Each polynomial
    # is stored in increasing powers of E.
    from math import comb
    c=[[Q(1)]]
    for k in range(1,q+1):
        r=[Q(0)]*(k+1)
        for a in range(1,k+1):
            for b in range(a+1):
                t=Q(q*comb(q*a,q*b),k*2**(q*a))
                for j,x in enumerate(c[k-a]):
                    r[j+b]-=x*t
        c.append(r)
    return c

def replay(q,N):
    # Coefficient check for all initial states on a ring by translation:
    # impulse in each of q phases, with no restriction to two blocks.
    c=predict(q)
    for j in range(q):
        x=[int(k==j) for k in range(N*q)]
        ys=[]
        for n in range(q+1):
            ys.append([Q(sum(x[b:b+q]),q*2**(q*n)) for b in range(0,q*N,q)])
            for _ in range(q):
                x=tick(x)
        for b in range(N):
            assert sum(v*ys[q-k][(b+d)%N] for k,r in enumerate(c)
                       for d,v in enumerate(r))==0
    return N*q

def exponential(q,R,z=2):
    # An arbitrary convex local meter lies between the min and max of
    # nearby samples. The two exponential rates eventually separate them.
    a=Q(1+z,2)
    b=Q(1+z**q,2)
    width=(a*z)**(2*R)
    assert b>a**q
    n=1
    while (b/a**q)**n <= width:
        n+=1
    # On [0,q*n+2R] with 2R plus q*n ticks a finite cone suffices.
    # Test temporal offsets -R..R by starting at t=R, x=R.
    size=2*q*n+4*R+1
    w=[z**i for i in range(size)]
    start=None
    for t in range(q*n+2*R+1):
        if t==R:
            start=[Q(w[R+q*j],2**t) for j in range(n+1)]
        if t<q*n+2*R:
            w=tick(w)
    assert all(x==a**R*z**(R+q*j) for j,x in enumerate(start))
    max_at_end=Q(w[2*R],2**(q*n+2*R))
    assert max_at_end==a**(q*n+2*R)*z**(2*R)
    # Lower endpoint in each initial window, observed t=x=0, then
    # evolve the putative coarse density n times using its conservation.
    lower=[Q(z**(q*j)) for j in range(n+1)]
    for _ in range(n):
        lower=[(x+y)/2 for x,y in zip(lower,lower[1:])]
    assert lower==[b**n] and lower[0]>max_at_end
    return n,size

def run():
    print("q  sharp next mean separation       exact (q through 7)")
    for q in range(2,21):
        g,w=maximum_gap(q)
        print(f"{q:2}  {float(g):.9e}"+(f" {g}" if q<=7 else ""))
        if q==2: assert g==Q(1,2)
    print("Predictions on arbitrary inputs, equivalent number of basis vectors",
          sum(replay(q,N) for q in range(2,10) for N in (2,3,7,13)))
    for q,R in ((2,0),(2,1),(2,2),(3,1),(4,2)):
        n,size=exponential(q,R)
        print("No convex meter for q",q,"radius",R,"by report",n,"on",size,"sites.")
if __name__=="__main__":
    if not __debug__: raise SystemExit("Enable assertions.")
    run()
