"""Explicit 2n-qubit states, perfect probes and optimal measurements."""
import numpy as np
from numpy.linalg import norm,qr
from math import pi,tanh,atanh,acos,cos,sin,sqrt,log
from itertools import product

def masks(n):
    return np.array([sum(1<<(2*i+((x>>i)&1)) for i in range(n)) for x in range(2**n)])
def char(L,x):
    return (-1.)**(int(L&x).bit_count())
def optimum(n,theta):
    return cos(max(0.,acos(2.**(-n/2))-theta))**2

def test(n,b):
    M=2**n
    c=1/sqrt(M)
    s=sqrt(1-1/M)
    D=M*M
    theta=acos(c)
    masks0=masks(n)
    diag=np.array([[char(L,x) for L in masks0] for x in range(D)])
    p=(1+b*diag[:,0])/M
    a=atanh(b)
    # Paired configurations, chi_i = parity of the selected bits
    equal=np.array([all(((x>>(2*i))&3) in (0,3) for i in range(n)) for x in range(D)])
    omega=np.sqrt(p*equal)
    assert abs(norm(omega)-1)<1e-12
    assert np.max(abs(diag[equal]-diag[equal,0,None]))==0
    # Superpose both signs of every nontrivial character.
    idx=[]
    for w in range(1,M):
        word=sum(((w>>i)&1)<<(2*i+1) for i in range(n))
        idx.extend([word,word^3])
    probe=np.zeros(D)
    probe[idx]=1/sqrt(2*(M-1))
    F=diag*probe[:,None]
    G=F.T@F
    assert np.max(abs(G-(M*np.eye(M)-1)/(M-1)))<1e-12
    assert norm(probe@F)<1e-12
    # The readout isometry persists unchanged along the entire optimal curve.
    measurement=c*probe[:,None]+1j*s*F
    assert norm(measurement.conj().T@measurement-np.eye(M))<1e-10
    for r in np.linspace(0,theta,13):
        phases=np.exp(1j*r*diag)
        shifted=omega[:,None]*phases
        assert norm(shifted-shifted[:,0,None])<1e-11
        assert abs((1-abs(omega@shifted[:,0])**2)-(1-b*b)*sin(r)**2)<1e-11
        replies=phases*probe[:,None]
        score=abs(np.diag(measurement.conj().T@replies))**2
        assert np.max(abs(score-optimum(n,r)))<1e-11
    # Product input and local X measurements
    for L in masks0:
        phase=np.array([char(L,x) for x in range(D)])
        y=phase/M
        for _ in range(2*n):
            y=y.reshape(-1,2)@np.array([[1,1],[1,-1]])/np.sqrt(2)
            y=y.T.flatten()
        assert abs(y[L]-1)<1e-11
    print('%d %3d  %.6f  %.6f  %.6f    %.6f'%(n,M,theta/a,pi/(2*a),optimum(n,theta/2),
                               sqrt(1-b*b)*s))
    return M*13

if __name__=='__main__':
    print('b=.6  parity odds 4:1  a=log 2')
    print('n   M   optimal T   local T   success(T*/2)  record distance(T*)')
    runs=sum(test(n,.6) for n in range(1,7))
    print(runs,'individual success probabilities checked. All optimal measurements orthonormal.')
    for a,d in product([.001,.17,.7,1.1,2.3],repeat=2):
        b,e=tanh(a),tanh(d)
        assert abs((b+e)/(1+b*e)-tanh(a+d))<1e-12
        assert abs(b-(np.exp(2*a)-1)/(np.exp(2*a)+1))<1e-12
    print('25 aligned hyperbolic compositions checked.')
