"""Two comparisons on a shared clock, autonomous entrance and exit rotations."""
import numpy as np
import math
from itertools import product
from functools import reduce

pi=math.pi
I=np.eye(2,dtype=complex)
X=I[::-1].copy()
P=I[1:, :].T@I[1:,:]
def kron(*xs):return reduce(np.kron,xs)
def vec(a):return I[:,(1-a)//2]
def signs():return product((1,-1),repeat=2)
def state(a,b):return kron(vec(a),vec(b),vec(1))
pin=(I-1j*X)/math.sqrt(2)
enter=kron(pin,pin,I)
plus=(np.eye(4)+kron(X,X))/2
minus=(np.eye(4)-kron(X,X))/2
exit_op=kron(plus,I)-1j*kron(minus,X)
reflect=kron(X,X,I)
flag=kron(I,I,P)
for u in [enter,exit_op]:
    assert np.max(abs(u.conj().T@u-np.eye(8)))<1e-13
    assert np.max(abs(reflect@u-u@reflect))<1e-13

def labels(m,l):
    return np.array([m*s+l*t for s,t in signs() for j in [0,1]])

def score(y,truth):
    p=np.sum(abs(y[1::2])**2)
    return p if truth==-1 else 1-p
cases=0
for m,l in signs():
    for a,b in signs():
        s=state(a,b)
        ideal=exit_op@(np.exp(1j*pi/4*labels(m,l))*(enter@s))
        assert abs(score(ideal,m*l)-(a==b))<1e-12
        cases+=1
print(cases,"ideal comparisons including opposite alignment. Independent random alignment gives 1/2.")

# In the unitary frame of W the comparison is an exact scalar propagation
# at each k. Apply the actual position-dependent W on the outgoing packet.
def ramp(r):
    # Smooth step via flat exponentials, u in [0,1].
    x=np.clip(r,1.e-5,1-1.e-5)
    return 1/(1+np.exp(np.clip(1/x-1/(1-x),-100.,100.)))

def evolve(n,nx,nsteps):
    u=4.5
    h=16/nx
    eps=1/n
    x=h*np.arange(nx)-8
    f=np.where((-2<=x)&(x<=-1),math.sqrt(8/3)*np.sin(pi*x)**2,0)
    assert abs(h*(f@f)-1)<2e-13
    dt=u/nsteps
    ks=np.array([-2,0,2])[:,None]
    half=np.exp(-.25j*dt*eps*(2*pi*np.fft.fftfreq(nx,h))**2)
    state_f=np.fft.fft(f)*half
    for j in range(nsteps):
        y=x+(j+.5)*dt
        g=np.where((y>0)&(y<1),2*pi/3*np.sin(pi*y)**4,0)
        state_f=np.fft.fft(np.fft.ifft(state_f)*np.exp(1j*dt*(ks*g-eps*g*g)))
        state_f*=half**2 if j+1<nsteps else half
    waves=np.fft.ifft(state_f)
    assert np.max(abs(h*np.sum(abs(waves)**2,axis=1)-1))<3.e-11
    e=math.sqrt(h*np.max(np.sum(abs(waves-np.exp(1j*pi/4*ks)*f)**2,axis=1)))
    assert e<49*u/n
    # Evaluate W on every grid point, including any portion still in either transition.
    chi=x+u
    p=pi/4*(1-ramp(chi+1))
    q=pi/2*ramp(chi-1)
    after=[]
    for m,l in signs():
        for a in [1,-1]:
            amp=(enter@state(a,a))[:,None]*waves[(labels(m,l)+2)//2]
            for op in [kron(X,I,I),kron(I,X,I)]:
                amp=amp*np.cos(p)+1j*(op@amp)*np.sin(p)
            amp=(kron(plus,I)@amp)+(kron(minus,I)@amp)*np.cos(q)-1j*(kron(minus,X)@amp)*np.sin(q)
            assert abs(h*np.sum(abs(amp)**2)-1)<4e-11
            bad=amp[1::2] if m==l else amp[0::2]
            wrong=h*np.sum(abs(bad)**2)
            joint=h*(np.sum(abs(bad[:,chi>=2])**2)+np.sum(abs(amp[:,chi<2])**2))
            edge=np.isclose(chi,2,rtol=0,atol=1e-12)
            joint+=.5*h*(np.sum(abs(amp[:,edge])**2)-np.sum(abs(bad[:,edge])**2))
            assert wrong<=joint+1e-11 and joint<e**2+1e-12
            after.append([wrong,joint])
    vals=np.array(after)
    assert np.ptp(vals[:,1])<1e-11
    for ids in [[0,1,6,7],[2,3,4,5]]:
        assert np.ptp(vals[ids,0])<1e-11
    return [max(vals[:,0]),vals[0,1],e]
coef=2*pi*pi/math.sqrt(3)+2*(2*pi/3)*(2*pi/math.sqrt(3))+math.sqrt(3)*pi*pi/2+3*(2*pi/3)**2
assert coef<49
print("Residual bound %.7f < 49"%coef)
print("Shared clock at u=4.5. All four sign inputs and both common alignments.")
print(" N      worst flag     joint failure      norm error      max probability shift")
for n in [32,64,128,256,512,1024]:
    a=evolve(n,1024,360)
    b=evolve(n,2048,720)
    shift=max(abs(x-y) for x,y in zip(a[:2],b[:2]))
    assert shift<.0002
    print("%4d   %.9f   %.9f      %.9f    %.3g"%(n,*b,shift))
print("Finite grid checks passed. The norm estimate controls the real-line model.")
