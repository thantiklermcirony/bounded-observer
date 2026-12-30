"""R451 independent detector checks. All observations are selective on 'lit'.
Python 3.11, NumPy and SciPy. No input, no network, no Monte Carlo estimates.
"""
import os
for variable in ("MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[variable] = "1"

import numpy as np
from scipy.linalg import block_diag, eigh, expm, hessenberg
from scipy.sparse import diags, eye, kron
from scipy.sparse.linalg import expm_multiply

pi = np.pi
C = 1+3*pi
T = 0.7


def check(condition):
    if not condition:
        raise ArithmeticError("detector comparison failed")


def device(M, a):
    p = np.convolve(np.ones(M)/M, np.ones(M)/M)
    u = np.sqrt(p)
    freq = a+pi*np.arange(len(p))
    return u, freq


def path(M, a, flips, reads):
    """Exact prescribed path and joint probability of all lit, spectral basis."""
    u, freq = device(M, a)
    psi = u.astype(complex)
    minus = False
    prev = 0.
    for time, read in sorted([(t, False) for t in flips]+[(t, True) for t in reads]):
        dt = time-prev
        if minus:
            psi *= np.exp(-1j*dt*freq)
        else:
            z = np.exp(-1j*dt*a)
            psi = z*psi + (1-z)*u*(u @ psi)
        if read:
            psi -= u*(u @ psi)
        else:
            minus = not minus
        prev = time
    return np.vdot(psi, psi).real


def explicit(M, a, flips, reads):
    """Physical r-bit tag on the code, one distinct flag queried at each reading."""
    u, freq = device(M, a)
    m, size = len(u), 2**len(reads)
    diff = np.eye(m)[0]-u
    R = np.eye(m)-2*np.outer(diff, diff)/(diff@diff)
    W = np.zeros((m*size,m))
    W[0] = R[0]
    W[2*size-1::size] = R[1:]
    check(np.linalg.norm(W.T@W-np.eye(m)) < 1e-12)
    outside = a*(np.eye(m*size)-W@W.T)
    lab = [outside+W @ h @ W.T for h in (a*(np.eye(m)-np.outer(u,u)), np.diag(freq))]
    psi, bit, sign, prev = W@u, 0, 0, 0.
    for t, read in sorted([(v, False) for v in flips]+[(v, True) for v in reads]):
        psi = expm(-1j*(t-prev)*lab[sign]) @ psi
        if read:
            psi[(np.arange(len(psi)) >> bit) % 2 == 0] = 0
            bit += 1
        else:
            sign ^= 1
        prev = t
    return np.vdot(psi,psi).real


def lower(M, rate, t):
    """Exactly one jump by the first read, integrated cosine by cosine."""
    u,_ = device(M,1.)
    p = u*u
    c = np.correlate(p,p,mode="full")[len(u)-1:]
    d = pi*np.arange(1,len(u))
    val = t*c[0]+2*np.dot(c[1:],np.sin(t*d)/d)
    full = (2*M*M+1)/(3*M**3)
    check(abs(full-c[0]) < 1e-13)
    check(-1e-13 <= full-val <= 1/(3*M**4*t**3)+1e-13)
    return rate*np.exp(-rate*t)*val


def machine(M,a,rate):
    """Exact master equation for the two unnormalized pointer densities.
    Householder followed by Hessenberg changes the ready state to e_0
    and makes the minus block tridiagonal, preserving sparse propagation.
    """
    u, freq = device(M,a)
    m = len(u)
    diff = np.eye(m)[0]-u
    R = np.eye(m)-2*np.outer(diff,diff)/(diff@diff)
    A,V = hessenberg((R*freq)@R.T,calc_q=True)
    H = diags([np.diag(A,k) for k in (-1,0,1)],[-1,0,1])
    check(np.linalg.norm((R@V)[:,0]-u)<2e-12)
    check(np.linalg.norm((R@V)@H@((R@V).T)-np.diag(freq))<1e-9)
    I=eye(m)
    def comm(h):
        return -1j*(kron(h,I)-kron(I,h.T))
    G = kron(diags([1.,0.]),comm(diags([0.]+[a]*(m-1))))
    G += kron(diags([0.,1.]),comm(H))
    G += kron(np.array([[-rate,rate],[rate,-rate]]),eye(m*m))
    start = np.zeros(2*m*m,dtype=complex)
    start[0]=1.
    return G.tocsr(), start


def trace(x,m):
    return np.trace(x.reshape(2,m,m),axis1=1,axis2=2).real.sum()


def read(x,m):
    # Unnormalized successful branch of a projective flag reading.
    z=x.reshape(2,m,m).copy()
    z[:,0,:]=0.
    z[:,:,0]=0.
    return z.ravel()


def average(M,a,rate,read_counts):
    m=2*M-1
    G, start = machine(M,a,rate)
    x = expm_multiply(G*T,start)
    check(abs(trace(x,m)-1) < 3e-10)
    first = read(x,m)
    active = -np.expm1(-rate*T)
    lo=lower(M,rate,T)
    out=[]
    for r in read_counts:
        y = first
        if r>1:
            step = G*((1-T)/(r-1))
            for unused in range(r-1):
                y = read(expm_multiply(step,y),m)
        miss = active-trace(y,m)
        check(lo-1e-9 <= miss <= min(active,2*C*rate/M)+1e-9)
        check(np.linalg.eigvalsh(y.reshape(2,m,m)).min() > -1e-9)
        out.append(miss)
    return lo, np.array(out)


def closed(M,a,d,K,rng):
    """Largest first-read probability over hidden states. No dephasing kicks."""
    u,freq=device(M,a)
    m=len(u)
    ready=np.outer(u,u)
    B=block_diag(a*(np.eye(m)-ready), np.diag(freq))
    raw=rng.normal(size=(2*d,2*d))+1j*rng.normal(size=(2*d,2*d))
    vals,V=eigh(raw+raw.T.conj())
    H=(V*(K*(2*(vals-vals[0])/(vals[-1]-vals[0])-1)))@V.T.conj()
    # Tensor order is port, private register, pointer.
    lab=np.stack([np.kron(np.eye(d),B[k*m:(k+1)*m,k*m:(k+1)*m]) for k in range(2)])
    eig,W=eigh(block_diag(*lab)+np.kron(H,np.eye(m)))
    launch=np.vstack([np.kron(np.eye(d),u[:,None]),np.zeros((d*m,d))])
    Q=np.kron(np.eye(2*d),np.eye(m)-ready)
    for t in (0.013,T,0.953,1.):
        x=W@(np.exp(-1j*t*eig)[:,None]*(W.T.conj()@launch))
        check(np.linalg.norm(Q@x,2)**2 <= min(1.,(2*K/a)**2)+2e-11)


def main():
    np.random.seed(451)  # Fix randomized norm-estimation choices in sparse propagation.
    rng=np.random.default_rng(451)
    print("Triangular spectra, m=2M-1, spacing pi. Unit duration.")
    print("Fixed-path selective readings, deadline T=0.7.")
    tries=informative=0
    for M in (3,17,64,256):
        for flips in ([.01],[.1,.6],[.1,.101,.23,.78,.9],[.15,.57,.79,.81,.91,.99]):
            x=min(T,flips[1] if len(flips)>1 else T)-flips[0]
            for r in (1,5,65,1025):
                reads=np.linspace(T,1,r)
                miss=1-path(M,2*M,flips,reads)
                bound=(C/(M*x))**2
                check(-2e-11<=miss<=min(1.,bound)+2e-11)
                tries+=1
                informative+=int(bound<1)
    print(tries,"paths and schedules,",informative,"nontrivial upper bounds passed.")
    for flips in ([],[.33],[.25,.27],[.15,.60,.77,.85]):
        reads=[T,.82,1.]
        check(abs(path(3,6,flips,reads)-explicit(3,6,flips,reads))<1e-12)
    print("Four explicit three-register tag trajectories agree with the compressed code.")
    for M in (3,8,12):
        for d in (1,3):
            for k in (.02,.2,.45):
                closed(M,2*M,d,2*M*k,rng)
    print("72 closed first-read bounds over private starts passed.")
    print("Poisson rate 1. Probability of at least one jump by T and a missed read.")
    print("The first read is at T. Later readings are equally spaced through time 1.")
    print(" M   one-jump floor    1 read     9 reads    65 reads   M x miss(65)")
    for M in (3,6,12,24,48):
        lo,vals=average(M,2*M,1.,(1,9,65))
        print(f"{M:3d}   {lo:.8f}     "+"  ".join(f"{v:.8f}" for v in vals)+f"   {M*vals[-1]:.6f}")
    lo,vals=average(4,8,3.,(1,1025))
    print(f"M=4, rate 3. One-read miss {vals[0]:.8f}, 1025-read miss {vals[1]:.8f}.")
    print("Early inspections. One jump at time zero, M=8, read uniformly over (0,1].")
    for r in (1,16,256,4096,65536):
        ratio=np.sin(8*pi/(2*r))/(8*np.sin(pi/(2*r)))
        blank=ratio**(4*r)
        print(f"{r:6d} reads   probability of all blank {blank:.8f}")
    print("All checks passed. Synthetic dynamics only.")

if __name__ == "__main__":
    main()
