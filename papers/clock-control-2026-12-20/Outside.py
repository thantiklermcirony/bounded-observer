"""Symbolic and rational checks for Outside.md. Python standard library."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial

# Polynomials in d_t, d_1, d_2, d_3, ell. Put the selected axis along 1.
one = {(0,)*5: 1}
var = [{tuple(int(i==j) for i in range(5)):1} for j in range(5)]


def add(*terms):
    d = {}
    for f in terms:
        for p,v in f.items():
            d[p] = d.get(p,0)+v
    return {p:v for p,v in d.items() if v}


def mul(*terms):
    d = one
    for f in terms:
        if isinstance(f,int):
            f = {(0,)*5:f}
        c = {}
        for p,v in f.items():
            for u,l in d.items():
                j = tuple(a+b for a,b in zip(p,u))
                c[j] = c.get(j,0)+l*v
        d = {p:v for p,v in c.items() if v}
    return d


def adj(f):
    return {p:v*(-1)**sum(p[:4]) for p,v in f.items()}


def symbol(f,omega,k,ell):
    # Evaluate even-order operators on exp(i k.x - i omega t).
    args = [-omega]+list(k)+[ell]
    total = 0
    for p,v in f.items():
        assert sum(p[:4])%2 == 0
        term = (-1)**(sum(p[:4])//2)*v
        for a,n in zip(args,p):
            term *= a**n
        total += term
    return total


def metric():
    d,ell = var[:4],var[4]
    eta = (-1,1,1,1)
    t = d[0]
    b = [{},ell,{},{}]
    sp,all4 = range(1,4),range(4)
    B = mul(ell,d[1])
    D = add(*(mul(d[i],d[i]) for i in sp))
    L = add(mul(t,t),mul(-1,D))
    phi = add(one,B)
    # Doubled stress, compact metric and gauge source, with f factored out.
    S,H = {},{}
    S[0,0],H[0,0] = mul(2,D,phi),mul(-1,phi)
    for i in sp:
        S[0,i] = S[i,0] = mul(-1,t,add(mul(d[i],add(mul(2),B)),mul(b[i],D)))
        H[0,i] = H[i,0] = mul(-1,t,b[i])
        for j in sp:
            S[i,j] = mul(t,t,add(mul(2*(i==j)),mul(b[i],d[j]),mul(b[j],d[i])))
            H[i,j] = mul(-int(i==j),phi)
    Xi = [mul(t,add(mul(2),B))]+[mul(t,t,b[i]) for i in sp]
    tr = add(mul(L,phi),mul(2,t,t))
    assert add(*(mul(eta[i],S[i,i]) for i in all4)) == mul(2,tr)
    for j in all4:
        assert not add(*(mul(d[i],S[i,j]) for i in all4))
        for i in all4:
            rhs = add(mul(eta[i]*eta[j],S[i,j]),mul(-eta[i]*(i==j),tr))
            assert add(mul(L,H[i,j]),mul(d[i],Xi[j]),mul(d[j],Xi[i])) == rhs
    print("All four divergences and all sixteen metric identities as polynomials.")
    # S^* : S and tr(S)^* tr(S), with the factor of four retained.
    X4 = add(*(mul(eta[i]*eta[j],adj(S[i,j]),S[i,j]) for i,j in product(all4,repeat=2)))
    Y = mul(tr,adj(tr))
    q,w,p = mul(-1,D),mul(-1,t,t),mul(-1,B,B)
    X40 = add(mul(4,L,L),mul(8,w,w),
              mul(2,L,add(mul(add(mul(2,q),mul(-1,w)),p),mul(-1,w,ell,ell,q))))
    assert X4 == X40
    assert Y == add(mul(add(L,mul(-2,w)),add(L,mul(-2,w))),mul(L,L,p))
    for k in ((1,2,2),(2,3,6),(3,4,0)):
        v = sum(a*a for a in k)
        omega = {9:3,49:7,25:5}[v]
        assert symbol(X4,omega,k,7) == 8*v*v
        assert symbol(Y,omega,k,7) == 4*v*v
    for h in range(1,8):
        for l in (Q(1,17),Q(2,13)):
            p0 = ((0,h,h),0)
            p1 = ((0,h,0),h)
            # For the trace-free ray |k|^2=3h^2, use a formal sqrt(3) in k_2.
            def test_ray(f):
                assert all(p[2]%2==0 for p in f if p[1]==p[3]==0)
                return symbol({p:v*3**(p[2]//2) for p,v in f.items()},p1[1],p1[0],l)
            assert symbol(X4,p0[1],p0[0],l) == 16*h**4
            assert symbol(Y,p0[1],p0[0],l) == 4*h**4
            assert test_ray(X4) == 4*h**4*(6-3*l*l*h*h)
            assert test_ray(Y)==0
    print("Both off-shell contraction polynomials and the three measuring rays verified.")

def timing():
    # U4/16 is monic. On [-1,1], sign(U4(x)) is the sign of sin(5 theta)
    # for x=cos(theta). Its moments through order three are zero.
    # Verify these facts directly in the rational extension Q(sqrt(5)).
    def add2(*x):
        return tuple(sum(t) for t in zip(*x))
    def mul2(x,y):
        a,b=x
        c,d=y
        return (a*c+5*b*d,a*d+b*c)
    def power2(x,n):
        out = (Q(1),Q(0))
        for _ in range(n):
            out = mul2(out,x)
        return out
    def sign_moment(j):
        if j%2:
            return (Q(0),Q(0))
        a,b=(Q(-1,4),Q(1,4)),(Q(1,4),Q(1,4))
        return mul2((Q(2,j+1),0),add2((1,0),mul2((2,0),power2(a,j+1)),
                                        mul2((-2,0),power2(b,j+1))))
    assert all(sign_moment(j)==(0,0) for j in range(4))
    assert sign_moment(4) == (Q(1,8),Q(0))
    print("Absolute integral of the monic fourth-degree lag weight is exactly 1/8.")

    # Six-shell result. Each of twelve projected shifts is uniform in [-1/120,1/120].
    def abs_moment(p):
        return Q(2*factorial(p)*sum((-1)**j*comb(12,j)*(6-j)**(12+p)
                                     for j in range(7)),60**p*factorial(12+p))
    assert abs_moment(0)==1 and abs_moment(2)==Q(1,3600)
    b = [Q(comb(7,p)*sum((-1)**j*comb(8,j)*(4-j)**(7-p)
                           for j in range(5)),factorial(7)) for p in range(8)]
    def moment_derivative(k):
        return sum(b[j]*factorial(j)/factorial(j-k)*abs_moment(j-k) for j in range(k,8))
    a4,a6 = moment_derivative(4),moment_derivative(6)
    assert a4 == Q(8,3)-10*abs_moment(2)+Q(35,6)*abs_moment(3)
    assert -a6==20-35*abs_moment(1)
    assert a4/(-a6)>Q("0.36")**2
    assert Q("0.00416")<a4/640<Q("0.00417")
    assert a4/(640*80000)<Q("5.21e-8")
    print("Six shells. Centred C/hbar per unit scalar fraction %.12f." % float(a4/640))
    print("At least half remains for a lag error of 0.36 T.")


def contacts():
    def val(coeffs,z):
        return sum(v*z**i for i,v in enumerate(coeffs))
    def interpolate(nodes,ys,z):
        total = Q(0)
        for j,x in enumerate(nodes):
            t = ys[j]
            for k,y in enumerate(nodes):
                if k != j:
                    t *= (z-y)/(x-y)
            total += t
        return total
    # Scalar fraction 1/7. Contact coefficients of degree at most two.
    f = Q(1,7)
    U = [2*(1-f),Q(2),Q(-5),Q(3)]
    V = [2*f-1,Q(-3),Q(3),Q(-1)]
    ell = Q(4)
    data = []
    for t in map(Q,("0.01","0.02","0.03","0.04")):
        z = 2*t*t
        u,v = val(U,z),val(V,z)
        xx,yy = 4*t**4*(u+v),t**4*(6-3*ell**2*t*t)*u
        a = yy/(t**4*(6-3*ell**2*t*t))
        data.append((z,a,xx/(4*t**4)-a))
    zs,us,vs = zip(*data)
    for y in range(6):
        assert interpolate(zs,us,Q(y))==val(U,Q(y))
        assert interpolate(zs,vs,Q(y))==val(V,Q(y))
    print("Four frequency pairs recover both degree-two contact polynomials and residues.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    metric()
    timing()
    contacts()
