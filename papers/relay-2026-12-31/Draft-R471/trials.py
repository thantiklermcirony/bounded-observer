"""R471. Quiet-run designs. Decimal arithmetic, no laboratory inputs."""
from decimal import Decimal as D, getcontext, ROUND_CEILING
from fractions import Fraction as F

getcontext().prec = 65

def trials(rate):
    # Direct powers confirm the reported threshold on both sides.
    n = int((D('.01').ln()/(1-rate).ln()).to_integral_value(rounding=ROUND_CEILING))
    assert (1-rate)**n < D('.01') < (1-rate)**(n-1)
    return n

def commuting(n):
    # x_i in [0,1] and fixed sum s. The largest sum of squares is
    # k+(s-k)^2 on each interval [k,k+1]. Optimize that piece exactly.
    pieces = []
    for k in range(n):
        s = min(F(k+1),max(F(k),F(4*n+1-k,5)))
        val = 4*(n-s)**2 + n-2*s+2*s*s - k - (s-k)**2
        pieces.append((val, s))
    return min(pieces)

assert commuting(3) == (F(44,5),F(11,5))
print("Sharp commuting floor at Y=0, three controls. J, s:",*commuting(3))
for name,rate in [('two specified devices, Z',D(12)/15625),
                  ('commuting, Y guaranteed zero, Z',D(44)/78125),
                  ('commuting, fair detector, conservative',D(3)/40000),
                  ('commuting, two to one',D(155)/1000000)]:
    print(name, "rate",rate,"attempts",trials(rate))
print("n   general commuting floor (fair detector)   trials   rank test each detector")
for n in range(2,9):
    c = 1/D(2*n-1)
    a = n+2
    h = (D(n)/(n-1)).sqrt()+c/2
    b2 = (2*n-1)*(n*(1+c)**2 + h*h)
    g2 = (n-1 + D(4)*(n-1)**2/5)*c**4
    floor = g2/(2*(a*a+b2))
    if n == 3:
        assert floor > D(3)/40000
    L = D(a)
    R = L+h*D(2*n-1).sqrt()
    U = (L+2*D(2*(n-1)).sqrt()*R)/c**2
    beta = D(n*(n-1)//2+2*n-1)/8 * U**2
    print(n,f"{floor:.10e}",trials(floor),trials(1/(4*beta)))

print("Same complete return effects, different local speed along label 1")
# Multiply amplitude by exp(4i t X). All phases on the menu are unchanged.
# Direct single-axis values at t=pi/8, ordinary return =1/25 in either case.
from math import pi, sin, cos
for j in range(4):
    assert abs(complex(cos(2*pi*j),sin(2*pi*j))-1)<1e-14
from cmath import exp
for freq in (1,5):
    t = pi/8
    u = exp(1j*freq*t)
    assert abs(abs(u/5)**2-.04)<1e-15
    print("frequency",freq,"real normalized amplitude",f"{u.real:.9f}","squared slope",freq**2)

def lower_tail(n,k,p):
    term = (1-p)**n
    acc = term
    for j in range(1,k+1):
        term = term*(n-j+1)*p/(j*(1-p))
        acc += term
    return acc

def noisy(bias, floor):
    target, null = bias, floor-bias
    assert 0<target<null
    for n in range(10000,3000001,10000):
        # The smallest count cutoff meeting power gives the smallest null tail.
        low, high = -1, int(n*target)*3+12
        while high-low>1:
            k = (low+high)//2
            if lower_tail(n,k,target)>=D(".95"):
                high=k
            else:
                low=k
        p = lower_tail(n,high,target)
        q = lower_tail(n,high,null)
        if q<D(".01") and p>D(".95"):
            print("absolute bias",bias,"attempts",n,"at most",high,
                  "false declaration",f"{q:.9f}","power",f"{p:.9f}")
            return
    raise AssertionError("no design")
for bias in ('0.000005','0.00001','0.00002','0.00003'):
    noisy(D(bias),D(3)/40000)
print('Improved three-control estimate, two to one')
assert (D(26)/5/625)/(D('37.5')+16)>D('0.000155')
for bias in ('0.000005','0.00001','0.00002','0.00003','0.00005'):
    noisy(D(bias),D('0.000155'))
