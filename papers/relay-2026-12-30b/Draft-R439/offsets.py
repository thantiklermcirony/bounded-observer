"""R439. Fixed precision cyclic sign tables. Python 3.11.9 and NumPy.
Seeded design examples only. Enumerate every nonempty subset by an integer
Walsh transform. Every ordered Pauli path pair is tested through length 3.
"""
import os
for name in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[name] = "1"
from itertools import product
from math import ceil, log
import numpy as np


I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Z = np.diag([1.,-1.])
PAULI = (I,X,Z,1j*X@Z)
CONTROLS = np.array([np.kron((I+Z)/2,A)+np.kron((I-Z)/2,B)
                     for A,B in product(PAULI,repeat=2)])
PHASE = np.kron(I,Z)
EPS = .25
TOL = 1e-11


def dag(A):
    return A.conj().swapaxes(-1,-2)


def check(a,b):
    np.testing.assert_allclose(a,b,rtol=TOL,atol=TOL)


def walsh(counts):
    out = counts.copy()
    k = 1
    while k < len(out):
        blocks = out.reshape(-1,2,k)
        x,y = blocks[:,0].copy(),blocks[:,1].copy()
        blocks[:,0],blocks[:,1] = x+y,x-y
        k *= 2
    return out


def design(n):
    K = ceil(8*EPS**(-2)*((n+1)*log(2)+1))
    M = K+n-1
    rng = np.random.default_rng(43900+n)
    bits = rng.integers(2,size=M,dtype=np.int64)
    # Bit j of each mask is one if the j-th encountered sign is negative.
    masks = sum(np.roll(bits,-j) << j for j in range(n))
    counts = np.bincount(masks,minlength=2**n).astype(np.int64)
    linear = np.bincount(masks[:K],minlength=2**n).astype(np.int64)
    a,b = walsh(linear),walsh(counts)
    assert a[0] == K and b[0] == M
    assert 8*max(abs(a[1:])) <= K and 4*max(abs(b[1:])) <= M
    assert 8*(n-1) <= M
    check(walsh(b),counts*(2**n))
    if n <= 3:
        # Direct products independently verify the mask ordering and wrap.
        for support in range(1,2**n):
            terms = np.prod([np.roll(1-2*bits,-j) for j in range(n)
                             if (support >> j)&1],axis=0)
            assert terms.sum() == b[support] and terms[:K].sum() == a[support]
    # Outside the two-path family a fresh Bell pair stored each step
    # distinguishes complete history distributions in total variation.
    tv = abs(counts/M-1/(2**n)).sum()/2
    print(f"{n:2d}  {K:5d} {M:5d}    {2**n-1:7d}    {max(abs(a[1:]))/K:.6f}   "
          f"{max(abs(b[1:]))/M:.6f}    {tv:.6f}")
    return 1-2*bits,masks,b/M


def check_paths(length,signs,masks,averages,states):
    # All ordered Pauli pairs, one member per path at every step.
    scripts = np.array(list(product(range(16),repeat=length)))
    B,M = len(scripts),len(signs)
    words = np.arange(2**length)
    weights = np.bincount(masks % len(words),minlength=len(words))/M
    evol = np.broadcast_to(np.eye(4),(len(words),B,4,4)).copy()
    subset = np.zeros((B,4),dtype=np.int64)
    for j,indices in enumerate(scripts.T):
        evol = CONTROLS[indices]@evol
        port = np.argmax(abs(evol[0]),axis=1) % 2
        subset |= port << j
        evol[((words >> j)&1)==1] = PHASE@evol[((words >> j)&1)==1]
    # Each computational input column follows one definite bit history.
    # Compare the exact scalar multiplying every matrix unit in that basis.
    relative = dag(evol[0])@evol
    phases = np.diagonal(relative,axis1=-2,axis2=-1)
    check(relative,phases[:,:,:,None]*np.eye(4))
    diffs = subset[:,:,None]^subset[:,None,:]
    channel = (weights[:,None,None,None]*
               (phases[:,:,:,None]*phases[:,:,None,:].conj())).sum(axis=0)
    check(channel,averages[diffs])
    error = channel-(diffs==0)
    assert np.max(abs(error)) <= EPS
    biggest = 0.
    for rho in states:
        actual = ((evol@rho@dag(evol))*weights[:,None,None,None]).sum(axis=0)
        ideal = np.broadcast_to(rho,(B,4,4))
        for indices in scripts.T:
            control = CONTROLS[indices]
            ideal = control@ideal@dag(control)
            ideal = (ideal+PHASE@ideal@PHASE)/2
        delta = actual-ideal
        check(delta,evol[0]@(rho*error)@dag(evol[0]))
        trace_dist = abs(np.linalg.eigvalsh(delta)).sum(axis=-1)/2
        assert max(trace_dist) <= max(abs(averages[1:]))+TOL
        biggest = max(biggest,max(trace_dist))
    return B,biggest


def pure_run(n,signs,masks,averages,initial):
    # Shape examiner clock, path and port, private offset. The pure private
    # launch is uniform. One fixed clock-controlled pulse and one fixed
    # sign/shift step repeat. The private state is traced only for checks.
    ids = (6,11,13)[:n]
    clock = np.zeros((4*n,4*n),complex)
    for j,i in enumerate(ids):
        k = (j+1)%n
        clock[4*k:4*k+4,4*j:4*j+4] = CONTROLS[i]
    check(dag(clock)@clock,np.eye(4*n))
    psi = np.zeros((4*n,len(signs)),complex)
    psi[:4] = initial[:,None]/np.sqrt(len(signs))
    for j in range(1,n+1):
        psi = clock@psi
        psi[1::2] *= signs
        psi = np.roll(psi,1,axis=1)
        expected = np.zeros((4,4),complex)
        counts = np.bincount(masks % 2**j,minlength=2**j)
        for w,count in enumerate(counts):
            vector = initial
            for pos,i in enumerate(ids[:j]):
                vector = CONTROLS[i]@vector
                if w >> pos & 1:
                    vector = PHASE@vector
            expected += count*np.outer(vector,vector.conj())/len(signs)
        c = np.eye(n)[j%n]
        check(psi@dag(psi),np.kron(np.outer(c,c),expected))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    raw = np.array([1,2j,-1+1j,3],complex)
    raw /= np.linalg.norm(raw)
    bell = np.array([1,0,0,1j])/np.sqrt(2)
    states = [np.outer(v,v.conj()) for v in (raw,bell)]
    states.append(.4*states[0]+.6*np.eye(4)/4)
    print("Seeded tables, epsilon 1/4. Maximum absolute subset means and full-word TV.")
    print(" n      K     M    subsets    no wrap    cyclic    Bell storage")
    results = []
    for n in (1,2,3,8,12,17):
        data = design(n)
        if n <= 3:
            checks = [check_paths(j,*data,states) for j in range(1,n+1)]
            results.append((n,sum(t[0] for t in checks),max(t[1] for t in checks)))
            pure_run(n,*data,raw)
    for n,count,maximum in results:
        print(f"n={n}  {count:4d} distinct prefix settings, largest sampled trace distance {maximum:.7f}")
    print("All entry multipliers, three input states and pure joint circuit checks passed.")
    print("Bell storage TV uses fresh pairs and a larger examiner outside the two-path family.")


if __name__ == "__main__":
    main()
