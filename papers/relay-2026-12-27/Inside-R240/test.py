"""R240 held-out speed and error-interval tests, no empirical inputs."""
from itertools import product
import sympy as s
import numpy as np

q,T,d,x,mu,nu,r=s.symbols('q T d x mu nu r',positive=True)
P=(x-d)*((1+mu)*x-1)-(1-d)*nu*x
rr=(1-mu)/(1+mu)
def zero(y):
    assert s.simplify(y)==0
poly=s.Poly(P,x)
a,b,c=poly.all_coeffs()
zero(2*c/a-d*(1+rr))
zero(2*(-b/a-d)/(1+rr)-1-(1-d)*nu)
zero(P.subs({mu:nu,x:1}))
zero(P.subs({mu:nu,x:d/(1+nu)}))
laws=[s.sqrt(T*(T-q)-s.Rational(1,10)*q**i) for i in (2,4)]
exact=s.sqrt(T*(T-q))
for n in (0,1):
    for V in laws: zero((V-exact).diff(q,n).subs(q,0))
zero((laws[1]-exact).diff(q,2).subs(q,0))
zero(-4*T*laws[0].diff(q,2).subs(q,0)-s.Rational(7,5))
print('Equal matched backgrounds. Quadratic alternative splits probe. Quartic matches at zero.')
print('family     E       Z       threshold Z    axial squared speed')
for name,V in zip(('selected','quadratic','quartic'),[exact]+laws):
    for E,Z in [(.5,.5),(.6,.35),(.3,.55)]:
        chi=float((2*V.diff(q,2)/V.diff(q)).subs({T:1,q:E-Z}))
        axial=(1-chi*Z)/(1+chi*E)
        assert axial>0
        print('%9s %6.2f  %6.2f     %10.7f    %12.8f'%(name,E,Z,1/chi,axial))
        if name=='quartic' and E!=Z:
            A=float((V.diff(q)**2+V*V.diff(q,2)).subs({T:1,q:E-Z}))
            assert A<0
n=0
# Scale and shear never enter the parameter-free predictions.
for scale,stretch,load,change in product((.01,.3,1.,2.,40.),(-2.,-.4,0.,.8,1.4),
                                         (.03,.25,.5,.69), (0.,.1)):
    R=scale*(1+np.exp(np.array([stretch,-stretch])))
    d2=1-scale/R
    C=scale*load
    u=(1+4*change)*load
    slow=(1-u)/(1+u)
    for trans,di in zip(R,d2):
        H=(1-di)*trans
        v=C/H
        assert abs(H-scale)<2e-13
        assert (1-slow)/(1+slow)>=v-1e-12
        # Direct symmetric 2x2 polynomial in wave speed.
        Cmat=np.diag([di,1])
        Amat=np.diag([1,1+u])
        Bmat=np.array([[0,np.sqrt((1-di)*load)],[np.sqrt((1-di)*load),0]])
        O=Bmat*0
        M=np.diag(1/np.sqrt(np.r_[np.diag(Amat),np.diag(Cmat)]))
        roots=np.linalg.eigvalsh(M@np.block([[-Bmat,Cmat],[Cmat,O]])@M)
        x1,x2=roots[2:]**2
        assert abs(2*x1*x2-di*(1+slow))<1e-12
        assert abs(2*(x1+x2-di)/(1+slow)-1-C/trans)<1e-12
        if change==0:
            assert abs(slow-(H-C)/(H+C))<1e-12
            assert abs(x2-1)<1e-12
        else:assert x2<1-1.e-6
        n+=1
print(n,'probe comparisons passed')
values=[((1-y)*R-C)/((1-y)*R+C) for y,R,C in product((.495,.505),(1.98,2.02),(.495,.505))]
assert 3/17+.01<min(values)<1/3<max(values)
print('Interval [%.8f,%.8f] separates 3/17 +/- 0.01'%(min(values),max(values)))
