"""R53. Rational bounds, then a separate 16-state finite-register replay.
Use python -B check.py with NumPy. No online services or data required.
"""
from fractions import Fraction as Q
from math import comb, pi, factorial
from decimal import Decimal as D, localcontext
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")


def moment(k):
    # E[f(s)^k], u=2s-1 and f=u(1-u^2)^3.
    if k % 2:
        return Q(0)
    return sum(Q((-1)**j*comb(3*k, j), k+2*j+1) for j in range(3*k+1))


m = moment(2)
assert m == Q(1024,45045)
assert 140*Q(factorial(3)**2,factorial(7)) == 1
eta = Q(1,10**7)
pihi = Q(22,7)
Alo = 6/(eta**2*m)
Ahi = 2*pihi/(eta**2*m)
assert 26*10**15 < Alo < Ahi < 28*10**15
phase_err = 10*pihi*eta**2
assert phase_err < Q(32,10**14)
fail = phase_err**2/4
assert fail < Q(26,10**27)
# Robustness with k in [0.9,1.1] and calibrated meters.
worst = pihi/20 + Q(11,10)*phase_err
assert worst**2/4 < Q(62,10000)

# Stress at fixed projector eigenvalue in a volume fraction nu.
nu = Q(1,512)
a = eta/(2*nu)
B0,B1,B2 = Q(4), Q(2), Q(3)  # h_*^2, |d/dv|, |d^2/dv^2| on [2,5]
z1,z2 = Q(2,3),Q(1,6)
f1,f2 = Q(14),Q(96)
def envelope(B, u, w, vmax):
    b0,b1,b2 = B
    u0,u1,u2 = u
    w1,w2 = w
    r0 = b0*u0
    r1 = b1*u0 + b0*u1*w1
    r2 = b2*u0 + 2*b1*u1*w1 + b0*(u2*w1**2 + u1*w2)
    p0,p1 = r0+vmax*r1, 2*r1+vmax*r2
    assert r0 < Q(2,vmax)
    assert p0 < Q(3,vmax**2)
    assert p0+r0 < Q(2,vmax)
    assert p1 < Q(6,vmax**3)
    assert p1+r1 < Q(2,vmax**2)
    return [r0,r1,r2,p0,p1]


echo = envelope((B0,B1,B2), (a,14*a,96*a),(z1,z2),5)
assert echo[4] < Q(31,1000)
# q=140t^3(1-t)^3. Loose bounds by product, t in [0,1].
q0,q1,q2 = Q(140),Q(840),Q(4200)
t = pihi/Alo
g0 = (t*q0+t**2*q0**2/4)/nu
g1 = (t*q1+t**2*q0*q1/2)/nu
g2 = (t*q2+t**2*(q1**2+q0*q2)/2)/nu
meter = envelope((9,12,32), (g0,g1,g2),(Q(1),Q(2,3)),7)
assert max(meter)<Q(1,10**6)
print('Integral f^2',m, 'A between',float(Alo),float(Ahi))
print('Upper errors  phase %.6g  ideal read %.6g  calibrated +/-10%% %.7f' %
      (float(phase_err),float(fail),float(worst**2/4)))
for tag,v in [('echo',echo),('controls',meter)]:
    print(tag,'bounds for rho, rho1, rho2, p, p1',*(format(float(x),'.7g') for x in v))

# Independent high precision moment expansion with a geometric tail estimate.
def dec(q):
    return D(q.numerator)/q.denominator


with localcontext() as c:
    c.prec = 70
    Pi = D("3.1415926535897932384626433832795028841971693993751058209749445923078")
    e = dec(eta)
    A = 2*Pi/(e**2*dec(m))
    coeff = Q(1)
    diff = Q(0)
    for k in range(1,11):
        coeff *= (Q(1,2)-(k-1))/k
        diff -= coeff*moment(k)*eta**k
    delta = 2*A*dec(diff)
    assert abs(delta-Pi/2) < dec(phase_err)
    assert 2*A*e**12/(1-e) < D("1e-66")
    print('A (rounded) %.12e' % float(A))
    print('Phase d minus pi/2 (series)',format(delta-Pi/2,'.8E'))

# Directly integrate TWO signs, without pairing equal and opposite times.
# Nodes are not mirrored by hand. A common phase is removed, then
# the remaining ~1e8 radian terms are summed at extended precision.
def direct(sign, N):
    ss,ww = np.polynomial.legendre.leggauss(N)
    with localcontext() as c:
        c.prec = 55
        integral = D(0)
        for node,weight in zip(ss,ww):
            u = D.from_float(float(node))
            f = u*(1-u*u)**3
            integral += D.from_float(float(weight))/2*((1+sign*e*f).sqrt()-1)
        return float(-2*A*integral)


for N in (16,32,64):
    pm = [direct(s,N) for s in (1,-1)]
    assert np.max(np.abs(np.array(pm)-float(delta))) < 2e-13
    print('Root quadrature',N,'d++, d--',*(format(d,'.15f') for d in pm))

# From microscopic energy to the eigenphase on a control projector.
# u = pi*q/(2A).  The argument multiplies h_*^2.
nodes,weights=np.polynomial.legendre.leggauss(32)
r = (nodes+1)/2
q = 140*r**3*(1-r)**3
Af=float(A)
w = (pi*q+pi**2*q**2/(4*Af))/Af
angle = np.dot(weights/2,2*Af*w/(np.sqrt(1+w)+1))
assert abs(angle-pi)<1e-13

# Factor order: local setting at B, B's system, A's system, memory at A.
zero,one = np.eye(2,dtype=complex)
I=np.eye(2)
X = np.array([[0,1],[1,0]])
Y = np.array([[0,-1j],[1j,0]])
prep_proj=np.kron(np.diag([0,1]),(I-X)/2)
read_proj=np.kron((I-Y)/2,(I-X)/2)
def pulse(P):
    assert np.allclose(P@P,P) and np.allclose(P.conj().T,P)
    return np.eye(4)+(np.exp(-1j*angle)-1)*P
prep,read=np.kron(pulse(prep_proj),np.eye(4)),np.kron(np.eye(4),pulse(read_proj))
def replay(phase,b):
    gate=np.kron(I,np.kron(np.diag(np.exp(1j*np.array(phase))),I))
    out=read@gate@prep@np.kron(np.kron(b,zero),np.kron((zero+one)/np.sqrt(2),zero))
    assert abs(np.linalg.norm(out)-1)<1e-13
    return np.linalg.norm(out[1::2])**2

print('k        P(+|+)            P(+|-)            contrast')
for k in (.1,.5,.9,1,1.1,1.5,2):
    p,r=(replay([k*pm[0],0,0,k*pm[1]],b) for b in (zero,one))
    assert abs(p+r-1)<2e-13
    assert abs(p-r-np.sin(k*float(delta)))<2e-13
    print('%3g %18.12g %18.12g %18.12g'%(k,p,r,abs(p-r)))
for b in zero,one:
    assert abs(replay([0,0,0,0],b)-.5)<1e-14
print('Both locally calibrated, separately reduced controls give 1/2 for either bit.')
