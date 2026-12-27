"""Parity archive with real material transport and signed turn errors."""
from itertools import product
import numpy as np

def build(n):
    N=2*n
    z=np.asarray([u for u in product([0,1],repeat=N) if sum(u)%2==0],int)
    assert np.all(1-z==z[::-1])
    d=len(z)
    assert d==2**(N-1)
    g=z-.5
    signs=1-2*np.asarray(list(product([0,1],repeat=N)),int)
    A=np.exp(-.5j*np.pi*signs@g.T)/np.sqrt(d)
    assert np.max(abs(A-A[:,::-1].conj()))<1e-12
    assert np.max(abs(abs(A)**2@g))<1e-13
    # Rows in a real orthonormal basis, pairing conjugate components.
    R=np.sqrt(2)*np.column_stack((A[:,:d//2].real,A[:,:d//2].imag))
    E=R[:d]
    assert np.max(abs(E@E.T-np.eye(d)))<2e-13
    assert np.max(abs(abs(R[d:][::-1]@E.T)-np.eye(d)))<2e-13
    all_pairs=(signs[:,:n,None]*signs[:,None,n:]).reshape(2*d,-1)
    assert len(set(map(tuple,all_pairs)))==d
    basis=np.column_stack((all_pairs[:,:n],all_pairs[:,n::n]))
    assert len(set(map(tuple,basis)))==d
    born=(R@E.T)**2
    assert np.max(abs(born@all_pairs[:d]-all_pairs))<2e-12
    print('%2d %4d %4d %4d %4d %4d'%(n,len(signs),n*n,2*n-1,d,len(signs)*n*n))
    return g,signs,E,all_pairs

print("n  words pairs bits states checks")
for n in range(1,6):
    g,S,E,Y=build(n)

t=np.linspace(0.,1.,301)
truth=S[107]
amps=np.ones(len(g),complex)/np.sqrt(len(g))
for j in range(len(t)-1):
    def profile(u):
        x=np.clip((u-np.repeat(np.arange(5)*.19,2))/.16,0,1)
        return x**3*(10+x*(-15+6*x))
    signs=np.column_stack((truth[:5],truth[5:])).flatten()
    ds=signs*(profile(t[j+1])-profile(t[j]))*np.pi/2
    angle=np.r_[ds[::2],ds[1::2]]@g.T
    assert abs(np.vdot(amps,angle*amps))<1e-12
    amps*=np.exp(-1j*angle)
    assert np.max(abs(amps-amps[::-1].conj()))<1e-12
def toreal(v):
    return np.sqrt(2)*np.r_[v[:len(v)//2].real,v[:len(v)//2].imag]
p=(toreal(amps)@E.T)**2
assert abs(p[107]-1)<5e-13
print("Two simultaneous trains, 300 local updates and zero source tests passed.")
print("Gain error   any-word error   tested pair error    exact pair error")
for bias in (0,.01,.05,.1,.2):
    e=truth*np.pi/2*bias
    A=amps*np.exp(-1j*g@e)
    p=(toreal(A)@E.T)**2
    observed=(1-Y[107]*(p@Y[:len(g)]))/2
    predicted=np.array([(1-np.cos(a)*np.cos(b))/2 for a in e[:5] for b in e[5:]])
    assert np.max(abs(observed-predicted))<1e-12
    print('%8.2f     %.8f       %.8f          %.8f'%(bias,abs(1-p[107]),abs(observed[0]),predicted[0]))
