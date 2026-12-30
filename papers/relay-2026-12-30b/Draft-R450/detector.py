"""Static detector check. All quantities are dimensionless with duration and hbar one."""
import numpy as np
from scipy.linalg import block_diag, expm, eigh
from numpy.polynomial.legendre import leggauss

def device(m, a, b):
    u = np.ones(m)/np.sqrt(m)
    p = np.outer(u, u)
    plus = a*(np.eye(m)-p)
    minus = np.diag(a+b*np.arange(m))
    return u, p, plus, minus

def reference(m, a, b, rate):
    u, p, plus, minus = device(m, a, b)
    # Column-major vectorization of two unnormalized density blocks in the X basis.
    eye = np.eye(m)
    def L(H):
        return -1j*(np.kron(eye,H)-np.kron(H.T,eye))
    jump = rate*np.eye(m*m)
    generator = np.block([[L(plus)-jump, jump],[jump, L(minus)-jump]])
    initial = np.r_[p.ravel(order="F"),np.zeros(m*m)]
    blocks = (expm(generator) @ initial).reshape((2,m,m)).transpose(0,2,1)
    for v in blocks:
        assert np.max(abs(v-v.T.conj())) < 2e-11
        assert np.linalg.eigvalsh(v).min() > -2e-11
    q = (1-np.exp(-2*rate))/2
    assert np.allclose(np.trace(blocks,axis1=1,axis2=2),[1-q,q],rtol=0,atol=2e-11)
    prob = (1-u @ blocks[0] @ u).real
    delta = sum(np.trace(v @ h).real for v,h in zip(blocks,(plus,minus)))
    width = a+(m-1)*b
    assert a*prob-1e-9 <= delta <= width*prob+1e-9
    target = -np.expm1(-rate)
    center = target-(target-q)/m
    margin = 2*np.pi*rate*q/(m*b)
    assert abs(prob-center) <= margin+2e-11
    assert prob <= target+2e-11
    return prob, delta/width, center, margin

def two_jumps(m,b):
    x,w = leggauss(256)
    gaps = (1+x)/2
    v = np.exp(-1j*b*np.outer(gaps,np.arange(m))).mean(axis=1)
    measured = np.dot(w,(1-gaps)*abs(v)**2)
    d = np.arange(1,m)
    theory = 1/m + 4/m**2*np.sum((m-d)*(1-np.cos(b*d))/(b*d)**2)
    assert abs(measured-theory)<2e-12
    if abs(np.sin(b/2))<1e-10:
        assert abs(measured-1/m)<2e-12

def closed(m,a,b,d,K,t,rng):
    u, _, plus, minus = device(m,a,b)
    lab = block_diag(plus,minus)
    # H acts on port and hidden only. Place pointer last during this construction.
    v = rng.normal(size=(2*d,2*d))+1j*rng.normal(size=(2*d,2*d))
    eigen,basis = eigh(v+v.T.conj())
    scaled = K*(2*(eigen-eigen[0])/(eigen[-1]-eigen[0])-1)
    h = (basis*scaled) @ basis.T.conj()
    H = np.kron(h,np.eye(m)).reshape(2,d,m,2,d,m).transpose(0,2,1,3,5,4).reshape(2*m*d,-1)
    total = np.kron(lab,np.eye(d))+H
    eigen,basis = eigh(total)
    launch = np.kron(np.r_[u,np.zeros(m)][:,None], np.eye(d))
    evolved = basis @ (np.exp(-1j*t*eigen)[:,None]*(basis.T.conj() @ launch))
    rejected = evolved - launch @ (launch.T.conj() @ evolved)
    prob = np.linalg.norm(rejected,ord=2)**2   # maximum over private pure launches
    assert prob <= min(1,(2*K/a)**2)+3e-11
    assert np.linalg.norm(evolved.T.conj()@total@evolved - launch.T.conj()@total@launch)<3e-9

if __name__=="__main__":
    count=0
    print("Unit duration, rate 1, b = 2 pi, a = 2 pi m^2. Complement of the launch state.")
    print(" m      A         departure  energy/2A  center     allowance")
    for m in (1,2,4,8,12,16):
        b=2*np.pi
        a=m**2*b
        p,e,c,w=reference(m,a,b,1.)
        count+=1
        print(f"{m:2d} {(a+(m-1)*b)/2:10.4f}    {p:.7f}  {e:.7f}  {c:.7f}  {w:.7f}")
    print("Limit for both quantities %.7f" % (-np.expm1(-1.)))
    pairs=0
    rng=np.random.default_rng(450)
    checks=0
    for m in (1,2,3,5,8):
        for b in (0.83,2*np.pi,9.3,6*np.pi):
            two_jumps(m,b)
            pairs+=1
            for a in (2.5,63.):
                for rate in (.15,1.,3.):
                    reference(m,a,b,rate)
                    count+=1
                for d in (1,2,4):
                    for k in (.01,.19,.46,.75):
                        for t in (.23,1.):
                            closed(m,a,b,d,k*a,t,rng)
                            checks+=1
    print(f"{count} density evolutions, {pairs} two-jump integrals, {checks} closed tests passed.")
