"""R59. Certified inequalities, numerical adjoint, and probe-noise checks."""
from fractions import Fraction as F
from flint import arb as R,ctx
from math import pi,sqrt
import numpy as np
if not __debug__: raise RuntimeError('enable assertions')
ctx.prec=160
L=F(16,100)**2/8+100*F(2,100)**2
err=F(16,100)*L/(1-L)
assert L==F(432,10000) and err<F(73,10000)
m0=F(427,10000)*F(1,100)*F(2,100)*100
assert m0==F(854,10**6)
A=R('1.16').sqrt()
bound=(R(5)/4).sqrt()+A*2*R('0.2')*2*R(2).sqrt()/(1-R('0.0432'))
assert bound<R('2.392') and R('2.392')*R('1.002')<R('2.40')
Rmin=1/(2*R.pi())-(2*R.pi()+1/R('1.14'))*R('1.15')/R('1.14')/20000
assert Rmin>R('0.158')
r=R('0.35')
upper=4*r*r+1/(R.pi()*r)
assert upper<R('1.41')
print('Certified L, correction and mean floor:',L,err,m0)
print('Center radius floor %.8f. Functional norm bound %.8f. Probe integral bound %.8f.'%tuple(map(float,(Rmin,bound,upper))))
for name,mu,cost,limit in [('direct','0.000854',0,'3e-7'),('ramp','0.000754',0,'6e-6'),('probe','0.000854',R('1.41')/8,'1e-6')]:
    z=R(mu)/((R('2.4')**2/2+cost)*R('1e-8')).sqrt()
    mills=(-z*z/2).exp()/(z*(2*R.pi()).sqrt())
    assert mills<R(limit)
    print('%6s  z = %.6f (rounded)   tail < %s'%(name,float(z),limit))

# Pull the outgoing spatial integral backward in the difference field.
# Spectral free rotation and two half kicks, transposed step by step.
def step(x):
    a=np.clip(x,.001,.999)
    return np.where(x<=0,0,np.where(x>=1,1,1/(1+np.exp(np.clip(1/a-1/(1-a),-700,700)))))
def adjoint(n,J,g):
    h=.16/J
    d=np.abs(np.fft.fftfreq(n))
    def bump(x):
        return step((x-.04)/.01)*step((.11-x)/.01)
    launch=bump(d)-bump(.5-d)
    mark=step((.02-d)/.01)
    k=2*pi*d*n
    c=np.cos(h*k)
    lower=-k*np.sin(h*k)
    higher=h*np.sinc(h*k/pi)
    def v(t):
        return .25/t**2+2*g*step((.01-abs(t-1.15))/.005)*mark
    q=np.full(n,-.5/sqrt(1.16))
    r=np.full(n,sqrt(1.16))
    for j in range(J,0,-1):
        q-=.5*h*v(1+j*h)*r
        a,b=np.fft.fft(q),np.fft.fft(r)
        q=np.fft.ifft(c*a+lower*b).real
        r=np.fft.ifft(higher*a+c*b).real
        q-=.5*h*v(1+(j-1)*h)*r
    k[0]=1
    norm2=np.sum(abs(np.fft.fft(q)/n)**2/k+k*abs(np.fft.fft(r)/n)**2)
    return -.5*np.mean(launch*r),sqrt((1.25+norm2)/2)
print('Numerical spectral adjoint. Grid, steps, mean and linear-functional norm')
prev=None
for n,J in [(400,200),(800,400),(1600,800),(3200,1600)]:
    m,norm=adjoint(n,J,100)
    print('%4d %4d %.10f %.10f'%(n,J,m,norm))
    assert m>m0 and norm<2.4
    if prev is not None:
        dm,dn=abs(m-prev[0]),abs(norm-prev[1])
    prev=m,norm
assert dm<1e-8 and dn<1e-7
off=adjoint(400,400,0)
assert abs(off[0])<1e-12 and abs(off[1]-sqrt(1.25))<1e-6

# Certified probe integral. Integrate self and cross terms separately.
# K_d(s) is the triangular average of exp(-s*(d+x)^2), decreasing in s.
def kernel(s):
    def F(t):
        return (t*R.pi().sqrt()*(s.sqrt()*t).erf()/s.sqrt() + (-s*t*t).exp()/s)/2
    a=2*(F(1)-F(0))
    b=F(5)-2*F(4)+F(3)
    return a*a*a,a*a*b
def bracket():
    lo,hi,p=-20,44,128
    initial=R(2)**lo
    s=initial
    a,b=kernel(s)
    left,right=R(0),R(0)
    for j in range(lo,hi):
        ds=R(2)**j/p
        for i in range(p):
            s+=ds
            c,d=kernel(s)
            left+=ds*(c-b)
            right+=ds*(a-d)
            a,b=c,d
    assert s==R(2)**hi
    # K_0 >= K_4 by support, K_0 <= sqrt(pi/s) for the tail.
    right+=initial+2*R.pi()**(R('1.5'))/s.sqrt()
    return left/R.pi()**2,right/R.pi()**2
lo,hi=bracket()
assert lo>0 and hi-lo<R('.005') and hi<upper
print('Certified spatial probe integral bracket: %.6f < I_D < %.6f'%(float(lo)-.000001,float(hi)+.000001))
# Independent Fourier-space Riemann sums, truncated at fixed physical frequency.
def fourier(n,cut):
    p=np.arange(cut*n+1)/n
    weight=np.sinc(p)**2
    weight[1:]*=2
    transverse=4*weight*np.sin(4*pi*p)**2
    r2=p[:,None]**2+p**2
    w=weight[:,None]*weight
    return sum(transverse[i]*np.sum(w/np.sqrt(r2+p[i]**2)) for i in range(1,len(p)))/(2*pi*n**3)
for n,cut in ((12,5),(20,8),(32,12)):
    val=fourier(n,cut)
    print('Numerical Fourier sum, spacing 1/%d and cutoff %d: %.8f'%(n,cut,val))
assert float(lo)-.003 < val < float(hi)+.003

# Euler mass controls. Verify exact ODE residues, initial conditions and
# canonical Wronskians on both sides of the repeated-root case.
import sympy as sp
s=sp.Symbol('s',positive=True)
u=sp.Rational
p=u(3,4)
examples=[(0,1,s-1),
          (p*(1-p),(p*s**(1-p)-(1-p)*s**p)/(2*p-1),(s**p-s**(1-p))/(2*p-1)),
          (u(1,4),sp.sqrt(s)*(1-sp.log(s)/2),sp.sqrt(s)*sp.log(s)),
          (u(5,4),sp.sqrt(s)*(sp.cos(sp.log(s))-sp.sin(sp.log(s))/2),sp.sqrt(s)*sp.sin(sp.log(s)))]
for nu2,x,y in examples:
    a,b=map(sp.sympify,(x,y))
    for f in (a,b):
        assert sp.simplify(sp.diff(f,s,2)+nu2*f/s**2)==0
    assert [f.subs(s,1) for f in (a,b,a.diff(s),b.diff(s))]==[1,0,0,1]
    assert sp.simplify(a*b.diff(s)-b*a.diff(s))==1
    print('Clock mass nu^2 = %s: both solutions, launch and Wronskian exact'%nu2)
# A nonzero sign mean with q=1/4, p=1 and beta=1.
# At one phase the field contains momentum only, at the other the mean vanishes.
for c,d,target in ((1,2,'momentum'),(-7,2,'zero mean')):
    pos=c-u(1,2)*d
    val=u(1,4)*pos+d
    if target=='momentum':assert pos==0 and val!=0
    else:assert val==0
print('Two phases of an example rotation give pure momentum and zero signal.')
