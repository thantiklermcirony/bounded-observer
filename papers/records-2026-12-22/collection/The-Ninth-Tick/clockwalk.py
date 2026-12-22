"""Compare an integer-delay walk with an independently integrated continuum.
The y and z coordinates use exact momentum sectors. x is a circle of length 2*pi.
"""
import math, json, sys
from pathlib import Path
import numpy as np

I=np.eye(4)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
ax,ay,az=[np.kron(Z,s) for s in (X,Y,Z)]
beta=np.kron(X,np.eye(2))
def rot(H,phi): return np.cos(phi)*I-1j*np.sin(phi)*H
ky,kz,m=.75,.5,1.1
def fields(x):
    return 1+.29*np.cos(x),1+.08*np.sin(2*x+.11)
def start(x):
    return np.column_stack([np.cos(2*x),np.exp(1j*x),np.sin(3*x),.4*np.cos(x)+.3j*np.sin(2*x)])

def continuum(n):
    """Fourier differentiation of the symmetrized Hermitian continuum operator,
    followed by a full diagonalization at high resolution. No walk used."""
    x=np.arange(n)*(2*np.pi/n)
    T,B=fields(x)
    k=np.fft.fftfreq(n,d=1/n)
    P=np.fft.ifft(k[:,None]*np.fft.fft(np.eye(n),axis=0),axis=0)
    H=np.kron(P,ax)+np.kron(np.eye(n),ky*ay+kz*az)+np.kron(np.diag(m*B),beta)
    root=np.sqrt(T).repeat(4)
    M=H/root[:,None]/root[None,:]
    assert np.max(abs(M-M.conj().T))<1.e-11
    w,V=np.linalg.eigh(M)
    z=start(x).ravel()*root
    f=V@((V.conj().T@z)*np.exp(-1j*np.pi*w))
    return (f/root).reshape(n,4)

def discrete(n,K):
    """Clock phases are represented by cyclic queues. Pointer 0 is the
    value just before release. Updating all heads then moving their pointers
    realizes the complete slot permutation, without allocating empty time."""
    h=2*np.pi/n
    x=np.arange(n)*h
    T,B=fields(x)
    lengths=np.rint(K*T).astype(int)
    assert lengths.min()>=2
    offsets=np.cumsum(lengths)-lengths
    S=np.repeat(start(x),lengths,axis=0)
    size=np.linalg.norm(S)
    Rp=(I+ax)/2
    Rm=(I-ax)/2
    R=rot(az,h*kz)@rot(ay,h*ky)
    c=np.cos(m*h*B)[:,None]
    s=-1j*np.sin(m*h*B)[:,None]
    for t in range(n*K//2):
        rows=offsets+t%lengths
        z=S[rows]
        z=c*z+s*(z@beta.T)
        z=np.roll(z@Rp.T,1,axis=0)+np.roll(z@Rm.T,-1,axis=0)
        S[rows]=z@R.T
    assert abs(np.linalg.norm(S)/size-1)<1.e-11
    return S,lengths,size

def check():
    ref=continuum(256)
    err=np.max(abs(ref[::2]-continuum(128)))
    assert err<2.e-10,err
    rows=[]
    for n in (16,32,64,128,256):
        K=n//2
        S,l,d=discrete(n,K)
        target=np.repeat(ref[::256//n],l,axis=0)
        error=np.linalg.norm(S-target)/d
        rows.append([n,K,n*K//2,int(l.min()),int(l.max()),round(float(error),9)])
    # Preserve every tested resolution. The finest is held to an absolute bound.
    assert rows[-1][-1]<.09
    assert all(u[-1]>v[-1] for u,v in zip(rows,rows[1:]))
    # A completely independent dispersion check of temporal replicas.
    U=rot(az,.13)@rot(ay,.79)@rot(ax,.61)@rot(beta,.31)
    for N in range(1,13):
        C=np.zeros((4*N,4*N),complex)
        C[:4,-4:]=U
        C[4:,:-4]=np.eye(4*(N-1))
        assert np.linalg.norm(np.linalg.matrix_power(C,N)-np.kron(np.eye(N),U))<1.e-12
        w=np.linalg.eigvals(C)
        for v in np.linalg.eigvals(U):
            assert sum(abs(w**N-v)<1.e-9)==N
    return dict(components=4,clock_period_checks=12,
        columns=['spatial_samples','ticks_per_step_reference','ticks','shortest_wait','longest_wait','relative_L2_error'],
        time_over_pi=1,values=rows)
if __name__=='__main__':
    if not __debug__:raise SystemExit("Enable assertions.")
    v=check()
    print(v)
    p=Path(__file__).with_suffix('.json')
    if '--record' in sys.argv:p.write_bytes((json.dumps(v,indent=2)+'\n').encode())
    else:
        w=json.loads(p.read_text(encoding='utf8'))
        assert np.allclose(v.pop('values'),w.pop('values'),atol=1.e-8,rtol=0.)
        assert v==w
