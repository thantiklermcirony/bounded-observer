"""R88. Exact count and rigorous logarithm intervals for the serial decoding test."""
from fractions import Fraction as Q
from math import log2
def fib(k):
    a,b=0,1
    for _ in range(k):a,b=b,a+b
    return a
def branches(n):
    if not n:
        yield ()
        return
    for w in branches(n-1):
        yield w+(0,)
        if not w or w[-1]==0: yield w+(1,)
def free(h):
    # For a fixed 1 at j>=1, its neighbors must vanish.
    return (h+1)*fib(h+3)-sum(fib(j+1)*fib(h-j+1) for j in range(1,h+1))
def command(x,b):return 1-x if b else 0
for n in range(1,18):
    ws=list(branches(n))
    assert len(ws)==fib(n+2)
    assert sum(n-sum(w[1:]) for w in ws)==free(n-1)
    for w in ws:
        x=w[0]
        for y in w[1:]:
            x=command(x,y)
            assert x==y
print('PASS all no-adjacent-one strings through length 17 and prefix commands')
# For 1 <= v <= 2, log(v) = 2 atanh((v-1)/(v+1)).
# Bound all omitted positive terms by a geometric series.
def unit(v,N=24):
    assert 1<=v<=2
    t=Q(v-1,v+1)
    lo=2*sum(t**(2*j+1)/(2*j+1) for j in range(N))
    return lo,lo+2*t**(2*N+1)/((2*N+1)*(1-t*t))
def ln(v):
    v=Q(v)
    assert v>=1
    k=0
    while v>=2:
        v/=2;k+=1
    return tuple(a+k*b for a,b in zip(unit(v),unit(2)))
def gap(h,d,e,sharper=True):
    # Positive lower endpoint excludes average error <= e by conditional entropy.
    m=fib(h+3)
    w=Q(free(h),m) if sharper else Q(h+1)
    p=Q((h+1)*e,w)
    assert 0<p<Q(1,2)
    return tuple(a-w*(p*b+(1-p)*c) for a,b,c in zip(ln(Q(m,d)),ln(1/p)[::-1],ln(1/(1-p))[::-1]))
h=16; D=16
assert fib(19)==4181 and free(h)==52390
assert gap(h,D,Q(10,100),False)[0]>0
assert gap(h,D,Q(11994,100000))[0]>0 and gap(h,D,Q(11995,100000))[1]<0
print('D=16, steps=16, strings=4181, (string,time) pairs=71077, non-forced=52390')
print('PASS coarse lower bound >10%, stronger root between 11.994% and 11.995%')
for h,d,e in [(8,16,Q(526,10000)),(16,16,Q(11994,100000)),(32,16,Q(1747-1,10000)),(400,10**60,Q(1,100))]:
    low,high=gap(h,d,e)
    assert 0<low<=high and high-low<Q(1,10**16)
    print('PASS d=%s h=%d average error >%.5f, entropy margin nats %.9g'%(d,h,float(e),float(low)))
# Independent conservative test of reservoir dimensions vs exact horizon.
for d in (16,256,10**60,10**71,10**146):
    n=0
    while fib(n+4)<=d:n+=1
    assert fib(n+3)<=d<fib(n+4)
    print('D=%s last horizon allowed by exact count %d'%('10^'+str(len(str(d))-1) if d>1000 else str(d),n))
# Single pre-specified one-sided tail if 10,000 independent trials err <= 10%.
# exp(-2*N*gap^2) < 1/2000. Prove with an exponential series lower bound.
from math import factorial
arg=2*10000*(Q(11994,100000)-Q(1,10))**2
assert sum(arg**j/factorial(j) for j in range(32))>2000
print('PASS fixed independent 10000-trial score >=90% has ideal-class upper tail below 1/2000')
