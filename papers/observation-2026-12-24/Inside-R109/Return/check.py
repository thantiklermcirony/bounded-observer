"""R109 Return. Standard-library diagnostics for the two one-sided maps."""
from math import exp, sqrt, fsum
from itertools import product

KAPPA, T0, L, W = 4/3, 1., 80., 16.
A = sqrt(2*KAPPA/3)
assert 0 < W < L/4


def step(z):
    if z <= 0:
        return 0., 0.
    if z >= 1:
        return 1., 0.
    # Logistic with exact constant continuations, stable on either side.
    a = 1/(1-z)-1/z
    e = exp(-abs(a))
    return (1 if a>=0 else e)/(1+e), e/(1+e)**2*(z**-2+(1-z)**-2)


def pulse(s,p):
    a,b = step(1+s/W)
    c,d = step(s/W)
    return (a+p*c)/2,(b+p*d)/(2*W)


def midpoint(fun,lo,hi,n):
    h = (hi-lo)/n
    return h*fsum(fun(lo+(j+.5)*h) for j in range(n))


def trial(n):
    dx = 2*W/n
    sq = [pulse(-W+(i+.5)*dx,1)[1]**2 for i in range(n)]
    increments = [KAPPA*T0*dx*z for z in sq]
    eps = fsum(increments)
    phase = 0.
    energy = 0.
    for dz,z in zip(increments,sq):
        energy += dx*z*exp(-phase-dz/2)
        phase += dz
    expected = (1-exp(-eps))/(KAPPA*T0)
    assert abs(energy-expected)<2e-10
    return eps,expected


def matching():
    for p,b in product((-1,1),repeat=2):
        # Common area orientation on both wall faces.
        def rate(s):
            return -b*sum(x*f for x,f in (pulse(s,p),pulse(s,-1)))
        dc = midpoint(rate,-W,W,8192)
        expected = -b*(1+p)/4
        assert abs(dc-expected)<1e-12
        for j in range(-255,256):
            s = j*W/256
            for side,q in ((1,p),(-1,-1)):
                x,xt = pulse(s,q)
                y,yt = b*x,b*xt
                xn,yn = -xt,b*xt  # outward coordinate derivatives
                assert y==b*x and xn+b*yn==0
                assert xt*xn+yt*yn==0
                assert xt**2+yt**2==xn**2+yn**2==2*pulse(s,1)[1]**2
                assert side*xn==(-xt if side==1 else xt)
        print("query",p,"sign",b,"wall integral per area",f"{expected:+.1f}",
              "left Y",int(b*pulse(2*W,p)[0]))
        for t in (0,L-W,L,L+W,2*L-W,2*L,2*L+W,400.):
            T = T0+t
            R = sqrt(T/T0)
            for x in (-L,0,L-W/2,L,L+W/2,2*L):
                u,v = t-x,t+x-2*L
                U,V = pulse(u,1)[1]**2,pulse(v,1)[1]**2
                z,r,q = (u,v,p) if x<=L else (v,u,-1)
                h = -1 if x<=L else 1
                xt,yt = pulse(z,q)[1],b*pulse(r,q)[1]
                xx,yx = h*xt,-h*yt
                assert abs(xt**2+yt**2-xx**2-yx**2)<1e-14
                dT = KAPPA*T0*(U+V)
                dx = KAPPA*T0*(V-U)
                assert abs(KAPPA*(xt**2+yt**2)/R**2-dT/T)<1e-14
                assert abs(KAPPA*(xt*xx+yt*yx)/R**2-dx/T)<1e-14
                if x==0 and v < -W:
                    assert pulse(v,q)[0]==0
        D=4*W
        for i in range(-512,512):
            x=i*W/64
            for t in (0,W,2*W,L,2*L):
                one,du=pulse(t-x,p)
                two,dr=pulse(t+x+D,p)
                value=one+two-(1+p)/2
                assert du*dr==0
                if t==0 and (x < -D-W or x > W):
                    assert value==du==dr==0
                if x in (0,L):
                    assert abs(value-one)<1e-14


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    a,e = trial(4096)
    eps,energy = trial(16384)
    assert abs(eps-a)<1e-12 and abs(e-energy)<1e-12
    assert abs(A*sqrt(3/(2*KAPPA))-1)<1e-12
    print(f"epsilon {eps:.10f}, incoming energy per area {energy:.10f}")
    print(f"separated energy per area at T=201 {energy*exp(-eps)/sqrt(201):.10f}")
    matching()
    assert 2*L+W<=176 and .1+.01*sqrt(401)<.31<.5
    print("for 177 <= T <= 401, decoded coordinate error < 0.31")
    print("PASS")
