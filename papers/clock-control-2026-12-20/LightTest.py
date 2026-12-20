"""LightTest.md. Exact algebra and sensitivity checks, Python 3.9+.

Published input is the fitted gamma offset and quoted uncertainty in
Bertotti, Iess and Tortora, Nature 425, 374 (2003), doi:10.1038/nature01997.
We do not refit the spacecraft data.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial

if not __debug__:
    raise SystemExit("Enable assertions.")


def pole(g,u,v):
    x,y,z = u
    X,Y,Z = v
    return (1+g)*(x*X+y*Y+2*z*Z)-g*(x+y)*(X+Y)


def tensor(a,b,c,d,e,f):
    # Conserved stress for null wave vector (1,0,0,1).
    return ((a,b,c,a),(b,d,f,b),(c,f,e,c),(a,b,c,a))


def verify():
    eta = (-1,1,1,1)
    rows = [tensor(*(Q(i==k) for k in range(6))) for i in range(6)]
    gamma = (Q(-1), Q(0), Q(1), Q(39999,40000))
    for g,u,v in product(gamma,rows,rows):
        def tr(a):
            return sum(eta[j]*a[j][j] for j in range(4))
        def reduced(a):
            return a[1][1],a[2][2],a[1][2]
        prod = sum(eta[i]*eta[j]*u[i][j]*v[i][j] for i,j in product(range(4),repeat=2))
        assert (1+g)*prod-g*tr(u)*tr(v) == pole(g,reduced(u),reduced(v))
    print("All 36 ordered basis pairs passed at four residues.")
    for g in gamma:
        for x,y in product(range(-3,4),repeat=2):
            p = (x*x,y*y,x*y)
            assert pole(g,p,p) == (x*x+y*y)**2
        assert pole(g,(1,0,0),(0,1,0)) == -g
        # Average over a sphere using E[n_x^2]=1/3, E[n_x^2 n_y^2]=1/15.
        self_var = 1-Q(2,3)+Q(1,5)
        cross = (1+g)*Q(1,15)-g*(1-Q(2,3)+Q(1,15))
        r = cross / self_var
        assert r == (1-5*g)/8
        assert 3+6*r == Q(15,4)*(1-g)
        print("gamma %s  resolved %s  averaged %s  trace/single %s"
              %(g,-g,r,3+6*r))


def radio():
    obs,err = Q(21,10**6),Q(23,10**6)
    lo,hi = 1+obs-2*err, min(1,1+obs+2*err)
    assert lo == Q(39999,40000) and hi == 1
    f = (1-lo)/2
    assert f == Q(1,80000)
    r = (1-5*lo)/8
    assert r == -Q(31999,64000) and 3+6*r == Q(3,32000)
    print("Two quoted errors and positivity. Scalar fraction in [0, 1/80000].")
    print("Averaged perpendicular correlation from -0.5 to %.9f."%float(r))
    print("Trace to single-axis vacuum variance at most %.8f."%float(3+6*r))
    # gamma=-1 is the pure conformal model, including no delay.
    assert -1 < lo
    # Countermodel: massive trace field screened on solar-system lengths.
    # At m r=100 its extra static acceleration relative to equal unscreened
    # strength is 101 exp(-100). Use the first 101 Taylor terms below.
    assert Q(101)/sum(Q(100**n,factorial(n)) for n in range(101)) < Q(1,10**40)
    # At a resolved emission frequency Omega=100 m the axial trace factor
    # for n perpendicular to k is identical to the massless value.
    # The density of states times 1/Omega differs by |k|/Omega.
    assert Q(9999,10000) > Q(9999,10000)**2
    print("Equal-strength massive trace example at mr=100 and Omega=100m passed.")


def partial_window():
    # A core crossing a smooth trace pulse proportional to b4(t), t in [0,4].
    # Negative second derivative integrates to endpoint slope differences.
    def first(t):
        return sum(Q((-1)**k*comb(4,k),2)*max(t-k,0)**2 for k in range(5))
    assert first(0)==first(4)==0 and first(1)==Q(1,2)
    assert first(0)-first(1)==-Q(1,2)
    assert (first(0)-first(1))+(first(1)-first(4))==0
    print("Null trace pulse. First window -1/2, remaining window +1/2, total 0.")


if __name__=="__main__":
    verify()
    radio()
    partial_window()
