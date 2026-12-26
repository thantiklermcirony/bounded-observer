"""Exact rational checks for the clock medium, followed by numerical probes."""
from fractions import Fraction as F
from itertools import product
from math import pi, sqrt, cos
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions")

D = range(4)


def curvature(t, s, x, k, l, u, v, h, m):
    # t, exp(2 sigma), exp(2p), cos(alpha), sin(alpha), q_t, q_z, q_zz, q_tz.
    assert k*k+l*l == 1
    w = h-u/t
    st, sz = 1/(4*t)+t*(u*u+v*v), 2*t*u*v
    stt = -1/(4*t*t)+u*u+v*v+2*t*(u*w+v*m)
    stz = 2*t*(u*m+v*h)
    szz = 2*t*(m*v+u*h)
    assert stz == 2*u*v+2*t*(w*v+u*m)
    # Diagonal metric. L_i is the gradient of log|g_ii|, H_i its Hessian.
    g = [s, -s, -t*x, -t/x]
    L, H = [], []
    for i in D:
        if i < 2:
            a, b, c, d, e = 2*st, 2*sz, 2*stt, 2*stz, 2*szz
        else:
            z = 2*k if i == 2 else -2*k
            a, b, c, d, e = 1/t+z*u, z*v, -1/t**2+z*w, z*m, z*h
        L.append((a,b,0,0))
        H.append(((c,d,0,0), (d,e,0,0), (0,)*4, (0,)*4))

    def gamma(i,j,b,der=None):
        def part(n,p):
            f = L[n][p]
            if der is not None:
                f = H[n][p][der]+f*(L[n][der]-L[i][der])
            return g[n]*f
        return ((part(i,j) if i == b else 0) + (part(i,b) if i == j else 0)
                - (part(j,i) if j == b else 0))/(2*g[i])

    C = {(i,j,b):gamma(i,j,b) for i,j,b in product(D,repeat=3)}
    grad = (u,v,0,0)
    for i,j in product(D, repeat=2):
        ric = sum(gamma(a,i,j,a)-gamma(a,i,a,j) for a in D)
        ric += sum(C[a,a,b]*C[b,i,j]-C[a,j,b]*C[b,i,a] for a,b in product(D,repeat=2))
        assert ric == F(i == j == 0)/t**2 + 2*l*l*grad[i]*grad[j]


def jets():
    gen = Random(235)
    def draw():
        return F(gen.randrange(-4,5),gen.randrange(1,7))
    for j in range(80):
        v = F(j % 10,9)
        k, l = (1-v*v)/(1+v*v), 2*v/(1+v*v)
        curvature(1+F(j,80),1+abs(draw()),1+abs(draw()),k,l,
                  draw(),draw(),draw(),draw())
    print("80 rational metric jets, 1280 Ricci components and 80 mixed constraints verified")


def calibration():
    count = 0
    assert F(5,18)-F(3,32) > F(1,6)
    for N,B,part,loc,scale in product([8,16,32,64],[1,4,8],range(17),
                                         [F(1),F(1,2)],[F(1,48),F(1,4)]):
        A = F(B,N)**2*loc*scale
        fraction = F(part,16)
        G, M = A*(1-fraction), A*fraction
        assert M/(M+G) == fraction
        eps = F(B,N)**2*loc/384
        for x,y in product([-eps,F(0),eps],repeat=2):
            est = (M+x)/(M+G+x+y)
            assert abs(est-fraction) <= eps/(A-2*eps) <= F(1,6)
            assert abs(est/8-fraction/8) <= F(1,48)
            count += 1
    for g,b in product(range(17),repeat=2):
        f = [F(g,64),F(b,64)]
        terms = [1+sign*r for r in f for sign in [1,-1]]
        assert min(terms) >= F(3,4)
        assert F(1,4) + sum(terms)/16 == F(1,2)
        assert sum(terms)/4 == 1
        for j in (0,1):
            assert 2*(terms[2*j]/4-terms[2*j+1]/4) == f[j]
    print(count,"exact noisy phase reconstructions, mean error <= 1/48")
    print("289 positive balanced rotor coefficient pairs verified")


def mode(N,steps):
    # w=N*q, r=q', a=N^2 integral q^2/t. Additional energy check.
    def flow(t,v):
        w,r,a,lost = v
        return N*r,-N*w-r/t,w*w/t,2*r*r/t
    def plus(v,k,h):
        return tuple(i+h*j for i,j in zip(v,k))
    h = 1/steps
    v = (0,.5,0,0)
    mid = None
    for i in range(steps):
        t = 1+i*h
        k1=flow(t,v)
        k2=flow(t+h/2,plus(v,k1,h/2))
        k3=flow(t+h/2,plus(v,k2,h/2))
        k4=flow(t+h,plus(v,k3,h))
        v=tuple(z+h*(a+2*b+2*c+d)/6 for z,a,b,c,d in zip(v,k1,k2,k3,k4))
        w,r,a,lost = v
        assert abs(w*w+r*r+lost-.25)<2e-9
        if i+1==steps//2:
            mid = a
        if i+1>=steps//2:
            assert 1/48 < a < 1/4
    return mid,v[2]


def probes():
    print("Illustration only. N, scaled integral at 1.5 and 2, fixed B=1 signal at 2")
    for N in [8,16,32,64,128]:
        a,b = mode(N,N*256)
        c,d = mode(N,N*512)
        assert max(abs(a-c),abs(b-d))<2e-9
        print(N,format(c,'.8f'),format(d,'.8f'),format(d/(N*N),'.10f'))
        # Relative unitary in a cell with mean cos^2=1/2.
        A = d/(N*N)
        m = round(4*pi/(sqrt(2)*A))
        charge = sqrt(2)*m  # Q/hbar
        phase = A*charge/8
        assert abs(cos(phase))<=A*sqrt(2)/16+1e-12
        assert charge>=2*N*N
    print("Five numerical two-level superpositions near orthogonality, if charge available")


if __name__ == "__main__":
    jets()
    calibration()
    probes()
