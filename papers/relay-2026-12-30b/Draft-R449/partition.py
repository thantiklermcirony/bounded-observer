"""One fixed private clock checked at several unequal partitions of [0,1]."""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np
from math import sin, cos

def rising(x):
    out = np.zeros_like(x)
    out[x>=1] = 1.
    i = (x>0)&(x<1)
    a,b = np.exp(-1/x[i]), np.exp(-1/(1-x[i]))
    out[i] = a/(a+b)
    return out


M,w = 525,1/16
grid = -2+4*np.arange(M)/M
v = ((grid>=0)&(grid<1)).astype(float)
v /= np.linalg.norm(v)
left = lambda y:rising((y+w)/(2*w))
shape = np.where(abs(grid)<=1,1-left(grid),left(np.where(grid<0,grid+2,grid-2)))
D = np.exp(1j*np.pi*shape)
freq = np.fft.fftfreq(M,d=4/M)
X = np.array([[0.,1.],[1.,0.]])
Z = np.diag([1.,-1.])
plus = np.ones(2)/np.sqrt(2)
R = (Z+X)/np.sqrt(2)
I = np.eye(2)

def advance(F,dt):
    state = F.astype(complex)
    state[1] *= D.conj()
    state = np.fft.ifft(np.fft.fft(state)*np.exp(2j*np.pi*freq*dt))
    state[1] *= D
    return state


def test(times):
    # One underlying event. A laboratory control of total norm cost <=0.8.
    F = np.outer(plus,v)
    quiet = np.outer(plus,plus)
    after = np.zeros((2,2))
    peak = 0.
    assert times[0]==0 and times[-1]==1
    for start,t in zip(times,times[1:]):
        dt = t-start
        assert dt>0
        U = cos(.8*dt)*I-1j*sin(.8*dt)*R
        quiet = U@quiet@U.conj().T
        after = U@after@U.conj().T+dt*Z@quiet@Z
        ideal = (1-t)*quiet+after
        F = advance(U@F,dt)
        real = F@F.conj().T
        assert abs(np.trace(real)-1)<2e-11
        peak = max(peak, abs(np.linalg.eigvalsh(real-ideal)).sum()/2)
    return peak


if __name__ == "__main__":
    assert __debug__
    A = np.outer(plus,v)
    for x,y in [(.3,.6),(.005,.03),(.872,.001)]:
        assert np.linalg.norm(advance(advance(A,x),y)-advance(A,x+y))<1e-11
    print("One event, M=525. Peak trace distance. Uniform, early, late, alternating.")
    for n in [7,31,127,511]:
        t = np.arange(n+1)/n
        d = np.cumsum([0.]+[1. if j%2 else 31. for j in range(n)])
        e = [test(a) for a in (t,t*t,1-(1-t)**2,d/d[-1])]
        print(n,*(f"{x:.7f}" for x in e))
        assert max(e)<.09
