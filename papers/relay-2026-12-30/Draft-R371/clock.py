"""R371. Finite pairwise clocks, Ramsey inversion and two-sector controls.
Run with Python + NumPy. No hardware or external input.
"""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
from math import pi,cos,sin,sqrt,log
from itertools import product
import numpy as np

I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.])
N=(I-Z)/2
vac=(I+Z)/2
plus=(I+X)/2
tol=2e-11
def kron(*args):
    z=np.array([[1.]])
    for x in args:z=np.kron(z,x)
    return z

def U(H,t):
    w,V=np.linalg.eigh(H)
    return (V*np.exp(-1j*t*w))@V.conj().T

def packet(q):
    s=(I+q*X+(1-q*q)*Z)/2
    assert np.linalg.eigvalsh(s).min()>-tol
    assert abs(np.trace(X@s)-q)<tol and abs(np.trace(2*N@s)-q*q)<tol
    return s

def flow(m,L):
    q=[]
    z=m
    for _ in range(L):
        # Small root of 2u-u^2=z without subtractive cancellation.
        u=z/(1+sqrt(1-z))
        q.append(u)
        z=u+u*u/2
    return q

def exact_star(edges,eta=1):
    """Explicit dense clock+incident qubit Hamiltonian. Other clocks off."""
    b=len(edges)
    d=2**b
    H0=np.zeros((d,d))
    B=np.zeros_like(H0)
    for i,(s,q) in enumerate(edges):
        embed=lambda O:kron(*[O if j==i else I for j in range(b)])
        H0+=embed(2*N)
        B+=embed(N-eta*s*X)
    omega=4*b+2
    H=kron(I,H0)+kron(N,omega*np.eye(d)+4*B)
    assert np.linalg.eigvalsh(H)[0]>-tol
    rho=kron(plus,*[packet(q) for s,q in edges])
    # Exact Fourier samples of the Ramsey coherence on the physical clock.
    L=6*b+1
    times=np.arange(L)*pi/L
    raw=[]
    for t in times:
        V=U(H,t)
        out=V@rho@V.conj().T
        raw.append(np.trace(kron(X+1j*Y,np.eye(d))@out))
    raw=np.array(raw)
    labels=np.arange(-2*b,4*b+1)
    coeff=np.exp(1j*np.outer(2*labels+omega,times))*labels[:,None]/(2*L)
    weights=coeff.sum(0)
    value=np.dot(weights,raw)
    direct=sum(q*q/2-eta*s*q for s,q in edges)
    assert abs(value-direct)<tol,(value,direct)
    norm2=sum(abs(weights)**2)
    assert abs(norm2-sum(labels**2)/(4*L))<tol
    return direct,raw,weights

def triangle():
    # Three physical qubits. The only pair interactions are clock-edge.
    H=kron(I,2*N,I)+kron(6*N,I,I)+kron(I,I,6*N)
    H+=4*kron(N,N-X,I)+4*kron(I,N+X,N)
    assert np.linalg.eigvalsh(H)[0]>-tol and abs(np.linalg.eigvalsh(H)[1]-2)<tol
    # Both clocks excited at once: uniform rate, no X component survives.
    assert np.linalg.norm(H[np.ix_([5,7],[5,7])]-(12*I+10*N))<tol
    assert np.linalg.norm(1j*((2*N)@((I+Y)/2)-((I+Y)/2)@(2*N))+X)<tol
    print('Three-qubit clock-edge-clock spectrum',np.linalg.eigvalsh(H).round(7))

def equilibrium():
    for a,b in [(1.,1.),(1.01,1.),(1.,1.01),(1.,5.)]:
        w,V=np.linalg.eigh((a+b)*N-(a-b)*X)
        v=V[:,0]
        q=v@X@v
        r=sqrt(((a+b)/2)**2+(a-b)**2)
        assert abs(q-(a-b)/r)<tol and abs(w[0]-((a+b)/2-r))<tol
        print('Ground rates %.2f %.2f, quantum q %.7f, quadratic q %.7f'%(a,b,q,(a-b)/(a+b)))

def coded(q):
    # Both rails retained. 11 is outside the logical sector.
    J=q*(kron(N,I)-kron(I,N))
    G=q*q*(kron(N,I)+kron(I,N))
    assert np.linalg.norm(G-J@J-2*q*q*kron(N,N))<tol
    assert np.linalg.eigvalsh(G).min()>=0
    for a,b in product((0,1),repeat=2):
        Gp=G+4*a*(G/2-J)+4*b*(G/2+J)+6*(a+b)*np.eye(4)
        assert np.linalg.eigvalsh(Gp).min()>=0

def finite_counts(raw,weights):
    shots=50000
    rng=np.random.default_rng(371)
    p=(1+np.vstack([raw.real,raw.imag]))/2
    counts=rng.binomial(shots,np.clip(p,0,1))
    x,y=2*counts/shots-1
    est=np.dot(weights,x+1j*y).real
    radius=sqrt(2*log(2/.01)*sum(abs(weights)**2)/shots)
    print('Synthetic sign counts, +X',*counts[0])
    print('Synthetic sign counts, +Y',*counts[1])
    print('Root estimate %.8f, 99%% radius %.8f, readings %d'%(est,radius,counts.size*shots))
    assert abs(est+.125)<radius and est+radius<0

def main():
    triangle()
    equilibrium()
    m=.125
    L=6
    q=flow(m,L)
    vertices=2**(L+1)-1
    print('Tree depth',L,'vertices',vertices,'dynamic qubits',2*vertices-1,'coded qubits',3*vertices-2)
    print('layer  vertices   outgoing q     n per vertex       m+n      no gradient')
    total=0.
    for k in range(L+1):
        edges=([(-1,q[k-1])] if k else [])+([(1,q[k])]*2 if k<L else [])
        excess,raw,weights=exact_star(edges)
        control,_,_=exact_star(edges,eta=0)
        net=excess+(m if k==0 else 0)
        assert k==L or abs(net)<tol
        if k==0: root=(raw,weights)
        total+=2**k*excess
        print('%5d %8d %13.8f %16.9f %11.7f %13.9f'%
              (k,2**k,q[k] if k<L else 0,excess,abs(net),control))
    cost=sum(2**(k+1)*v*v for k,v in enumerate(q))
    assert abs(total-cost)<tol and cost>0
    print('Total excess %.10f, outer sum %.10f'%(cost,total+m))
    for a in q:coded(a)
    print('Static encoding: smallest isolated bare edge gap %.10f'%q[-1]**2)
    for t in (0.,pi/4,pi/2):
        a=q[0]
        s=U(2*N,t)@packet(a)@U(2*N,t).conj().T
        v=np.trace(X@s).real
        assert abs(v-a*cos(2*t))<tol
        print('Free delay %.7f, root residual %.7f'%(t,m+a*a-2*v))
    finite_counts(*root)
    print('All local Fourier inversions, uniform shift and rail controls passed.')

if __name__=='__main__':
    main()
