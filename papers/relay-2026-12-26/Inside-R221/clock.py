"""Finite trigger attached to a two-direction source, with no intermediate measurement.

T = 1, H_* = 1.2. In the indexed version of Tags, n=m=2. Each particle
has four orbital modes ordered A0,A1,B0,B1. The tag-antisymmetric sector
has launch weight 1/4, and there the signal is the normalized alternating
state A0 wedge A1. Its six-dimensional orbital space is preserved. In the
remaining sectors certification is impossible. Their flag stays zero and
the clock writes 0 upon crossing, exactly as in the comparison evolution.

In the active sector, certification means both B modes are occupied. In
the dressed basis each orbital pair carries the corresponding flag value.
This subspace is invariant even with the clock attached, since the flag
controls a swap but is not changed by that swap. Thus the source matrix
itself is the bare wedge generator on this basis. The gate edge must swap
blank with 1 on B0 wedge B1 and with 0 everywhere else. We evolve that
full coupled Hamiltonian and compare with the ideal edge that writes 1.

Two couplings test different regimes. At omega=1 the signal is still
small near the gate. At omega=10*pi the ideal source visits its activation
peak early, then returns to its starting state at the deadline. This
second case stress-tests late returns, outside the short-interval premise
of Flag (7). Neither example uses the much larger m needed in bound (9). This is a
check of the coupled propagation and of (8), not of high-confidence operation.
"""
from itertools import combinations
from math import ceil, pi, sqrt, e
import numpy as np
from scipy import sparse as sp
from scipy.linalg import expm
from scipy.sparse.linalg import expm_multiply

L=12
D=L//2
H=1.2
JBOUND=(8*pi+1)*L


def clock():
    h=ceil(16*pi*H)
    w=np.ones(1)
    for _ in range(L):
        w=np.convolve(w,np.ones(h)/h)
    n=len(w)
    assert n==L*(h-1)+1 and min(w)>0
    E=(np.arange(n)-(n-1)/2)/H
    assert E[-1]<=JBOUND
    # Multiplication by E in the initial-vector orthogonal polynomial basis.
    B=np.empty((n,n))
    B[0]=np.sqrt(w)
    for j in range(1,n):
        v=B[j-1]*E
        for _ in range(2):
            v-=(B[:j]@v)@B[:j]
        B[j]=v/np.linalg.norm(v)
    J=(B*E)@B.T
    off=np.diag(J,1)
    Jtri=np.diag(off,-1)+np.diag(off,1)
    assert np.max(abs(J-Jtri))<2e-10
    assert np.max(abs(B@B.T-np.eye(n)))<1e-12
    def amplitudes(t, rows):
        return (B[:rows]*B[0])@np.exp(-1j*np.outer(E,t))
    # The early and late bounds are analytical. Here we sample them.
    early=amplitudes(np.linspace(0,1/(e*12*(8*pi+1)),51),D-1)
    assert np.max(1-np.sum(abs(early)**2,axis=0))<4**(-2*L/3)
    times=np.linspace(1,H,41)
    tail=np.linalg.norm(amplitudes(times,D+1),axis=0)
    assert np.all(tail<(1/(8*times))**(L/2))
    assert abs(amplitudes([2*pi*H],1)[0,0])>1-1e-12
    print('Clock positions',n,'edge',D-1,D,'coupling %.6f'%off[D-1])
    return off,amplitudes


def source(omega,full):
    links=omega*np.array([sqrt(3),2,sqrt(3)*int(full)])
    A=np.diag(links,-1)+np.diag(links,1)
    U=np.eye(4)
    V=np.stack([(np.kron(U[i],U[j])-np.kron(U[j],U[i]))/sqrt(2)
                for i,j in combinations(range(4),2)])
    G=V@(np.kron(A,U)+np.kron(U,A))@V.T
    # Direct orbital comparison at several times, including the activation peak.
    for t in (.01,.10,.13,.29,1.,H):
        amp=np.linalg.det(expm(-1j*t*A)[2:,:2])
        assert abs(amp-expm(-1j*t*G)[-1,0])<1e-12
        assert abs(abs(amp)**2-full*np.sin(omega*t)**8)<1e-12
    return G


def run(case,omega,full,off,amplitudes):
    n=len(off)+1
    G=source(omega,full)
    # Coordinates clock position x orbital pair x memory (blank,0,1).
    swaps=[np.eye(3)[[1,0,2]],np.eye(3)[[2,1,0]]]
    gate=sp.block_diag([swaps[0]]*5+[swaps[1]],format='csr')
    edges=off.copy()
    edges[D-1]=0
    J=sp.diags([edges,edges],[-1,1])
    edge=sp.coo_matrix(([off[D-1]]*2,([D-1,D],[D,D-1])),shape=(n,n))
    A=sp.kron(J,sp.eye(18))+sp.kron(sp.eye(n),np.kron(G,np.eye(3)))+sp.kron(edge,gate)
    A=A.tocsr()
    A.eliminate_zeros()
    assert (A-A.T).nnz==0
    v=np.zeros(A.shape[0],complex)
    v[0]=1
    angle=0.
    p_first=None
    for t in (1.,H):
        v=expm_multiply((-1j*(t-angle))*A,v,traceA=0.)
        angle=t
        psi=v.reshape(n,6,3)
        assert abs(np.linalg.norm(psi)-1)<2e-10
        pos=amplitudes([t],n)[:,0]
        bare=expm(-1j*t*G)[:,0]
        ideal=np.zeros_like(psi)
        ideal[:D,:,0]=np.outer(pos[:D],bare)
        ideal[D:,:,1+int(full)]=np.outer(pos[D:],bare)
        distance=np.linalg.norm(psi-ideal)
        p_yes=np.linalg.norm(psi[:,:,2])**2/4
        if full:
            # Numerical comparison to the integral in (8), conditioned on the
            # alternating sector, using ||W1-W0||=sqrt(3) on that edge.
            estimates=[]
            # Split at the cusps of sqrt(1-sin^8) for the fast case.
            for order in (24,32):
                z,w=np.polynomial.legendre.leggauss(order)
                grid=(np.arange(round(t*20))[:,None]+(1+z)/2)/20
                contact=np.linalg.norm(amplitudes(grid.ravel(),D+1)[D-1:],axis=0)
                miss=np.sqrt(np.maximum(0,1-np.sin(omega*grid)**8))
                integral=np.sum((contact.reshape(grid.shape)*miss)@w)/40
                estimates.append(sqrt(3)*off[D-1]*integral)
            assert abs(estimates[-1]-estimates[0])<1e-7
            assert distance<estimates[-1]+1e-6
        else:
            assert distance<1e-10 and p_yes<1e-24
            assert np.linalg.norm(psi[:,:,1])**2>1-1e-10
        if case=='return':
            assert abs(bare[-1])<1e-12 and .18093<p_yes<.18095
        if case=='slow':
            assert 1e-12<p_yes<1e-10
        if p_first is None:
            p_first=p_yes
        else:
            assert abs(p_first-p_yes)<1e-7
        print('%s %.1f %.7f %.10g %.6f %.6f'%(case,t,abs(bare[-1])**2/4,p_yes,
              distance,estimates[-1] if full else 0.))


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required.')
    off,amplitudes=clock()
    print('case time bare_Pyes memory_Pyes sector_distance estimated_bound')
    run('null',10*pi,False,off,amplitudes)
    run('slow',1.,True,off,amplitudes)
    run('return',10*pi,True,off,amplitudes)
