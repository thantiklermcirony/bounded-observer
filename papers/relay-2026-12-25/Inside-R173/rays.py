"""Solve the Doppler and group-direction equations directly. No shell
support formula is used in the solver. Units hbar=1. NumPy only.
"""
from math import sqrt
import numpy as np

G = np.array([[1.,.3,-.2],[.3,1.7,.1],[-.2,.1,1.2]])
K = np.linalg.inv(G)
I = np.eye(3)
assert np.linalg.eigvalsh(G).min() > .5


def jet(p, m, eta):
    # Analytic value, gradient, Hessian of F(e)=e+eta*e^3, e^2=m^2+p K p
    e = sqrt(m*m+p@K@p)
    v = K@p/e
    d = 1+3*eta*e**2
    return e+eta*e**3,d*v,d*(K-np.outer(v,v))/e+6*eta*e*np.outer(v,v)


def solve(z,w,rate,omega,m,eta=0):
    # Estimate the stationary point using the rest solution.
    e = omega
    for _ in range(10):
        e -= (e+eta*e**3-omega)/(1+3*eta*e**2)
    p = G@z*sqrt((e*e-m*m)/(z@G@z))
    l = jet(p,m,eta)[1]@z/(z@z)
    for _ in range(25):
        E,v,H = jet(p,m,eta)
        f = np.r_[v-w-l*z,E-w@p-omega*rate]
        if abs(f).max()<2e-14:
            assert l>0
            return p@z,p,l
        J = np.zeros((4,4))
        J[:3,:3]=H
        J[:3,3]=-z
        J[3,:3]=v-w
        dx = np.linalg.solve(J,f)
        p -= dx[:3]
        l -= dx[3]
    raise ArithmeticError(f)


def frame(w):
    d=1-w@G@w
    rate=sqrt(d)
    L=I-np.outer(w,G@w)/(1+rate)
    return rate,L


def square(z,w,m,omega,rate,L):
    plus,p,s=solve(L@z,w,rate,omega,m)
    minus,_,_=solve(-L@z,w,rate,omega,m)
    return ((plus+minus)/(2*omega))**2


def tests():
    rng=np.random.default_rng(302173)
    omega=2.
    m,n=.45,1.36
    i,j=(m/omega)**2,(n/omega)**2
    for run in range(180):
        u=rng.normal(size=3)
        beta=(run%19)/25
        w=beta*u/sqrt(u@G@u)
        z=rng.normal(size=3)
        g=z@G@z
        rate,L=frame(w)
        d=1-w@G@w
        for sp in (m,n):
            a,p,s=solve(L@z,w,rate,omega,sp)
            assert abs(a-omega*w@G@L@z/rate-sqrt((omega**2-sp**2)*g))<1e-10
        # Unknown rod and clock changes. Recover both from two squared readings.
        k=1+.04*rng.uniform(-1,1)
        distorted=L+0.015*rng.normal(size=(3,3))
        zz=distorted@z
        rate*=k
        A=square(z,w,m,omega,rate,distorted)
        B=square(z,w,n,omega,rate,distorted)
        H=(A-B)/(j-i)
        assert abs(H-(zz@G@zz+(w@G@zz)**2/d))<2e-10
        assert abs(A/H+i-rate*rate/d)<3e-11
    print('180 oblique frames. Both raw phases and inverse clock and rod test passed.')


def contrast():
    # Nonlinear reparametrization f(e) shared across all masses at the same frequency.
    z = np.array([.2,1.,-.5])
    u=np.array([1.,-.3,-.2])
    u-=z*(z@G@u)/(z@G@z)
    u/=sqrt(u@G@u)
    paths=[z, np.array([.2,-.6,.1])]
    paths.append(-sum(paths))
    eta=.03
    h=.0004
    print('frequency  first derivative  inferred ratio b/omega from two transverse returns')
    for omega in (1.55,2.,2.6):
        def path(t):
            w=t*u
            r,L=frame(w)
            return sum(solve(L@x,w,r,omega,m,eta)[0] for x,m in zip(paths,(.4,.9,1.1)))
        slope=(path(h)-path(-h))/(2*h)
        assert abs(slope)<1e-6
        row=[]
        for mass in (.4,1.1):
            def leg(t):
                # Deliberately deform rods with an additional even term.
                w=t*u
                r,L=frame(w)
                return solve((1+.23*t*t)*L@z,w,r,omega,mass,eta)
            q,p,l=leg(0.)
            curvature=(leg(h)[0]+leg(-h)[0]-2*q)/h**2
            row.append((l**2,l*curvature))
        (x,y),(a,b)=row
        ratio=1+(x*b-a*y)/(x-a)/omega
        e=omega
        for _ in range(12):
            e-=(e+eta*e**3-omega)/(1+3*eta*e**2)
        ref=e/(1+3*eta*e*e)/omega
        assert abs(ref-ratio)<1e-6
        print(f'{omega:5.2f}        {slope:+.3e}            {ratio:.6f}')


def foil():
    # Exact one-branch counterexample with a different clock and length law.
    mass=1.7
    gap=2.3
    for i in range(20):
        w=np.array([i/25.,-.12,.13])
        r=1-mass*(w@G@w)/(2*gap)
        L=I/sqrt(r)
        for omega in (2.5,3.,4.,5.):
            z=np.array([1.,-.35,.3])
            rest=sqrt(2*mass*(omega-gap)*(z@G@z))
            # Complete the square in the translated Galilean shell.
            radius=sqrt(2*mass*(omega*r-gap)+mass**2*(w@G@w))
            assert abs(radius*sqrt((L@z)@G@(L@z))-rest)<1e-12
    print('80 one-branch Galilean counterexamples passed all opposite-leg checks.')


if __name__=='__main__':
    tests()
    contrast()
    foil()
