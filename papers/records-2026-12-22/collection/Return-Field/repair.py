"""Finite-frequency phase bounds, radial and transverse enclosures and a resolved low-frequency check."""
from fractions import Fraction as F
from math import sqrt,factorial
import numpy as np
from scipy.integrate import solve_ivp
import sky
A=F('.00080594')
C=F('.00034124')
w=F('1e-7')
Y=10600
mass=10**11
delta=F('3e-5')
example=(float(A),0.,float(C),0.,0.,float(w))
def check():
    h=F('3e-7')
    assert A+2*C*Y**3<29000**2
    assert 29000<mass*h
    assert F(3,2)*(F(11,7)*3+F(25,2)*h)<8*(1-F('2.36')*h)
    assert sum(F(10**j,factorial(j)) for j in range(16))>Y
    r=F('2.36')*h
    lo=(1-80*h)/(1+r)
    hi=1/((1-80*h)*(1-r))
    assert 1-delta<lo<hi<1+delta
    print('Corrected energy, certified ratio to dust between %.8f and %.8f'%(lo,hi))
    # Rational bounds on the causal path length.
    # Integral 2/sqrt(C)*(1/sqrt(1060)-1/sqrt(10600)).
    bounds=[]
    from math import isqrt
    def recip(x):
        scale=10**15
        n=isqrt((scale**2*x.denominator)//x.numerator)
        return F(n,scale),F(n+1,scale)
    c0=C*(1-delta)
    c1=C*(1+delta)+A/1060**3
    lo=2*(recip(1060*c1)[0]-recip(Y*c1)[1])
    hi=2*(recip(1060*c0)[1]-recip(Y*c0)[0])
    assert F('2.2737')<lo<hi<F('2.2740')
    assert F('.4397')<1/hi<1/lo<F('.4400')
    print('Maximum causal length %.8f to %.8f, speed required %.7f to %.7f'%(lo,hi,1/hi,1/lo))
    pred=sky.trial(example)
    print('Dust proxy, not the exact rapidly oscillating field. Chi2 %.6f'%sky.score(pred))
    # Monotone sums for the analytic reference only. The exact H need not be monotone for this step.
    worst=0.
    for i,(_,_,tag) in enumerate(sky.m):
        D=[]
        z=float(sky.y[i]-1)
        for sign in (-1,1):
            grid=np.linspace(0,z,65537)
            f=1/np.sqrt(float(A)+float(C*(1-sign*delta))*(1+grid)**3)
            line=z*np.mean(f[1:] if sign<0 else f[:-1])
            assert line<40
            dm=np.sin(np.sqrt(float(w))*line)/np.sqrt(float(w))
            dh=f[-1]
            D.append({'DH_over_rs':dh,'DM_over_rs':dm,'DV_over_rs':(dm*dm*dh*z)**(1/3)}[tag])
        assert D[0]<pred[i]<D[-1]
        worst=max(worst,max(abs(a-sky.data[i]) for a in D)/sqrt(sky.v[i,i]))
    print('Max marginal distance in numerical enclosures %.6f'%worst)
    assert worst<1.98
def slow(m=30):
    # Forward time. State is alpha, velocity, log scale, H, integrated residual.
    # Lower frequency allows direct integration. It is not the high-mass proof.
    rho0=1.5*float(C)
    def eq(t,S):
        a,v,l,h,J=S
        u=m*np.sin(a)
        target=1.5*(-v**2*a*v+h*(u**2-m*a*u*np.cos(a)))
        return v,-3*h*v-u*m*np.cos(a),h,-v*v,np.exp(3*l)*target
    sol=solve_ivp(eq,(0,10),[0,sqrt(2*rho0),0,sqrt(float(A+C)),0],
                  t_eval=np.linspace(0,10,1001),rtol=2e-12,atol=2e-14,method='DOP853')
    a,v,l,h,j=sol.y
    e=(v**2+(m*np.sin(a))**2)/2
    assert max(abs(h*h-float(A)-2*e/3))<1e-11
    assert max(abs((e+1.5*h*a*v)*np.exp(3*l)-rho0-j))<1e-11
    return sol.t,e*np.exp(3*l)/rho0,(e+1.5*h*a*v)*np.exp(3*l)/rho0
if __name__=='__main__':
    check()
    for m in [1,4,30]:
        t,x,b=slow(m)
        print('Resolved m=%d. Max relative variation %.7f, corrected %.7f'%(m,max(abs(x-1)),max(abs(b-1))))
