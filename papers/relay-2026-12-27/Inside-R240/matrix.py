"""Algebra and finite diagnostics for the matrix extension."""
import sympy as s
import numpy as np

def zero(x):
    assert s.simplify(x)==0,x

r,phi,q,T,E,Z,L,a,h,j,u,v=s.symbols('r phi q T E Z L a h j u v',positive=True)
# Hessian minimization along a longitudinal signal polarization
A=s.Function('A')(r)
zero((A**2).diff(r,2)+2*A*(A*(A.diff(r)/A)**2-2*(A.diff(r)/A)*A.diff(r)-A.diff(r,2)))
# Tangential Hessian of a completely arbitrary Cartesian function
b,c=s.symbols('b c')
# The identity uses only the 2-jet, represented here by an arbitrary quadratic.
u0,u1,u2,u3,u4,u5=s.symbols("u0:6")
G=u0+u1*b+u2*c+u3*b*b+u4*b*c+u5*c*c
cart=G.subs({b:r*s.cos(phi),c:r*s.sin(phi)})
p={b:r*s.cos(phi),c:r*s.sin(phi)}
direction=(-s.sin(phi),s.cos(phi))
Hess=s.hessian(G,(b,c)).subs(p)
zero(r*cart.diff(r)+cart.diff(phi,2)-r**2*(s.Matrix(direction).T*Hess*s.Matrix(direction))[0])
print("Polarization minimum and arbitrary angular Cartesian Hessian passed")
# Axis rotation at a crossing
rot=s.Matrix([[s.cos(phi),-s.sin(phi)],[s.sin(phi),s.cos(phi)]])
C=rot*s.Matrix([[0,E],[E,0]])*rot.T
zero(s.trace(C))
zero((C[0,0]-C[1,1])**4-16*E**4*s.sin(2*phi)**4)
for n in (0,1,2):
    zero(((b-c)**4).diff(b,n).subs({b:0,c:0}))
print("Off-axis contrast and invisible value, gradient and Hessian passed")
# Exact comparison function in w=sqrt(Z)
for R in [T,L]:
    f=T-R+s.sqrt(R*(R-E+v*v))
    zero(f.diff(v,2)-s.sqrt(R)*(R-E)/(R-E+v*v)**s.Rational(3,2))
    zero(f.subs(v,s.sqrt(E))-T)
    zero(f.diff(v).subs(v,s.sqrt(E))-s.sqrt(E))
    H=T-R+s.sqrt(R*(R-q))
    zero((H**2).diff(q,2)+(T-R)*s.sqrt(R)/(2*(R-q)**s.Rational(3,2)))
print("Both envelope laws, axial tangent and squared concavity passed")
# All 3 entries under rotated preparations. Test the general angular
# minimum and average inequalities on a nonsymmetric concave perturbation.
angles=np.arange(720)*2*np.pi/720
n=0
for tr in np.linspace(-.62,.62,37):
    rho=np.linspace(abs(tr)/2+.001,.81-tr/2,80)
    t=rho[:,None]
    X=t*np.cos(angles)
    Y=t*np.sin(angles)
    f=1-tr-.012*(X+.2*Y)**4-.002*(X-.3*Y)**2
    assert f.min()>0
    assert np.max(np.diff(np.min(f,axis=1)))<=3e-14
    assert np.max(np.diff(np.mean(f,axis=1)))<=3e-14
    n+=f.size
print(n,'angular evaluations of a test function, monotonicities passed')
print('Crossing E=.5, eta=.1. axis rotation, G, discrepancy')
for p in [0,7.5,15,22.5,30,37.5,45]:
    d=.1*np.sin(np.deg2rad(2*p))**4
    print('%4.1f    %.8f   %.8f'%(p,1-d,d))
for lo in (.65,.8,.9,.999,1.):
    for tr in np.linspace(-.6,.6,41):
        V=1-lo+np.sqrt(lo*(lo-tr))
        assert V<=np.sqrt(1-tr)+1e-14
        E0=np.linspace(max(tr,0),lo,250)
        lower=1-E0+np.sqrt(E0*(E0-tr))
        assert np.max(lower-V)<2e-14
print("Half-load example at 90 percent capacity:",'%.6f to %.6f'%(.1+np.sqrt(.9*.4),np.sqrt(.5)))

print("Rotated axes: local V, channel energy/b, axial stiffness test")
for E0 in (.25,.5):
    eta=.1
    h=2*E0
    G=1-eta*h**4
    V=np.sqrt(G)
    energy=V+E0*(1+4*eta*h**3)/V
    d=(1-4*eta*h**3)/(2*V)
    dd=-6*eta*h**2/V-(1-4*eta*h**3)**2/(4*V**3)
    axial=d+2*E0*dd
    assert (axial>0)==(E0==.25)
    print('%.2f      %.8f  %.8f   %+.8f'%(E0,V,energy,axial))
