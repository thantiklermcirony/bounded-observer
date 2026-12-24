"""Independent polynomial, Fourier and periodic checks for a prescribed polarization."""
import math as m
import sympy as s
import numpy as np
x=s.Symbol("x", real=True)
def moment(p,n):  # integral of x^n*(1-x^2)^(p/2) from -1 to 1
    if n%2: return s.Integer(0)
    a,b=s.Rational(n+1,2),s.Rational(p,2)+1
    return s.simplify(s.gamma(a)*s.gamma(b)/s.gamma(a+b))
def av(p,f):
    return s.expand(sum(c*moment(p,i) for (i,),c in s.Poly(f,x).terms()))
def monic(p,n):
    a=s.Rational(p+1,2)
    return s.Poly(s.gegenbauer(n,a,x),x).monic().as_expr()
def operator(p,f):
    if p==4:return s.diff((1-x*x)**2*f,x,4).expand()
    h=3*x/2-x**3
    hf=0
    for i in range(s.degree(f,x)+1):
        hf+=s.expand(f).coeff(x,i)*h
        h=x*h-moment(3,i)/s.pi
    return -s.diff(hf,x,3).expand()
for p,expected in [(3,[128/s.pi**2,12288/s.pi**2]),(4,[360/s.pi,50400/s.pi])]:
    for n in range(11):
        f=monic(p,n)
        lam=s.factorial(n+p)/s.factorial(n)
        assert s.expand(operator(p,f)-lam*f)==0
        assert all(av(p,f*x**i)==0 for i in range(n))
        if n<2:
            c=lam*2**(p+1+2*n)/(2*s.pi*av(p,f*f))
            assert s.simplify(c-expected[n])==0
        if n==2:assert s.simplify(f-x*x+s.Rational(1,p+3))==0
    print('p=%d, exact eigenvalues and orthogonality through degree 10. Constants'%p,expected)

# One nonsymmetric zero-extended pulse, line norms computed two ways.
# Fourier grid has an artificial period 128. Odd p is sensitive to periodic images.
n=2**18
t=np.arange(n)*128/n-64
f=np.maximum(1-t*t,0)**6*(1+t-3*t*t)
k=np.fft.fftfreq(n,128/n)*2*m.pi
for p in (3,4):
    freq=float(np.sum(abs(k)**p*abs(np.fft.fft(f)/n)**2)*128)
    sums=[]
    for j in range(19):
        a=monic(p,j)
        y=av(12,a*(1+x-3*x*x))
        h=av(p,a*a)
        sums.append(float(y*y/h*s.factorial(j+p)/s.factorial(j)))
    prefix=np.cumsum(sums)
    assert abs(prefix[-1]/freq-1)<1e-6
    print('p=%d, moments 0-1, 0-2, 0-18, FFT: %.7f %.7f %.7f %.7f'%(p,prefix[1],prefix[2],prefix[-1],freq))
# A closed cycle, chi = product of four identical compact factors
# (1-y^2)^6_+. Piecewise smooth, with sufficient vanishing derivatives.
w=(1-x*x)**6
A,B,C=[av(0,s.diff(w,x,j)**2) for j in range(3)]
cyc=-3*C*A**3/2+6*B**2*A**2-(3*C*A**3+6*B**2*A**2)/2
assert cyc<0
print('Compact Box cycle action %.8f, zero on-shell transform'%float(cyc))

# Torus test with real midpoint data. On the ball choose g=(1-r^2/a^2)^6, h=0.
# Numerical space and reciprocal lattice sums vs exact ball integrals.
L=0.5
a=L/2
M=128
v=(np.arange(M)/M-.5)**2
r2=(v[:,None,None]+v[None,:,None]+v[None,None,:])
g=np.maximum(1-r2/a**2,0)**6
v=(np.fft.fftfreq(M)*M*2*m.pi)**2
k=np.sqrt(v[:,None,None]+v[None,:,None]+v[None,None,:])
g2=abs(np.fft.fftn(g)/M**3)**2
N,E=[float(np.sum(k**j*g2)) for j in (1,2)]
I=2*m.pi*a**3*float(av(0,x*x*w))
exact=2*m.pi*a*float(av(0,x*x*s.diff(w,x)**2))
assert abs(g.mean()/I-1)<1e-8 and abs(exact/E-1)<1e-7
assert E>=360*I**2/(m.pi*L**5) and N>=(12/L**3-2*m.pi)*I**2
print('Torus N %.9f, E %.9f, exact local E %.9f'%(N,E,exact))
assert 1.331*m.pi/6<0.7
q=2**36
assert 3*m.pi**2*q/20>10**11
print('Field-odd pi phase at .99 visibility requires continuum U_d L >= %.5f (rounded)'%(16*m.pi/(-9*m.log(.99))))
print('Torus L=q^(-1/3), q=2^36, pi phase: N >= %.6g, E L >= %.6g (rounded)'%(3*m.pi**2*q/10,60*m.pi*q))
print('PASS')
