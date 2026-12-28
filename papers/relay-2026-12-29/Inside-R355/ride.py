"""Finite joint trial. Evolve an actual time-independent clock with a carried
hopping Hamiltonian and two entire surface histories. Coordinates are restricted
to the invariant sector reached from launch. No clock step is applied by hand.
"""
from math import pi
import numpy as np
from scipy.sparse import eye, kron, diags
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh, expm
from delays import weights
from traces import tick, source, check


def surfaces(m):
    start=[((0,)*m, source(0), b, 0, 1) for b in range(2)]
    z=start
    for j in range(2*m+1):
        (f0,g0,d0),(f1,g1,d1)=(check(a[0]) for a in z)
        assert z[0][1]==z[1][1] and all(len(g0[i])==len(g1[i]) for i in g0)
        z=[tick(a) for a in z]
    assert (d0['S'],d1['S'])==(8+4*m,8+6*m)
    return np.array([d0['S'],d1['S']])


def cargo(n):
    # K/B on the normalized uniform shells
    r=np.arange(1,n+1)
    b=np.sqrt(r*(n+1-r))/n
    A=np.diag(b,1)+np.diag(b,-1)
    x,V=eigh(A)
    assert max(abs(x-np.linspace(-1,1,n+1)))<1e-12
    _,U=eigh(A[:n//2,:n//2])
    psi=np.zeros(n+1)
    psi[:n//2]=U[:,-1]
    partner=psi*(-1)**np.arange(n+1)
    states=np.c_[psi, partner]
    assert np.allclose(np.diag(states.T@A@states),[1-2/n,2/n-1])
    for t in (.1,.75,1.23,pi/2):
        paths=abs(expm(-1j*n*t*A)@states)**2
        assert max(abs(paths[:,0]-paths[:,1]))<1e-11
    return A,V,states


def instrument_check(n,m):
    A,V,packets=cargo(n)
    D=surfaces(m)
    # Keep both packet columns, superposed preparation and a coherent control.
    psi=(V[:,n//4]+V[:,3*n//4])/np.sqrt(2)
    inputs=np.c_[packets,psi]
    J=2*n-1+2*m
    edge=np.sqrt(np.arange(1,J+1)*np.arange(J,0,-1))
    d=n+1
    theta=(np.eye(d)-A)*(pi/4)
    U=expm(np.kron([[0.,-1.],[1.,0.]],theta))
    out=np.zeros((2,d,d,3),complex)
    for i,(_,w) in enumerate(weights(n)):
        # Through stage 2*i+1 add one elementary delay on each link.
        # In the geometric section, |stage,bit> already represents the
        # complete corresponding triangulation and source location.
        link=diags(edge,-1,shape=(J+1,J+1))
        part=diags(edge*(np.arange(J)<2*i+1),-1,shape=link.shape)
        forward=kron(part,U,format='csr')+kron(link-part,eye(2*d),format='csr')
        H=(forward+forward.T).tocsr()
        blank=np.zeros((H.shape[0],3))
        blank[:d]=inputs
        final=expm_multiply((-1j*pi/2)*H,blank,traceA=0.)
        assert np.linalg.norm(final[:-2*d])<2e-10
        at=final[-2*d:].reshape(2,d,3)
        out+=w*np.einsum('ril,rjl->rijl',at,at.conj())
    # Independently build the instrument that asks one threshold question.
    target=np.zeros_like(out)
    for i in range(n):
        frames=[V[:,i+1:],V[:,:i+1]]
        for b,E in enumerate(frames):
            hit=E@(E.T@inputs)
            target[b]+=np.einsum('il,jl->ijl',hit,hit)/n
    assert np.max(abs(out-target))<1.e-10
    probs=np.trace(out,axis1=1,axis2=2).real
    assert np.allclose(probs.sum(axis=0),1)
    assert np.allclose(probs[0], [1-1/n,1/n,.5])
    assert np.allclose(D@probs,8+5*m-m*np.array([1-2/n,2/n-1,0]))
    test=psi@out[:,:,:,2].sum(axis=0).real@psi
    assert abs(test-.75)<1e-10
    print(f'n={n:2} cells={m:2} stages={J:2} dim={n*(J+1)*2*d:5} '
          f'short={probs[0,0]:.6f}/{probs[0,1]:.6f} '
          f'D={D@probs[:,0]:.3f}/{D@probs[:,1]:.3f} return={test:.6f}')


if __name__=='__main__':
    for n,m in [(4,4),(8,8),(16,32)]:
        instrument_check(n,m)
    # Larger case by multiplying conditional gates on the matter system.
    # Independent of the fully autonomous simulations above.
    n=64
    A,V,states=cargo(n)
    U=expm(np.kron([[0.,-1.],[1.,0.]],(np.eye(n+1)-A)*(pi/4)))
    B=U@U
    z=U@np.vstack([states,np.zeros_like(states)])
    prob=np.zeros(2)
    for _,w in weights(n):
        prob+=w*np.sum(z[:n+1,:]**2,axis=0)
        z=B@z
    assert np.max(abs(prob-np.array([63/64,1/64])))<1e-11
    assert np.allclose(surfaces(32)@np.vstack([prob,1-prob]),[137,199])
    print(f'n=64 circuit, short={prob[0]:.6f}/{prob[1]:.6f}, mean distances=137/199')
    print('Joint outputs agree with the two threshold projections averaged over the threshold.')
