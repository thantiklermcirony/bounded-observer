"""Independent checks for the paper extension on distributed readings.
LP uses only moment constraints on a refined grid. It is not the continuous proof.
"""
from math import pi
from itertools import product
import numpy as np
from scipy.optimize import linprog

def moments(k,b,x):
    D=b*(k-1)
    a=[np.ones(len(x))]
    for m,l in product(range(1,k),range(b)):
        z=(2*x/D-1)**l*np.exp(-2j*pi*m*x/k)
        a.extend([z.real,z.imag])
    return np.array(a)

def solve(k,b,drop):
    D=b*(k-1)
    x=np.arange(8*D+1-drop)/8.
    A=moments(k,b,x)
    c=np.zeros(A.shape[0])
    c[0]=1
    r=linprog(np.zeros(len(x)),A_eq=A,b_eq=c,method='highs',
              options=dict(primal_feasibility_tolerance=1.e-9,dual_feasibility_tolerance=1.e-9))
    if drop:
        assert r.status==2,(k,b,r.message)
        return
    assert r.success,(k,b,r.message)
    w=np.array([1])
    for _ in range(b):
        w=np.convolve(w,np.ones(k,dtype=int))
    expected=np.zeros(len(x))
    expected[::8]=w/k**b
    assert max(abs(r.x-expected))<2e-7
    assert max(abs(A@expected-c))<1e-12
    # Equality predicts arrival probability at all fractional steps.
    for u in [.1,.3,.5,.9,1.,1.4]:
        amp=r.x@np.exp(-2j*pi*(u-1)*x/k)
        assert abs(abs(amp)**2-abs(np.sinc(u-1)/np.sinc((u-1)/k))**(2*b))<2e-7
    return w

def direct_sum(k,b):
    # Independent tensor construction, energy basis of one register is Fourier.
    F=np.exp(2j*pi*np.outer(np.arange(k),np.arange(k))/k)/np.sqrt(k)
    local=(F*(2*pi*np.arange(k)/k))@F.conj().T
    H=np.zeros((k**b,k**b),complex)
    for j in range(b):
        H+=np.kron(np.eye(k**j),np.kron(local,np.eye(k**(b-j-1))))
    E,V=np.linalg.eigh(H)
    assert abs((E[-1]-E[0])/(2*pi)-b*(1-1/k))<3.e-12
    for m in range(k+1):
        target=sum((m%k)*k**j for j in range(b))
        state=V@(np.exp(-1j*m*E)*V[0].conj())
        assert abs(abs(state[target])**2-1)<2e-12
    state=V@(np.exp(-.5j*E)*V[0].conj())
    y=(k**b-1)//(k-1)
    assert abs(abs(state[y])**2-(1/(k*np.sin(pi/(2*k))))**(2*b))<3.e-12
    return abs(state[y])**2

if __name__=='__main__':
    print("Each of b separate groups can read the full K-valued time.")
    print("K  b   min(tW/pi)  narrower LP  half-arrival  threshold spectral counts")
    for k,b in [(2,1),(2,2),(2,3),(2,4),(2,6),(3,2),(3,3),(3,4),(4,2),(4,3),(5,2),(6,2)]:
        w=solve(k,b,0)
        solve(k,b,1)
        v=direct_sum(k,b)
        print(f'{k}  {b}     {2*b*(1-1/k):8.4f}  infeasible    {v:9.6f}    '+','.join(map(str,w)))
    print('Grid step 1/8 in x. Narrower interval omits the last grid point.')
    print('All tensor evolutions, moments, fractional arrivals and linear programs passed.')
