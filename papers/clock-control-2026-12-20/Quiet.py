"""Matched tensor response and idle covariance. Only standard Python."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from Plane import bare, apply
from Order import c

O=(0,0,0)
dirs=[tuple(a*int(i==j) for i in range(3)) for j in range(3) for a in (1,-1)]+[O,O]
axes=list(range(1,4))
types=[(i,j) for i in axes for j in axes if i<=j]
def plus(x,y):
    return tuple(a+b for a,b in zip(x,y))
def minus(x,y):
    return tuple(a-b for a,b in zip(x,y))
def clean(x):
    return {k:v for k,v in x.items() if v}

def profile(ab):
    return apply(bare,{(c.parity(*ab),*ab):1})

def numerator():
    # Record integer twice the trace-reversed source. Apply the
    # adjoint detector as a separate doubled-cell loop.
    N={}
    for ab in types:
        J=profile(ab)
        tab=defaultdict(int)
        for (site,i,j),v in J.items():
            tab[site,i,j]+=2*v
            if i==j:
                for k in axes:
                    tab[site,k,k]-=v
        field=apply(bare,clean(tab))
        mat=defaultdict(int)
        for (site,i,j),v in field.items():
            off=minus(site,c.parity(i,j))
            assert off[0]==0 and all(a%2==0 for a in off)
            x=tuple(a//2 for a in off[1:])
            mat[(i,j),x]+=(1 if i==j else 2)*v
        N[ab]=clean(mat)
    for a in types:
        for b in types:
            assert sum(v for (i,x),v in N[a].items() if i==b)==0
        for (b,x),v in N[a].items():
            assert N[b][a,minus(O,x)]==v and max(map(abs,x))<=2
    return N

def prepare(N,ab):
    # Real amplitude T. The imaginary amplitudes W are in units of 1/32.
    u={(ab,O,j):1 for j in range(8)}
    w=defaultdict(int)
    for (b,x),v in N[ab].items():
        y=O
        for i,k in enumerate(x):
            j=2*i+int(k<0)
            for _ in range(abs(k)):
                w[b,y,j]+=v
                w[b,y,6]-=v
                y=plus(y,dirs[j])
        assert y==x
    total=defaultdict(int)
    for (b,x,j),v in w.items():
        total[b,x]+=v
        assert max(map(abs,x))<=2
    assert not any(total.values())
    return u,clean(w)

def evolve(h):
    # Four times a tick. Coin reflection first, then a flip and hop.
    total=defaultdict(int)
    for (b,y,j),v in h.items():
        total[b,y]+=v
    out={}
    for (b,y),s in total.items():
        for j,d in enumerate(dirs):
            v=s-4*h.get((b,y,j),0)
            if v:
                out[b,plus(y,d),j^1 if j<6 else j]=v
    assert sum(v*v for v in out.values())==16*sum(v*v for v in h.values())
    return out

def observe(real,imag,W):
    # -2 Im <probe|U^n|drive>. The factor of 2 is applied in the comparison.
    out=defaultdict(int)
    for (b,y,j),v in imag.items():
        out[b,y]-=v
    for (a,y,j),v in real.items():
        for b,x,w in W[a,j]:
            out[b,minus(y,x)]+=w*v
    return clean(out)

def advance(x,y):
    # Classical recursion in units 4^n times twice the numerator.
    out=defaultdict(int)
    for (b,y0),v in y.items():
        for d in dirs:
            out[b,plus(y0,d)]+=v
    for k,v in x.items():
        out[k]-=16*v
    return clean(out)

def compare(N):
    states={a:prepare(N,a) for a in types}
    W=defaultdict(list)
    for b,(u,w) in states.items():
        for (a,x,j),v in w.items():
            W[a,j].append((b,x,v))
    count=0
    for a in types:
        real,imag=states[a]
        assert not observe(real,imag,W)
        x,y={},N[a]
        for n in range(1,9):
            real,imag=evolve(real),evolve(imag)
            # 2*observed/(32*4^n) = y/(2*4^n)
            q=observe(real,imag,W)
            assert q=={k:8*v for k,v in y.items()},(a,n)
            count+=len(y)
            x,y=y,advance(x,y)
    print("All 6 x 6 channels through tick eight. Equal full sparse maps.")
    print("Nonzero position, time and port entries:",count)
    return states

def sqrt_bounds(a):
    assert a>=0
    scale=10**22
    x=isqrt(a.numerator*scale**2//a.denominator)
    lo,hi=Q(x,scale),Q(x+1,scale)
    assert lo**2<=a<hi**2
    return lo,hi

def quiet(states,N):
    # Axis spectrum at transverse zero. N here stores twice the numerator.
    dic=defaultdict(int)
    for (b,x),v in N[2,3].items():
        if b==(2,3):
            dic[x[0]]+=v
    assert clean(dic)=={-2:4,-1:-16,0:24,1:-16,2:4}
    for st in states[2,3]:
        assert not ({x[0]%12 for b,x,j in st} &
                    {(x[0]+6)%12 for b,x,j in st})
    # Canonical plane covariance. Use increasing radical and exact intervals.
    a,b=sqrt_bounds(Q(3))
    m=[(Q(0),)*2,(2-b,2-a),(Q(1),)*2,(Q(2),)*2,(Q(3),)*2,(2+a,2+b),(Q(4),)*2]
    lo=hi=lo2=hi2=Q()
    for i,(l,h) in enumerate(m):
        weight=Q(1 if i in (0,6) else 2,12)*(-1)**i
        u=sqrt_bounds(4*l**3/(16-l))[0]
        v=sqrt_bounds(4*h**3/(16-h))[1]
        lo+=min(weight*u,weight*v)
        hi+=max(weight*u,weight*v)
        lo2+=min(weight*l*u,weight*h*v)
        hi2+=max(weight*l*u,weight*h*v)
    assert Q('-0.00097282316495')<lo2<=hi2<Q('-0.00097282316493')
    assert Q('0.00157609030027')<lo<=hi<Q('0.00157609030028')
    for st in states[2,3]:
        assert not ({(x[0]+j)%12 for b,x,k in st for j in (0,1)} &
                    {(x[0]+6+j)%12 for b,x,k in st for j in (0,1)})
    print("Difference of adjacent planes: -0.00097282316495 < C < -0.00097282316493 vs 0.")
    print("Plane separation six of twelve, product vacuum: exactly 0.")
    print("Positive-phase spectral prediction: 0.00157609030027 < C < 0.00157609030028.")

def slow_modes():
    # Choose axial difference magnitude 2/h. The target implies
    # variance >= |chi_n|/2. Locate one tick with this at least m^(3/2)/2.
    # Every comparison uses rational arithmetic, with no inverse trig.
    for h in [2,4,8,16,32,64,128]:
        m=Q(4,h*h)
        u,v=Q(0),Q(1)
        for n in range(1,2*h+1):
            floor=m*m*abs(v)/4
            if floor>=Q(4,h**3):
                break
            u,v=v,(2-m/4)*v-u
        else:
            raise AssertionError(h)
        assert floor**2<=4*m**3/(16-m)
        print("Axial amplitude 2/%d: tick %d verifies variance floor 4/%d."%(h,n,h**3))

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    N=numerator()
    states=compare(N)
    quiet(states,N)
    slow_modes()
