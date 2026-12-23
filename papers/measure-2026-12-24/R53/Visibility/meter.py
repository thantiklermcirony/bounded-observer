"""R53. Arithmetic in the bound on the cost of the second, recording pulse."""
from fractions import Fraction as F
from math import comb
if not __debug__:
    raise RuntimeError("Enable assertions")


def sobolev(r):
    # Mean of squared real derivatives, integrate in u = (x-center)/r.
    c = [F(0) for _ in range(13)]
    for j in range(7):
        c[2*j] = F(3003,512)/r*(-1)**j*comb(6,j)
    assert r*sum(a/(i+1) for i,a in enumerate(c))/2 == 1
    vals=[]
    for order in range(3):
        vals.append(r/2*sum(a*b/(i+j+1) for i,a in enumerate(c) for j,b in enumerate(c)))
        c=[(i+1)*a/r for i,a in enumerate(c[1:])]
    return vals


wide,narrow=[sobolev(r) for r in (F(1,4),F(1,128))]
for label,(a,b,c),d in (('broad',wide,181),('narrow',narrow,185000)):
    assert b*c<d**4
    print(label,'mean squares of S, S1, S2:',*(format(float(x),'.10g') for x in (a,b,c)),'D <',d)

m=F(1024,45045)
eta=F(1,10**7)
pi=F(22,7) # upper bound
assert 6/m/eta**2>26*10**15
assert 2*pi/m<17**2
assert F(59,4000)**3 > F(4**4,(12*36)**3)
W=F(59,4000)
gamma=17*W*(181+185000)/8
assert gamma<6000
Amin=26*10**15
B=2*pi*W*181/160000000
assert 160000000**2<Amin
assert B<F(11,10**8)
assert 140*F(1,4)**3 < 3
assert F(7,6)**2 < 2
phase=3*pi**2*(wide[0]+2*wide[1])/(4*Amin)+B**2/2
assert phase<F(2,10**12)
cost=(B+phase+2*B*gamma)**2/4
assert cost < F(44,10**8)
print('Upper bounds')
for label,q in [('incoming norm',gamma),('control length',B),
                ('self phase',phase),('one-bit loss',cost)]:
    print(label,format(float(q),'.10g'))
print('All rational inequalities passed.')
