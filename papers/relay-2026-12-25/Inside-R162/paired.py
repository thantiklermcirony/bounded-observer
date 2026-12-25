"""R162. Integer commutators on real models. The experiment is synthetic."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations

def combine(*terms):
    out=defaultdict(int)
    for a,x in terms:
        for k,w in x.items():out[k]+=a*w
    return {k:v for k,v in out.items() if v}

def mul(a,b):
    cols=defaultdict(list)
    for (k,j),v in b.items():cols[k].append((j,v))
    out=defaultdict(int)
    for (i,k),u in a.items():
        for j,v in cols[k]:out[i,j]+=u*v
    return {k:v for k,v in out.items() if v}

def bracket(a,b):return combine((1,mul(a,b)),(-1,mul(b,a)))
def dot(a,b):return sum(v*b.get(k,0) for k,v in a.items())
def norm(a):return dot(a,a)
def proj(v):return {(i,j):a*b for i,a in enumerate(v) for j,b in enumerate(v) if a*b}

def axes(d,n):
    def toggle(k):
        return {(i^(2<<k),i):(-1)**((i//2) % (1<<k)).bit_count() for i in range(n)}
    return [toggle(k) for k in range(d+1)]

def slopes(C,rho):
    for i in range(len(C)):
        yield C[i],1
        for j in range(i):
            for s in (-1,1):yield combine((1,C[i]),(s,C[j])),2

def residual(c,x,g):
    u=bracket(c,x)
    return combine((1,bracket(c,bracket(c,u))),(-4*g,u))

def read(C,rho):
    for c,g in slopes(C,rho):
        u=bracket(c,rho)
        v=bracket(c,u)
        w=bracket(c,v)
        assert norm(u)>0 and norm(v)==4*g*norm(u)
        assert norm(u)*norm(w)==norm(v)**2
        assert all(not residual(c,bracket(a,rho),g) for a in C)

def solve(C,B,rho):
    # Use real commutators throughout, dropping known powers of -i.
    m=[combine((F(1,4),bracket(bracket(B,a),a))) for a in C]
    z={}
    for i,j in combinations(range(len(C)),2):
        q=combine((1,m[i]),(-1,m[j]))
        rows=[rho,bracket(C[i],rho),bracket(C[j],rho)]
        def gram(U,V):
            return sum(dot(bracket(U,r),bracket(V,r)) for r in rows)
        A=C[i]
        E=combine((-1,C[j]))
        aa,ae,ee=gram(A,A),gram(A,E),gram(E,E)
        aq,eq=gram(A,q),gram(E,q)
        det=aa*ee-ae**2
        assert det>0
        a=F(ae*eq-ee*aq,det)
        b=F(ae*aq-aa*eq,det)
        assert z.setdefault(i,a)==a and z.setdefault(j,b)==b
        assert not gram(combine((1,q),(a,A),(b,E)),combine((1,q),(a,A),(b,E)))
    D=combine((1,B),*((-z[i],a) for i,a in enumerate(C)))
    M=combine((F(1,4),bracket(bracket(D,C[0]),C[0])))
    return tuple(int(z[i]) if z[i].denominator==1 else z[i] for i in range(len(C))),norm(bracket(bracket(D,M),rho))

def model(d):
    n=2**(d+2)
    gamma,*C=axes(d,n)
    X={(i^1,i):1 for i in range(n)}
    Z={(i,i):(-1)**i for i in range(n)}
    M=mul(gamma,Z)
    rho=proj([(13*i+7)%17-8 for i in range(n)])
    read(C,rho)
    z=(2,-1,3)[:d]
    P=combine(*zip(z,C))
    base=combine((1,M),(1,P))
    good=combine((1,base),(1,Z))
    bad=combine((1,base),(1,X))
    assert all(bracket(good,a)==bracket(bad,a) for a in C)
    # The finite alphabet proof uses a perpendicular spatial combination.
    # Here W is left unnormalized, W^2=(z[0]^2+z[1]^2)I.
    W=combine((-z[1],C[0]),(z[0],C[1]))
    one={(i,i):1 for i in range(n)}
    assert mul(W,W)==combine((z[0]**2+z[1]**2,one))
    J=combine((1,Z),(-1,M),(-1,P))
    for i,a in enumerate(C):
        assert mul(good,a)==combine((1,mul(a,J)),(2*z[i],one))
        assert mul(J,a)==combine((1,mul(a,good)),(-2*z[i],one))
    assert mul(J,W)==mul(W,good) and not bracket(good,J)
    assert bracket(bad,combine((1,X),(-1,M),(-1,P)))
    # Arbitrary powers of B use one reference in the span. Check a finite grid.
    powers=[one]
    for i in range(6):powers.append(mul(good,powers[-1]))
    for i in range(6):
        for j in range(6):
            def state(a,b):
                return mul(powers[a],mul(W,mul(powers[b],mul(W,rho))))
            assert mul(J,state(i,j))==state(i,j+1)
            assert mul(good,state(i,j))==state(i+1,j)
    print("Both rest-power recurrences passed on 36 pairs.")
    g=solve(C,good,rho)
    h=solve(C,bad,rho)
    assert g==(z,0) and h[0]==z and h[1]>0
    print(d,"axes,",n,"states, recovered",g[0],"in both models")
    print("Squared residuals before normalizing the vector:",g[1],h[1])

def outsider():
    # A third eigenvalue gives the same distance to one sign but a new gap to the other.
    A={(0,0):-1,(1,1):1,(2,2):3}
    C={(1,2):1,(2,1):1}
    rho=proj([1,1,0])
    assert not residual(A,rho,1)
    out=residual(A,bracket(C,rho),1)
    assert norm(out)==2*(4**3-4*4)**2
    print("First gap residual zero, descendant squared residual",norm(out))

if __name__=="__main__":
    if not __debug__:raise RuntimeError('Enable assertions')
    for d in [2,3]:model(d)
    outsider()
    print("PASS. Operator and Gram identities on fixed invented inputs.")
