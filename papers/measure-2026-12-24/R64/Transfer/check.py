"""Fixed-volume branch actions and responses, python-flint 0.9.0."""
from flint import arb as R, arb_series as S, ctx
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Assertions required")
ctx.prec = 192
degree = 17
ctx.cap = degree + 1
L = R(1) / 16


def margins():
    # Exact thresholds for the finite-amplitude virial argument.
    x = F(1,64)
    a = F(1,16)
    low, high = F(".24"), F(8,15)
    assert 1/(4+9*x) > low
    assert 3*2+F(3,2)*9*x < F("2.5")**2
    assert (4*x*F(8,3)-x*(1+3*F(8,3))) / F(15,8) < F(".02")
    assert F("1.02")**2 * F("2.5") < 3
    restoring = F(1,5)+8*x
    assert restoring/10+a < F(".1")
    assert restoring/10+2*a < F(".16")
    assert F(".1")**2+F(".16")/10 < F(".03")
    assert 1-2*high*F(".03") > F(".98")**2
    assert 1+2*high*F(".03") < F("1.02")**2
    assert 2*high**2*(F(".1")**2+F(".16")**2) < F(".025")
    assert 2*low-F(".025") > F(".45")
    assert high*(9+restoring)+F(".025") < 5
    assert F(".45")-5*F(".4")**2/4 == F(".25")
    assert F(".45")-F("5.01")*F(".4")**2/2 > F(".049")
    print("Finite-load virial margins passed.")


def space(v):
    s = v - 1
    f = (1-s)**3
    e = 1-L+L*f
    d = 3*v**3*e
    return s, f, e, d


def step_coeff(v, y, field):
    # Coefficients [0,degree] at a point, or on a full Taylor box.
    n = degree
    v = S([v,1], n)
    rhs = field(v)
    p = [S([i],n) for i in y]
    for j in range(1,n+1):
        b = rhs(*p)
        assert len(b) == len(p) and min(i.prec for i in b) >= j
        if j == n:
            return p, [i[j-1]/j for i in b]
        for u, q in zip(p,b):
            u[j] = q[j-1]/j


def solve(field, dim, N=64):
    # An initial state of zero and one unit of time in V.
    y = [R(0)]*dim
    step = R(1)/N
    domain = R(0).union(step)
    for i in range(N):
        v = 1+i*step
        box = [q+R(0,step) for q in y]
        span = v+domain
        derivative = field(span)(*box)
        for b,q,g in zip(box,y,derivative):
            assert b.contains_interior(q+domain*g), (v,b,q,g)
        polys,_ = step_coeff(v,y,field)
        _,rem = step_coeff(span,box,field)
        z = []
        for p,t in zip(polys,rem):
            for j in range(degree-1,-1,-1):
                t = p[j]+step*t
            z.append(t)
        y = z
    return y


def centerfield(v):
    s,f,e,d = space(v)
    g = d.sqrt()
    h = s**4*(1-s)**4
    b = 3*v*f*s*s/2
    return lambda *_: (b*h/g, b*h*s/g)


def clock(v):
    s,f,e,d = space(v)
    G = d.sqrt()
    A = 3*v*L*f
    B = (v.log()*4/3).exp()
    psi = 3*v*v/(2*d)
    rho = psi*(1+3*B)/2
    t = s*(1-s)
    h = t**4
    hp = 4*t**3*(1-2*s)
    hpp = 12*t*t*(1-2*s)**2-8*t**3
    z = h*(s-center)
    zp = hp*(s-center)+h
    zpp = hpp*(s-center)+2*hp
    dp = 9*v*v*e-9*v**3*L*(1-s)**2
    w = d*zpp+dp*zp/2+A*z
    if isinstance(v,R):
        assert d>0 and G>0 and e>0
        assert abs(w)<1
    return G,A,B,psi,rho,z,zp,w


def transfer(v):
    G,A,B,psi,rho,z,zp,w = clock(v)
    if isinstance(v,R):
        ww = clock(S([v,1],2))[-1]
        assert ww.prec>=2 and abs(ww[1])<9
    J = (G*zp)**2+A*z*z-2*w*z
    trace = psi*J
    constants = (1/G, G*zp*zp, w*z/G, (rho*J-2*B*z*z)/G,
                 trace*J/(2*G), -trace/G, -v*trace/G)
    def rhs(y,l,m,n,r,H,*_):
        return ((2*l/G+2*rho*zp, (-A*y/2+2*B*z+rho*(w-A*z))/G,
                 2*n/G+2*trace*zp, (-A*m/2+trace*(w-A*z))/G,
                 H/G, (-A*r-2*B*z*z)/G) + constants +
                (-w*(y+2*rho*z)/(2*G), -w*(m+2*trace*z)/(4*G)))
    return rhs


def exact(a,eps):
    x = eps*eps
    def field(v):
        base,A,B,_,rho,_,_,w = clock(v)
        G0 = base*(1+2*rho*x).sqrt()
        def rhs(u,p,r,H,*_):
            X = B*(2*r/3-u).exp()
            Y = B*(2*r/3+u).exp()
            Z = B*(-4*r/3).exp()
            Q = (3*p*p+H*H+A*(3*u*u/4+r*r)+3*a*w*u
                 +3*x*(X+Y+Z-3*B)/2)
            square = G0*G0+v*v*Q
            if isinstance(v,R):
                assert square>0 and G0>0
            G = square.sqrt()
            delta = 1/G-1/G0
            action = (2*p*p+2*H*H/3)/G-2*Q/(3*(G+G0))
            return (2*p/G, (x*(X-Y)/2-A*u/2-a*w)/G, H/G,
                    (x*(Z-(X+Y)/2)-A*r)/G, delta, v*delta, action)
        return rhs
    return field


def show(label,value):
    print(f"{label:25} {value.str(13)}")


margins()
d0,d1 = solve(centerfield,2)
center = d1/d0
assert d0>0 and 0<center<1 and center.rad()<R("1e-18")
show("exact center enclosed",center)
(y,l,m,n,r,H,T,E,C0,C1,C4,sigma,proper,c1alt,c4alt) = solve(transfer,15)
print("On the full volume interval: |w| < 1 and |dw/dV| < 9.")
assert c1alt.overlaps(C1) and c4alt.overlaps(C4)
assert T<R(".4") and E>0 and C1>8*E/5 and -sigma>9*E/25 and C4>0
assert C0<0 and r<0 and H<0
for label,val in zip(("u / (a x)", "p / (a x)", "u / a^3", "p / a^3",
                      "r / (x a^2)", "H / (x a^2)", "duration tau",
                      "integral zdot^2", "C0", "C1", "C4",
                      "delta sigma / (eps a^2)", "delta t / a^2"),
                     (y,l,m,n,r,H,T,E,C0,C1,C4,sigma,proper)):
    assert val.rad()<R("1e-19") and not val.contains(0), (label,val)
    show(label,val)
print("Independent action derivatives overlap for C1 and C4.")
for strength in (0,R(1)/8):
    a = R(1)/16
    u,p,r1,H1,dtau,dt,I = solve(exact(a,strength),7)
    residual = I-(u*p+2*r1*H1/3)/2-a*a*C0
    expected = a*a*(strength**2*C1+a*a*C4)
    print("Full flat branch a=1/16, epsilon=",strength.str(4) if strength else 0)
    for label,val in zip(("u","p","r","H","delta tau","delta proper",
                          "action minus a^2 C0","ratio to leading terms"),
                         (u,p,r1,H1,dtau,dt,residual,residual/expected)):
        show(label,val)
    assert residual>0 and dtau<0 and dt<0
    if strength:
        assert r1<0 and H1<0
        assert R("2.4825e-9")<residual<R("2.4827e-9")
        assert R(".959")<residual/expected<R(".96")
    else:
        assert r1.contains(0) and H1.contains(0)
        assert R("2.694e-14")<residual<R("2.696e-14")
print("Classical homogeneous branches at fixed scalar momentum, no quantum fidelity claim.")
