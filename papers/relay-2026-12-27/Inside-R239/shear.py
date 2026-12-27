"""Check anisotropic spacetime and the area response in R239."""
from geometry import tensors, zero
import numpy as np
import sympy as s
t=s.symbols("t",positive=True)
B,E,S,lam,h=s.symbols("B E S lam h",real=True)
z,x,w=s.symbols("z x w")
sig=s.Function("sigma")(t,z)
m=s.exp(2*sig)
g=s.diag(m,-m,-t**(1+h),-t**(1-h))
G,R=tensors((t,z,x,w),g)
Ric=s.Matrix(4,4,lambda a,b: sum(R[i,a,i,b] for i in range(4)))
vol=m*t
zero(g.det()+vol**2)
gram=-g.inv().extract([2,3],[2,3])
zero(gram.det()-t**-2)
for i,power in [(2,-h),(3,h)]:
    zero(-vol*g.inv()[0,0]*g.inv()[i,i]-t**power)
    zero(vol*g.inv()[1,1]*g.inv()[i,i]-t**power)
A=E+B*lam**2/2+(h**2-1)/4
p,q,r,u=s.symbols('p q r u')
replacement={sig.diff(t):A/t+p+q,sig.diff(z):-p+q,
             sig.diff(t,2):-A/t**2+r+u,sig.diff(z,2):r+u}
want=s.diag((2*E+B*lam**2)/t**2+(p+q)/t,(p+q)/t,0,0)
want[0,1]=want[1,0]=(q-p)/t
for value in Ric.xreplace(replacement)-want:
    zero(value)
print("Fixed area, unequal stretches, all 16 Ricci components passed")
print("Maxwell transverse weights t^(-h),t^h and label determinant t^(-2) passed")
a,b,c=s.symbols('a b c',positive=True)
D=a*c-b**2
for X in (a,b,c):
    zero(s.diff(s.sqrt(D),X)/s.sqrt(D)-s.diff(D,X)/(2*D))
print("Material response weight 1 for all positive transverse metrics with det=t^2")
def oddmean(d,p,rate,drift,degree,scale):
    xi=np.linspace(0,2*np.pi,1024,endpoint=False)
    return ((1-2*p/d+rate*drift)*(degree+scale*np.cos(xi))+
            2*rate*scale*np.cos(xi)).mean()
n=0
for degree in (-3,-1,1,2):
    for d in range(1,7):
        for p in range(d+1):
            k=1-2*p/d
            for l,r in ((1,2),(.25,1.5),(.9,1.1)):
                bound=abs(k)*abs(l-r)/(l+r)
                for drift in (-2*k/(l+r),-1,0,1):
                    a1=oddmean(d,p,l,drift,degree,.3)
                    a2=oddmean(d,p,r,drift,degree,-.5)
                    assert abs(a1-degree*(k+l*drift))<1e-12
                    assert abs(a2-degree*(k+r*drift))<1e-12
                    assert max(abs(a1),abs(a2))/abs(degree) >= bound-1e-12
                    if drift == -2*k/(l+r):
                        assert abs(max(abs(a1),abs(a2))/abs(degree)-bound)<1e-12
                    n+=1
print(n,"degree and rate comparisons passed")
print("clock rate, shear, scalar, x Maxwell, w Maxwell, material")
for l,H in ((1,0),(1.2,0),(1,.2),(.8,-.2),(1.2,.2)):
    print("%4.1f %+.1f %+.1f %+.1f %+.1f  0.0"%(l,H,l-1,H,-H))

alpha,g,R,v,k,zeta,omega,gp,gm=s.symbols('alpha g R v k zeta omega gp gm',real=True)
# Substitute a covector (c,1) into the quadratic action for transverse tests.
lag=((zeta**2-1)*(R**2+v**2)-2*g*R*zeta*v+alpha*(v+g*zeta*R)**2)/2
pol=s.expand(s.hessian(lag,(R,v)).det())
zero(pol-(((1+alpha*g**2)*zeta**2-1)*(zeta**2-1+alpha)-(1-alpha)**2*g**2*zeta**2))
zero(pol.subs(zeta,1)-(2*alpha-1)*g**2)
zero(pol.subs({alpha:0,zeta:(s.sqrt(g**2+4)+g)/2}))
long=omega**2+alpha*(gp*(omega-k)**2+gm*(omega+k)**2)
zero(s.discriminant(long,omega)+4*k**2*alpha*(gp+gm+4*alpha*gp*gm))
print("Principal symbols, transverse root and longitudinal discriminant passed")
print("g, alpha=0 fast speed, alpha=1 balanced growth per axial wave number")
for g0 in (.001,.05,.5,1.):
    print("%.3f %.7f %.7f"%(g0,(np.sqrt(g0**2+4)+g0)/2,g0/np.sqrt(1+g0**2)))
