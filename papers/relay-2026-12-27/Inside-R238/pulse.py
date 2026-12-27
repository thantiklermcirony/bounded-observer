"""R238. Clock evolution in a frame moving at unit speed, in the pulse units."""
import math as m
import numpy as np

def shape(x):
    return np.where((0<=x)&(x<=1),np.sin(m.pi*x)**4*(2*m.pi/3),0)

def compute(n,nx,steps,length=16.):
    # Strip off the fast incident plane wave. The coordinate is chi-u.
    h=length/nx
    x=np.arange(nx)*h-length/2
    f=np.where((-1<=x)&(x<=0),m.sqrt(8/3)*np.sin(m.pi*x)**2,0)
    assert abs(h*f@f-1)<1.e-12
    psi=np.array([f,f],complex)
    eps=1/n
    du=2.5/steps
    sign=np.array([[1.],[-1.]])
    half=np.exp(-.25j*du*eps*(2*np.pi*np.fft.fftfreq(nx,h))**2)
    kinetic=half*half
    state=np.fft.fft(psi)*half
    for j in range(steps):
        v=shape(x+(j+.5)*du)
        force=np.exp(1j*du*(sign*v-.5*eps*v**2))
        state=np.fft.fft(np.fft.ifft(state)*force)
        if j+1<steps:
            state*=kinetic
    psi=np.fft.ifft(state*half)
    assert np.max(abs(h*np.sum(abs(psi)**2,axis=1)-1))<2e-11
    z=np.vdot(psi[1],psi[0])*h
    residue=psi-f*np.exp(1j*sign*m.pi/4)
    err=m.sqrt(h*np.max(np.sum(abs(residue)**2,axis=1)))
    wrong=(1-z.imag)/2
    miss=h*np.max(np.sum(abs(psi[:,x+2.5<1])**2,axis=1))
    return z,err,wrong,miss

const=2*m.pi**2/m.sqrt(3)+(2*m.pi/3)*(2*m.pi/m.sqrt(3))+m.sqrt(3)*m.pi**2/4+4*m.pi**2/9
assert const<28
print("Crossing residual coefficient bound %.8f < 28"%const)
print("u=2.5, signed pair, translating envelope. Error estimates from a separate proof.")
print(" N    real z       imag z      wrong     packet norm error     missed gate    parity wrong")
errors=[]
for n in [16,32,64,128,256,512,1024]:
    z,e,p,r=compute(n,2048,640)
    z0,e0,p0,r0=compute(n,1024,320)
    z1,e1,p1,r1=compute(n,4096,640,length=32.)
    errors.append([abs(z-z0),abs(z-z1),abs(e-e0),abs(r-r0)])
    assert e<28*2.5/n and p<e**2+1e-12 and r<e**2+1e-12
    print("%4d  % .8f  %.8f  %.8f    %.8f         %.8f     %.8f"%(n,z.real,z.imag,p,e,r,(1-z.imag**2)/2))
s=np.max(errors,axis=0)
print("Largest |delta z| on grid/time doubling %.3g and interval doubling %.3g."%(s[0],s[1]))
print("Largest packet error and gate probability changes %.3g %.3g."%(s[2],s[3]))
assert s[0]<1e-4 and s[1]<1e-3 and s[2]<.001 and s[3]<.002
print("Finite regressions passed. Increasing the interval tests periodic wrap.")
