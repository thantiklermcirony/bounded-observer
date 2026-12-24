"""Exact allowances for Coupled.md. The toy below tests polarity, not the PDE."""
from fractions import Fraction as F
import numpy as np

M=10**210
A=10**260
S=10**212
alpha=2**18
beta=F(22,14*alpha)
B=4*(alpha+1)
sigma=F(1,10**6)
assert F(2)+F(1,16)+sigma < F(220,100)
assert 10*(F(4,10)-sigma)/3 > 1
assert 10*(3-F(22,10))*2==16<31
assert F('2.8')+sigma < F('2.9')
assert 3*10**32 < S
assert S+6*M+3*10**32+320*B**2 < 2*S
h=2*S*6**4
assert h < 3*10**215
assert 6*h < (2*10**108)**2
load=F(27*h,32**3*A**2)
assert load<F(6,10**9)
print(f'three clocks and two fields, scaled density bound {float(load):.8g}')
assert 10**36+10*(7*B)**2 < 10**38
assert 3*10**21+10*B<4*10**21
assert 100*100*alpha < 10**10
assert alpha+beta<3*10**5
assert 4*10**10*3*10**5<4*10**16
assert 64*F(3,10)*4*10**20<10**23
assert (4*10**16)**2+10**23<10**36
assert 3*(2*10**46+F(22,7)/sigma)*F(4,3)<10**49
tail=F(10**49,M)
deriv=(3*10**32+4*10**21*(4*10**108+100))*tail+4*10**21*F(2,10**105)*10**19
assert deriv < F(1,10**29)
assert 2*(tail**2+4*deriv)<F(1,10**26)
clock=F(1,10**13)
pi2=F(22,7)**2
echo=3*pi2*(1+64+121*pi2)/(4*10**12)
link=F(142,100)*beta**2
assert echo<F('9.34e-9') and link<F('5.2e-11')
assert (1+F('0.000206')+12*sigma)/(1-F('1e-5')) < F('1.001')
assert (1-F('0.000206')-12*sigma)*(1-F('1e-5'))>F('0.999')
assert echo+link+clock<F(1,10**8)
print(f'joint overlap derivative <= {float(deriv):.8g}')
print(f'echo {float(echo):.12g} link {float(link):.12g} clock {float(clock):.8g}')
print(f'total probability bound {float(echo+link+clock):.12g}')
# Truncated two-level echo register, finite link oscillator and receiver.
# Noncommuting read/write operations deliberately overlap.
i=np.eye(2)
x=np.array([[0,1],[1,0.]])
z=np.diag([1.,-1])
y=1j*x@z
n=5
m=np.diag(np.arange(n))
a=np.diag(np.sqrt(np.arange(1,n)),1)
q=a+a.T
p=np.diag((-1.)**np.arange(n))
def prod(A,C,D):return np.kron(np.kron(A,C),D)
r=prod(i,p,x)
k=prod(i,m,i)
common=0.23*prod(x,np.eye(n),i)+0.52*prod(i,q,z)
source=0.84*prod(z,q,i)
read=prod(i,np.eye(n),-y)
assert np.allclose(r@read@r,-read)
assert np.allclose(r@source@r,-source)
assert np.allclose(r@common@r,common)
assert np.allclose(r@k@r,k)
start=np.kron(np.kron([1,0],np.eye(n)[0]),np.ones(2)/np.sqrt(2))
assert np.allclose(r@start,start)
def trial(b,scale):
    state=start
    history=[]
    for j in range(96):
        t=(j+.5)/24
        H=k/scale(t)+common+b*source
        e,u=np.linalg.eigh(H)
        state=u@(np.exp(-1j*e/24)*(u.T@state))
        history.append([float(np.vdot(state,h@state).real) for h in (H,k,read)])
    return np.array(history)
for fun in (lambda t:(1+4*t)**(1/3),
            lambda t:((1+(3*t-2)**2)/5)**(1/6)):
    plus,minus=trial(1,fun),trial(-1,fun)
    assert np.max(np.abs(plus-minus*np.array([1,1,-1])))<1e-10
    assert np.max(np.abs(plus[:,2]))>.1
print("192 paired toy steps: equal energy, equal derivative source, opposite spin passed")
