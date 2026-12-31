"""R479 finite example. Three-bank calibration without delays.
Only the direct-matrix and synthetic checks use floating point.
"""
from itertools import product
from pathlib import Path
from fractions import Fraction as F
import importlib.util
import os
import sys

sys.dont_write_bytecode = True
for var in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[var] = "1"

def previous(name):
    for parent in Path(__file__).resolve().parents:
        for directory in ("Draft-R478", "R478-shared"):
            file = parent/directory/(name+".py")
            if file.exists():
                spec = importlib.util.spec_from_file_location(name+"478", file)
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                return mod
    raise FileNotFoundError("Expected the R478 companion directory")

clock = previous("clock")
I, U, C = clock.I, clock.U, clock.as_i
mul, real_power = clock.times, clock.real_power
ZERO = (0,)*5

def opposite(k):
    return tuple(-v for v in k)

def add(k,l):
    return tuple(a+b for a,b in zip(k,l))

def modes():
    # C(t) = sum_k c[k] z[k]^t. Components R=sum a z^t, J=-i sum b z^t.
    h = -C(6).root()/8
    x = (1+h)/2
    p = (1-x*x).root()
    c,z = {}, {}
    for j,(d,s) in enumerate(product((1,-1),repeat=2)):
        mag = (C(10)-C(28)*d/3).root()
        g = s*mag/8
        y = (1+g)/2
        q = (1-y*y).root()
        overlap = (1-s*(C(6).root()-C(14)*d/(3*C(6).root()))/mag)/4
        for e,f in product((1,-1),repeat=2):
            k = (-e,)+tuple(f if a==j else 0 for a in range(4))
            l = C(1)/2+e*(h-1)/(4*p)
            r = C(1)/2+f*(g-1)/(4*q)
            c[k] = overlap*(l*r+e*f*(C(3)/4-h*g)/(8*p*q))
            z[k] = mul((x,-e*p),(y,f*q))
    a = {k:(c[k]+c[opposite(k)])/2 for k in c}
    b = {k:(c[k]-c[opposite(k)])/2 for k in c}
    assert sum(c.values()).lo <= U <= sum(c.values()).hi
    return a,b,z

def conv(x,y):
    result = {}
    for k,p in x.items():
        for l,q in y.items():
            r = add(k,l)
            result[r] = result.get(r,C(0))+p*q
    return result

def squared(z):
    return {add(k,l):mul(p,q) for k,p in z.items() for l,q in z.items()}

def second(x,n,sign):
    s = {k:sign*v*(n-1)/n for k,v in conv(x,x).items()}
    s[ZERO] += C(1)/n
    return s

def powers(z,n):
    out = C(1), C(0)
    for digit in bin(n)[2:]:
        out = mul(out,out)
        if digit == "1":
            out = mul(out,z)
    return out

def averages(z,n):
    # n>0 is an exact width. n<0 certifies all widths at least -n.
    cache = {}
    def G(k,l):
        r = add(k,l)
        if r == ZERO:
            return C(0)
        if r not in cache:
            t = mul(z[k],z[l])
            num = (2-2*real_power(t,n)).root() if n>0 else C(2)
            cache[r] = num/(abs(n)*(2-2*t[0]).root())
        return cache[r]
    def residual(x):
        return {k:sum(p.size()*G(k,l) for l,p in x.items()) for k in z}
    def triple(x,y,w,imag=False):
        u,v = residual(x), residual(y)
        t = {k:x[opposite(k)]*y[opposite(k)]*w[k] for k in z}
        err = sum(w[k].size()*(u[k]*y[opposite(k)].size()+
                    v[k]*x[opposite(k)].size()+u[k]*v[k]) for k in z)
        def at(d):
            return sum(t[k]*powers(z[k],d)[int(imag)] for k in z)
        return at,err
    return triple

def verify():
    a,b,z = modes()
    zz = squared(z)
    r = second(a,8,1)
    j = second(b,16,-1)
    w = conv(a,b)
    print("rigorous integer brackets below, units 1e-12")
    for n in (395,-8192):
        one,two = averages(z,n),averages(zz,n)
        true,e = one(b,b,a)
        wrong,f = one(a,b,b)
        x,g = two(j,j,r)
        y,h = two(r,j,j)
        z0,k = two(w,j,w)
        print("width",n,"(negative means at least its absolute value)")
        print("gap loss upper", (e+f).digits()[1], "second moment error upper",
              (g+h+2*k).digits()[1])
        for d in range(4):
            gap = true(d)-wrong(d)-e-f
            moment = x(d)+y(d)+2*z0(d)+g+h+2*k
            print("abs skew",d,"gap lower",gap.digits()[0],
                  "second moment upper",moment.digits()[1])
            assert gap.lo*10000 > (448 if d==0 else 416)*U
            assert moment.hi*10000 < 194*U
        if n==395:
            for d in (0,3,14):
                print("resonant H",d,true(d).digits())
            assert (true(14)-wrong(14)+e+f).hi < 0
    for trials,gap in ((224,448),(256,416)):
        err = 2*(1-2*F(gap,10000)+2*F(194,10000))**trials
        assert err < F(1,50000)
        print("trials",trials,"signs",72*trials,"error upper / 1e-12",
              (err*10**12).__ceil__())
    # Optional: infer the sign of a promised nonzero skew, calibrated Y orientation.
    one,two = averages(z,3978),averages(zz,3978)
    odd,e = one(b,b,b,True)
    sq,f = two(j,j,j)
    for d in (1,2,3):
        margin = -odd(d)-e
        moment = sq(d)+f
        print("skew",d,"odd-product margin lower",margin.digits()[0],
              "second moment upper",moment.digits()[1])
        assert margin.lo*10**6>990*U and moment.hi*10**6 < 4400*U
    error = (1-F(990,5*10**6)+F(4400,50*10**6))**100000
    assert error < F(1,50000)
    print("100000 skew-sign trials, error upper / 1e-12",(error*10**12).__ceil__())
    return a,b,z

def diagnostics(a,b,z):
    import math
    import numpy as np
    full = previous("direct")
    k,zero,X,Y = full.k,full.zero,full.X,full.Y
    beta = np.sqrt(5/54)
    w = np.array([-np.sqrt((1-beta)/2), np.sqrt((1+beta)/2)])
    xp = (zero+X@zero)/np.sqrt(2)
    ym = (zero-1j*(X@zero))/np.sqrt(2)
    assert np.allclose(Y@ym,-ym)
    launch = np.stack([k(full.v,w,zero,zero,q,xp) for q in (zero,ym)],axis=1)
    W = full.physical(1)
    ang = np.array([np.angle(complex(x.middle(),y.middle())) for x,y in z.values()])
    coeffs = np.array([(a[k]+b[k]).middle() for k in z])
    times = np.arange(4100)
    expected = np.exp(1j*np.outer(times,ang))@coeffs
    for t in times:
        psi = launch.reshape(-1,2,2,2)
        signs = (abs(psi[:,0])**2-abs(psi[:,1])**2).sum(axis=(0,1))
        same = psi[...,0].transpose(1,0,2).reshape(2,-1)
        assert abs(np.vdot(same,Y@same)-signs[1])<1.e-9
        assert abs(complex(*signs)-expected[t])<1.e-9
        launch = W@launch
    print("Physical W and both quadratures match at ticks 0..4099 within 1e-9")
    rng = np.random.default_rng(479017)
    def decide(sr,sj):
        # sr,sj hold raw sums, before division by 8,16.
        s = sr*np.roll(sj,1,axis=0)*np.roll(sj,-1,axis=0)
        den = 8*16**2
        def beats(i,j):
            values = map(int, s[i]-s[j])
            num = math.prod(den**2+2*den*x+2*x*x for x in values)
            return num < den**(2*s.shape[1])
        return [i for i in range(3) if all(i==j or beats(i,j) for j in range(3))]
    cases=0
    for actual,d in product(range(3),range(-3,4)):
        n = 224 if d==0 else 256
        T = rng.integers(1009,1404,n)
        U0 = rng.integers(1701,2096,n)
        age = np.roll(np.array([T+U0+d,T,U0]),actual,axis=0)
        f = expected[age]
        sr = 2*rng.binomial(8,np.clip((1+f.real)/2,0,1))-8
        sj = 2*rng.binomial(16,np.clip((1+f.imag)/2,0,1))-16
        assert decide(sr,sj)==[actual]
        assert decide(sr,-sj)==[actual]
        cases+=1
    print(cases,"synthetic bank/skew cases recovered, also under global Y reversal")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    diagnostics(*verify())
