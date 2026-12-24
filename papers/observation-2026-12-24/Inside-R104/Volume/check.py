"""Local and homogeneous checks of R104 Volume. Python 3 with NumPy."""
import math as m
import numpy as np
h=m.acosh(m.sqrt(2))
def build(q):
    B=((1+q)/(1-q))**2
    c=1-1/B
    l=m.sqrt(abs(c)*B)
    def D(u):
        return l*m.atan(l*u) if c>=0 else -l*m.atanh(l*u)
    A=2*m.exp(D(1))
    def x(z):return z+D(m.tanh(z))
    def Z(t):
        a,b=-32,32
        for _ in range(90):
            M=(a+b)/2
            if x(M)<t:a=M
            else:b=M
        return (a+b)/2
    # gamma=rho_c=1, delta=2/sqrt(B)
    def row(z):
        t=x(z)
        p=-A*m.exp(-t)
        pb=-m.sqrt(B)*m.atan2(1,m.sqrt(B)*m.sinh(z))
        T=-p*m.cosh(z)
        return p,pb,T
    eps=1e-4
    for z in np.linspace(-3,3,81):
        p,pb,T=row(z)
        def deriv(j):
            return (8*(row(z+eps)[j]-row(z-eps)[j])-(row(z+2*eps)[j]-row(z-2*eps)[j]))/(12*eps)
        assert abs(T*deriv(1)/deriv(0)-1)<8e-8
        u=m.sin(-pb/m.sqrt(B))**2
        y=B*u/(1+(B-1)*u)
        assert abs(y-1/m.cosh(z)**2)<5e-14
        V=1.987
        CE=1/V-V*p*p
        CB=1/(V*T)-V*T*y
        assert m.isclose(CE/T,CB,rel_tol=5e-11,abs_tol=5e-11)
        Y=0.32
        w=-0.74
        assert m.isclose(T**2*(w*w/2+Y*T**(-4/3)),(w*T)**2/2+Y*T**(2/3))
        if q==0:
            assert m.isclose(T,1+p*p/4) and m.isclose(pb,2*m.atan(p/2))
    for centre in np.linspace(-2,2,11):
        def r(t,E):
            V=m.exp(t)/A if E else m.cosh(Z(t))
            return V**(-1/3)*m.exp(-0.84+1.7*t)
        def statistic(E):
            return r(centre-h,E)*r(centre+h,E)/r(centre,E)**2
        assert abs(statistic(True)-1)<5e-14
        if q==0:assert abs(statistic(False)**3-1/(1+(m.sinh(h)/m.cosh(centre))**2))<5e-14
    centre=0
    pred=m.cosh(Z(h))**(-2/3)
    assert abs(pred-statistic(False))<1e-13
    print(f"{q:+.5f}  {A:11.7f}  {A**(-2/3):12.8f}   {pred:.8f}")
print("Scalar marks -acosh(sqrt(2)), 0, +acosh(sqrt(2)). E always predicts 1.")
print("q          T at turn    speed ratio   B statistic")
for q in [-1/3,-1/6,0,1/6,1/3]:build(q)
print("405 momentum derivatives and constraint identities. 55 affine drift tests.")
print("Zero-tail log error threshold",round(m.log(2)/24,9))
x=np.arange(4096)*2*np.pi/4096
ell=-.5
r=m.sqrt(3)*abs(ell)
expected=r*(2**(4/3)-1)/2
for eps in [1e-2,1e-3,1e-4]:
    a=ell+r*eps*np.sin(x)/2
    X=eps**2*np.cos(x)**2/2
    L=np.full_like(x,ell)
    for _ in range(8):
        p=2*(a+2*L)/3
        d=(1+p*p)**(4/3)
        dp=8*p/3*(1+p*p)**(1/3)
        eq=a*a/2-2*a*L+r*r/2+d*X
        L-=eq/(-2*a+4*dp*X/3)
    assert np.max(np.abs(eq))<3e-15
    A11=2*a-4*dp*X/3
    bracket=np.mean(-A11*np.sin(x)+d*r*eps*np.cos(x)**2)
    assert abs(bracket/eps-expected)<2.1*eps**2
    assert abs(np.mean(-2*a*np.sin(x)+r*eps*np.cos(x)**2))<1e-15
    print(f"Deformed E gradient. eps={eps:.4f} bracket/eps={bracket/eps:.9f} limit={expected:.9f}")

# Finite apparatus. Vb=1. E and B start at V=1 at central comparison.
# E is expanding there, B is at the turn. Integrate second order
# equations in the scalar coordinate, and check both first integrals.
Delta,eta,sigma=0.01,1.,0.007
gap=2*m.log(m.cosh(h))/3-eta*h*h/6
e=sigma+Delta*m.sqrt(1+eta)/3
assert gap>8*e
print("Finite loads. Worst-case log gap after windows and errors",round(gap-8*e,8))
def evaluate(a,d,B,steps):
    F0=1+a+d
    def dx(s,z):
        V=m.exp(s)
        F=1+a*V+d*V**(2/3)
        Fs=a*V+2*d*V**(2/3)/3
        return z,Fs/2+(F*(F-Fs)/(V*V*F0) if B else 0.)
    def sample(t):
        s,z=0.,0. if B else m.sqrt(F0)
        dt=t/steps
        for _ in range(steps):
            k1,l1=dx(s,z)
            k2,l2=dx(s+dt*k1/2,z+dt*l1/2)
            k3,l3=dx(s+dt*k2/2,z+dt*l2/2)
            k4,l4=dx(s+dt*k3,z+dt*l3)
            s+=dt*(k1+2*k2+2*k3+k4)/6
            z+=dt*(l1+2*l2+2*l3+l4)/6
        V=m.exp(s)
        F=1+a*V+d*V**(2/3)
        assert F-1<=eta
        assert abs(z*z-F*(1-F/(V*V*F0) if B else 1.))<2e-9
        return V
    nodes,weights=np.polynomial.legendre.leggauss(8)
    def window(t):
        V=np.array([sample(t+Delta*j) for j in nodes])
        # dt_proper / dx is proportional to V. The two phases
        # measure the integrals of V^(2/3) and V in scalar units.
        q=m.log(np.dot(weights,V**(2/3))/np.dot(weights,V))
        r=-m.log(sample(t))/3
        assert abs(q-r)<Delta*m.sqrt(1+eta)/3
        return np.array([r,q])
    y=window(-h)+window(h)-2*window(0)
    if B:assert y[0]<=-2*m.log(m.cosh(h))/3+2e-9
    else:assert -eta*h*h/6<=y[0]<=0
    return y
for a,d in [(.01,.02),(.1,.1),(.2,.1)]:
    pairs=[]
    for rival in [False,True]:
        sample=evaluate(a,d,rival,256)
        assert max(abs(sample-evaluate(a,d,rival,128)))<2e-8
        pairs.append(sample)
    assert pairs[0][1]-pairs[1][1]>8*sigma
    print(f"a={a:.2f} d={d:.2f}  finite-window R_E={m.exp(pairs[0][1]):.7f} R_B={m.exp(pairs[1][1]):.7f}")
print("PASS")
