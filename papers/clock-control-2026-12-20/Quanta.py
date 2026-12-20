"""Exact tests for Quanta.md in the staggered WAVES model. Python 3.10+."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from math import comb
import waves as w

axes = (1, 2, 3)
entries = [(i, j) for i in axes for j in axes if i <= j]


def modes():
    # Spatial frequency ell = 8. Arrays refer to the impulse origin
    # used by waves.py, which includes the off-diagonal half shifts.
    for pol in ({(1,1):1, (2,2):1, (3,3):-2, (1,2):1},
                {(1,3):-1, (2,3):1}):
        # Forward free wave and response to a pulse of strength 4.
        for driven in (0, 1):
            def q(t):
                return 0 if driven and t <= 0 else (0,1,0,-1)[t%4]
            def sign(x,y):
                return 1-2*((x+y)%2)
            for n in range(-2,8):
                for x,y,z in product(range(2),repeat=3):
                    got=defaultdict(int)
                    for ij,a in pol.items():
                        for ((dt,dx,dy,dz),i,j),v in w.impulse(*ij).items():
                            got[i,j]+=a*v*sign(x-dx,y-dy)*q(n-dt)
                    for i,j in product(range(4),repeat=2):
                        ij=tuple(sorted((i,j)))
                        # Registered output for off diagonals is at
                        # the opposite half shift to the impulse.
                        phase=sign(x-int(i in (1,2)),y-int(j in (1,2) and j!=i))
                        assert got[i,j]==4*driven*int(n==0)*pol.get(ij,0)*phase
                    if not (driven and n==0):
                        assert -4*(q(n+1)-2*q(n)+q(n-1))==8*q(n)
    for ell in range(1,13):
        c=1-F(ell,8)
        s2=1-c*c
        assert s2>0
        a,b,x,y=map(F,(1,2,3,5))
        flux=2*(a*y-b*x)
        for n in range(30):
            p=2*(c*b-a)
            assert p*p+4*s2*b*b==4*(b-a)**2+ell*a*b
            f,g=F(n%5-2),F(2-n%3)
            u,v=2*c*b-a+f/4,2*c*y-x+g/4
            assert 2*(b*v-u*y)-flux==(b*g-f*y)/2
            a,b,x,y=b,u,y,v
            flux=2*(a*y-b*x)
    print("Two real polarizations at (pi,pi,0): free and driven, 5120 registered entries.")
    print("Flux with sources and invariant identity: 12 parameters, 30 steps each.")


def plus(*terms):
    out=defaultdict(int)
    for a,t in terms:
        for k,v in t.items():out[k]+=a*v
    return {k:v for k,v in out.items() if v}


def offset(x,i,d):
    return tuple(a+d*(k==i) for k,a in enumerate(x,1))


def diff(t,i):
    return plus(*[(s,{offset(x,i,-s):v for x,v in t.items()}) for s in (-1,1)])


def ell(t):
    return plus(*[(-1,diff(diff(t,i),i)) for i in axes])


def r(t,i,j):
    return plus((1,diff(diff(t,i),j)),(int(i==j),ell(t)))


def compact():
    # Compact symmetric, transverse and traceless stress impulse.
    # Sites use doubled spatial coordinates, no wrapping.
    delta={(0,0,0):1}
    src={(i,j):plus((2,r(r(delta,j,2),i,2)),(-1,r(r(delta,2,2),i,j)))
         for i,j in entries}
    assert not plus(*[(1,src[i,i]) for i in axes])
    for i in axes:
        assert not plus(*[(1,diff(src[tuple(sorted((i,j)))],j)) for j in axes])
    hi=5
    scale=4**(hi+1)
    out=defaultdict(int)
    def origin(x,i,j):
        shifts=[int(i!=j and k in (i,j)) for k in axes]
        assert all((a-b)%2==0 for a,b in zip(x,shifts))
        return tuple((a-b)//2 for a,b in zip(x,shifts))
    for i,j in entries:
        for x,v in src[i,j].items():
            base=origin(x,i,j)
            target=tuple(a+int(k in (i,j))
                         for k,a in enumerate(base,1))
            for a,b in set(((i,j),(j,i))):out[(0,)+target,a,b]-=scale*v
        prev,now={},{}
        for n in range(hi+2):
            if n>0:
                for x,v in now.items():
                    base=(n,)+origin(x,i,j)
                    for (u,a,b),wgt in w.impulse(i,j).items():
                        if u[0]+n<=hi:
                            out[tuple(p+q for p,q in zip(base,u)),a,b]+=wgt*v
            nxt=plus((8,now),(-4,prev),(-1,ell(now)),(scale*int(n==0),src[i,j]))
            if n>hi:break
            assert all(v%4==0 for v in nxt.values())
            nxt={x:v//4 for x,v in nxt.items()}
            if n and i==j==2:
                front=(2*(n+1),0,0)
                outer=(2*(n+2),0,0)
                assert now[front]==scale//4**n
                assert all(sum(map(abs,p))<=2*(n+1) for p in now)
                assert -4*(nxt.get(outer,0)-2*now.get(outer,0)+prev.get(outer,0))==-scale//4**n
            prev,now=now,nxt
    assert not any(out.values())
    print("Compact TT pulse: all registered components match through tick 5.")
    print("Outer K_02,02 at distance n+2:",*(str(-F(1,4**n)) for n in range(1,hi+1)))


def cutoff():
    # Unnormalized number basis. |n> has squared norm prod(n_i!).
    # Thus creation has weight 1 and annihilation has weight n_i.
    L=2
    states=[n for n in product(range(L+1),repeat=2) if sum(n)<=L]
    assert len(states)==comb(L+2,2)==6
    def ladder(i,step,t):
        ans={}
        for n,a in t.items():
            m=(n[0]+step*int(i==0),n[1]+step*int(i==1))
            if m in states:ans[m]=a*(n[i] if step<0 else 1)
        return ans
    def q0(t):return plus((F(1,2),ladder(0,-1,t)),(F(1,2),ladder(0,1,t)))
    def q1_over_i(t):return plus((F(-1,2),ladder(0,-1,t)),(F(1,2),ladder(0,1,t)))
    responses={}
    for n in states:
        v={n:1}
        for i,j in product(range(2),repeat=2):
            f=ladder(i,-1,ladder(j,1,v))
            g=ladder(j,1,ladder(i,-1,v))
            lhs=plus((1,f),(-1,g))
            rhs=plus((int(i==j),v)) if sum(n)<L else plus((-1,g))
            assert lhs==rhs
        # 8*(i/2)[Q_1,Q_0] is the next-tick electric susceptibility.
        t=plus((-4,q1_over_i(q0(v))),(4,q0(q1_over_i(v))))
        assert set(t)<={n}
        responses[n]=t.get(n,0)
    assert responses=={(0,0):2,(0,1):2,(1,0):2,(0,2):0,(1,1):-2,(2,0):-4}
    assert sum(responses.values())==0
    assert q0(q0({(0,0):1}))[0,0]==F(1,4)
    # The ordinary first-tick commutator kernel is zero at (3,0,0)
    # on an 8 by 2 by 2 torus. Only the occupied mode survives on top.
    periods=(8,2,2)
    vol=8*2*2
    def spread(t):
        u=defaultdict(int)
        for x,v in t.items():
            for i in (0,2):
                u[x]+=2*v
                for d in (-1,1):
                    y=x[:i]+((x[i]+d)%periods[i],)+x[i+1:]
                    u[y]-=v
        return u
    assert spread(spread({(0,0,0):1}))[3,0,0]==0
    assert comb(2*(vol-1)+L,L)==2016
    local=F(8**2,6*vol)*(-1)**3*F(responses[2,0],4)
    assert local==F(1,3)
    print("Two oscillators, 6 states. Next-tick electric slopes:",*(str(responses[n])
          for n in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))))
    print("Full torus, 2016 states: remote commutator in the interior 0, occupied top =",local)


if __name__=="__main__":
    if not __debug__:raise SystemExit("Enable assertions.")
    modes()
    compact()
    cutoff()
