"""Exact arithmetic for FaceGeometry.md. Python 3, standard library only.

R and C use integer numerators with denominators q**3 and q**6.
"""
from functools import lru_cache
from itertools import product

cache = lru_cache(maxsize=None)
I = range(4)
s = (-1,1,1,1)
O = (0,0,0,0)
pairs = tuple(product(I, repeat=2))


def move(x,i,n=1):
    return x[:i]+(x[i]+n,)+x[i+1:]


def sample(x,dirs,q):
    for counts in product(range(q), repeat=len(dirs)):
        z = x
        for d,t in zip(dirs,counts):
            z = move(z,d,t)
        yield z


def tangent(i):
    return tuple(a for a in I if a!=i)


def geometry(h, stride=1):
    """Unreduced gap-free turn, loop, Ricci contraction and signed trace."""
    def gap(x,a,b,c):
        return h(x,a,c)+h(move(x,a,stride),b,c)-h(move(x,b,stride),a,c)-h(x,b,c)

    @cache
    def u(x,a,c,b):
        val = -gap(x,a,b,c)+gap(x,a,c,b)-gap(x,c,b,a)
        assert val%2==0
        return val//2

    @cache
    def loop(x,a,k,b,m):
        return u(x,a,b,m)+u(move(x,a,stride),k,b,m)-u(move(x,k,stride),a,b,m)-u(x,k,b,m)

    @cache
    def ric(x,i,j):
        return sum(s[a]*loop(x,a,i,a,j) for a in I)

    @cache
    def G(x,i,j):
        if i!=j:
            return ric(x,i,j)
        tr = sum(s[a]*ric(x,a,a) for a in I)
        assert tr%2==0
        return ric(x,i,j)-s[i]*(tr//2)
    return u,loop,G


def orient(i,l):
    a,k = (j for j in I if j not in (i,l))
    p = (i,a,k,l)
    sign = (-1)**sum(p[r]>p[t] for r,t in pairs if r<t)
    return a,k,sign


def contract(x,i,j,read):
    v = 0
    for l in I:
        if l==i or l==j:
            continue
        a,k,e = orient(i,l)
        b,m,f = orient(j,l)
        v += s[i]*s[j]*s[l]*e*f*read(x,l,a,k,b,m)
    return v


def filters(G,q):
    @cache
    def R(x,i,j):
        return sum(G(z,i,j) for z in sample(x,tangent(i),q))

    @cache
    def C(x,i,j):
        return sum(R(z,i,j) for z in sample(x,tangent(j),q))
    return R,C


def moments(G,q,x,i,j):
    # Diagonals use face moments. Mixed entries use volume moments.
    # Expand each triangular weight on the first and the next block.
    dirs = tangent(i) if i==j else tuple(I)
    transverse = tuple(k for k in I if k not in (i,j))
    total = 0
    for z in sample(x, dirs,q):
        for bits in product(range(2),repeat=len(transverse)):
            w, y = 1, z
            for k,b in zip(transverse,bits):
                c = z[k]-x[k]+1
                w *= q-c if b else c
                y = move(y,k,q*b)
            total += w*G(y,i,j)
    return total


def test(q):
    # A deterministic nonsymmetric step field with even entries.
    @cache
    def h(x,a,b):
        v = 7
        for n in x+(a,b):
            v = (1103515245*(v+n)+12345) % (1<<31)
        return 2*((v>>11)%31-15)

    u,K,G = geometry(h)
    R,C = filters(G,q)

    @cache
    def H(x,i,j):
        return sum(h(z,i,j) for z in sample(x,(i,j),q))
    U,L,_ = geometry(H,q)

    def rim(x,l,a,k,b,m):
        # Edge walks only, averaging over the third tangent coordinate.
        return sum(u(z,a,b,m)-u(move(z,k,q),a,b,m) for z in sample(x,(l,a),q)) + \
               sum(u(move(z,a,q),k,b,m)-u(z,k,b,m) for z in sample(x,(l,k),q))

    def paired(x,l,a,k,b,m):
        return sum(L(z,a,k,b,m) for z in sample(x,(l,l),q))

    for i,j in pairs:
        assert U(O,i,j,0) == sum(u(z,i,j,0) for z in sample(O,(i,j,0),q))
        assert R(O,i,j) == contract(O,i,j,rim)
        assert C(O,i,j) == contract(O,i,j,paired)
        assert C(O,i,j) == moments(G,q,O,i,j)
        assert C(O,i,j) == C(O,j,i)
    for a,k,b,m in product(I,repeat=4):
        assert L(O,a,k,b,m) == sum(K(z,a,k,b,m) for z in sample(O,(a,k,b,m),q))
    for F in (R,C):
        for j in I:
            assert sum(s[i]*(F(move(O,i,q),i,j)-F(O,i,j)) for i in I)==0
    asym = max(abs(R(O,i,j)-R(O,j,i)) for i,j in pairs)
    assert asym>0
    print("q",q,"loop, tensor, moments, conservation passed. Max abs R_ij-R_ji numerator",asym)


def resonance():
    def h(x,i,j):
        return (int(i==j==2)-int(i==j==3))*(0,1,0,-1)[(x[0]-x[1])%4]
    G = geometry(h)[2]
    R,C = filters(G,2)
    for t,x1 in product(range(2),repeat=2):
        x = (2*t,2*x1,0,0)
        phase = (-1)**(t+x1)
        for i,j in pairs:
            a = phase*(int(i==j==3)-int(i==j==2))
            assert G(x,i,j)==4*a and R(x,i,j)==2*8*a and C(x,i,j)==64*a
    print("q 2 alternating transverse contrast at origin: G -8, R -4, C -2")


def invisible():
    # Twice the scalar potential decomposed into temporal eigenmodes rho=0,4.
    def atom(x,rho):
        v = 1 if rho==0 else -((-1)**x[0])
        for p in x[1:]:
            v *= (0,1,0,-1)[p%4]
        return v

    @cache
    def field(x,i,j,rho):
        if i%2==j%2:
            return 0
        if i%2:
            return field(x,j,i,rho)
        k,l = 2-i,4-j
        w = (-1)**(i//2+j//2)*s[k]*s[l]
        return w*(atom(move(move(x,k),l),rho)-atom(move(x,k),rho)
                  -atom(move(x,l),rho)+atom(x,rho))

    def T(x,i,j):
        w = field(x,i,j,0)+field(x,i,j,4)
        assert w%2==0
        return w//2

    @cache
    def power(x,i,j,rho,n):
        if not n:
            return field(x,i,j,rho)
        # On spatially antiperiodic fields, Delta_k^2 = -2 E_k.
        return -2*sum(power(move(x,k),i,j,rho,n-1) for k in (1,2,3))

    def den(r):
        return r**4+40*r*r+144
    scale = 2*den(0)*den(4)

    @cache
    def h(x,i,j):
        value = 0
        for r in (0,4):
            w = [power(x,i,j,r,n) for n in range(4)]
            # (r+L)(r^2+40+L^2) divided by den(r) inverts r-L.
            value += den(4-r)*((r*r+40)*(r*w[0]+w[1])+r*w[2]+w[3])
        return value

    G = geometry(h)[2]
    R,C = filters(T,2)
    count = 0
    for x in product(range(2),range(4),range(4),range(4)):
        for i,j in pairs:
            assert G(x,i,j)==scale*T(x,i,j)
            assert abs(T(x,i,j))<=1
            if x[i]%2==0:
                assert T(x,i,j)==0
            count += 1
    assert R(O,0,1)==0 and C(O,0,1)==4 and moments(T,2,O,0,1)==4
    print("q 2 hidden mode:",count,"exact ordered geometric entries.")
    print("All aligned boundary tractions vanish pointwise. C_01 at origin = 4/64 = 1/16.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    for q in (2,3):
        test(q)
    resonance()
    invisible()
