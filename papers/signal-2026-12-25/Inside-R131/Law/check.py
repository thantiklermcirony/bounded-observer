"""Synthetic experiment. Rational time enclosures and a separate numerical echo."""
from fractions import Fraction as Q
from math import comb,isqrt,sqrt,cos,sin,pi
from cmath import exp
if not __debug__:
    raise RuntimeError('Enable assertions')

# Check the smooth ramp on each density line by degree elevation to 120.
def add(p,q): return [a+b for a,b in zip(p,q)]
def scale(c,p): return [c*a for a in p]
def dot(p): return add([i*Q(8,7)*a for i,a in enumerate(p)][1:]+[0],[-i*a for i,a in enumerate(p)])
def bern(p):
    return min(sum(a*Q(comb(k,i),comb(120,i)) for i,a in enumerate(p)) for k in range(121))
for amplitude in (0,3):
    p=[Q(99,100)+amplitude,0,0,-10*amplitude,15*amplitude,-6*amplitude]
    s=dot(p)
    t=dot(s)
    tests=(add(scale(2,p),s),add(scale(4,p),add(scale(-5,s),t)),
           add(scale(8,p),add(scale(2,s),scale(-1,t))))
    assert all(bern(v)>0 for v in tests)
assert 3*Q(15,8)*Q(8,7)<7
assert 3*(6*Q(8,7)**2+Q(15,8)*Q(16,7))<40
assert Q(3,4)*7**2+20<57
print('Ramp bounds and material signs passed')

# Unknown load shape identity and the measured ratio.
def h(d,v): return 1/d-1/(d+v)
def ratio(a,b,c): return b/a+b/c
for D in range(8,80):
    d=Q(D,8)
    e=2*d-1
    vals=[Q(i,30) for i in range(101)]
    rows=[(h(Q(1),v),h(d,2*v),h(e,3*v)) for v in vals]
    for v,(a,b,c) in zip(vals,rows):
        assert 2*d*d*b-a-e*e*c==2*(d-2)**2*v*v/((1+v)*(d+2*v)*(e+3*v))
    a,b,c=map(sum,zip(*rows))
    assert ratio(a,b,c)>=2
    assert (ratio(a,b,c)==2)==(d==2)
print('7272 log identity checks and 72 mixtures passed')
for z in (Q(1,3),1,3,7,10,50):
    n=4096
    mixed=sum(1/(1+float(z)*sin(pi*(i+.5)/(2*n))**2) for i in range(n))/n
    assert abs(mixed-1/sqrt(1+float(z)))<1e-13
print('Six examples of the exact hidden modulation identity checked')

N=65536
S=10**15
def ramp(c,d):
    # T = ∫ (1+c/d K)^(-1/2) from 1 to 8.
    total=0
    for i in range(N+1):
        q=N+7*i
        p=8*i
        num=(q-p)**3*(q*q+3*p*q+6*p*p)
        den=d*q**5
        j=isqrt(S*S*den//(den+c*num))
        total+=j*(1 if i in (0,N) else 2)
    lo=Q(7*total,2*N*S)
    err=Q(57*7**3,12*N*N)
    return lo-err,lo+Q(7,S)+err

def invroot(n,d=1):
    j=isqrt(S*S*d//n)
    return Q(j,S),Q(j+1,S)
def display(v): return f'{float(v):.9f}'
def shape(u):
    if abs(u)>1:return 0.
    z=abs(u)
    return ((1-z)*(2+cos(2*pi*z))+3*sin(2*pi*z)/(2*pi))/3
def find_ell(read):
    def test(z):
        y=abs(read(z))-1/6
        return 0 if abs(y)<=.000015 else (1 if y>0 else -1)
    for j in range(73):
        z=8+j/8
        sign=test(z)
        if not sign:return z+.25
        if sign>0:break
    assert sign>0 and j>0
    a,b=z-.125,z
    for _ in range(12):
        z=(a+b)/2
        sign=test(z)
        if not sign:return z+.25
        if sign>0:b=z
        else:a=z
    return (a+b)/2+.25

small=ramp(1,3)
tip=invroot(4,3)
saved=[2-(tip[i]+small[i])/4 for i in (1,0)]
assert saved[0]>Q(33,1000)
print('Conservative enclosure of A',display(saved[0]),display(saved[1]))
timings=[]
eps=Q(2,10**5)
calls=0
for n in range(3):
    r=ramp(n,1)
    u=invroot(n+1)
    pair=[]
    for active in (0,1):
        inner=[2,2] if not active else [(tip[i]+small[i])/4 for i in (0,1)]
        lo,hi=[1+2*r[i]+u[i]*inner[i] for i in (0,1)]
        ell=float((lo+hi)/2)
        phase=2.7*n+active*1.43
        def read(z):
            global calls
            calls+=1
            assert 8<=z<=ell
            error=.000009*complex(sin(9*z+phase),cos(7*z-phase))
            return -exp(1j*phase)*shape(2*(ell-z))+error
        value=Q(find_ell(read))
        assert value-eps<=lo<=hi<=value+eps
        print('Bias',n,'on' if active else 'off','ell in',display(lo),display(hi),
              'recovered',display(value))
        pair.append(value)
    timings.append(pair[0]-pair[1])

def interval(deltas,r):
    a,b,c=deltas
    if min(deltas)<=r:raise ValueError('Savings not resolved')
    return ratio(a+r,b-r,c+r),ratio(a-r,b+r,c-r)
intervals=interval(timings,2*eps)
delta=Q(1,200)
limit=2*((1-delta)/(1+delta))**2
print('Echo calls',calls,'savings',*(display(x) for x in timings))
print('Trial R interval',*(display(x) for x in intervals))
print('Half-percent log floor',display(limit))
assert intervals[1]<limit and limit>Q('1.96039')
assert 1.93185165<float(intervals[1]) and float(intervals[0])<1.93185166

# Uniform bound for the entire allowed measurement box, including a
# second interval expansion around the measured centers.
assert Q('1.41421')**2 < 2 and Q('1.73206')**2 > 3
R0=(1+Q('1.73206'))/Q('1.41421')
assert min(saved)/Q('1.73206')>Q('.019')
f=4*eps/Q('.019')
worst=R0*(1+f)/(1-f)
print('Upper R including both errors and inference',display(worst))
assert worst<limit
print('The matched example separates from all the stated logarithmic rivals.')
try:interval(timings,Q(1))
except ValueError: print('Unresolved denominators abstain.')
else: raise AssertionError

# Second protocol. The estimator receives magnitudes, with no ell argument.
def refine(read):
    threshold=1/6
    for k in range(37):
        z=8+k/4
        y=read(z,.5)
        if y>=threshold-.02:break
    assert k>0 and y>=threshold-.02
    if y<=threshold+.02:
        mid=z+.25
    else:
        z-=.125
        y=read(z,.5)
        if abs(y-threshold)<=.02: mid=z+.25
        else: mid=z+.25+(.0625 if y<threshold else -.0625)
    states=[]
    for j in range(8):
        a=.5/3**j
        z=mid-a/2
        y=read(z,a)
        l,u=.375,.625
        for _ in range(12):
            m=(l+u)/2
            if shape(m)>y:l=m
            else:u=m
        mid=z+a*(l+u)/2
        states.append((mid,a/24))
    return states

def replay(ell,kind,phase=0):
    calls=[]
    def read(z,a):
        assert 8-1e-10<=z<=ell+1e-10
        calls.append((z,a))
        noise={'negative':-.01999,'positive':.01999,'alternate':.01999*(-1)**len(calls),
               'wave':.01999*sin(4*z+len(calls)+phase)}[kind]
        return max(0.,min(1.,shape((ell-z)/a)+noise))
    stages=refine(read)
    for mid,width in stages: assert abs(mid-ell)<=width+1e-12
    assert len(calls)<=46
    return stages,len(calls)
for i in range(257):
    for k in ('negative','positive','alternate','wave'):
        replay(9+i/32,k)
print('1028 synthetic timing and perturbation cases passed')
new=[]
total=0
for n in range(3):
    r=ramp(n,1)
    u=invroot(n+1)
    pair=[]
    for active in (0,1):
        inner=[2,2] if not active else [(tip[i]+small[i])/4 for i in (0,1)]
        lo,hi=[1+2*r[i]+u[i]*inner[i] for i in (0,1)]
        stages,calls=replay(float((lo+hi)/2),'wave',n+active)
        total+=calls
        val=Q(stages[-1][0])
        assert val-Q(1,100000)<=lo<=hi<=val+Q(1,100000)
        pair.append(val)
        print('Adaptive',n,active,'recovered',display(val),'calls',calls)
        if n==2 and active:
            for j,(x,width) in enumerate(stages):
                print(' Step',j+1,'center',f'{x:.10f}','radius',f'{width:.11f}')
    new.append(pair[0]-pair[1])
left,right=interval(new,Q(2,100000))
print('Adaptive calls',total,'savings',*(display(x) for x in new))
print('Adaptive R interval',display(left),display(right))
assert right<limit
