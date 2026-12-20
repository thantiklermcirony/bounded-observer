"""Exact infinite-web checks for Relay.md. Run python -B Relay.py."""
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction as Q
from itertools import permutations
from math import comb
from Order import I, Z, response, c
from Plane import apply, bare, source_site, check_source
from Ray import e, S, mono, add, prod, scale, diff
import corners

def kernel(r,p1):
    a,b,c0=(scale(diff(i),w) for i,w in zip(e[1:],r))
    return scale(prod(add(a,b),add(a,c0)),p1)

def tensor():
    # Exact doubled-cell identities before substituting a time operator.
    for alpha,p in [((2,1,1,1),(Q(-2,3),1,1,1)),((3,1,4,2),(Q(-4,7),2,3,5))]:
        J=apply({ij:response((1,0,0,0),alpha,*ij) for ij in c.sym},
                {(source_site,2,3):1})
        div=defaultdict(int)
        for (x,i,j),v in J.items():
            for b,d in {(i,j),(j,i)}:
                for s in [-1,1]:
                    div[c.add(x,b,-s),d]+=s*alpha[b]*v
        assert not any(div.values())
        C=Q(1,p[1]*p[2]*p[3])
        N=defaultdict(Q)
        for (x,i,j),v in J.items():
            N[x,i,j]+=C*p[i]*p[j]*v
            if i==j:
                for k in I:
                    N[x,k,k]-=C*p[k]*p[i]*v/2
        N={k:v for k,v in N.items() if v}
        lhs=apply({ij:response(p,alpha,*ij) for ij in c.sym},N)
        rhs=defaultdict(Q)
        for (x,i,j),v in J.items():
            for k in I:
                for s,a in [(-2,1),(0,-2),(2,1)]:
                    rhs[c.add(x,k,s),i,j]+=v*a*alpha[k]**2*p[0]/p[k]
        assert lhs=={k:v for k,v in rhs.items() if v}
        y=apply({(2,3):response((1,0,0,0),alpha,2,3)},N)
        r=[Q(alpha[i]**2,p[i]) for i in (1,2,3)]
        assert y=={(tuple(i-2*j for i,j in zip(source_site,k)),2,3):v
                   for k,v in kernel(r,p[1]).items()}
    print("Two full source and response identities passed in doubled cells.")
    J=apply(bare,{(source_site,2,3):1})
    assert len(J)==15 and check_source(J)
    T={}
    for (x,i,j),v in J.items():
        z=tuple((x[k]+int(k==i)+int(k==j))//2 for k in I)
        T[z,i,j]=T[z,j,i]=v
    assert len(corners.positions(T))==8
    corners.stream([T])

def proxy(r,g):
    # Normalize away the common prefactor p1 / alpha0^2.
    src=kernel(r,1)
    B=add(*(scale(diff(i),Q(x,4)) for i,x in zip(e[1:],r)))
    symbol=add(diff(e[0]),prod(B,add(mono(Z,-1),scale(diff(S),-4*g))))
    assert symbol.pop(e[0])==1
    edges={tuple(a-v for a,v in zip(e[0],k)):-w for k,w in symbol.items()}
    for t,x,y,z in edges:
        assert t>=0 and 18*t-5*(x+y+z)>0
        assert all(6*t+5*(i-j-k)>=0 and t+i-j-k>=0
                   for i,j,k in permutations((x,y,z)))
    # No spatial cut. Recursive calls strictly decrease summed rank.
    @lru_cache(None)
    def get(t,x,y,z):
        if t<1 or 18*t-5*(x+y+z)<8:
            return 0
        a=src.get((0,-x,-y,-z),0) if t==1 else 0
        for (m,i,j,k),v in edges.items():
            prev=get(t-m,x-i,y-j,z-k)
            if prev:
                a+=v*prev
        return a
    return get

def vacuum():
    # A cyclic one-excitation channel, with the vacuum fixed.
    # For a kick exp(-i lambda X_i) the tangent vector is -i |i>.
    def response_at(i,j,n):
        return int(2*((-1j)*1j**n).real) if (i+n)%3==j else 0
    assert all(response_at(i,(i+1)%3,1)==2 and
               response_at(i,(i-1)%3,1)==0 for i in range(3))
    print("Unitary stationary counterexample. First cyclic products 8 and 0.")

def ports():
    C=(2,-1,-1)
    D=(1,-1,0)
    B=(1,-2,-1)
    total=0
    for r in [(1,1,1),(1,2,3),(3,1,2),(2,3,1)]:
        for g in [Q(-1,96),Q(-1,64),Q(0),Q(1,64),Q(-1,3)]:
            get=proxy(r,g)
            x,y,z=r
            amps=[get(1,*(v-w for v,w in zip(target,source)))
                  for source in [(0,0,0),B] for target in [C,D]]
            assert amps==[g*x**3,x*y+2*g*x*x*z,x*y,y*z]
            for a,b,c0,d in [(1,1,1,1),(-2,3,4,7),(5,1,-2,-1)]:
                ac,ad,bc,bd=[v*u for v,u in zip(amps,(a*c0,a*d,b*c0,b*d))]
                p=ac*bd
                h=ad*bc-2*p
                assert h!=0 and Q(p,h)==g*x*z/y
                total+=1
            get.cache_clear()
    print(total,"four-port algebra checks including anisotropy and signed gains.")


def compact():
    # First rank test. The first spatial weight is the largest.
    count=0
    for n in range(1,5):
        for y in range(1,n+1):
            for z in range(1,n+1):
                for g in [Q(-1,4*(n+y+z)),Q(0),Q(1,32)]:
                    get=proxy((n,y,z),g)
                    a=get(1,2,-1,-1)
                    b=get(1,-1,1,0)
                    c0=get(1,-1,0,1)
                    assert (a,b,c0)==(g*n**3,y*(n+g*y*z),z*(n+g*y*z))
                    assert get(1,-2,1,1)==0 and (a*b*c0!=0)==bool(g)
                    count+=1
                    get.cache_clear()
    print(count,"short triangle checks. Reverse leading coefficient zero.")

def axis(n,q):
    a=Q(1,4)-2*q
    return sum(comb(n,k)*comb(n-k,k)*a**(n-2*k)*q**(2*k)
               for k in range(n//2+1))

def face(n,q):
    return q**(n-1)*((2*n-1)+(28*n+18)*q+(2*n+3)*q*q)

def joint():
    # Construct finite impulse records. Use arbitrary integer origin offsets
    # and one factor for each source and detector. No pair-specific delay.
    import Array
    C,D,B=(2,-1,-1),(1,-1,0),(1,-2,-1)
    def conv(x,y):
        out=defaultdict(Q)
        for t,a in x.items():
            for k,b in y.items():
                out[t+k]+=a*b
        return {i:v for i,v in out.items() if v}
    count=0
    for d in map(Q,("-1/16","-1/24","0","1/24","1/16")):
        get=proxy((1,1,1),d/4)
        seqs=[]
        for i,(origin,a) in enumerate([((0,0,0),{-3:Q(-2),-2:1}),(B,{7:3,10:-4})]):
            for dest,b in [(C,{3:5,4:-1}),(D,{-5:-3,-4:2})]:
                k=tuple(x-y for x,y in zip(dest,origin))
                r={t:Q(get(t,*k),4) for t in range(1,6)}
                seqs.append(conv(conv(a,r),b))
        ac,ad,bc,bd=seqs
        p=conv(ac,bd)
        r=conv(ad,bc)
        shift=min(u for u in set(p)|set(r) if r.get(u,0)!=2*p.get(u,0))
        obs=p.get(shift,0)
        recovered=4*Q(obs,r.get(shift,0)-2*obs)
        assert recovered==d
        for n in range(8):
            for jitter in [True,False]:
                data=Array.products(Array.records(d,n,jitter))
                assert Array.accepts(data,recovered)
                assert not Array.accepts(data,-d if d else Q(1,24))
                count+=1
        get.cache_clear()
    print(count,"delayed local predictions matched array records and rejected a rival.")

def loops():
    for q in [Q(0),Q(-1,96),Q(-1,64),Q(1,64)]:
        get=proxy((1,1,1),q)
        for n in range(2,8):
            for t,x,y,w in [(n-1,n,0,axis(n-2,q)),(n,0,n,-4*axis(n-1,q)),
                            (1,-n,-n,face(n,q))]:
                assert all(not get(i,x,y,0) for i in range(t))
                assert get(t,x,y,0)==w,(n,q,t,x,y,get(t,x,y,0),w)
            for x,y,m in [(-n,0,n-1),(0,-n,n-1),(n,n,2*n-1)]:
                assert all(not get(i,x,y,0) for i in range(m))
            val=-axis(n-2,q)*axis(n-1,q)*face(n,q)/16
            assert (val!=0)==bool(q)
            if q==Q(-1,96):
                print("n",n,"forward",2*n,"reverse at least",4*n-3,
                      "forward product %.10g"%float(val))
        get.cache_clear()
    print("24 triangles. First coefficients, zero windows and path weights checked.")

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    tensor()
    vacuum()
    ports()
    compact()
    loops()
    joint()
