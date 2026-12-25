"""Rational analytic allowances and a separate finite Fourier state check."""
from fractions import Fraction as Q
from math import sin,cos,pi,sqrt
from cmath import exp

if not __debug__:
    raise RuntimeError("Enable assertions")
r = Q(1415,1000)
l = Q(1414,1000)
u = Q(22,7)
assert l*l<2<r*r
W = 2**20
P = W**4
Bs = 40*u
assert 35/l<25 and 840/l<600
bs = ((r*Bs+Bs**2/(4*P))/1024)**10
short = Q(3,2)*(Bs**2+50*Bs+625+600)/(4*P)
assert short+2*bs**2<Q(1,10**13)
Bl = 4*u/W
hl = r*Bl+Bl**2/(4*P)
assert hl<18/Q(W)
assert Q(2560,4)+5*Q(56**2,16)==1620
long = 17*(1620+56*4*u+(4*u)**2)/(4*P*W)
assert long+2*(hl/1024)**2 < Q(1,10**15)

assert (3*u)**2*(1+Q(4,17)) < 12**2
assert u+1<6*(1-Q(1,8))
assert 1024*u<P
ks = Q(12*1024,2**36)
kl = Q(12*2**18,2**48)
state_s = ks+(1+u)*1024*bs
state_l = kl+(1+u)*18
z_s = ks*Q(3,2)/l+2*bs**2
z_l = kl*17/l+2*Q(18,2**18)**2
print('Short ideal echo bound',f'{float(short+2*bs**2):.8g}')
print('Long ideal echo bound',f'{float(long+2*(hl/1024)**2):.8g}')
print('Finite clock Z bounds',f'{float(z_s):.9g}',f'{float(z_l):.9g}')
print('Finite raw C bounds',f'{float(state_s):.9g}',f'{float(state_l):.9g}/W')
assert z_s<Q('2e-7') and z_l<Q('1.5e-7')
assert state_s<Q('.00012') and state_l<75

assert 1-(u/10)**2/2>Q('.95')
assert Q(2,3)*(1+Q('.95')-u*Q('.55')*Q('.315'))>Q('.9')
eta = Q(15,10**6)
assert r*Q(1,10**5)+Q(5,10**7)+Q(1,10**15)<eta
assert max(2*eta/Q('1.8'),Q(1,65536))<Q('.00002')
tests=2*6*(73+12)
repeats=3*10**11
assert repeats*Q(1,10**5)**2/2==15
assert 2*tests*1000<Q('2.7')**15
print('Maximum binary trials',tests*repeats)

def verify(M,s):
    w = [sqrt(2/(M+1))*sin(pi*(j+1)/(M+1)) for j in range(M)]
    grid = [(2*pi*k/M) for k in range(-M//2,M//2)]
    p = [abs(sum(wj*exp(-1j*(x+s)*j) for j,wj in enumerate(w)))**2/M for x in grid]
    assert abs(sum(p)-1)<1e-12
    m = sum(v*cos(x+s) for x,v in zip(grid,p))
    assert abs(m-cos(pi/(M+1))-w[0]**2*cos(M*s))<1e-12
    if abs(s)<=1:
        assert sum(v*(x+s)**2 for x,v in zip(grid,p)) <= (12/M)**2
        for delay in (.125,.5,1,2.75):
            diff = sum(v*exp(1j*delay*(x+s)) for x,v in zip(grid,p))-1
            assert abs(diff)<=12*delay/M
for M in (16,32,64):
    for j in range(-36,37):
        verify(M,j/16)
print('219 independent small Fourier state calculations passed')
for gamma in (0,.5,1,2,4,7.5,8):
    from cmath import phase
    z = exp(1j*2.37)
    moved = z*exp(-1j*sqrt(2)*gamma/4)
    fit = -4*phase(moved*z.conjugate())/sqrt(2)
    assert abs(fit-gamma)<1e-12
    aliased = gamma+4*sqrt(2)*pi
    assert abs(moved-z*exp(-1j*sqrt(2)*aliased/4))<1e-12
print('Gain recovery and out-of-range aliases checked')

# Recenter and shrink eight times. Uniform allowances for w >= W/4374.
K=2*3**7
assert K==4374
assert 1+Q('.707')-2*u*u*Q(3,8)*Q(1,8)>Q('.75')
assert Q('.707')**2<Q(1,2)
assert 2*Q('.02')+Q(1,4*8192)<Q(1,24)
assert Q(1,16*3**8)<Q(1,100000)
Bb=2*u*K/W
hb=r*Bb+Bb**2/(4*P)
assert hb<39000/Q(W)
raw=17*(1620+56*2*u*K+(2*u*K)**2)/(4*P*W)
b0=Q(39000,2**24)
zfinite=Q(12*17,2**20)/l+2*b0**2+raw
assert zfinite<Q('.00015')
assert raw+2*(hb/1024)**2<Q('3e-9')
assert Q(12,2**20)+(1+u)*39000<162000
assert r*Q('.0135')+Q('.0005')+zfinite<Q('.02')
queries=2*6*(37+1+8)
n=160000
exponent=n*Q('.0135')**2/2
assert exponent>Q('14.5')
assert 2*queries*1000<Q('2.7')**14*Q('1.625')
print('Eight narrower returns, maximum frequency factor',K)
print('Finite signal bound',f'{float(zfinite):.8g}','raw C below 162000/W')
print('Maximum binary trials',queries*n,'vs',tests*repeats)
print('Reduction of sufficient budget',tests*repeats//(queries*n),'fold or more')
