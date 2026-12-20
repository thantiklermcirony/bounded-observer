"""Small finite and continuum checks for What the Echo Can Prove.
Python 3.10+, numpy. Run as a script without -O. No external data.
"""
from fractions import Fraction as F
from math import pi, sin, sinh, sqrt, log
from itertools import product
import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O so the tests execute.")


def rank(vs):
    """Rational row reduction."""
    rows = [list(x) for x in vs]
    k = 0
    for j in range(len(rows[0])):
        pivot = next((i for i in range(k,len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[k],rows[pivot] = rows[pivot],rows[k]
        rows[k] = [x/rows[k][j] for x in rows[k]]
        for i in range(k+1,len(rows)):
            rows[i] = [x-rows[i][j]*y for x,y in zip(rows[i],rows[k])]
        k += 1
    return k


def run_tree(b, separate, hop=F(1)):
    n = 3+b
    h = [[F(0)]*n for _ in range(n)]
    for i,j in [(0,1),(1,2)]:
        h[i][j] = h[j][i] = F(1)
    for j in range(3,n):
        h[2][j] = h[j][2] = hop
        h[j][j] = F(j-2,4) if separate else F(0)
    seq = [[F(int(i==0)) for i in range(n)]]
    for _ in range(24):
        v=seq[-1]
        seq.append([sum(x*y for x,y in zip(row,v)) for row in h])
    return [v[0] for v in seq], rank(seq[:n]),np.array(h,dtype=float)


def tree_test():
    base,_,_=run_tree(0,False)
    print("Tree tests. Exact moments and orbit rank, numerical telescope at N=19.")
    print("leaves  separate   hop    sixth excess   orbit   trace error")
    for b in (1,2,4):
        for sep in (False,True):
            m,k,h=run_tree(b,sep)
            assert m[:6]==base[:6] and m[6]-base[6]==b
            assert k==(3+b if sep else 4)
            val,vec=np.linalg.eigh(h)
            U=(vec*np.exp(-.5j*val))@vec.T
            assert abs(U[0,0])>.01 and .5*(val[-1]-val[0])<2*pi
            A=U.copy()
            A[0,:]=0
            t=np.eye(len(h),dtype=complex)
            total=0.
            for _ in range(19):
                total+=np.vdot(t[:,0],t[:,0]).real
                t=A@t
            err=abs(total-len(h)+np.vdot(t,t).real)
            assert err<1e-11
            print(f"{b:5}   {str(sep):>6}      1        {str(m[6]-base[6]):>2}          {k}     {err:.2g}")
    one,_,_=run_tree(1,False)
    four,k,_=run_tree(4,False,F(1,2))
    assert one==four and k==4
    print("PASS  One unit branch vs four half branches, moments 0..24 identical.")
    print("      Storage capacities are 1 and 4 bits. The paper gives the all-time proof.")


def cut_test():
    n=5
    pairs=[(i,j) for i in range(n) for j in range(i)]
    # All 1024 simple graphs on 5 labelled vertices. Every cut verified.
    def member(mask,i): return (mask>>i)&1
    for mask in range(1<<len(pairs)):
        h=np.zeros((n,n),dtype=int)
        for z,(i,j) in enumerate(pairs):
            h[i,j]=h[j,i]=member(mask,z)
        q=h@h
        vals=[]
        for S in range(1<<n):
            p=np.diag([member(S,i) for i in range(n)])
            cuts=sum(int(h[i,j]) for i,j in pairs if member(S,i)!=member(S,j))
            # Leading term of tr(P U* (I-P) U P) in t^2.
            obs=int(np.trace(p@q@p-p@h@p@h@p))
            assert cuts==obs
            vals.append(obs)
        for i,j in pairs:
            assert vals[1<<i]+vals[1<<j]-vals[(1<<i)|(1<<j)]==2*h[i,j]
    print("PASS  1,024 five-site graphs, 32 cuts each. Crossing counts and pair recovery.")


def capacity_test():
    # State space on each active sheet. Read each flag, hide just the
    # flagged crossing bits. At the origin the two sheets each weigh 1/4.
    n,q,k=4,3,1  # n interior slots
    ext=(2*q)**2  # two unobserved exterior slots
    M=(2*q)**n*ext
    L=2*M+1
    for plus,minus in product(range(n+1), repeat=2):
        slopes=[]
        count=0
        for b in (plus,minus):
            tally={}
            for flags in product(range(q),repeat=n):
                for bits in product(range(2),repeat=n):
                    outcome=(flags,tuple(bits[j] for j in range(n) if j>=b or flags[j]>=k))
                    tally[outcome]=tally.get(outcome,0)+ext
            assert sum(tally.values())==M
            # The fixed exterior log rank cancels between the sheets.
            slopes.append(sum(F(v,M)*((v//ext).bit_length()-1) for v in tally.values()))
            assert all(v==ext*2**((v//ext).bit_length()-1) for v in tally.values())
            count+=len(tally)
        assert 1<=L-count<=2*M
        assert (slopes[0]-slopes[1])/2==F(k*(plus-minus),2*q)
    print("PASS  All 25 ordered two-sheet cuts. Exact ranks, common outcome budget and slopes (delta=1).")


def S(K,x):
    return (sin(sqrt(K)*x)/sqrt(K) if K>0 else
            sinh(sqrt(-K)*x)/sqrt(-K) if K<0 else x)


g,w=np.polynomial.legendre.leggauss(16)
def points(a,b):
    return zip((a+b)/2+(b-a)/2*g, (b-a)/2*w)


def area(K,ell,ratio):
    """Constant sectional curvature. Target volume 4 pi ell^3 / 3.
    Return analytic area at the matched radius and the normalized continuum
    cut integral. Spherical cosine law, cancellation-free difference.
    """
    a,b=0,2*ell
    for _ in range(62):
        mid=(a+b)/2
        vol=sum(dx*S(K,x)**2 for x,dx in points(0,mid))
        if vol<ell**3/3: a=mid
        else: b=mid
    R=(a+b)/2
    r=ell*ratio
    integ=0
    for x,dx in points(R-r,R):
        for y,dy in points(R,x+r):
            v=y-x
            D=2*S(K,(r+v)/2)*S(K,(r-v)/2)
            integ+=8*pi*pi*S(K,x)*S(K,y)*D*dx*dy
    return 4*pi*S(K,R)**2,4*integ/(pi*r**4)


def curvature_test():
    print("Quadrature on 3D space forms. Normalized cut integral, not a graph simulation.")
    for ratio in (.25,.125,.0625,.03125):
        a,b=area(.5,.4,ratio)
        print(f" K=0.5  ell=0.4  r/ell={ratio:.5f}  relative cut error={b/a-1:.8f}")
        a0,b0=area(0.,.4,ratio)
        assert abs(b0/a0-1+ratio**2/18)<1e-10
    target=-4*pi/5
    print(f"Two sheets K=+/-0.5. Target difference / ell^4 -> {target:.9f}")
    for ell in (.4,.2,.1,.05):
        p=area(.5,ell,.01)
        m=area(-.5,ell,.01)
        x,y=((j-k)/ell**4 for j,k in zip(p,m))
        print(f" ell={ell:4.2f}   exact-area slope={x:.9f}   cut slope (r/ell=.01)={y:.9f}")
    assert abs(x-target)<1e-5 and abs(y-target)<.001
    print("PASS  Small-ball coefficient in this numerical check.")


if __name__=="__main__":
    tree_test()
    cut_test()
    capacity_test()
    curvature_test()
