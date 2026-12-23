"""Norm, pressure and probability bounds for scale-dependent readout.
Uses pi<22/7 and exp(t) <= 1/(1-t) for 0<=t<1.
"""
from fractions import Fraction as F
pi=F(22,7)
eps=F(1,50); m=F(1,2)
A=10**32; w=F(1,10**14); L=385_000_000
assert 256*10**6*(1+eps**2+m)<L
def gap2(x):
    return ((1-eps**2)*x-m)**2+4*eps**2*x*x
assert F('1.732')**2<3<F('1.733')**2
def early(u):
    return m/(1-eps**2-2*eps/u)
assert F('.512')<early(F('1.733'))<early(F('1.732'))/(1-3*w)<F('.513')
assert F(1,4)/(1-3*w)<F('.251')
for start,end,g,hs in [
    (F('.512'),F('.513'),F('.025'),F('1.149')),
    (F('.25'),F('.251'),F('.252'),F('1.017'))]:
    # g^2 is convex. E+ <= (trace+gap)/2. Each h_c >= 1+x^3.
    assert max(gap2(start),gap2(end))<g*g
    E=(m+(1+eps**2)*end+g)/2
    assert hs< (1+start**3)*F('1.016')
    assert hs**2>((1+end**3)**2+end**3*E)*F('.984')**2
    G=2*pi*hs/w
    press=end**3*2*pi**2*hs/w**2/(3*A)
    assert press<F('.00011')
    rate=end**3/2*(g*F('.00028')+(L+G)/A)+27*w
    assert rate<F('0.00000061')
    cost=6*w*L+3*pi*hs*F('.00000061')
    assert cost<F('.000030')
    print(f"x={float(start):.3f}..{float(end):.3f}, pressure < {float(press):.6e}, rate < {float(rate):.6e}, vector error < {float(cost):.6e}")
assert 2*(pi*F('.016')/2)**6<F('.000023')**2
a,b=F('.007063'),F('.004')
assert a*a>2*F('.00002494') and b*b>2*F('.000007994')
d=2*F('.000053')+a+b
assert d<F('.01118') and F('.01118')**2<F('.000125')
print("Both output codes correct with probability > 0.999875.")
print("All arithmetic certificates passed.")
