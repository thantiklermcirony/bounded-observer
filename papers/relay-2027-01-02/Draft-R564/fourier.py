"""Periodic five-door logarithm. Numerical signs on grids do not settle the continuum."""
import numpy as np

def bulk(z, m=44):
    p = z.sum(-1)
    e = (p*p - (z*z).sum(-1))/2
    X = abs(p)**2 - 5
    Y = abs(e)**2 - 10 - 3*X
    def log_half(c):
        C = 1059.0625 - 687.5*c + 101*c*c
        a = 55.375 - 27.5*c + 4*c*c
        return np.log(C - a*X + 6.25*Y)
    return sum(log_half(c) for c in np.cos(np.pi*(np.arange(m)+.5)/m))*2/m

def check(n,m):
    z = np.exp(2j*np.pi*np.arange(n)/n)
    a = np.empty((n,n,n,n))
    p = np.empty((n,n,n,5), complex)
    p[...,1:4] = np.moveaxis(np.array(np.meshgrid(z,z,z,indexing='ij')),0,-1)
    p[...,4] = 1
    for i in range(n):
        p[...,0] = z[i]
        a[i] = bulk(p,m)
    h = np.fft.fftn(a).real/n**4
    assert np.isfinite(h).all() and h.flat[1:].max()<2e-14
    print(n,m,'average',h.flat[0],'root',h[1,0,0,0],'disjoint',h[1,1,-1,-1])
    print('nonzero-grid modes',n**4-1,'min',h.flat[1:].min(),'max',h.flat[1:].max())

if __name__ == '__main__':
    from pathlib import Path
    import sys
    parent=Path(__file__).resolve().parents[1]
    sys.path.insert(0,str(parent/'Draft-R563'))
    from threshold import parts
    rng=np.random.default_rng(564)
    eye=np.eye(4)
    for j in range(240):
        x=rng.uniform(-np.pi,np.pi,4)
        if j<3:x=np.array([0,0,0,np.pi*j])
        z=np.exp(1j*np.append(x,0.))
        B,M=parts(x)
        angle=rng.uniform(-np.pi,np.pi)
        c=np.cos(angle)
        H=B-np.exp(1j*angle)*eye
        A=np.block([[H,M],[-M.conj().T,H.conj().T]])
        p=z.sum()
        e=(p*p-(z*z).sum())/2
        X=abs(p)**2-5
        Y=abs(e)**2-10-3*X
        F=1059.0625-687.5*c+101*c*c-(55.375-27.5*c+4*c*c)*X+6.25*Y
        assert F>0 and abs(np.linalg.det(A)/F**2-1)<2e-11
    print("240 scalar reductions matched the original 8 by 8 symbol")
    for n,m in [(16,44),(25,44),(25,90),(32,52)]:
        check(n,m)
