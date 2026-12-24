"""Exact margins and numerical illustrations. Run with mpmath 1.3.0."""
from fractions import Fraction as Q
from math import factorial, pi, cos, sin, cosh, acosh, sqrt
import mpmath as mp

# Elementary rational brackets for pi, log(2), cosh(pi/2).
def at(x,n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
lo=Q(314,100)
hi=Q(22,7)
assert lo < 16*at(Q(1,5),6)-4*at(Q(1,239),7)
assert hi > 16*at(Q(1,5),7)-4*at(Q(1,239),6)
loglower=2*sum(Q(1,3)**(2*j+1)/(2*j+1) for j in range(5))
assert (2-2*loglower)/lo<Q(196,1000)
def c(x):
    return sum((x/2)**(2*j)/factorial(2*j) for j in range(7))
assert Q(2505,1000)<c(lo)
assert c(hi)+2*(hi/2)**14/factorial(14)<Q(255,100)
dmin=Q(145,1000)
dmax=Q(196,1000)
f=lambda x: x/(x*x+Q(1,4))
half=Q(1,2)
assert sum(f(i)-f(i+half) for i in range(1,5))+f(5)/2>hi*dmin
assert 1-(dmax*hi)**2/6>Q(936,1000)
C=Q(2505,1000)
assert 16*(C-1)/(C+3)>Q(209,100)**2
moment=4*hi**2/3
extra=Q(8,3)*dmax**2*Q(31,10)*hi**2/2
assert moment+extra<15 and 2*moment+extra<29
a=Q(145,1000)*Q(936,1000)*Q(209,100)/(2*hi)
c2=Q(1,3)+35/(24*hi**2)
assert c2>Q(48,100)
assert a*Q(2,3)>Q(30,1000)
assert a*Q(2,3)-Q(15,128**2)>Q(29,1000)
assert a*Q(48,100)-Q(29,160**2)>Q(20,1000)
print("PASS exact rational phase, slope, moment and two finite gate margins")
print("Lower estimates with finite gates", *(f"{float(v):.7f}" for v in
    [half+a*Q(2,3)-Q(15,128**2),half+a*Q(48,100)-Q(29,160**2)]))

# Passive closure including nontrivial spin-dependent baseline.
for K in (1,2,3):
    for b in (0,1,2):
        for width in (Q(1,10),Q(1,100),Q(1,1000)):
            t=K*K+2*b*width
            b0=b*K*K/t
            g=b+2*width-b0
            assert t>0 and b0>=0 and g>0
            for k in [Q(j,7) for j in range(1,36)]:
                E=k*k
                # Cross-multiplied coefficient identity and real-wave norm.
                assert b0*(E-t)+g*E==b*(E-K*K)+2*width*E
                h=k-K*K/k
                def B(k,b):return (k-1j*b)/(k+1j*b)
                assert abs(B(h,2*width)*B(k,b)-B(k*(E-t),b0*(E-t)+g*E))<2e-14
                assert abs(abs(B(h,2*width)-1)**2-16*width**2/(h*h+4*width**2))<3e-15
print("PASS common factor closure and reflection norms, 945 cases")

# For K=1 and W=1, a sine-squared energy envelope on [1/2,3/2].
# Put h=2 gamma tan z to resolve the resonance without a narrow mesh.
mp.mp.dps=28
P=mp.pi
def resonance(e):
    def angle(E): return mp.atan((E-1)/(2*e*mp.sqrt(E)))
    def stuff(z):
        k=e*mp.tan(z)+mp.sqrt(1+(e*mp.tan(z))**2)
        density=8*mp.cos(P*(k*k-1))**4/3
        inv=2*k**3/(1+k*k)
        return (8*inv*density, 2*density,
                2*mp.cos(z)**2*density/inv)
    pts=[angle(mp.mpf('.5')),0,angle(mp.mpf('1.5'))]
    return [mp.quad(lambda z:stuff(z)[i],pts) for i in range(3)]
print('gamma    norm_gap^2/gamma    delay     gamma*delay_slope_second_moment')
for e in ('.01','.0001','.000001'):
    row=resonance(mp.mpf(e))
    print(e,*(f'{float(w):.6f}' for w in row))
limits=[64*P/3,16*P/3,8*P/3]
assert all(abs(x-y)<mp.mpf('.001') for x,y in zip(row,limits))
print('limit',*(f'{float(w):.6f}' for w in limits))

# Bare singlet from the gamma ratio, d phase /du checked independently.
def S(u):
    z=u/(2j*P)
    return (mp.gamma(.5+z)*mp.gamma(1-z)/(mp.gamma(.5-z)*mp.gamma(1+z))
            *(1+u/(1j*P))/(1-u/(1j*P)))
def d(u):
    t=1j*u/(2*P)
    return mp.re(mp.digamma(1+t)-mp.digamma(1.5+t))/P
for i in range(21):
    u=P*i/20
    assert abs(d(u)-mp.im(mp.diff(S,u)/S(u)))<mp.mpf('1e-23')
    assert -.196<float(d(u))<-.145
print("PASS 21 gamma-derivative checks including the regular threshold limit")

# Direct midpoint quadrature of the uncut Fourier kernel on a unit energy interval.
# u is the inverted physical energy. The independent comparator weights the kernel by h.
def h(z):
    return (2/3)*((1-z)*(1+.5*cos(2*pi*z))+(3/(4*pi))*sin(2*pi*z))
assert abs(sum(2*h((i+.5)/512)**2/512 for i in range(512))-(1/3+35/(24*pi*pi)))<1e-11
def gates(n):
    W=2*(cosh(pi/2)-1)
    grid=[]
    for i in range(n):
        x=(i+.5)/n
        E=2+W*x
        u=2*acosh(E/2)
        grid.append((x,sqrt(8/3)*sin(pi*x)**2,complex(S(u)),float(d(u))*2*W/sqrt(E*E-4)))
    vals=[0.,0.]
    for i,(x,rx,sx,dx) in enumerate(grid):
        for j,(y,ry,sy,dy) in enumerate(grid):
            c=rx*ry*((sx*sy.conjugate()).imag/(x-y) if i!=j else dx)
            vals[0]+=c
            vals[1]+=h(abs(x-y))*c
    return [.5-v/(2*pi*n*n) for v in vals]
small=gates(80)
large=gates(200)
assert all(abs(x-y)<1e-7 for x,y in zip(small,large))
assert large[0]>.53 and large[1]>.52
print('Uncut early, independent-order probabilities (numerical)',*(f'{v:.7f}' for v in large))
