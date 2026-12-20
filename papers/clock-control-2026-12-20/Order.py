"""Staggered common cuts, local reciprocity, and the stability threshold.
Pure integer calculations. Read ORDER.md. Run python -B Order.py.
"""
from collections import defaultdict
from itertools import product
from fractions import Fraction
from functools import lru_cache
import CutsAudit as c
from Movers import oriented

I=range(4)
Z=(0,)*4
D=(-1,1,1,1)
A=(2,1,1,1)
def neg(z):return tuple(-v for v in z)
def bump(z,d):return tuple(v+w for v,w in zip(z,d))
def factor(i,j):return 1 if i==j else 2

def cuts():
    forward=[(6,*z) for z in product((-5,5),repeat=3) if z[0]*z[1]*z[2]>0]
    assert len(forward)==4
    for a,b in product(I,repeat=2):
        assert sum(g[a]*g[b] for g in forward)==(0 if a!=b else 144 if a==0 else 100)
    # Orthogonal columns give |z_0| <= 2, |z_i| <= 12/5.
    pts=[z for z in product(range(-2,3),repeat=4)
         if sum(z)%2==0 and all(abs(c.dot(g,z))<=12 for g in forward)]
    assert len(pts)==41
    for i,j in c.sym:
        rows={r for z in pts for r in c.fields(i,j,z)}
        result=c.check(i,j,rows)
        assert result==((60,54,6) if i==j else (49,47,2))
    print("Four forward clocks with reciprocal support. 41 offsets.")
    print("Four diagonal checks (60,54,6), six mixed (49,47,2).")

@lru_cache(None)
def response(p,alpha,i,j):
    # W_ij at a site as a functional of symmetric step components
    # at displacements from that site in doubled coordinates.
    out=defaultdict(int)
    for a in I:
        if a in (i,j):continue
        x,(k,l)=oriented(i,a)
        y,(m,n)=oriented(j,a)
        for u,v,b,d,s in ((k,n,l,m,1),(k,m,l,n,-1),(l,n,k,m,-1),(l,m,k,n,1)):
            for du,dv in product((-1,1),repeat=2):
                z=c.add(c.add(Z,u,du),v,dv)
                assert c.blank(c.parity(i,j),z)==c.parity(b,d)
                out[z,min(b,d),max(b,d)]+=p[a]*x*y*alpha[u]*alpha[v]*s*du*dv
    return {k:v for k,v in out.items() if v}

def reciprocity():
    for alpha in [A,(3,2,5,7)]:
        for a in I:
            p=c.add(Z,a,1)
            for i,j in c.sym:
                mat=response(p,alpha,i,j)
                if i==j:assert (Z,i,j) not in mat
                for (z,b,d),v in mat.items():
                    assert factor(i,j)*v==factor(b,d)*response(p,alpha,b,d)[neg(z),i,j]
                if i==j and i!=a:
                    j2,k=[b for b in I if b not in (i,a)]
                    assert mat[c.add(Z,k,2),j2,j2]==-alpha[k]**2
    # Delayed law samples W two half-time units in the past.
    # W22 at tick two responds to a unit h11 at zero, not conversely.
    step=c.add(Z,0,2)
    u=response(D,A,2,2)[neg(step),1,1]
    v=response(D,A,1,1).get((c.add(Z,0,6),2,2),0)
    assert (u,v)==(-4,0)
    print("Four generators, two scale choices: all transpose weights matched.")
    print("Unit rectangle, one-tick delay: directed coefficients",u,v)

def calc(p,alpha,h,x,i,j):
    return sum(t*h(b,d,bump(x,z)) for (z,b,d),t in response(p,alpha,i,j).items())

def electric(h,x,alpha):
    return sum(v*h(b,d,bump(x,r))*alpha[0]**2//4
               for (r,b,d),v in c.loop(0,1,0,1).items() if b==d==1)

def edge():
    # p=(-1,3,3,3), all scales one. Spatial symbol (2i,2i,2i).
    P=(-1,3,3,3)
    scale=(1,1,1,1)
    amp=((1,-2,1),(-2,1,1),(1,1,-2))
    assert all(sum(r)==0 for r in amp) and sum(amp[i][i] for i in range(3))==0
    def h(i,j,x):
        if i*j==0:return 0
        assert sum(x)%2==0 and x[0]%2==0
        return (x[0]//2)*(-1)**((sum(x)//2)%2)*amp[i-1][j-1]
    for t in range(-3,9):
        for i,j in c.sym:
            z=c.add(c.parity(i,j),0,2*t)
            assert calc(P,scale,h,z,i,j)==0
        assert electric(h,c.add(Z,0,2*t),scale)==4*t*(-1)**(t%2)
    print("Marginal corner: all ten vacuum entries vanish, electric curvature amplitude 4*abs(tick).")

def auxiliary():
    # Pairs denote a + b sqrt(5). Check the exact geometric inverse,
    # the three uncharged shifts and the offending impulse in section 4.
    w=(10,12,12,12)
    def plus(x,y):return (x[0]+y[0],x[1]+y[1])
    def times(x,y):return (x[0]*y[0]+5*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
    lam=(Fraction(3,2),-Fraction(1,2))
    v=(0,Fraction(1,5))
    assert plus(times(lam,lam),times((-3,0),lam))==(-1,0)
    assert times(plus((3,0),times((-2,0),lam)),v)==(1,0)
    q=c.add(w,0,2)
    assert sorted(c.dot((6,*s),q) for s in product((-5,5),repeat=3)
                  if s[0]*s[1]*s[2]>0)==[12,12,12,252]
    row=response(D,A,2,2)
    assert all(max(map(abs,z))<=2 for z,b,d in row)
    assert row[bump(q,neg(w)),1,1]==-4
    assert times((-4,0),times(v,lam))==(2,-Fraction(6,5))
    print("Auxiliary model: ranks 12 12 12 252. Distant response 2 - 6 sqrt(5)/5.")

def test_modes():
    # Identity and failures for the scalar recurrence.
    for a in [Fraction(-1,4),Fraction(0),Fraction(1,4),Fraction(3,4),Fraction(1),Fraction(5,4)]:
        u,v=Fraction(1),Fraction(0)
        for n in range(1,21):
            assert (u-v)**2+4*a*u*v==1
            if a<=0 or a>=1:assert abs(u)>=n
            u,v=(2-4*a)*u-v,u
    print("Six parameters, 20 updates per mode. Both growth thresholds included.")

if __name__=="__main__":
    if not __debug__:raise SystemExit("Enable assertions.")
    cuts()
    reciprocity()
    edge()
    auxiliary()
    test_modes()
