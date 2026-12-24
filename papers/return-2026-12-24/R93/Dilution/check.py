"""Check reciprocal-stiffness identity and exact interval bounds."""
import sympy as s
from fractions import Fraction as Q
n,w,k,y=s.symbols('n w k y',positive=True)
g=s.Function('G')(n)
t=1/g-y*y/(n*w)
delta=n*n*g.diff(n)**2/g-n*n*g.diff(n,2)/2-g*g*y*y/(n*w)
assert s.simplify(delta-n**2*g**2*t.diff(n,2)/2)==0
print('Reciprocal curvature identity: exact.')
# For k=w=y=1 pick the chord of 1/n plus an arch, or the chord itself.
for low,high in [(Q(1,8),8),(Q(1,1000),2),(Q(3,7),Q(9,7)),(Q(1,3),300)]:
    for i in range(65):
        x=low+(high-low)*i/64
        cap=low*high/(x*(high+low-x))
        for arch in (0,1,5):
            T=(high+low-x)/(low*high)+arch*(x-low)*(high-x)
            G=1/(T+1/x)
            v2=G*x/(x*(x-G))
            assert 0<v2<=cap<=1
            if arch==0: assert v2==cap
            if 0<i<64 and arch: assert v2<cap
        if i==32:
            assert cap==4*low*high/(high+low)**2
            print('span',high/low,'midpoint cap on v^2 = %.9g'%float(cap))
T=4-(n-1)**2
G=1/(T+1/n)
D=s.simplify(delta.subs({w:1,y:1,g:G}).doit())
assert s.simplify(D+n*n*G*G)==0
assert D.subs(n,1)==-s.Rational(1,25)
print('Finite-interval escape at n=1: v^2=1/4, delta=-1/25. Necessary test only.')
for span in (2,4,11,101,1101):
    print('scale factor ratio %4d, mid-density v cap %.8g'%(span,2*span**1.5/(span**3+1)))
print('PASS 780 exact speed comparisons, signs, chord sharpness')
