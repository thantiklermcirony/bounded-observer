"""R64. Volume Hamiltonian checks. Python standard library, assertions enabled."""
from fractions import Fraction as Q
from math import comb, sqrt, exp, cos, sin, cosh, sinh

if not __debug__:
    raise RuntimeError("Enable assertions")


# Ascending powers in s = V-1. Exact rational Bernstein bounds on [0,1].
def add(*args):
    return [sum(p[i] for p in args if len(p)>i) for i in range(max(map(len,args)))]


def mul(*args):
    out = [Q(1)]
    for a in args:
        p = a if isinstance(a, list) else [Q(a)]
        v = [Q(0)]*(len(p)+len(out)-1)
        for i, x in enumerate(p):
            for j, y in enumerate(out):
                v[i+j] += x*y
        out = v
    return out


def deriv(p):
    return [j*p[j] for j in range(1,len(p))]


def val(p,x):
    z = 0
    for c in p[::-1]:
        z = z*x+c
    return z


def positive(p):
    n = len(p)-1
    coeff = [sum(p[k]*Q(comb(i,k),comb(n,k)) for k in range(i+1)) for i in range(n+1)]

    def split(b, depth):
        if min(b)>0:
            return 1
        assert depth < 14, "increase subdivisions or check polynomial"
        left, right = [b[0]], [b[-1]]
        while len(b)>1:
            b = [(x+y)/2 for x,y in zip(b,b[1:])]
            left.append(b[0])
            right.append(b[-1])
        return split(left, depth+1) + split(right[::-1], depth+1)
    return split(coeff, 0)


def echo(center):
    s, t, V = [0,1], [1,-1], [1,1]
    F = mul(t,t,t)
    D = mul(Q(3,16),V,V,V,add([15],F))
    A = mul(Q(3,16),V,F)
    y = mul(s,s,s,s,[-center,1])
    z = mul(t,t,t,t,y)
    # w = t^2 r, no division by endpoint zeros.
    ry = add(mul(t,t,deriv(deriv(y))),mul(-8,t,deriv(y)),mul(12,y))
    rx = add(mul(t,t,deriv(y)),mul(-4,t,y))
    r = add(mul(D,ry),mul(Q(1,2),deriv(D),rx),mul(A,t,t,y))
    w = add(mul(D,deriv(deriv(z))),mul(Q(1,2),deriv(D),deriv(z)),mul(A,z))
    assert w == mul(t,t,r)
    pieces = positive(add(mul(90,V,V),mul(-1,t,r,r)))
    print(f"center {center}, 90 V^2 - (2-V) r^2 positive on {pieces} Bernstein pieces")
    return w


for center in (Q(46,100),Q(47,100)):
    echo(center)
assert Q(4,7)**4 * Q(3,7)**3 < Q(1,100)
assert Q(120,32**2) < (Q(4,9)-Q(1,10))**2
assert Q(15,16)-Q(4,9)**2*Q(64,15) > Q(1,16)
print("Coercivity: residual >= 1/16 + F Q/256 in the stated range.")

# Flat full-strength example using exp(700) < 3^700.
w = echo(Q(46179258,10**8))
s = Q(24,25)
V, u = 1+s, -700
mat = V*(Q(15,16)+(1-s)**3*(1+Q(3,4)*u*u)/16) + val(w,s)*u/16
winding_upper = Q(2*(3**700+2),10**400)
assert mat+winding_upper < -1
print("Full fraction at V=49/25, u=-700, k=1e-200, flat target.")
print(f"V times modified material energy = {float(mat):.7f}, D < -1 at zero momenta.")


# Floating-point check, intentionally separate from the exact bounds.
# State is u, r, sigma, p_u, p_r, P, t, integral F*u dt.
def rates(V,z,K):
    u,r,sigma,p,q,P,_,_ = z
    X = V**(4/3)*exp(-u+2*r/3)
    Y, Z = X*exp(2*u), X*exp(u-2*r)
    f,g = ((cosh(sigma),sinh(sigma)),(1,0),(cos(sigma),-sin(sigma)))[K+1]
    A = X*f*f
    F = (2-V)**3
    E = (15+F*(1+3*u*u/4+r*r))/16
    D = p*p+3*q*q/4+P*P/2+(A+Y+Z)/2+V*E
    W = sqrt(3*D)
    Du = (Y-A)/2 + V*F*3*u/32
    Dr = (A+Y-2*Z)/3 + V*F*r/8
    return [d/(V*W) for d in (2*p,3*q/2,P,-Du,-Dr,-X*f*g,V,V*F*u)]


def solve(K,n):
    z = [0,0,0,0,0,1,0,0]
    h = 1/n
    for i in range(n):
        t = 1+h*i

        def step(c,k):
            return [x+c*h*y for x,y in zip(z,k)]
        a = rates(t,z,K)
        b = rates(t+h/2,step(.5,a),K)
        c = rates(t+h/2,step(.5,b),K)
        d = rates(t+h,step(1,c),K)
        z = step(1,[(i+2*j+2*k+l)/6 for i,j,k,l in zip(a,b,c,d)])
    return z[6],z[7]


print("Original R63 zero-bias run from volume Hamiltonian, not the signed echo.")
for K,t0,i0 in [(-1,.27574303,3.835880859e-7),(0,.27582710,0),(1,.27591176,-3.844377909e-7)]:
    coarse = solve(K,128)
    t,I = solve(K,512)
    assert abs(coarse[0]-t)<1e-9 and abs(coarse[1]-I)<1e-12
    assert abs(t-t0)<6e-9 and abs(I-i0)<1e-15
    print(f"K={K:+d} t={t:.8f} I={I:+.10e}")
print("RK4 comparison only. No quantum propagation simulated.")
