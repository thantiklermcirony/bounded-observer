"""Pure programmes. Exact rational bounds and independent matrix checks."""
from fractions import Fraction as R
from math import isqrt, sqrt
import numpy as np
from scipy.optimize import brentq

def enclosure(n):
    """Outward rational enclosure of a nonnegative rational square root."""
    n = R(n)
    unit = 10**12
    lo = isqrt(n.numerator * unit**2 // n.denominator)
    assert R(lo, unit)**2 <= n < R(lo+1, unit)**2
    return R(lo, unit), R(lo+1, unit)

def exact():
    l3, h3 = enclosure(3)
    _, h2 = enclosure(2)
    # Lower bound on G(1/2) using u=0.6287 or another trial value.
    u = R(6287,10000)
    g_low = 4*enclosure(1-u*u)[0]*(R(3,2)*u+R(1,2))
    assert 4+3*h3-2*g_low < R(219,1000)
    # For alpha <= 1/2, the tangent line at the midpoint bound.
    c = R(5593,10000)
    l, h = enclosure(2+2*c)
    y, z = enclosure(1-c*c)
    top = R(3,2)*h+(1+c)/2+2*z
    dlo = R(3,2)/h+R(1,2)-2*c/y
    dhi = R(3,2)/l+R(1,2)-2*c/z
    tangent = top+max(0, -c*dlo, (1-c)*dhi)
    assert 3*l3-tangent > R(219,2000)
    print('Certified rationally: gamma < .219 and small-error tangent gap > .1095')
    # Middle intervals. Use concavity and a tangent separately on c>=1/2.
    rows = [(1,2,5761,60,141), (6,11,5851,70,157),
            (7,12,5928,75,171), (3,5,5963,80,178)]
    for n,d,anchor,hi,margin in rows:
        m = R(n,d)
        c = R(anchor,10000)
        v = 1+c
        y, z = enclosure(1-c*c)
        l,h = enclosure(m*m*v*v+8*(1-m)*v)
        a = m*m*v+4*(1-m)
        dlo, dhi = m+a/h-2*c/y, m+a/l-2*c/z
        tangent = m*v+h+2*z+max(0,(R(1,2)-c)*dlo,(1-c)*dhi)
        left_der = m+4*(1-m)/enclosure(R(9,4)*m*m+12*(1-m))[1]-2/l3
        assert left_der > 0
        assert 3*l3-tangent > R(margin,1000) > R(219*hi,100000)
        print(f'm={m}, left derivative positive, gap > {margin}/1000')
    # Programme t=1/4. Cubic in unscaled x has a root above .4274.
    x = R(4274,10000)
    cval = (1+x)*(x*x-R(3,16)) + (R(3,16)-R(3,8)*x)/4
    after = 2+4*x+l3/2
    before = 2+3*h3/2-(3*l3-2-2*h2)/16
    assert cval < 0 and after > R(45756,10000) > R(45751,10000) > before
    print('Certified separation: joint score > 4.5756, all classical pre-readings < 4.5751')

def single(p):
    u = 2*(2-p)/(p+sqrt(p*p+8*(2-p)**2))
    return 4*sqrt(1-u*u)*((2-p)*u+p)

def cap(p,t):
    e = 2*p*(1-p)*t/(1+sqrt(max(0,1-4*p*(1-p)*t)))
    return 4*(1-p)+3*sqrt(3)*p-(4+3*sqrt(3)-2*single(.5))*e

def spin(v):
    x,y,z = v
    return np.array([[z,x+1j*y],[x-1j*y,-z]])  # transpose

def scaled_x(p,t,v):
    b = np.linalg.norm(v)/2
    if b == 0:
        return 0.
    h = np.clip(v[2]/(2*b),-1,1)
    a = 2*(1-p)/p
    if t == 1:
        return max(0.,(sqrt(max(0.,a*a+4*b*(b+a*h)))-a)/2)
    def secular(y):
        return (b*y+a)*(y*y-1)+a*t*(1-y*h)
    return b*brentq(secular,0,1)

def compare(p,t,dirs):
    a,b,c = dirs
    f = np.array([sqrt(t),sqrt(1-t)])
    s0 = np.diag([1.,0.])
    s1 = np.outer(f,f)
    d = 2*(1-p)*np.kron(s0,s0)
    y = 0.
    for v,weight in [(a-b,1),(a-c,1),(b-c,0)]:
        mat = weight*d+p*np.kron(spin(v),s1)/2
        y += np.sum(np.abs(np.linalg.eigvalsh(mat)))
    xx = scaled_x(p,t,a-b)+scaled_x(p,t,a-c)
    cubic = 4*(1-p)+p*(2*xx+np.linalg.norm(b-c))
    assert abs(y-cubic)<2e-10 and y<=cap(p,t)+1e-10
    return y

def mixed_check(rng,n):
    # Conditional product memories, Alice informed, Bob arbitrary dimension.
    p = rng.uniform(.01,.99)
    X = rng.normal(size=(2,n,n))+1j*rng.normal(size=(2,n,n))
    rho = X @ X.conj().transpose(0,2,1)
    A,B = [k*m/np.trace(m) for k,m in zip((1-p,p),rho)]
    tr = lambda mat: float(np.abs(np.linalg.eigvalsh(mat)).sum())
    a,b,c = random_dirs(rng)
    prod = 2*np.kron(np.diag([1.,0.]),A)
    y = tr(prod+np.kron(spin(a-b),B)/2)+tr(prod+np.kron(spin(a-c),B)/2)
    y += p*np.linalg.norm(b-c)
    e = (1-tr(A-B))/2
    gamma = 4+3*sqrt(3)-2*single(.5)
    assert y <= 4*(1-p)+3*sqrt(3)*p-gamma*e+1e-10

def random_dirs(rng):
    dirs = rng.normal(size=(3,3))
    return dirs/np.linalg.norm(dirs,axis=1)[:,None]

def pair_check(rng):
    def reflection():
        H = rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
        Q = np.linalg.qr(H)[0]
        return (Q*rng.choice([-1,1],4))@Q.conj().T
    K = np.kron
    A,L,R = [reflection() for _ in range(3)]
    U,V,W = [reflection() for _ in range(3)]
    H = K(A,U-V)+K(L,U-W)+K(R,V-W)
    val,Q = np.linalg.eigh(U-V)
    d = np.minimum(2,np.abs(val))
    f = d+2*np.sqrt(2+np.sqrt(4-d*d))
    cap = K(np.eye(4),(Q*f)@Q.conj().T)
    assert np.linalg.eigvalsh(cap-H).min() > -1e-9
    assert min(4-2*d+(3*sqrt(3)-f)/2)>4+1.5*sqrt(3)-1.5*single(1/3)-1e-10

def run():
    exact()
    p,t = .5,.25
    w = sqrt(3)/2
    equi = np.array([[0.,0.,1.],[w,0.,-.5],[-w,0.,-.5]])
    y = compare(p,t,equi)
    before = 2+3*sqrt(3)/2-(3*sqrt(3)-2-2*sqrt(2))/16
    print(f'Example joint {y:.10f}, pre-read ceiling {before:.10f}, gamma ceiling {cap(p,t):.10f}')
    rng = np.random.default_rng(5280)
    for i in range(3000):
        p = rng.uniform(.001,.999)
        t = (i%2 if i<200 else rng.random())
        compare(p,t,random_dirs(rng))
    print('3000 full 3-space triples checked against cubic, trace norms and error bound')
    for _ in range(1000):
        mixed_check(rng,int(rng.integers(1,9)))
    print('1000 complex mixed pairs, dimensions 1 to 8, checked against the error bound')
    for _ in range(500): pair_check(rng)
    print(f'500 operator inequalities checked, common-pair constant {4+1.5*sqrt(3)-1.5*single(1/3):.10f}')

if __name__ == '__main__':
    run()
