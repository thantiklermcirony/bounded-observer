"""Two free half-line channels.  Pure standard library, Python 3.10+."""
from fractions import Fraction as Q
from math import isqrt, asinh, asin, acosh, pi, exp, log, sqrt, atan

t, g = Q(905, 422), Q(1771, 422)
assert g > 0 and t > 0
C, L, D = 1/(g-3), 3*t/(g-3), (3*g-t)/(g-3) - 3*t/(g-3)**2
assert 0 < C < 1 and 5 < L < 6 and 4 < D < 5
assert C-D/(8*L)>0 and C+D/L<2 and 9*D**2 < 4*L**3
def F(k):
    return k*(4408+422*k*k)/(2715+505*k*k)
def p(f):
    return 1/(1+f*f)
for k in map(Q, [0, 1, '5/2', '7/3', 20, 10000]):
    assert F(k)==k*(C+D/(L+k*k))==k*(3*g-t+k*k)/(3*t+(g-3)*k*k)
assert (F(Q(1)), F(Q(5,2))) == (Q(3,2), Q(3))
print('PASS passive contacts, two exact calibrations, monotonicity and curvature constants')

def pair(k):
    u,w=k*(float(t)-k*k),float(g)*k*k
    return (u+1j*w)/(u-1j*w), (k-3j)/(k+3j)
for k in [0.002, 1, sqrt(float(t)), 2.5, 1000]:
    ss,st=pair(k)
    assert abs(ss/st-(F(k)-1j)/(F(k)+1j))<2e-15
    assert abs(abs(ss-st)**2/4-p(F(k)))<2e-15
print('PASS complex reflection comparison including the hidden contact pole')

# Rigorous bounds on asinh(x) = 2 atanh[x/(1+sqrt(1+x*x))].
# Input in [0,15/8]. Integer endpoints in units of 1/M.
M=10**27
def ceil(a,b):
    return -((-a)//b)
def log_bounds(l,h):
    assert 0<=l<=h and 5*h<=3*M
    pl,ph=l,h
    low=high=0
    for j in range(1,82,2):
        low += 2*pl//j
        high += ceil(2*ph,j)
        pl=pl*l*l//(M*M)
        ph=ceil(ph*h*h,M*M)
    # ph bounds the power 83. A geometric upper bound controls all higher terms.
    return Q(low,M),Q(high+ceil(2*ph*25,83*16),M)
def inverse_sinh_bounds(x):
    a,b=x.numerator,x.denominator
    m=isqrt((a*a+b*b)*M*M)
    return log_bounds(a*M*M//(b*M+m+1),ceil(a*M*M,b*M+m))
lnlo,lnhi=log_bounds(M//3,ceil(M,3))
assert Q(2,3)<lnlo<lnhi<Q(7,10)
def rapidity_p(k):
    low,high=inverse_sinh_bounds(3*k/4)
    return p(3*high/(2*lnlo)),p(3*low/(2*lnhi))
def error_bound(v,lo,hi):
    return max(Q(0),lo-v,v-hi),max(abs(v-lo),abs(v-hi))
step=Q(5,8192)
lower=upper=Q(0)
for i in range(4097):
    k=i*step
    lo,hi=rapidity_p(k)
    a,b=error_bound(p(F(k)),lo,hi)
    lower=max(lower,a)
    upper=max(upper,b)
upper+=20*step**2/8
assert Q(10459,10**7)<lower<upper<Q(1047,10**6)
assert Q(1,10)-Q(16,241)>32*upper
print('PASS 4097 rational interval samples plus interpolation remainder')
print('peak exchange error on [0, 5/2] strictly between 0.0010459 and 0.001047')
print('peak error improves by a factor exceeding 32 compared with fixed-contact calibration')

# Floating point check of the continuous quadrature and all-pass factorization.
# Units k=m x.  CDF for y=t sin(theta).
def cdf(y):
    return 2/pi*(asin(y)+y*acosh(1/y))
def mesh(n):
    assert n>=2
    cuts=[exp(-j/n) for j in range(2*n*n,-1,-1)]
    cumulative=list(map(cdf,cuts))
    return [(0., cumulative[0])] + [(y, b-a) for y,a,b in zip(cuts,cumulative,cumulative[1:])]
amp=1.5/log(2)
def approx(x,terms):
    return amp*x*sum(w/(1+(x*y)**2) for y,w in terms)
def phase(f):
    return (f-1j)/(f+1j)
for n in (2,4,8,16):
    terms=mesh(n)
    assert abs(sum(w for _,w in terms)-1)<2e-14 and all(w>0 for _,w in terms)
    err=0.
    for i in range(-100,401):
        x=exp(i/10)
        v=approx(x,terms)
        f=amp*asinh(x)
        assert v>=f*(1-3e-14)
        if x<=exp(n):
            assert v<=exp(2/n)*f
        err=max(err,abs(phase(v)-phase(f)))
    bound=max(exp(2/n)-1,2/(amp*n))
    assert err<bound
    print(f'n={n:2d} positive quadrature points={2*n*n:3d} sampled phase error={err:.6f} analytic ceiling={bound:.6f}')

terms=mesh(3)
def H(z):
    return amp*z*sum(w/(1-(z*y)**2) for y,w in terms)
edges=[0.]+sorted(1/y for y,w in terms if y)
edges.append(2*edges[-1])
assert H(edges[-1])>1
def root(l,r,sign):
    for _ in range(100):
        u=(l+r)/2
        if u==l or u==r:
            break
        if H(u)<sign:
            l=u
        else:
            r=u
    return (l+r)/2
zeros=[root(a,b,1) for a,b in zip(edges,edges[1:])]
poles=[root(a,b,-1) for a,b in zip(edges[1:],edges[2:])]
def product(k,roots):
    z=1.
    for a in roots:
        z*=(k-1j*a)/(k+1j*a)
    return z
for j in range(-80,81):
    x=exp(j/8)
    q=product(x,zeros)/product(x,poles)
    assert abs(q-phase(approx(x,terms)))<5e-13
print('PASS n=3 factorization into 19 and 18 elementary reflection factors at 161 points')

def passive(roots):
    def delta(k):
        return sum(atan(z/k) for z in roots)
    beta0=1/sum(1/z for z in roots) if len(roots)%2 else 0.
    modes=[]
    for i in range(len(roots)//2):
        lo,hi=0.,2*sum(roots)
        for _ in range(90):
            u=(lo+hi)/2
            if delta(u)>(i+0.5)*pi:
                lo=u
            else:
                hi=u
        u=(lo+hi)/2
        c=2/sum(z/(u*u+z*z) for z in roots)
        assert c>0 and u>0
        modes.append((u*u,c))
    for j in range(-80,81):
        k=exp(j/8)
        beta=beta0-sum(c*k*k/(t-k*k) for t,c in modes)
        assert abs((k-1j*beta)/(k+1j*beta)-product(k,roots))<1e-10
    return len(modes)
assert (passive(zeros),passive(poles))==(9,9)
print('PASS two nonnegative contact realizations with nine modes each at 161 points')
