"""Six independent Maxwell fields. Python 3 standard library only.

Conformal coordinates, unit amplitudes. E_i=F_0i, B_i=F_jk cyclically.
Exact rational geometry, transversality and stress checks precede a
floating-point profile replay. No approximation to a point detector.
"""

from fractions import Fraction as Q
from itertools import product
from math import cos, fsum, pi, sin

if not __debug__:
    raise RuntimeError("Enable assertions")

SIGNS = tuple(product((1,-1),repeat=2))
BEAMS = tuple(product(range(3),(1,-1)))
START = tuple(Q(n,100) for n in (-51,179,311,443))
L, W = Q(132,100), Q(1,100)
ENDS = tuple(a+L for a in START)
S = tuple(map(float,START))
T = tuple(map(float,ENDS))
PERIOD = 2*pi


def smooth(x):
    return x**3*(10+x*(-15+6*x))


def pulse(j,u,d,e):
    # u in [0,1.32]. The last transition is the reflected first one.
    a = (d,e,-e,-d)[j]
    p = (-1)**j
    if .01 <= u <= 1.31:
        return a,0
    tail = u > 1.31
    v = (1.32-u if tail else u)/.01
    angle = .5*pi*smooth(max(0.,min(1.,v)))
    return a*sin(angle),(-p if tail else p)*cos(angle)


def turn(p,u):
    # One full turn, u in [0,1]. The second half is antipodal.
    second = u >= .5
    angle = pi*smooth(2*u-int(second))
    k = -1 if second else 1
    return k*sin(angle),k*p*cos(angle)


def profile(t,d,e):
    t = S[0]+(t-S[0])%PERIOD
    for j,(lo,hi) in enumerate(zip(S,T)):
        if lo <= t < hi:
            return pulse(j,t-lo,d,e)
    if t < S[1]:
        return turn(-1,(t-T[0])/(S[1]-T[0]))
    return turn(1,(t-T[3])/(S[0]+PERIOD-T[3]))


def exact_geometry():
    # A bound on pi suffices for the wraparound gap and early domain.
    assert START[0] < ENDS[0] < START[1]
    assert ENDS[1] == START[2] and ENDS[2] == START[3]
    assert ENDS[3] < START[0]+2*Q("3.14")
    R = Q(1,2)
    width = Q(3,5)*R
    gates = ((-R,width+R),(Q("2.6")-width-R,Q("2.6")+R))
    assert gates == ((Q("-.5"),Q(".8")),(Q("1.8"),Q("3.1")))
    for j,pair in enumerate(gates):
        assert (START[j]+W,ENDS[j]-W) == pair
    # |x_1|<=.8 throughout the first gate, including its initial slab.
    assert ENDS[2]-2*Q("3.14") < Q("-.8")
    assert Q(".8")+width < START[1]
    # smooth'=30x^2(1-x)^2, smooth''=60x(1-x)(1-2x).
    for x in (0,1):
        assert smooth(x)==x and 30*x*x*(1-x)**2==60*x*(1-x)*(1-2*x)==0
    # Each pulse has the same integrated sine weight, and the two
    # cosine ramps cancel by reflection. Each gap has two opposite halves.
    poles = tuple((-1)**j for j in range(4))
    assert all(-poles[j]==poles[(j+1)%4] for j in range(4))
    for d,e in SIGNS:
        assert sum((d,e,-e,-d))==0
    area = 16*(Q(1,3)-Q(1,2)+Q(1,5))
    assert area*width == Q(".32")*R
    floor = 1200/Q("1.26")
    assert floor > 950
    print("Exact contacts [-0.5,0.8], [1.8,3.1]. No e-dependent support in [-0.8,1.1].")
    print("C2 endpoints, reflected ramps and paired turns. Gate area 0.32 R.")
    print(f"Signed scaled gate lower bound 1200/1.26 = {floor} = {float(floor):.9f}.")


def tensor(i,eps,y,z):
    # The measured wave has i=0, eps=+1. Propagation is toward -eps.
    j,k = (i+1)%3,(i+2)%3
    E,B = [0]*3,[0]*3
    E[j],E[k],B[j],B[k] = y,z,-eps*z,eps*y
    F = [[0]*4 for _ in range(4)]
    for a in range(3):
        b,c = (a+1)%3+1,(a+2)%3+1
        F[0][a+1],F[a+1][0] = E[a],-E[a]
        F[b][c],F[c][b] = B[a],-B[a]
    return F


def stress(F):
    # Covariant T_ab at conformal scale one.
    g = (-1,1,1,1)
    C = [[sum(g[q]*F[a][q]*F[b][q] for q in range(4))
          for b in range(4)] for a in range(4)]
    trace = sum(g[a]*C[a][a] for a in range(4))
    for a in range(4):
        C[a][a] -= g[a]*trace/4
    return C


def exact_beams():
    # The two basis inputs span all transverse derivatives. Their sum
    # also fixes the mixed coefficient in the quadratic stress identity.
    total = [[0]*4 for _ in range(4)]
    for i,eps in BEAMS:
        k = [1,0,0,0]
        k[i+1] = eps
        for y,z in ((1,0),(0,1),(1,1)):
            F = tensor(i,eps,Q(y),Q(z))
            C = stress(F)
            for a,b in product(range(4),repeat=2):
                assert C[a][b]==(y*y+z*z)*k[a]*k[b]
                if y==1 and z==0:
                    total[a][b] += C[a][b]
                # dF=0 and divergence=0 on replacing F by dF/dphase.
                assert -F[0][a]+eps*F[i+1][a]==0
                for c in range(4):
                    assert k[a]*F[b][c]+k[b]*F[c][a]+k[c]*F[a][b]==0
    assert total==[[2*(1+2*(a==0))*(a==b) for b in range(4)] for a in range(4)]
    print("Exact Maxwell identities and covariant sum T_ab = diag(6,2,2,2) for unit beams.")


def replay():
    # Midpoint quadrature split at each join so even the narrow ramps
    # and the last turn receive a full grid.
    edges = sorted(set([S[0]+PERIOD]+list(S+T)+[x+.01 for x in S]+[x-.01 for x in T]
                       +[(T[0]+S[1])/2,(T[3]+S[0]+PERIOD)/2]))
    norm = mean = join = early = periodic = residual = 0.
    n = 256
    for d,e in SIGNS:
        terms = [[],[]]
        for lo,hi in zip(edges,edges[1:]):
            dt = (hi-lo)/n
            for m in range(n):
                t = lo+(m+.5)*dt
                y,z = profile(t,d,e)
                norm = max(norm,abs(y*y+z*z-1))
                for j,u in enumerate((y,z)):
                    terms[j].append(dt*u)
                    periodic = max(periodic,abs(u-profile(t+PERIOD,d,e)[j]))
        mean = max(mean,*(abs(fsum(items))/PERIOD for items in terms))
        for t in edges:
            for j in range(2):
                join = max(join,abs(profile(t-1e-9,d,e)[j]-profile(t+1e-9,d,e)[j]))
        for m in range(501):
            t = -.8+1.9*m/500
            for j in range(2):
                early = max(early,abs(profile(t,d,e)[j]-profile(t,d,-e)[j]))
            for start,sign in ((-.5,d),(1.8,e)):
                y,z = profile(start+1.3*m/500,d,e)
                assert abs(y-sign)<1e-12 and abs(z)<1e-12
            # Five further, independent, circularly polarized fields.
            x = (t,cos(3*t),sin(5*t))
            s = 2*pi*m/500
            total = [[0.]*4 for _ in range(4)]
            for i,eps in BEAMS:
                phase = s+eps*x[i]
                y,z = profile(phase,d,e) if (i,eps)==(0,1) else (sin(phase),cos(phase))
                C = stress(tensor(i,eps,y,z))
                for a,b in product(range(4),repeat=2):
                    total[a][b] += C[a][b]
            for a,b in product(range(4),repeat=2):
                residual = max(residual,abs(total[a][b]-(6 if a==0 else 2)*(a==b)))
    assert norm < 1e-14 and mean < 1e-12 and join < 1e-11
    assert early==0 and periodic < 1e-11 and residual < 1e-13
    print(f"Four inputs, {n} samples per smooth piece, 501 stress events each.")
    print(f"Max norm-squared error {norm:.3e}, mean magnitude per component {mean:.3e}.")
    print(f"Max join difference {join:.3e}, period error {periodic:.3e}, early change {early:.3e}.")
    print(f"Max summed stress error {residual:.3e}.")


if __name__ == "__main__":
    exact_geometry()
    exact_beams()
    replay()
