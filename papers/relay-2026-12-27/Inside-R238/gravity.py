"""R238. Arithmetic bounds, matched clocks and nonlinear oscillator replay.

Use python -B gravity.py with NumPy. The finite propagation is a resolution
check. The proof in Gravity.md uses no truncation of the nonlinear solution.
"""
from math import cos, sin, exp, pi, sqrt, log, factorial
from fractions import Fraction as Q
import numpy as np

assert Q(27,16)*Q(5,2) + Q(80,3)*Q(16,15)*Q(7,10) < 25
assert 2*Q(5,2)**4 < 80
assert (1 + sqrt(2))**2 < 6 and (1 + 1/sqrt(2))**2 < 3
assert 2*pi*16/15*sqrt((.5+.5/4)**2+1/8)<5
assert log(2)<.7
for m in range(4, 161, 4):
    for n in (256, 4096, 2**24):
        eps = 1/(m*n)
        w = 1/sqrt(n)
        i0,i1 = .5-24*eps, .5+24*eps
        v0,v1 = .5+pi*eps, .5-pi*eps
        assert .25<=i0<=i1<=.75 and .45<v1<=v0<1
        assert abs((n*(v0-v1)-2*pi/m))<2e-8
        assert (1-w)>.93 and v1/(1+w)>.4
        assert abs(.25+.5*(i0*i0+i1*i1)-(.5+576*eps**2))<1e-14
        e2 = 3/(4*m)+1/4
        assert e2**2+1/(4*m)<.26
        # Dilation packet bound, both coherent and sharp number inputs.
        dilation = (2*eps/w + w/4 + 16/15*(w*(.5+.51)+576*eps**2+
                     pi*eps*.72))
        assert dilation<=3*w
        assert exp(8*(1+1/m)/n**2) < 2
        assert exp(2*sqrt(2)/n+8/(m*n*n)) < 2
        beta = 2*pi/m
        for s in (.1,.7,1):
            probs = [exp(-m/2)*(m/2)**j/factorial(j) for j in range(150)]
            amp = sum(p*np.exp(1j*j*beta*s) for j,p in enumerate(probs))
            closed = np.exp(m/2*np.expm1(1j*beta*s))
            assert abs(amp-closed)<3e-12
print("120 scale pairs, 360 characteristic functions and constant checks passed.")
print("Coherent input limits at the final gate")
print("m  P(correct M)  joint success  M rest distance to branch zero")
for m in (4,8,16,32,64,128):
    u = np.exp(m/2*np.expm1(2j*pi/m))
    pm = (1-u.real)/2
    print(f"{m:3}  {pm:.8f}    {(1+pm)/2:.8f}    {sqrt(1-abs(u)**2)/2:.8f}")
print("Sharp number inputs, m=4. Conservative per-input error certificate")
for n in (2**12,2**16,2**20,2**24):
    print(f"{n:9}   {(200/n+4/sqrt(n))**2:.4e}")

print("Coherent inputs. Optimal dependence on longitudinal energy levels")
print("m   label success  peak ratio M/G at even label")
for m in range(4,161,4):
    # Truncate far above either mean. Check the discarded mass numerically.
    g=np.zeros(482)
    a=np.zeros(482)
    g[0]=exp(-m/4)
    a[0]=exp(-m/2)
    for j in range(1,482):
        a[j]=a[j-1]*m/(2*j)
        if j%2==0:
            g[j]=g[j-2]*m/(2*j)
    assert abs(g.sum()-1)+abs(a.sum()-1)<1e-13
    assert (a[::2]<=g[::2]).all()
    assert abs(np.maximum(g,a).sum()/2-(.75-exp(-m)/4))<1e-13
    level=np.arange(482)/(2*m)+.75/m
    assert abs(g@level-a@level)<1e-13
    assert abs((g-a)@(level**2)-1/(8*m))<1e-13
    ratios=a[:2*m:2]/g[:2*m:2]
    assert np.argmax(ratios)==m//4
    if m in [4,8,16,32,64,128]:
        print(f"{m:3}   {np.maximum(g,a).sum()/2:.9f}    {max(ratios):.9f}")
print("40 expansion comparisons passed.")

# Frozen joint comparison. Discretize the scalar energy E in units
# of spacing 1/16. Pad above the initial support for the translation.
for n in (256,1024,4096):
    B=sqrt(n)
    count=int(16*B)
    for b in (1-1/sqrt(n),1.,1+1/sqrt(n)):
        slope=2*log(2)*(1-1/b)
        for shift in (0,1,3,27,91,count,count+1):
            d=shift/16
            E=np.arange(count+shift)/16
            state=np.zeros(E.size,complex)
            state[:count]=np.exp(1j*slope*E[:count])/sqrt(count)
            moved=np.zeros_like(state)
            moved[shift:]=state[:count]
            assert np.max(abs((E[shift:]-d)/b-E[:count]/b))<1e-12
            factor=np.vdot(state,moved)
            assert abs(factor-max(0,1-d/B)*np.exp(-1j*slope*d))<1e-12
            assert abs(1-factor)<=d*(1/B+abs(slope))+1e-12
print("63 frozen comparison translations and calibration factors passed.")

def propagate(n,m,beta,dimension,steps):
    # beta = positive area momentum b at each batched node.
    # Both branch speeds, both input types. The gravitational transverse
    # factor is common across clock branches and cancels from the overlap.
    nodes,wts=beta
    b=np.repeat(nodes,2)
    eps=1/(m*n)
    v=np.tile([.5+pi*eps,.5-pi*eps],len(nodes))
    lam=n*v/b
    j=np.arange(dimension)
    off=np.sqrt(np.arange(1, dimension)/2)
    z,mat=np.linalg.eigh(np.diag(off,1)+np.diag(off,-1))
    start=np.zeros((3,dimension),complex)
    start[0,0]=1
    start[1,m//2]=1
    start[2,0]=exp(-m/4)
    for k in range(1,dimension):
        start[2,k]=1j*sqrt(m/(2*k))*start[2,k-1]
    def pot(t):
        # Taylor-summed U-q^2/2 through degree 14 for the split calculation.
        # U = [cosh(sqrt(8) q)-1]/8.
        q2=z*z/(n*n*m*t)
        r=1.
        for k in range(14,4,-2):
            r=1+8*q2*r/(k*(k-1))
        assert np.max(8*q2)<.2
        return (v/b)[:,None]*(eps*z**4/(3*t)*r)+z*z/(8*lam[:,None]*t*t)
    def multiply(a,p):
        return ((a@mat)*np.exp(1j*p[:,None,:]))@mat.T
    states=multiply(start,z*z/(4*lam[:,None]))
    dt=1/steps
    rot=np.exp(-.5j*dt*lam[:,None]*(j+.5))
    for step in range(steps):
        states*=rot[:,None,:]
        states=multiply(states,-dt*pot(1+(step+.5)*dt))
        states*=rot[:,None,:]
    states=multiply(states,-z*z/(8*lam[:,None]))
    ref=np.exp(-1j*lam[:,None,None]*(j+.5))*start
    norm=np.sum(abs(states)**2,axis=-1)
    assert np.max(abs(norm-1))<1e-8
    overlap=np.einsum('i,ijk,ijk->j',wts,states[0::2].conj(),states[1::2])
    # Probability of the plus port in G and minus port in either M state.
    read=(overlap*np.exp(-1j*pi/m)).real
    success=(1+read*np.array([1,-1,-1]))/2
    return np.r_[success,np.max(np.linalg.norm(states-ref,axis=2))]

def check(n,d,f,k):
    nodes,wts=np.polynomial.legendre.leggauss(k)
    wts=wts*np.cos(pi*nodes/2)**2
    assert abs(sum(wts)-1)<1e-9
    return propagate(n,4,(1+nodes/sqrt(n),wts),d,n*f)
print("Finite nonlinear material propagation m=4, including the b packet")
print("N   vacuum G   Fock M    coherent M   node error   grid shift")
for n in (32,64,128,256):
    low=check(n,22,4,9)
    high=check(n,32,8,13)
    diff=max(abs(low[:3]-high[:3]))
    assert diff<2e-5 and high[-1]<25*4/n
    print(f"{n:3}  {high[0]:.6f}   {high[1]:.6f}   {high[2]:.6f}    {high[3]:.6f}    {diff:.2e}")
print("All checks passed. Finite runs are numerical regressions.")
