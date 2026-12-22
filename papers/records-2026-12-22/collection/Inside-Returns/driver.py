"""Two static generators on the same direct6 star as device.py.
Python 3.9+ with NumPy. The 8192-dimensional operators are matrix free.
"""
from itertools import product
from math import pi, sqrt, exp
from pathlib import Path
from runpy import run_path
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
direct6=run_path(str(Path(__file__).resolve().parents[1]/"Inside-Branches"/"supply.py"))["direct6"]


def check(x,y):
    assert np.max(np.abs(x-y))<2e-10


n,m=3,4
v=2*n*m/(n*n+m*m)
a,b=(1+v)/2,(1-v)/2
I=np.eye(16)
# Low bit is centre. Uniform site, fair tie control, six coherent ready bits.
labels=list(product(range(4),range(2),product(range(2),repeat=6)))
ix={z:i for i,z in enumerate(labels)}
g=np.array([sqrt(a**(6-sum(w))*b**sum(w)/8) for _,_,w in labels])
L=len(g)
J=np.kron(I,g[:,None])
neighbors=((1,2,3),(0,),(0,),(0,))
perm=np.empty(16*L,dtype=int)
walls=[]
for x in range(16):
    bits=[x>>i&1 for i in range(4)]
    walls.append(sum(y!=bits[0] for y in bits[1:]))
    for j,(i,c,w) in enumerate(labels):
        N=tuple(bits[h] for h in neighbors[i])
        y,z,_=direct6(bits[i],N,w,c)
        perm[x*L+j]=(x^((y^bits[i])<<i))*L+ix[i,c,z]
assert np.array_equal(perm[perm],np.arange(16*L))
p=(b/a)**(np.array(walls)/2)
p/=np.linalg.norm(p)
UJ=J[perm]
A=J.T@UJ
K=np.sum(UJ.reshape(16,L,16)**2,axis=1)
check(J.T@J,I)
check(UJ@p,J@p)
check(A,A.T)
check(K.sum(0),1.)
check(A*p[:,None],K*p[None,:])


def driver(X,z=0.):
    RX=2*J@(J.T@X)-X
    return RX-X[perm]+z*(X-RX)


def propagate(X,t,z):
    # Real generators, complex state vectors. At z=0,1 and t=pi,
    # remainder norm <= (2*pi)^61 / 61! for unit input.
    term=X.astype(complex)
    result=term.copy()
    for k in range(1,61):
        term=(-1j*t/k)*driver(term,z)
        result+=term
    return result


print('Star, n=3 m=4, six ready bits, uniform sites, fair tie. Joint 8192, target 16.')
print('x=1 (centre opposite leaves). K acts on probability columns.')
check(driver(driver(J)),2*J@(I-A))
for z in (0.,1.,-.75):
    second=driver(driver(J,z),z)
    fourth=driver(driver(second,z),z)
    check(J.T@second,2*(I-A))
    check(J.T@fourth,4*(I-A)@(I-A)+4*z*z*(I-A@A))
    print(f'z={z:5.2f}  second[x,x]={J[:,1]@second[:,1]:.10f}  fourth[x,x]={J[:,1]@fourth[:,1]:.10f}')

initial=J[:,1]
Y=propagate(initial,pi,0.)
check(np.linalg.norm(Y),1.)
check(propagate(initial,pi,1.),initial)
# H_1=I-U so the same revival holds on the entire workspace.
check(driver(J,1.),J-UJ)
freq,V=np.linalg.eigh(2*(I-A))
assert freq.min()>-2e-12
freq=np.sqrt(np.maximum(freq,0.))
expected=(V*(np.cos(pi*freq)-.5j*freq*np.sin(pi*freq)))@V.T
check(J.T@Y,expected[:,1])
amp=initial@Y
print(f't=pi H: amplitude {amp.real:.10f}{amp.imag:+.10f}i  fidelity {abs(amp)**2:.10f}')
print(f'        supply-only return probability {np.linalg.norm(J.T@Y)**2:.10f}')
print('t=pi H_1: amplitude 1+0i  fidelity 1')

# Independently restrict the actual H to span(J,UJ) by thin SVD.
# Invariance is checked before using this small Hermitian eigensystem.
Q,sig,_=np.linalg.svd(np.column_stack([J,UJ]),full_matrices=False)
Q=Q[:,sig>1e-10]
B=Q.T@driver(Q)
check(B,B.T)
check(driver(Q),Q@B)
check(Q@(Q.T@J),J)
eig,S=np.linalg.eigh(B)
T=S.T@(Q.T@J)
check((T.T*np.exp(-1j*pi*eig))@T,expected)

# Independent Gaussian quadrature of the full compressed propagator,
# variance s, using the physically realized spectrum above.
s=1.5
nodes,weights=np.polynomial.hermite.hermgauss(40)
gauss=sum(w*((T.T*np.exp(-1j*sqrt(2*s)*u*eig))@T)
          for u,w in zip(nodes,weights))/sqrt(pi)
heat=(V*np.exp(-s*freq**2/2))@V.T
check(gauss,heat)
poisson=term=exp(-s)*I
for k in range(1,51):
    term=(s/k)*(K@term)
    poisson=poisson+term
check(poisson.sum(0),1.)
check(poisson,p[:,None]*gauss/p[None,:])
print(f'Invariant dimension {len(eig)}. Gaussian variance {s:g}, 40 nodes, Poisson terms 0..50.')
print(f'Mean return amplitude {gauss[1,1].real:.10f} = Poisson classical return {poisson[1,1]:.10f}.')
# Cosine leakage at pi/4 from the invariant subspace of H, and H_1.
for z,cosine in [(0.,Q@S@(np.cos(pi/4*eig)[:,None]*T)),(1.,(J+UJ)/2)]:
    leak=cosine-J@(J.T@cosine)
    pcols=(leak**2).sum(axis=0)
    check(pcols,z*(1-np.diag(A@A))/4)
    second=driver(driver(J,z),z)
    fourth=driver(driver(second,z),z)
    target=2*(I-A)
    gap=np.trace(J.T@fourth-2*(J.T@second)@target+target@target)
    check(gap, np.sum((second-J@target)**2))
    print(f'z={z:.2f}  pi/4 joint leakage mean={pcols.mean():.10f}  x=1: {pcols[1]:.10f}  trace discrepancy={abs(gap):.8f}')

mass=T[:,1]**2
mean_prob=mass@np.exp(-s*(eig[:,None]-eig[None,:])**2/2)@mass
assert mean_prob>abs(gauss[1,1])**2
print(f'Mean return probability {mean_prob:.10f}, squared mean amplitude {abs(gauss[1,1])**2:.10f}.')
print('PASS: generator moments, complex evolution, Gaussian/heat/Poisson matrices, tolerance 2e-10.')
