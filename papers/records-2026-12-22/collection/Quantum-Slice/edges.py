"""Edge energy, commutator tests and finite spectral estimates. Python and NumPy."""
import numpy as np
from numpy import pi,sin,cos
print("one-dimensional pure shift failure for k=n/4 and constant excess energy")
print(" n    energy    actual     target     second moment with hbar=1 per unit length")
for n in (16,32,64,128,256):
    a=2*pi/n
    x=np.arange(n)*a
    k=n//4
    p=cos(k*x)
    om=2*sin(k*a/2)/a
    phi=sin(k*x)/om
    def grad(f): return (np.roll(f,-1)-f)/a
    def back(f): return (np.roll(f,1)+f)/2
    def A(v,f):return back(v*grad(f))
    v,w=cos(x+a/2),sin(x+a/2)
    b=np.mean(p*(A(v,A(w,phi))-A(w,A(v,phi))))
    d=np.mean(p*A(1,phi))
    e=np.mean(p*p+grad(phi)**2)/2
    assert abs(b)<2.e-11 and abs(d-1/np.sqrt(8))<2.e-13 and abs(e-.5)<1e-13
    print("%3d  %.6f   %.6f   %.6f   %.5f"%(n,e,abs(b),d,e**2+e*om/(2*pi)))
rng=np.random.default_rng(324)
print("3D random field, full edge Poisson vs reorganized link current")
for n in (7,11,17):
    a=2*pi/n
    phi,p,N,M=rng.normal(size=(4,n,n,n))
    b=d=0
    for i in range(3):
        def shift(f):return np.roll(f,-1,axis=i)
        def avg(f):return (f+shift(f))/2
        def dif(f):return (shift(f)-f)/a
        b+=np.mean(dif(phi)*(avg(N)*dif(M*p)-avg(M)*dif(N*p)))
        d+=np.mean(dif(phi)*avg(p)*(N*shift(M)-M*shift(N))/a)
    print("n=%d independent bracket % .7f  target % .7f"%(n,b,d))
    assert abs(b-d)<1.e-11
print("3D spectral error norms for N=1, M=sin(x), only x-flux")
print(" n    HS pair     scaled by 1/sqrt(a)   row-sum bound    weighted HS/a   witness/a")
for n in (8,16,32,64,96):
    a=2*pi/n
    idx=np.arange(n)*a/2
    t=idx[:,None,None]
    other2=(sin(idx)**2)[None,:,None]+(sin(idx)**2)[None,None,:]
    # A positive mass 1 for this test. Both Fourier side bands counted.
    freq=lambda v: np.sqrt(1+4/a**2*(sin(v)**2+other2))
    w=freq(t)
    err=2/a*sin(a/2)-1
    HS2=weighted=0
    absolute=0
    for r in (-1,1):
        u=t+a*r/2
        ratio=np.sqrt(freq(u)/w)
        # k=l+r. Use the unwrapped k for the two half-angle factors.
        L=err/a*ratio*cos(u)*sin(t)
        R=-err/a/ratio*cos(t)*sin(u)
        HS2+=np.sum(((L+R)/2)**2)
        weighted+=np.sum(((L+R)/2)**2/w)
        absolute+=np.max(abs(L))
    hs=np.sqrt(HS2)
    p=1/(2*np.max(w))
    lower=2*np.sqrt(p*(1-p))*hs/np.sqrt(2)
    print("%3d   %.7f     %.7f             %.7f        %.7f       %.7f"%
          (n,hs,hs/np.sqrt(a),absolute,np.sqrt(weighted)/a,lower/a))
    assert .04<lower/a<.3 and .04<np.sqrt(weighted)/a<.3
    assert hs<np.sqrt(a)*.5 and absolute<.2*a
