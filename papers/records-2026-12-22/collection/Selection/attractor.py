"""Arbitrary phase data in the sub-pressure band. Offline checks for Attractor.md."""
from fractions import Fraction as F
from math import sqrt, log, factorial
import numpy as np
from scipy.integrate import solve_ivp

A, C = F('.00080594'), F('.00034124')
Y, m, kmax = 10600, 10**11, 30
EPS, U = F('4.4e-7'), F('1e-9')


def certificate():
    # Bounds independent of the unresolved phase angle. Time factors are in the paper.
    eps, u = EPS, U
    v = 1-8*eps
    dmin = 1-3*eps/2
    delta = F('1.02e-11')
    assert (kmax*Y)**2/(m*m*F('.9999')**2) < delta
    assert kmax**2/(3*C*Y*v) < 83
    d, e = F('2.6e-5'), F('9e-10')
    assert kmax**4*Y/(4*C*v*m*m*F('.9999')**2*dmin**2) < d*d
    assert (4+83)*delta/dmin**2 < e
    assert 6+d+e < F('6.01')
    assert 1/(1-10*(d+e)) < F('1.001')
    assert sum(F(10**j,factorial(j)) for j in range(16)) > Y
    lam = F('5.2e-12')
    assert delta/(2*dmin*dmin) < lam
    assert 2+3*eps + 2*(3+F('4.5')*eps*(1+eps/2)/dmin) < F('8.1')
    osc = (2*lam+(F('8.1')+F('6.01'))*lam/2)*F('1.001')
    assert osc < F('5e-11') and osc+e*F('1.001') < u
    assert 2*lam+(F('8.1')+F('6.01')+4)*lam/2 < F('7e-11')
    print('All forward subintervals: drift in P+V < 1e-9 times initial sum norm.')
    # Compare the homogeneous expansion kernels.
    assert (1-F('4.1')*eps)**2 < 1-8*eps
    assert F('4.1')/(1-F('4.1')*eps) < F('4.2')
    assert 1+A/C < F('1.84')**2
    assert F('4.2')*(F('.7')+F('1.84')) < 11
    assert 3*C/(2*A+5*C)>F('.30')
    assert F('1.1e-9')+11*eps < F('5e-6')
    assert F('1.1e-9')+F('.60001')*u/(1-u) < F('1.8e-9')
    assert F('.60001')/(1-u) < F('.601')
    assert 1/(1-u)**2 < F('1.01')
    assert F('1.8e-9')+F('.601')*F('1.01')*u+11*F('2.1e-12') < 3*u
    assert u/(1-u)+F('.601')*2*F('1.01')*u < 3*u
    assert 11*eps+3*u < F('5e-6')
    # Norm and shape bounds.
    assert (F('4e-13')**2)*27 < F('2.1e-12')**2
    for y, h in [(1,F('1.60e-10')),(3,F('1.42e-9'))]:
        assert F(y,Y)**2*(A+C*y**3*(1+8*eps))/(A+C*Y**3*v)<h*h
    assert Y*(1+8*eps)<10601
    # Solve for |B/A_g| from an endpoint contrast bound.
    g = F('5e-6')
    lim = (10601*F('.600001')+F('.6')+g)/(1-g-10601*F('1.001')*F('1.60e-10'))
    assert lim < 6400
    for r, goal in [(10,F('8e-8')), (6400,F('3.5e-5')), (10**6,F('.0053'))]:
        ez = (3*u+(1+3*u)*F('1.42e-9')*r)/F('.30')
        eo = (3*u+(1+3*u)*F('1.60e-10')*r)/F('.30')
        ej = F('1.7e-11')
        upper = (1+ez)/(1-eo)/(1-ej)-1
        lower = 1-(1-ez)/(1+eo)/(1+ej)
        assert max(upper,lower) < goal
        print(f'|B/A_g| <= {r:7d}: relative shape error below {float(goal):.7g} on 0 <= z <= 2.')
    # Sign-independent bound for the decaying line.
    h2 = (A+C*Y**3)/(A+C)
    assert h2*v*(1-3*u)**2 / ((1+8*eps)**2*(1+3*u)**2) > 595200**2
    assert h2*(1+8*eps)*(1+3*u)**2 / (v**2*(1-3*u)**2) < 595230**2
    print('Exact decaying line: 595200 < |initial contrast / present contrast| < 595230.')
    assert 213766479**3 < m*m/(3*C) < 213766480**3
    print('The extrapolated dust energy crosses the barrier between y=213766479 and 213766480.')


def numerical_examples():
    # This is the closed dust comparison, not the rapidly oscillating exact flow.
    ratio = float(A/C)
    def rhs(N,p):
        y = Y*np.exp(-N)
        return -p+1.5/(1+ratio/y**3)*(1-p)
    sol = solve_ivp(rhs, (0, log(Y)), [.6], method='DOP853',
                    rtol=1e-12, atol=1e-14, dense_output=True)
    assert sol.success
    print('Dust reference. y, growing potential, decaying potential, decaying contrast relative to initial')
    for y in [Y,1000,100,10,3,1]:
        p = sol.sol(log(Y/y))[0]
        scale = sqrt((ratio+y**3)/(ratio+Y**3))
        print(f'{y:5d}  {p:.8f}    {y/Y*scale:.6e}    {scale:.6e}')


def resolved():
    # Independent original and transformed linear systems with the same background.
    # Backwards from today at a resolved test mass; use N=0 today in this check only.
    a, c, mass = float(A), float(C), 12.
    k2 = 1e-7*3400*3402
    def rhs(t, z):
        alpha,v = z[:2]
        s, om = mass*np.sin(alpha), mass*np.cos(alpha)
        J = s*s+v*v
        H = np.sqrt(a+J/3)
        f, g, eta = v*v/J, v*s/J, H/om
        R, K = J/H**2, k2*np.exp(-2*t)/H**2
        D = 1+3*g*eta
        P, W = z[2:6].reshape(2,2)
        dist = (-K*P-3*R*f*W)/(R*D)
        dp = -P+R*f*W+R*g*eta*dist
        dw = P+(3*(2*f-1)-R*f)*W-3*g*eta*dp+K*g*eta*W+(K-R)*(1-f)*eta**2*dist
        p, u = z[6:].reshape(2,2)
        d = K*g*eta/D
        e = K*eta**2*(1-f)*(1+3*f-K/R)/D**2
        return np.r_[v/H,-3*v-s*om/H,dp,dw,
                     -(1+d)*p+R*f*u,(1+e)*p+(-R*f+d)*u]
    I = np.eye(2).ravel()
    sol = solve_ivp(rhs,(0,-.4),np.r_[0.,sqrt(3*c),I,I],method='DOP853',
                    rtol=1.e-12,atol=1.e-14,t_eval=np.linspace(0,-.4,1001))
    assert sol.success
    alpha,v = sol.y[:2]
    s,om = mass*np.sin(alpha),mass*np.cos(alpha)
    H = np.sqrt(a+(v*v+s*s)/3)
    D = 1+3*v*s*H/((v*v+s*s)*om)
    p,w = sol.y[2:6].reshape(2,2,-1)
    x,u = sol.y[6:].reshape(2,2,-1)
    assert np.max(abs(x-p)+abs(u-w/D))<2e-9
    assert np.max(abs(x[0]*u[1]-x[1]*u[0]-np.exp(-sol.t)*H/H[0]))<2e-9
    print('Resolved m=12 check: both systems and the exact determinant agree to within 2e-9.')


if __name__ == '__main__':
    certificate()
    numerical_examples()
    resolved()
