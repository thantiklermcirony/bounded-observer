"""Two contact phases, one interval, one retained parity. Independent checks."""
from fractions import Fraction as Q
from math import asinh, atan, pi, ceil, exp, log

def atan_bounds(x):
    t=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(8))
    return t,t+x**17/17

a,b=atan_bounds(Q(1,5));c,d=atan_bounds(Q(1,239))
pi0=Q(31415926,10**7);pi1=Q(31415927,10**7)
assert pi0<16*a-4*d<16*b-4*c<pi1
cut=64
Z0=1-4*atan_bounds(Q(1,cut))[1]/pi0
Z1=1-4*atan_bounds(Q(1,cut))[0]/pi1
assert (2/pi0+1-Z0)/Z0<Q(67,100)
print("PASS passive full range 2/pi, cut bound below 0.670")
N=32
units=10**6
grid=256
def sinh_bounds(z):
    assert 0<z<7
    s=a=z
    for j in range(1,22):
        a=a*z*z/(2*j*(2*j+1))
        s+=a
    return s,s+2*a*z*z/(44*45)
def mid(t):
    r=round(units*asinh(4*float(t))/pi)
    y0=Q(r-1,units);y1=Q(r+1,units)
    assert 0<y0<y1<2
    assert sinh_bounds(pi1*y0)[1]<4*t<sinh_bounds(pi0*y1)[0]
    P,L=t.numerator,-t.denominator
    for n in range(1,N+1):
        d=n*units
        P,L=P*d+L*r,L*d-P*r
        d=(2*n+1)*units
        P,L=P*d-L*2*r,L*d+P*2*r
    d=2*(N+1)*units
    P,L=P*d+L*r,L*d-P*r
    # c=(3-4i)/5. P+iL gives the half angle.
    return Q(-3*(P*P-L*L)-8*P*L,5*(P*P+L*L))

def certify():
    lb=ub=Q(0)
    radius=(1+2/pi0)/(2*grid)+Q(2,units)+Q(1,N*N)+Q(8,3*N**3)
    for j in range(-6,6):
        dt=Q(2)**j/grid
        for i in range(grid):
            a=dt*(grid+i);b=a+dt
            m=mid((a+b)/2)
            k=int((m*10**9).__floor__())
            l=Q(k,10**9)-radius;h=Q(k+1,10**9)+radius
            w0=2*dt/((1+b*b)*pi1*Z1)
            w1=2*dt/((1+a*a)*pi0*Z0)
            lb+=Q((min(l*w0,l*w1)*10**12).__floor__(),10**12)
            ub+=Q(ceil(max(h*w0,h*w1)*10**12),10**12)
    return lb,ub
L,H=certify()
print("PASS 3072 rational cells. Projected singlet contrast",L,H,float(L),float(H))
assert L-1/Q(192)>Q(4,5)
print("PASS independent uniform log jitter of radius 1/8 in test momentum, singlet modulus > 0.800")
assert (1+Q(67,100)**2)/2 < Q(725,1000)
assert (1+Q(4,5)**2)/2 == Q(82,100)
assert Q(2)*1700*Q(3,80)**2>log(100)
print('PASS ideal archive agreement < 0.725 vs > 0.820. Per-side 1700-shot error with 0.01 bias',round(exp(-2*1700*(3/80)**2),7))

# Numerically integrate the original gamma ratio and the two-momentum packet.
import numpy as np
from scipy.special import roots_legendre, loggamma
def bare(k):
    z=-1j*np.arcsinh(k)/pi
    t=np.exp(2j*np.imag(loggamma(.5+z)+loggamma(-z)))
    return t*(2*z+1)/(2*z-1)
def B(t):return (t-1j)/(t+1j)
def amp(k):return np.ones_like(k)
def mean(f,m):
    g,w=roots_legendre(m)
    lo=atan(1/cut)
    p=np.tan(pi/4+g*(pi/4-lo))
    k=4*p[:,None]*np.exp(g[None,:]/8)
    return (w*B(p))@f(k)@w/4
for name,f in [('constant',amp),('matched',lambda k:B(k/4)),
        ('bare singlet', bare),('inverse reference',lambda k:1/B(k/4))]:
    v=mean(f,136)
    assert abs(v-mean(f,252))<2e-12
    if name=='bare singlet':
        assert -(v*(3-4j)/5).real>0.8
    elif name=='inverse reference':
        assert abs(v)>1-1/384
    else:
        assert abs(v)<.67
    print(name,'|A| %.8f  agreement %.8f'%(abs(v),.5+.5*abs(v)**2))

# Explicit three-writer calculation. Each local matrix acts on selected sites
# of a 256-component state, with no postselection on the unobserved spins.
I2=np.eye(2)
up,down=I2
kron=np.kron
s=(kron(up,down)-kron(down,up))/np.sqrt(2)
S=np.outer(s,s)
T=np.eye(4)-S
U=kron(up,up)
def apply(M,u,*slots):
    labels=[i-1 for i in slots]
    nb=len(labels)
    order=labels+[j for j in range(8) if j not in labels]
    a=u.reshape([2]*8).transpose(order)
    b=(M@a.reshape(2**nb,-1)).reshape([2]*8)
    return b.transpose(np.argsort(order)).reshape(256)
def localSwap(i,j):
    return np.eye(16).reshape([2]*4+[16]).swapaxes(i,j).reshape(16,16)
L=6*np.eye(16)+sum(c*localSwap(i,j) for i,j,c in
    [(0,1,1),(0,2,2),(1,2,2),(2,3,1)])
e,v=np.linalg.eigh(L)
writer=(v*np.exp(-1j*pi*(np.sqrt(e+.25)+.5)))@v.T
source=kron(kron(kron(U,s).reshape([2]*4).transpose(0,2,1,3).reshape(16),s),s)
state=apply(writer,source,1,3,2,4)
ideal=kron(kron((kron(s,U)+kron(U,s))/np.sqrt(2),s),s)
assert abs(abs(np.vdot(state,ideal))-1)<1e-12
def flag(H,u):
    return np.vdot(u,apply(H,u,5,6,7,8)).real
for j in range(64):
    a=np.exp(1j*(j+.125))
    b=np.exp(-1j*j/4)
    z=apply(T+a*S,state,1,2)
    z=apply(T+b*S,z,3,4)
    z=apply(writer,z,1,3,5,6)
    z=apply(writer,z,2,4,7,8)
    assert abs(flag(kron(S,S),z))<1e-13
    assert abs(flag(kron(T,T)+kron(S,S),z)-abs(a+b)**2/4)<1e-12
print('PASS 256 amplitudes, three stationary writer maps and two archived flags on 64 phase pairs')
