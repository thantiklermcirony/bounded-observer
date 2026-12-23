"""Interval certificate for the moving reader. Requires python-flint."""
from collections import Counter
from flint import arb as R, ctx

ctx.prec = 192
pi = R.pi()
n = 8192
h, k = R(1)/8, R(2)**49
z, d = R(2)**-15, R(2)**-84
r, s = R("0.999"), R("1.001")
a, t = R("0.194196295451"), R("1.013532743907")
w, ell = R("0.04"), R(1)/4
L = 128*pi/35
def show(name, val):
    print(name, R(val).str(17))

# Cubic nearest-neighbor snake. Adjacent indices in each row form a pair.
plane = [(x if y%2 == 0 else 31-x, y) for y in range(16) for x in range(32)]
route = [(x,y,u) for u in range(16) for x,y in (plane if u%2 == 0 else plane[::-1])]
assert len(set(route)) == n
assert all(sum(abs(i-j) for i,j in zip(p,q))==1 for p,q in zip(route, route[1:]))
assert all(p[1:]==q[1:] for p,q in zip(route[::2], route[1::2]))
events = [(i*(1<<69), i) for i in range(n)]
events += [(9*(1<<84)+i*(1<<69), n-1-i) for i in range(n)]
assert all(p[0]<q[0] for p,q in zip(events,events[1:]))
assert Counter(x[1] for x in events) == Counter({i:2 for i in range(n)})
print("cells, write/erase hops, rail points", n, len(events), 12*(1<<84)+1)
stop = 9+n*z
assert R("9.76")-ell*2>stop and 10-ell<11
assert R("9.86")-R(".1")-2*ell>stop and 10+R(".1")-ell<11
assert (6*h).cos()**2>R(1)/2
lag = 3*(1-(1-2*a**2).sqrt())
assert lag<R(".12")
assert -R("4.53")+r*(9-(n-1)*z)>4
assert -R("4.47")+4*s<-ell-lag and -R("4.53")+r*(R("5.5")-n*z)>ell
assert (R(".06")+R("5.5")*(s-r)+s*z)<R(".073")
for K, T in [(-1,R.tanh),(0,lambda x:x),(1,R.tan)]:
    J = 2*(T(h*(t+3*ell))-T(h*t))-T(2*h)+T(h/2)
    eta0 = abs(2*a*n*J-2*pi*K/3)
    show(f"phase discrepancy K={K}",eta0)
    assert eta0<R("1.32e-11")
eta = R("1.32e-11")
t0=R(".58")
assert (R(".5")+w)/r<t0
m1,m2,m3 = [(L+R(6)/8)*(8*pi)**j for j in range(1,4)]
d1=3*pi/w+m1*t0
d2=d1**2+m2*t0
d3=d1**3+3*d1*m2*t0+m3*t0
delta=(3*d2+8*h*h+(d3+8*h*h*d1)/k)/k
assert L/2+R(3)/8<7
C1=n*(s*d1+7)
C2=n*n*(s*s*d2+14*s*d1+49)+n*s*m1
jump=s*d1+L+R(6)/8
G0,G1,G2=4,160,6500
for j,b in enumerate((G0,G1,G2)):
    assert (16/(5*ell)).sqrt()*(3*pi/ell)**j<b
C=G0*C2+2*G1*C1+G2
e1,e2,e3=10*n*s*delta,40*d*C,10*G0*jump*(2*n*d).sqrt()
E=e1+e2+e3
risk=(E+eta)**2
for key,val in [("per-clock residual",delta),("second derivative bound",C),
                ("propagation cost",e1),("rail smooth cost",e2),
                ("rail jump cost",e3),("distance bound",E),
                ("loss upper bound incl blank",risk)]:
    show(key,val)
A, B=R(35)/256,5*pi**2/4
lo=L*(A/s-R(".073")**2*B/(2*r))
hi=L*A/r
assert 0<lo<pi/2<hi<pi
assert E<lo.sin()<hi.sin()
p=(lo.sin()-E)**2
show("pair rotation lower bound",lo)
show("pair rotation upper bound",hi)
show("transfer lower bound",p)
show("hopping norm",1/(2*d))
show("mean energy upper bound",1/d+n*(s*k+L/2+R(3)/8))
speed=(stop+R(3)/8-(1+stop)*risk)/R("9.76")
show("required share of hopping norm",speed)
energy_fraction=1-(1-speed**2).sqrt()
show("required energy as share of 1/d",energy_fraction)
show("energy lower bound",energy_fraction/d)
assert R(".986")<speed<1 and energy_fraction>R(".834")
show("loss bound with idle perturbation",(E+eta+R("1e-6"))**2)
show("transfer bound with idle perturbation",(lo.sin()-E-R("1e-6"))**2)
assert risk<R("5.99e-9") and p>R(".8625")
