"""Exact local symbols, a growing vacuum wave and a staggered alternative.
Standard library only. See WAVES.md. Integer arithmetic unless indicated.
"""
from itertools import product,combinations
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction as Q
import Movers as m
import corners as c
import rooms as r
I=m.I
s=m.s
O=m.O
alpha=(2,1,1,1)

def symbol(p,metric):
    # Use the independent quadratic curvature basis in Movers.py.
    for b in m.sym:
        a={u:sum(p[i]*p[j]*m.step((i,j),b,())[u] for i,j in m.sym) for u in m.curv}
        yield {(i,j):sum(m.entry(a,i,k,j,l)*metric[k][l] for k in I for l in I)
               for i,j in m.sym}

def diag(d):
    return tuple(tuple(v*int(i==j) for i in I) for j,v in enumerate(d))

def speeds():
    probes=[m.inc((1,0,0,0),i,d) for i in m.space for d in (-1,1)]
    probes.extend(m.inc(m.inc((5,0,0,0),i,3),j,4) for i,j in combinations(m.space,2))
    rows=[{(i,j):p[i]*p[j]*(1 if i==j else 2) for i,j in m.sym} for p in probes]
    assert m.rank(rows)==9 and all(m.rank(rows[:a]+rows[a+1:])==8 for a in range(9))
    assert all(sum(y[j,j]*s[j] for j in I)==0 for y in rows)
    assert all(m.rank(symbol(p,diag(s)))==4 for p in probes)
    assert m.rank(symbol((1,0,0,0),diag(s)))==6
    assert all(m.rank(symbol(p,diag((1,)*4)))==6 for p in probes)
    print('Nine independent cone conditions. Quotient ranks 4 on the nine nulls, 6 on pure time.')
    for d in ((0,0,0),(0,0,1),(1,-1,0),(1,-1,1)):
        rr=sum(x!=0 for x in d)
        assert m.rank(symbol((1,0,0,0),diag((1,*d))))==(0,3,4,6)[rr]
    from FaceGeometry import geometry
    def h(z,i,j):
        assert z[0]>=0
        return 3**z[0]*(-1)**(z[1]%2)*(int(i==j==2)-int(i==j==3))
    _,K,G=geometry(h)
    for t in range(9):
        z=(t,0,0,0)
        assert not any(G(z,i,j) for i in I for j in I)
        assert K(z,0,2,0,2)==-4*3**t
    print('Forward vacuum: K_02,02 at ticks 0 and 8:',K(O,0,2,0,2),K((8,0,0,0),0,2,0,2))

@lru_cache(None)
def impulse(b,d):
    # Input at doubled coordinate 0 for diagonal h and e_b+e_d otherwise.
    # Form all four second-difference terms of each dual loop directly.
    center=O if b==d else m.inc(m.inc(O,b),d)
    out=defaultdict(int)
    for i,j,a in product(I,repeat=3):
        if i==a or j==a:continue
        x,(k,l)=m.oriented(i,a)
        y,(n,o)=m.oriented(j,a)
        for u,v,e,f,sign in ((k,o,l,n,1),(k,n,l,o,-1),(l,o,k,n,-1),(l,n,k,o,1)):
            if (e,f) not in ((b,d),(d,b)):continue
            for du,dv in product((-1,1),repeat=2):
                z=m.inc(m.inc(center,u,-du),v,-dv)
                addr=m.inc(m.inc(z,i),j)
                assert all(w%2==0 for w in addr)
                t=tuple(w//2 for w in addr)
                out[t,i,j]+=alpha[i]*alpha[j]*x*y*s[a]*sign*du*dv*alpha[u]*alpha[v]
    out=c.clean(out)
    c.check(out)
    return out

def probe(w,r0,k):
    # Two active cuts meet here, the remaining directions are interior.
    w=r.sides(w)
    u=(r0+1)%8
    i,j=r0%4,u%4
    p=tuple((w[i] if r0>=4 else 0) if a==i else
            (w[j] if u>=4 else 0) if a==j else 2 for a in I)
    if k in (i,j):
        b=next(a for a in I if a not in (i,j))
        h=impulse(b,b)
        p=m.inc(p,k,-1)
    else:
        h=impulse(i,k)
        p=m.inc(p,i,-1)
    x=c.move(h,p)
    mag=r.room(x,w)[r0,k]
    assert 4%mag==0
    x=c.scale(4//mag,x)
    assert r.room(x,w)==c.scale(4,r.aim(r0,k))
    for e in r.E:
        if e not in (r0,u):
            assert not r.room(x,w,c.add(O,e%4,w[e%4] if e>=4 else -w[e%4]))
    return x

def stagger():
    # Check the ten step impulses, including gauge cancellation at all fine sites.
    for a,b in m.sym:impulse(a,b)
    for b in I:
        ans=[]
        for a in I:
            for sign in (-1,1):
                # Vector potential at e_b in doubled coordinates.
                # Component aa has its step origin at 0, off-diagonal at e_a+e_b.
                v=m.inc(m.inc(O,b),a,-sign)
                if b!=a:v=m.inc(m.inc(v,b,-1),a,-1)
                assert all(z%2==0 for z in v)
                ans.append(c.scale(sign*alpha[a]*(1+(a==b)),
                                   c.move(impulse(a,b),tuple(z//2 for z in v))))
        assert not c.combine(*ans)
    print('Staggered operator: symmetry and forward conservation on ten generators, four gauge inputs zero.')
    shapes=[*r.widths,*[w for w in product((4,5),repeat=4) if min(w)!=max(w) and sum(w)%2==0]]
    tests=[probe(w,e,k) for w,e,k in product(shapes,r.E,I)]
    swaps=sum(r.execute(x)[0] for x in tests)
    print('Staggered calibrations:',len(tests),'pulses, weight 4,',swaps,'controlled swaps reversed.')
    # lambda is 4 times the sum of squared half-angle sines.
    # Quarter-turn wave numbers give values 0,2,4 per axis.
    for vv in product((0,2,4),repeat=3):
        lam=sum(vv)
        u,v=Q(2),Q(3)
        e=4*(u-v)**2+lam*u*v
        for _ in range(40):
            u,v=(2-Q(lam,4))*u-v,u
            assert 4*(u-v)**2+lam*u*v==e
        if lam:assert 0<lam<16 and e>0
    print('Scalar recurrence energy invariant: 27 wave numbers, 40 rational updates each.')

def retarded():
    # A packet obstructed for compact forward steps. Clear denominators
    # before the finite retarded calculation. h, trace reversal and T use
    # the impulse addresses of this checker. U uses forward row addresses.
    hi=5
    src=c.scale(4**(hi+6),c.twice(0,2,0,2,O))
    c.check(src)
    force=defaultdict(int)
    for (x,i,j),value in src.items():
        if j<i:continue
        p=c.add(x,i,-1) if i==j else c.add(c.add(x,i,-1),j,-1)
        force[p,i,j]=value*s[i]*s[j]//(alpha[i]*alpha[j])
    rev={}
    lo=min(p[0] for p,i,j in force)
    for t in range(lo,hi):
        acc=defaultdict(int)
        for (p,i,j),v in force.items():
            if p[0]==t:acc[c.add(p,0),i,j]+=v
        for (p,i,j),v in rev.items():
            if p[0]==t-1:acc[c.add(p,0,2),i,j]-=4*v
            if p[0]!=t:continue
            q=c.add(p,0)
            acc[q,i,j]+=2*v
            for k,a in product(m.space,(-1,1)):acc[c.add(q,k,a),i,j]+=v
        assert all(v%4==0 for v in acc.values())
        rev.update({k:v//4 for k,v in acc.items() if v})
    tr=defaultdict(int)
    for (p,i,j),v in rev.items():
        if i==j:tr[p]+=s[i]*v
    h=defaultdict(int,rev)
    for p,t in tr.items():
        assert t%2==0
        for k in I:h[p,k,k]-=s[k]*(t//2)
    out=defaultdict(int)
    for (p,i,j),v in c.clean(h).items():
        for (q,a,b),y in impulse(i,j).items():
            assert q[0]>=-1
            z=tuple(x+w for x,w in zip(p,q))
            if z[0]<hi:out[z,a,b]+=v*y
    assert c.clean(out)==src
    assert any(v and p[0]==hi for (p,i,j),v in h.items())
    print('Retarded field: full source recovered exactly through tick',hi-1,'with a nonzero step tail.')

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    speeds()
    stagger()
    retarded()
