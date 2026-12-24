"""One shared excitation vs two autonomous copies. Python 3 + NumPy."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, log, sin, sqrt

import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O")
rng = np.random.default_rng(97027)
D, g, offset = 1., .02, 4.
R, C = [1672,1648,1656,1632], [2172,2064,2148,2040]
pairs = [(0,3), (1,2), (2,1), (3,0)]

def close(a,b):
    np.testing.assert_allclose(a,b,atol=8e-12,rtol=8e-12)

def cross(z):
    G,A,B,H = z
    return (G-A)*(B-H)/((G-B)*(A-H))

def odds(z):
    return z/(1-z)

def exact(x):
    a,b = x[0]-x[1],x[0]-x[2]
    assert x[0]+x[3] == x[1]+x[2]
    p = lambda i,j: Q(x[i],x[i]+x[j])
    # Fixed two-port confusion, unequal retention and a blank on either arm.
    read = lambda z: (Q(3,5)*z+Q(1,20)*(1-z))/(Q(4,5)*z+Q(3,5)*(1-z))
    # Loss only, left:right ratio 7:9.
    loss = lambda i,j: Q(7,9)*odds(p(i,j))
    for i,j,k in product(range(4),repeat=3):
        assert odds(p(i,k)) == odds(p(i,j))*odds(p(j,k))
        assert loss(i,j)/loss(i,i) == Q(x[i],x[j])
        assert loss(i,j)/loss(j,i) == Q(x[i],x[j])**2
    for j in range(4):
        assert cross([read(p(i,j)) for i in range(4)]) == Q(a,b)**2
    z = [p(i,j) for i,j in pairs]
    assert cross([read(v) for v in z]) == Q(a,b)**2
    d1,d2 = z[0]-z[3],z[2]-z[1]
    assert (d1+d2)/(d1-d2) == Q(a,b)
    assert d2/d1 == Q(a-b,a+b)
    score = 2*d2-d1
    # U=1000, D=1, g=1/50. Rational bounds for the all-delay example.
    mu2 = Q(x[0]+x[3],2500)
    assert mu2 > Q(114,100)**2 and 1+4*mu2 > (1+4*Q(37,100))**2
    assert mu2 < 2 and Q(316,1000)**2 < Q(1,10)
    assert max(Q(abs(x[i]-x[j]),2500) for i,j in pairs) <= Q(528,10000)
    bound = 2*Q(528,10000)*(Q(100,114)+Q(100,37))/(1001*Q(316,1000))
    assert bound < Q(12,10000) and abs(score) > 6*Q(12,10000)
    n = ceil(5*log(100)/float(score)**2)
    print(f"S={x[0]+x[3]}, cross ratio {cross(z)}, D2/D1 {d2/d1}, "
          f"score {float(score):+.9f}, sufficient accepted trials/setting {n:,}")

def full(x):
    # Arbitrary orthonormal images. These are representatives on four
    # strength eigenstates, not a simulation of the entire exchange lattice.
    V = np.linalg.qr(rng.normal(size=(6,4))+1j*rng.normal(size=(6,4)))[0]*np.sqrt(x)
    B = g*np.vstack([np.kron(V,np.eye(4)),np.kron(np.eye(4),V)])
    close(B.conj().T@B, g*g*np.diag(np.add.outer(x,x).ravel()))
    H = np.block([[np.zeros((16,16)),B.conj().T],[B,D*np.eye(48)]])
    E,U = np.linalg.eigh(H)
    assert np.sum(abs(E-D)<1e-10) == 32 and offset+E.min()>0
    eye = np.eye(64)
    times = [.072, .45, 1., 4., 19., 133.]
    states = [(U*np.exp(-1j*t*E))@U[:16].conj().T for t in times]
    dressed = {}
    for i,j in product(range(4),repeat=2):
        k = 4*i+j
        total = x[i]+x[j]
        omega = sqrt(D**2+4*g*g*total)
        e = eye[:,k]
        bright = np.r_[np.zeros(16),B[:,k]/(g*sqrt(total))]
        l,r = bright.copy(),bright.copy()
        l[40:] = r[:40] = 0.
        dark = sqrt(x[j]/x[i])*l-sqrt(x[i]/x[j])*r
        close(np.vdot(dark,dark),1)
        close(H@dark,D*dark)
        c,d = sqrt((1+D/omega)/2), sqrt((1-D/omega)/2)
        for sign,vec in [(-1,c*e-d*bright),(1,d*e+c*bright)]:
            energy = (D+sign*omega)/2
            close(H@vec,energy*vec)
            dressed[i,j,sign] = offset+energy,vec
        for t,Y in zip(times,states):
            state = Y[:,k]
            expected = 4*g*g*total/omega**2*sin(omega*t/2)**2
            left,right = [float(np.vdot(v,v).real) for v in (state[16:40],state[40:])]
            close(left,expected*x[i]/total)
            close(right,expected*x[j]/total)
            close(np.vdot(dark,state),0.)
    # Empty-sector-only probe changes first copy. Verify every spectator.
    for j in range(4):
        m0,final = dressed[0,j,-1]
        products = []
        for i in (1,2):
            probe = np.zeros((64,64))
            swap = np.zeros((4,4))
            swap[i,0] = swap[0,i] = 1.
            probe[:16,:16] = np.kron(swap,np.eye(4))
            close(probe@U[:,abs(E-D)<1e-10],0)
            gaps = []
            for sign in (-1,1):
                m,initial = dressed[i,j,sign]
                assert abs(np.vdot(final,probe@initial)) > .01
                gaps.append(m/m0-1)
            assert min(gaps)>0
            close(sum(gaps),sqrt(D**2+4*g*g*(x[0]+x[j]))/m0)
            products.append(gaps[0]*gaps[1])
            close(products[-1],g*g*(x[0]-x[i])/m0**2)
        close(products[0]/products[1], (x[0]-x[1])/(x[0]-x[2]))
    print("64-state test: 32 dark levels, 96 launch/time cases, "
          "16 bright transitions, four spectator ratios OK")

def blockade(x):
    # Exact four-state reduction including a finite double occupation cost.
    errors, ratios, n, uniform = [], [], 0, 0
    for i,j in product(range(4),repeat=2):
        a,b = g*sqrt(x[i]), g*sqrt(x[j])
        mu = sqrt(a*a+b*b)
        for penalty in [0., 10., 100., 1000.]:
            energy = 2*D+penalty
            H = np.array([[0,a,b,0],[a,D,0,b],[b,0,D,a],[0,b,a,energy]])
            evals,U = np.linalg.eigh(H)
            for t in [.1, 1., 3., 20., 300.]:
                state = U@(np.exp(-1j*t*evals)*U[0])
                assert abs(state[3]) <= 2*mu/energy+1e-12
                y = abs(state[1])**2+abs(state[2])**2
                assert y>1e-8
                dark = abs(b*state[1]-a*state[2])/mu
                err = abs(abs(state[1])**2/y-(a/mu)**2)
                limit = 2*abs(a*a-b*b)*t/energy
                assert dark <= limit+1e-11 and err <= dark/sqrt(y)+1e-11
                rho = (sqrt(D*D+4*mu*mu)-D)/4
                if energy-mu*mu/rho >= D+rho:
                    assert sum(abs(evals-D)<rho) <= 1
                    uni = 2*abs(b*b-a*a)/mu/(energy-D)*(1+mu/rho)
                    assert dark <= uni+1e-11
                    uniform += 1
                if penalty==1000 and t==1 and (i,j) in pairs:
                    errors.append(err)
                    ratios.append(limit/sqrt(y))
                n += 1
    print(f"Double occupancy: {n} finite-time and {uniform} uniform-bound checks")
    print(f"U=1000 and t=1 opposite pairs "
          f"max error {max(errors):.8g}, max bound {max(ratios):.8g}")

def independent(x):
    t = 300.
    z = []
    for v in x:
        omega = sqrt(D**2+4*g*g*v)
        z.append(4*g*g*v/omega**2*sin(omega*t/2)**2)
    y = {}
    for i,j in product(range(4),repeat=2):
        left,right = z[i]*(1-z[j]),z[j]*(1-z[i])
        y[i,j] = left/(left+right)
        close(odds(y[i,j]),odds(z[i])/odds(z[j]))
    d = (y[2,1]-y[1,2])/(y[0,3]-y[3,0])
    assert abs(d-(x[2]-x[1])/(x[0]-x[3]))>.9
    print(f"Independent copies, t={t:g}: D2/D1 {d:+.8f}, odds still transitive")

for name,x in [('Real',R),('Complex',C)]:
    print(name)
    exact(x)
    full(x)
    independent(x)
    blockade(x)
print("All checks passed.")
