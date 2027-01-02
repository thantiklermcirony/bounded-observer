"""Independent deterministic checks for Poles.md. Python 3 with NumPy."""
from fractions import Fraction as F
from itertools import combinations
from math import ceil, log, sqrt, sin
import numpy as np


def response(s, x, p):
    return sum(w*s/(s+t) for t,w in zip(x,p))


def identities(x,p,a,b,c):
    U,V,W = [response(s,x,p) for s in (a,b,c)]
    def pairs(scales):
        def term(i,j):
            q = p[i]*p[j]*(x[i]-x[j])**2
            for s in scales:
                q /= (s+x[i])*(s+x[j])
            return q
        return sum(term(i,j) for i,j in combinations(range(len(x)),2))
    if sum(p) == 1:
        D = b*U-a*V-(b-a)*U*V
        assert D == a*b*(b-a)*pairs((a,b)) >= 0
        A = a+b+(b-a)*(U-V)
        d = 2*float(D)/(float(A)+sqrt(A*A-4*(b-a)*D))
        z = float(a)*(1/(float(U)-d)-1)
        assert abs(float(V)+d-float(b)/(float(b)+z)) < 2e-13
    S = (c-a)*b/V-(c-b)*a/U-(b-a)*c/W
    assert S*(U/a)*(V/b)*(W/c) == (b-a)*(c-a)*(c-b)*pairs((a,b,c)) >= 0
    z = a*b*(V-U)/(b*U-a*V)
    M = (b-a)*U*V/(b*U-a*V)
    assert 0 < M <= 1 and z >= 0
    assert M*a/(a+z) == U and M*b/(b+z) == V
    lo,hi = 0.,float(U)
    for _ in range(50):
        d = (lo+hi)/2
        if (c-a)*b/(V+d)-(c-b)*a/(U-d)-(b-a)*c/(W-d) > 0:
            lo=d
        else:
            hi=d
    k = (c/(W-d)-b/(V+d))/(c-b)
    z = a/(U-d)/k-float(a)
    assert k >= 1-5e-13 and z >= -5e-13
    assert abs(a/(k*(a+z))-(U-d)) < 5e-13
    assert abs(b/(k*(b+z))-(V+d)) < 5e-13
    assert abs(c/(k*(c+z))-(W-d)) < 5e-13
    return d,1/k,z


def split():
    x,y = F(1,4),F(3,4)
    p = (F(1,2),F(1,2))
    m = (x+y)/2
    assert response(x,(x,y),p)-x/(x+m) == F(1,24)
    g = sqrt(x*y)
    k = ((sqrt(y)-sqrt(x))/(sqrt(y)+sqrt(x)))**2
    u = sqrt(2/(3-k+sqrt((1-k)*(9-k))))
    a = g*(1-u)/(1+u)
    b = g*g/a
    gap = k*u*(1-u*u)/(2*(1-k*u*u))
    print("Equal split, calibrated squared speed 1/2, gap at scale 1/4 = 1/24")
    print(f"Equal split, free squared speed, worst error = {gap:.12f}")
    for t in (a,b):
        print(f"scale {t:.12f} mixed {response(t,(x,y),p):.12f} pure {t/(t+g):.12f}")
    for t in np.geomspace(1e-5,1e5,2001):
        assert abs(response(t,(x,y),p)-t/(t+g)) <= gap+1e-14
    print("twist     raw echo error      two-scale error")
    for e in (1.,.1,.01,.001):
        h = (2*sin(e/2)/e)**2
        err = response(a*h,(x*h,y*h),p)-a*h/(a*h+g*h)
        assert abs(err-gap) < 1e-14
        print(f"{e:<8g} {sin(e/2)**4/4:.10e}    {err:.12f}")
    d,M,z = identities((x,y),(F(1,4),F(1,4)),F(1,16),F(1,2),F(4))
    print(f"Half total mass, scales (1/16,1/2,4), best fit M={M:.10f} z={z:.10f} error={d:.10f}")
    e,tail,tau,alpha = .01,.001,.006,.05
    assert 2*(tail+tau) < gap
    print("Ideal independent readout, twist .01, repetitions per scale",ceil(2*log(4/alpha)/tau**2))
    for t in (a,b):
        s = t*(2*sin(e/2)/e)**2
        r = 1/(1+e*(e*s+sqrt((e*s)**2+4*s))/2)
        cutoff = ceil(log(tail*(1+r)/2)/log(r))-1
        assert 2*r**(cutoff+1)/(1+r) <= tail < 2*r**cutoff/(1+r)
        print(f"scale {s:.12f} cutoff {cutoff} ticks")


def resolvent():
    K = np.array([[.4,.3j,.13],[-.3j,-.8,.22j],[.13,-.22j,.25]],complex)
    w,B = np.linalg.eigh(K)
    U0 = np.diag([1.,1.,1j])
    v = np.array([1.,1j,-2.])/sqrt(6.)
    eye = np.eye(3)
    normK = max(abs(w))
    gamma = sqrt(2.)
    s = .4
    limit = np.linalg.solve(s*np.eye(2)+K[:2,:2]@K[:2,:2],s*v[:2])
    limit = np.vdot(v[:2],limit).real
    print("Noncommuting unitary, two slow and one fast coordinates")
    print(f"limiting response {limit:.12f}")
    print("twist        observed error      proven bound")
    for e in (.1,.03,.01,.003,.001,.0003,.0001):
        U = U0@(B*np.exp(1j*e*w))@B.conj().T
        A = (eye-U)/e
        c = (s*e+sqrt(s*s*e*e+4*s))/2
        y = np.linalg.solve(eye*c+A,c*v)
        C = np.vdot(y,y).real
        X = A.conj().T@A
        direct = np.vdot(v,np.linalg.solve(s*eye+X,s*v))
        assert abs(direct-C) < 1e-10
        h = min(1,e*(c+normK)/gamma)
        bound = 2*(e*normK**2/2+normK*h)/c+h*h+(c-sqrt(s))/(c+sqrt(s))
        assert abs(C-limit) <= bound
        print(f"{e:<11g}  {abs(C-limit):.8e}      {bound:.8e}")


if __name__ == "__main__":
    n=0
    for x in combinations(map(F,(0,1,2,3,5,8)),3):
        for s in combinations(map(F,(1,2,3,6,9)),3):
            for M in (F(1),F(1,2)):
                p = (M/2,M/3,M/6)
                identities(x,p,*s)
                n+=1
    print(n,"rational mixtures, exact pair identities and numerical minimax checks passed")
    for t in (F(1,10),F(1,100),F(1,10000)):
        x,p = (0,1/(1-t)),(t,1-t)
        delta = response(F(1),x,p)-F(1,2)
        mse = t+(1-t)*(sqrt(x[1])-1)**2
        assert mse <= 4*delta
        print(f"Sharpness test p(0)={float(t):g} MSE/delta={mse/delta:.9f}")
    split()
    resolvent()

