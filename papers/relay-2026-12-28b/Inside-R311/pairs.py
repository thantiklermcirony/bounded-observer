"""R311. The invariant-mass test for the static pair response.

Python 3 with NumPy. The contact decomposition uses exact fractions. The
independent scalar replay uses real on-shell momenta and numerical quadrature.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import pi
import numpy as np


def exact():
    # Align the wave vector with the first spatial coordinate. Order the real
    # source as P, R_i, Q_11, Q_22, Q_33, Q_12, Q_13, Q_23. A rest stress
    # tensor is spatial. Transform the source into the pair frame.
    def rest(q, lam, mu):
        return lam*sum(q[:3])**2 + mu*(sum(t*t for t in q[:3]) +
                                        2*sum(t*t for t in q[3:]))

    def test(h, lam, mu, v, g):
        assert g*g-v*v == 1
        p,r,x,y,c,d,e,f,j,k = h
        q = (c,d,e,f,j,k)
        u = v*v
        n = sum(rest((c*g*g+p*u+2*s*r*v*g,d,e,f*g+s*x*v,
                      j*g+s*y*v,k),lam,mu) for s in (-1,1))/F(2)
        base = rest(q,lam,mu)
        t = d+e
        tr2 = d*d+e*e+2*k*k
        einstein = 2*p*t - t*t + tr2 - 2*(x*x+y*y)
        boundary = (p*(2*c-t) + c*c + (t*t-3*tr2)/F(2)
                    + 3*(x*x+y*y) + 4*r*r)
        remainder = lam*(p-t)**2 + mu*(p*p+tr2-2*(x*x+y*y))
        predicted = (base + u*((3*lam+mu)*einstein/F(2) +
                               (lam+mu)*boundary)
                     + u*u*remainder/(1+u))
        assert n/(1+u) == predicted

    count = 0
    for l,m in ((1,0),(-F(1,3),1)):
        for v,g in ((F(3,4),F(5,4)),(F(5,12),F(13,12))):
            for i,j in combinations_with_replacement(range(10),2):
                h = [F((a==i)+(a==j)) for a in range(10)]
                test(h,l,m,v,g)
                count += 1
    print(count, "rational polarization checks passed for trace and traceless stresses.")


def nodes(m, count=144):
    # Upper invariant mass 1. ds = 8r dr for opposite rest momenta of size r.
    x,w = np.polynomial.legendre.leggauss(count)
    rmax = np.sqrt(.25-m*m)
    r = .5*rmax*(x+1)
    s = 4*(r*r+m*m)
    weight = .5*rmax*w * 8*r * 2*r/np.sqrt(s)
    return r,s,weight


def scalar(m,xi,pitch):
    # No preaveraged stress formulas. Boost both individual momenta.
    r,s,w = [a[:,None] for a in nodes(m)]
    z,angle = np.polynomial.legendre.leggauss(10)
    e = np.sqrt(s+pitch*pitch)
    p0 = e/2+pitch*r*z/np.sqrt(s)
    q0 = e/2-pitch*r*z/np.sqrt(s)
    p1 = pitch/2+e*r*z/np.sqrt(s)
    q1 = pitch/2-e*r*z/np.sqrt(s)
    tr = r*r*(1-z*z)
    assert np.max(abs(p0*p0-p1*p1-tr-m*m)) < 1e-13
    assert np.max(abs(q0*q0-q1*q1-tr-m*m)) < 1e-13
    clock = s/2-2*p0*q0 + 2*xi*pitch*pitch
    longitudinal = -2*p1*q1-s/2+2*xi*e*e
    length = longitudinal+2*tr-s+4*xi*s
    assert np.max(abs(clock-length-(1-6*xi)*s-2*m*m)) < 1e-13
    terms = [clock**2,2*clock*length,length**2,longitudinal**2]
    return np.array([np.sum(f*w*angle/(2*e*e)) for f in terms])*(-1/(64*pi*pi))


def scalar_test():
    print("Coefficients of k^2 multiplied by 96 pi^2 at invariant mass cutoff 1.")
    print("mass     xi            PP           PQ           QQ           NN")
    for m,xi in ((0.,0.),(0.,1/6),(.12,0.),(.12,1/6),(.33,.1),(.45,0.)):
        r,s,w = nodes(m)
        trace = np.sum(w*(1-6*xi+2*m*m/s)**2)
        # Angular average of (2r^2 z^2/s - 1/2 + 2xi)^2.
        a,b = 2*r*r/s, 2*xi-.5
        nn = np.sum(w*(a*a/5+2*a*b/3+b*b))
        predicted = np.array([0.,-trace,trace/2,-1.5*nn])
        k = .0002
        diff = 96*pi*pi*(scalar(m,xi,k)-scalar(m,xi,0))/k**2
        assert np.max(abs(predicted-diff)) < 3e-6
        assert nn+1e-13 >= trace/9
        row = np.where(abs(predicted)<1e-13,0,predicted)
        print(("%5.2f  %8.5f" + "  %11.7f"*4) % (m,xi,*row))
    print("Individual-momentum replay at k=0.0002 agrees within 0.000003 in these units.")


def spins():
    # Independently check the Dirac and Proca squared traces by spin sums.
    i2 = np.eye(2)
    x = np.array([[0,1],[1,0]])
    z = np.diag([1,-1])
    y = 1j*x@z
    gamma0 = np.kron(z,i2)
    gamma1 = np.kron(1j*y,x)
    eta = np.diag([1,-1,-1,-1])
    print("Trace moments in scalar units for a Dirac pair and a real Proca pair.")
    for m in (.02,.12,.33,.45):
        r,s,w = nodes(m)
        for j in range(0,len(r),12):
            e = np.sqrt(s[j])/2
            p = np.array([e,r[j],0,0])
            q = np.array([e,-r[j],0,0])
            pp = e*gamma0-r[j]*gamma1
            qq = e*gamma0+r[j]*gamma1
            spin = m*m*np.trace((pp+m*np.eye(4))@(qq-m*np.eye(4)))
            proca = 4*m**4*np.trace((-eta+np.outer(p,p)/m**2)@eta@
                                     (-eta+np.outer(q,q)/m**2)@eta)
            assert abs(spin-2*m*m*(s[j]-4*m*m)) < 1e-12
            assert abs(proca-((s[j]-2*m*m)**2+8*m**4)) < 1e-12
        fermion = np.sum(w*4*m*m*(s-4*m*m)/s**2)
        vector = np.sum(w*((s-2*m*m)**2+8*m**4)/s**2)
        print("m %.2f   Dirac %.7f   Proca %.7f" % (m,fermion,vector))


if __name__ == "__main__":
    exact()
    scalar_test()
    spins()
