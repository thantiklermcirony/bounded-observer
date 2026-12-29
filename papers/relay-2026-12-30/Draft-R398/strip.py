"""R398. A single Hamiltonian carries, damages and restores. Synthetic matrix checks."""
from copies import clock, coeff
import numpy as np
from math import pi

X=np.eye(2)[::-1]


def near(a,b):
    assert np.max(abs(a-b))<5.e-9


def check(L,m,n):
    hp=clock(L,m)
    hb=2*clock(2,n)
    d=len(hp)*(n+1)
    pos=np.kron(hp,np.eye(n+1))+np.kron(np.eye(len(hp)),hb)
    j,b=np.divmod(np.arange(d),n+1)
    # All site coordinates sharing an edge differ by at most one unit in one direction.
    a,r=np.where(abs(pos)>1.e-9)
    assert max(abs(j[a]-j[r])+abs(b[a]-b[r]))<=1
    # The first two internal levels at site 0 represent event 0, then two for 1.
    # Away from site 0 the event coordinate is the memory.
    mapping=np.arange(d*4).reshape(d,2,2)
    mapping[b==n,1,:]=mapping[b==n,1,::-1]
    perm=mapping.ravel()
    h0=np.kron(pos,np.eye(4))
    H=h0[np.ix_(perm,perm)]
    # Check distances as missing paths. Internal payload flips do not create jumps.
    a,r=np.where(abs(H)>1.e-9)
    assert max(abs(j[a//4]-j[r//4])+abs(b[a//4]-b[r//4]))<=1
    e,B=np.linalg.eigh(H)
    width=m*(L-1)+L*n
    near(e[0],0.)
    near(e[-1],width*2*pi/L)
    # All launch vectors via compressed spectral effects.
    bins=np.rint(e*L/(2*pi)).astype(int)
    near(e,bins*2*pi/L)
    marks=[0]*(n*L+1)
    marks[::L]=coeff(2,n)
    law=np.convolve(marks,coeff(L,m))/(2**n*L**m)
    for k,p in enumerate(law):
        q=B[:4,bins==k]
        near(q@q.T,p*np.eye(4))
    near(np.linalg.eigvalsh(h0),e)
    half=(B*np.exp(-.5j*e))@B.T
    tick=half@half
    init=np.eye(len(H))[:,:4]
    # No matrix elements are silently discarded in the propagator.
    middle=half@init
    near(middle.reshape(d,4,4)[b!=n],0.)
    envelope=middle[::4,0]
    for x in [0,1]:
        col=slice(2*x,2*x+2)
        ref=np.zeros((d,4,2),complex)
        ref[:,col,:]=envelope[:,None,None]*(X if x else np.eye(2))
        near(middle[:,col],ref.reshape(d*4,2))
    state=init
    for k in range(1,L+1):
        state=tick@state
        f=state[::4,0]
        near(state,np.kron(f[:,None],np.eye(4)))
        near(f[b!=0],0.)
        if k<L:
            near(f[j<m],0.)
        else:
            near(state,init)
    # Replace the record at the midpoint by value zero. Check output Kraus maps.
    fe=0.
    for x in [0,1]:
        erased=np.zeros((d,4,2),complex)
        erased[:,:2,:]=middle[:,2*x:2*x+2].reshape(d,4,2)[:,2*x:2*x+2,:]
        ans=(half@erased.reshape(d*4,2)).reshape(d*2,2,2)
        fe+=.5*np.linalg.norm(np.trace(ans,axis1=1,axis2=2)/2)**2
    near(fe,.5)
    print("%2d %2d %2d   %4d      %9.5f          %.2f"%(L,m,n,len(H),2*width/L,fe))
    if (L,m,n)==(3,2,1):
        print("Times 18, spectral weights:",np.rint(18*law).astype(int).tolist())


if __name__=="__main__":
    print("L  m  n    dim      width*T/pi      reset fidelity")
    for L,m,n in [(2,1,1),(3,2,1),(4,2,2),(5,3,2),(6,4,3)]:
        check(L,m,n)
    print("All intact payload maps are identity. Changing the physical flip")
    print("rule preserves spectra. Erasure was tested on the damaged system.")
