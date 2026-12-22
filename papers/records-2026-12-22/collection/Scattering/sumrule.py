"""Direct quadrature of the phase sum rule and a deliberately excluded pole."""
import mpmath as mp
if not __debug__:raise RuntimeError("Enable assertions")
mp.mp.dps=44
pi=mp.pi
b=mp.sinh(pi)
def factor(z,b):
    return (z-1j*b)/(z+1j*b)
def test(name,f,s,inside):
    ref=f(s)
    assert abs(abs(ref)-1)<mp.mpf("1e-40")
    slope=mp.im(mp.diff(f,s)/ref)
    def integrand(t):
        if abs(t-s)<mp.mpf("1e-24"):return slope**2
        return abs((f(t)-ref)/(t-s))**2
    points=sorted(set([-mp.inf,-b,-1,0,s,1,b,mp.inf]))
    integral=mp.quad(integrand,points)/(2*pi)
    print(name,*(format(float(x),".12f") for x in (s,slope,integral,mp.sqrt(1+s*s)*slope)))
    if inside:assert abs(integral-slope)<mp.mpf("1e-30")
    else:assert slope<0 and abs(integral+slope)<mp.mpf("1e-30")
    return slope
print("factor, sinh(theta), local slope, positive integral / 2pi, rapidity slope")
test("reference",lambda t:mp.mpc(1),b,True)
d=test("matched",lambda t:factor(t,b)**4,b,True)
assert abs(d*b-4)<mp.mpf("1e-40")
assert abs(factor(b,b)**4-1)<mp.mpf("1e-40")
test("product",lambda t:factor(t,b)*factor(t,1)**2,mp.mpf(2),True)
test("pole_excluded",lambda t:1/factor(t,b),b,False)
for width in [mp.mpf(1)/10,mp.mpf(1)/10000]:
    f=lambda t:factor(t-3,width)*factor(t+3,width)
    d=mp.im(mp.diff(f,1)/f(1))
    print("narrow pair: width, local slope at 1, amplitude difference at 3",
          *(format(float(x),".12f") for x in (width,d,abs(f(3)-f(1)))))
print("All sum-rule checks passed.")
