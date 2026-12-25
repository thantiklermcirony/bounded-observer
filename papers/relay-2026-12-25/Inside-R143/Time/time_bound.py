"""Numerical examples of the two-way time bound. No input data."""
from math import factorial
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(143)
I=np.eye(2)
X=I[::-1]

def arms(d,tag):
    n=2*d+2
    U=np.zeros((2*n,2*n),complex)
    for j in range(n-2): U[2*j+4:2*j+6,2*j:2*j+2]=I
    U[2:4,:2]=I
    U[-2:,-4:-2]=tag
    return U+U.conj().T

def unit(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]

def control_test(d,time):
    # bit memory at each site, external qubit lab. Four finite time steps, arbitrary joint control at B.
    H=[np.kron(arms(d,U),I) for U in (X,I)]
    diff=np.linalg.norm(H[0]-H[1],2)
    state=np.zeros((len(H[0]),2),complex)
    state[:8,:]=unit(8)[:,[0]]
    free=[expm(-1j*time*h/4) for h in H]
    for _ in range(4):
        for j in range(2):state[:,j]=free[j]@state[:,j]
        state[:8]=unit(8)@state[:8]
    # optimal accessible final effect may inspect all joint components in B
    # and only the laboratory elsewhere. Two orthogonal blocks.
    def reduced(v):
        y=v[8:].reshape(-1,2)
        return np.outer(v[:8],v[:8].conj()),y.T@y.conj()
    one,two=map(reduced,state.T)
    bias=sum(np.linalg.norm(x-y,'nuc') for x,y in zip(one,two))/2
    upper=min(1.,2*diff*time**(2*d+1)/factorial(2*d+1))
    assert bias<=upper+2e-13
    return bias/upper

def leading(d,time):
    import mpmath as mp
    mp.mp.dps=65
    time=mp.mpf(time)
    def p(u):
        mat=mp.matrix(arms(d,u).real.tolist())
        basis=mp.eye(mat.rows)[:,0]
        v=mp.expm(-mp.j*time*mat)*basis
        return abs(v[0]-mp.j*v[2])**2/2
    return float((-1)**(d+1)*(p(I)-p(X))*factorial(2*d+1)/time**(2*d+1))

if __name__=='__main__':
    for d in range(1,6):
        ratios=[control_test(d,t) for _ in range(10) for t in (.3,.6,1.,1.5)]
        print('d =',d,'largest observed fraction of the guarantee %.6g'%max(ratios))
    for d in range(1,4):
        values=[leading(d,t) for t in ('0.12','0.03','0.0075','0.001')]
        print('d =',d,'ratio to first term at T=0.12, 0.03, 0.0075, 0.001',values)
        # At T=.12 even depth one missed our initial five percent cutoff.
        assert abs(values[-1]-1)<.001 and all(abs(x-1)>abs(y-1) for x,y in zip(values,values[1:]))
