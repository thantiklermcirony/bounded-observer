"""Rational audit of the local sweep. Synthetic error boxes, no human data."""
from fractions import Fraction as Q
from math import comb, isqrt, floor

if not __debug__:
    raise RuntimeError("Enable assertions")
W = 2**20
L = 9*W
P = W**4
D = Q(10**6,P)
F = Q(35,8)
A = Q(comb(24,12),2**25)
B = Q(comb(48,24),2**49)
rho = A*A/(2*B)
assert A>Q(8,100) and rho>Q(1,20)
assert F*Q(3,4)**3*(1-Q(1,2**25)/B)>Q(9,5)

# f^(j) / max(f) with u=4r-1. For degree 2, use
# -6+36u^2-30u^4 = -6(1-u^2)(1-5u^2).
# Its maximum is 24/5 at u^2=3/5. The cubic has extrema
# at u=+-1/sqrt(5) and the endpoints.
bounds = [1,8,6*16,48*64,288*256,720*1024,720*4096]
assert all(z<=18**j for j,z in enumerate(bounds))
assert 24**2 * 4**4 <= 8**2 * 5**5  # first derivative
assert 48**2 >= Q(48**2,5)               # third derivative at the inner extrema
ratio = Q(1)
for j in range(12):
    b = 151+18*j
    ratio *= (Q(1415,1000)*b + Q(b*b,4*P) + 8*F)/1024
tail = ratio**2
assert tail < Q(5,10**11)
print('Launch spectral tail below',f'{float(tail):.6g}','rho',f'{float(rho):.9f}')

# Uniform left-overlap bounds, including conditioning.
eps = 3*D
eta = Q(1,10**8)
assert 1/A+2*10**6 < 3*10**6
assert 1+Q(1,10**8)/16+3*eps < 1+eta
assert (1-Q(1,10**8)/16-3*eps)/(1+5*D) > 1-eta
assert (1+3*eps)/(1-5*D)/(1-tail) < 1+eta
assert Q(201,100)/Q(99,100)**3*Q(1415,1000) < 3
# Gain estimate permits independent, adversarial certified F_a error 10^-7.
mean = Q(6,10**6)
shape = Q(1,10**7)
sigma = Q(1,10**14)
gain = (2*(mean+sigma+2048*tail)+8*shape)/(Q(9,5)-shape)
assert gain < Q(1,10**5)
assert 8*Q(1415,2000)+2*D < 2*Q(314,100)
assert 7/Q(1415,1000)-2*D > Q(3,2)*Q(22,7)
du = gain/Q(444,100)+2*D/3
assert du < Q(3,10**6)
print('Full-scale gain absolute radius below',f'{float(gain):.6g}')

def hat(u):
    return max(0,min(2*u,Q(1),3-2*u))
for j in range(4097):
    y = Q(j,4096)
    assert hat(y)+hat(y+1)==1
    assert hat(y+2)==0
    if y>=Q(1,2): assert hat(y+1)==0
print('Taper partition passed at 4097 offsets')

w = Q(1,10**10)
M = 129
N = 10**23
cal = 10**19
delta = Q(235,100000)
c = 1+eta
noise = sigma/w
grid = Q(1,2**192)
assert (8/rho*4)**2 * 35*grid / w**3 < Q(1,10**18)
assert 2*grid<Q(1,10**16)
assert (2*c+Q(1,10**9))/(1-tail)<Q(201,100)
assert Q(44,10)*(1-(1+noise)/2)/2>1
assert Q(44,10)*Q(201,100)<9
assert tail*Q(201,100)<Q(1,10**9)
bias = eta+19*(du+2*grid)+9*noise+Q(2,10**9)
v = 9*8/(rho*w*N)
failure = M*v/delta**2 + 2*1024**2/(cal*mean**2)
assert failure < Q(1,100)
e = 8*L*w/3+bias+delta
e += (1+e)*gain/7
assert e<Q(6,1000)
assert e/(1-e)<2*Q(314,100)/1000
print('Common sweep size',N,'calibration per endpoint',cal)
print('129 centers, joint failure bound',f'{float(failure):.6g}')
print('Complex error bound',f'{float(e):.6g}','phase turn radius < 0.001')

# Free interior. Certified carrier offset via Machin and integer square root.
def atan(q):
    s=sum((-1)**i*q**(2*i+1)/(2*i+1) for i in range(60))
    return s,s+q**121/121
l,h=atan(Q(1,5))
a,b=atan(Q(1,239))
pl,ph=16*l-4*b,16*h-4*a
scale=10**70
sl=Q(isqrt(2*scale**2),scale)
sh=sl+Q(1,scale)
assert sl*sl<2<sh*sh
# Exact Fourier expansion of the overlap of sin^48 and the sextic bump.
def shape_range():
    l=h=Q(comb(48,24))
    for j in range(1,25):
        a=2*j*pl
        b=2*j*ph
        x=140*(12/b**4-720/a**6)
        y=140*(12/a**4-720/b**6)
        r=2*(-1)**j*comb(48,24-j)
        l += min(r*x,r*y)
        h += max(r*x,r*y)
    return l/(B*2**48),h/(B*2**48)
fl,fh=shape_range()
f8=Q(round(fl*10**8),10**8)
assert Q(9,5)<fl<=fh<F and f8-shape<fl<=fh<f8+shape
print('Calibrating shape factor',f'{float(f8):.8f}','within 1e-7')

assert ph*sh < Q(445,100) and pl*sl > Q(444,100)
offset=-2*P*L*sh/pl
assert -2*P*L*sl/ph-offset < Q(1,10**30)
model=[]
for i in range(-64,65):
    center=offset+i/(8*sl*pl)
    # 10^-20 turns is wider than carrier rounding, linearization and trace error.
    assert abs(i/(8*sl*pl)-i/(8*sh*ph))+Q(10,P)+Q(1,10**30)<Q(1,10**20)
    model.append(center)
# Synthetic wrapped estimates perturbed towards alternating edges of the bound.
q=Q(1,1000)
angles=[(x+(-1)**i*q*Q(99,100))%1 for i,x in enumerate(model)]
lift=[angles[0]]
for y in angles[1:]:
    inc=(y-lift[-1]+Q(1,2))%1-Q(1,2)
    assert abs(inc)<=Q(1,6)+2*q
    lift.append(lift[-1]+inc)
assert Q(1,6)+2*q<Q(1,2)
n=floor(model[0])
assert all(abs(x-(y+n))+Q(1,10**20)<q for x,y in zip(model,lift))
assert all(floor(lift[i]-q)==floor(lift[i]+q) for i in (0,-1))
count=floor(lift[-1])-floor(lift[0])
assert count==floor(model[-1])-floor(model[0])
print('Synthetic endpoint estimates in turns',f'{float(lift[0]):.6f}',f'{float(lift[-1]):.6f}')
print('Certified crossings on the free grid',count)
# One near-zero reading by itself does not certify an empty gap.
assert floor(Q(1,2)-q)==floor(Q(1,2)+q)
assert floor(q/2-q)!=floor(q/2+q)
print('A boundary straddling an integer is unresolved as required')

# Predict line brackets without observing the chosen knob setting separately.
# The generated true strength is 15/2 at full scale.
gamma=Q(15,2)
estimated=gamma+Q(7,10**6)
assert abs(estimated-gamma)<gain
t0=(pl-2*D)*sl/(estimated+gain)
t1=(ph+2*D)*sh/(estimated-gain)
print('Certified return setting enclosed by',
      floor(t0*10**8)/10**8,'and',(floor(t1*10**8)+1)/10**8)
assert Q(59,100)<t0<t1<Q(60,100)
for s in (0,Q(1,3),Q(1,2)):
    z=estimated*s/(pl*sl)
    # Root of phi(E)-u(E,s)=2 in the unwrapped estimate.
    lower=max(j for j,x in enumerate(lift) if x+q<2+z-du)
    upper=min(j for j,x in enumerate(lift) if x-q>2+z+du)
    assert lower<upper and upper-lower<=2
    assert model[lower]-n+Q(1,10**20) < 2+gamma*s/(ph*sh)-2*D
    assert model[upper]-n-Q(1,10**20) > 2+gamma*s/(pl*sl)+2*D
    print('One branch at setting',str(s),'bracket in units of 1/(8L)',lower-64,upper-64)