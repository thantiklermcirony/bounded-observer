"""R90 autonomous readout. Run with Python 3.10+ and NumPy."""
from fractions import Fraction as F
from math import comb, isqrt, sqrt
import numpy as np


h, L, D, R = 16, 17, 24, 19
N = h+L                         # energy sectors 0 through 32
counts = [comb(h,j) for j in range(h+1)]
target = np.array([comb(h,j)*16**(h-j)/17**h for j in range(h+1)])
raw = np.array([comb(h,j)*64**(h-j)/65**h for j in range(h+1)])
phase = (63-16j)/65
denom = 1-F(16,17)**8
readiness = 1-F(7,2*(D+1))


def close(x,y,tol=1.e-10):
    assert np.max(np.abs(x-y)) < tol


def envelope(num):
    scale = 10**16
    k = isqrt(num*scale**2 // 1)
    return F(k,scale),F(k+1,scale)


def overlap_bounds(js):
    # The phase step is exactly (63 - 16i)/65.
    a,b = 1,0
    x,y = 0,0
    for j,c in enumerate(counts):
        if j in js:
            x += c*a*65**(h-j)
            y += c*b*65**(h-j)
        a,b = 63*a+16*b,63*b-16*a
    m = sum(counts[j] for j in js)
    return envelope(F(x*x+y*y,(m*65**h)**2))


def source(x,j,i):
    # Reflect the first coordinate onto sqrt(b_j); then apply the phases.
    v = np.eye(len(x))[:,0] - x
    P = np.eye(len(x))
    if np.linalg.norm(v)>0:
        P -= 2*np.outer(v,v)/(v@v)
    return (phase**(i*np.array(j)))[:,None]*P


def detector(X,Y):
    # Inputs have record blank 0, outputs use only 1,...,18.
    # QR on the two input columns also fixes the basis on the output side.
    rank = min(2,len(X)//R)
    Q,T = np.linalg.qr(X[:,:rank],mode="reduced")
    W = Y[:,:rank]@np.linalg.inv(T)
    check = Q-W
    close(check.conj().T@check,2*np.eye(rank))
    return np.eye(len(X))-check@check.conj().T


def sym_hadamard():
    # Restriction of the 16-fold Hadamard to permutation-symmetric states.
    return np.array([[sqrt(counts[k]/counts[j])*sum(
        (-1)**t*comb(k,t)*comb(h-k,j-t)
        for t in range(max(0,j+k-h),min(j,k)+1))/2**(h/2)
        for j in range(h+1)] for k in range(h+1)])


sectors = []
low = high = F(0)
first_out = np.zeros((2,R))
p0 = np.eye(h+1)[0]
for n in range(N):
    js = [j for j in range(h+1) if 0 <= n-j < L]
    assert all(j+(n-j)==n for j in js)
    m = sum(counts[j] for j in js)
    mass = F(m,L*2**h)
    lo,hi = overlap_bounds(js)
    assert F(88,100)<lo and hi>=lo
    low += mass*(1-hi)/denom
    high += mass*(1-lo)/denom
    amplitudes = np.sqrt([counts[j]/m for j in js])
    prep = [source(amplitudes,js,i) for i in (0,1)]
    for P in prep:
        close(P.conj().T@P,np.eye(len(js)))
    X = np.column_stack([P[:,0] for P in prep])
    close(X[:,0],amplitudes)
    close(X[:,1],amplitudes*phase**np.array(js))
    c = np.vdot(X[:,0],X[:,1])
    assert float(lo)-1e-13 <= abs(c) <= float(hi)+1e-13
    q = 0 if len(js)==1 else (1-abs(c))/float(denom)
    assert 0<=q<=1
    # The second output carries the actual overlap phase, with no selector
    # acting on the detector. The phase has no effect on record statistics.
    Y = np.column_stack([np.sqrt(np.r_[0.,q*law,1-q]) for law in (p0,target)])
    Y = Y.astype(complex)
    Y[:,1] *= c/abs(c)
    close(X.conj().T@X,Y.conj().T@Y)
    blank = np.eye(R)[:,[0]]
    fid = np.eye(len(js))[:,[0]]
    XX,YY = np.kron(X,blank),np.kron(fid,Y)
    U = detector(XX,YY)
    close(U.conj().T@U,np.eye(len(U)))
    close(U@XX,YY)
    first_out += float(mass)*abs(Y.T)**2
    sectors.append((float(mass),q))
    if n==16:
        transform = sym_hadamard()
        close(transform@transform.T,np.eye(h+1))
        close(abs(transform@X)**2,np.column_stack([p0,raw]))
        close(q,(1-(64/65)**8)/float(denom))
        central = q

assert sum(len([j for j in range(h+1) if 0<=n-j<L]) for n in range(N)) == 17*17
weights,rates = np.array(sectors).T
mean = weights@rates
variance = weights@(rates**2)-mean**2
close(weights.sum(),1.)
assert F(24079360,10**8)<low<=high<F(24079362,10**8)
for arm,law in enumerate((p0,target)):
    close(first_out[arm],np.r_[0.,mean*law,1-mean])
print("PASS 33 exact overlap enclosures, both source unitaries and every detector block")
print("PASS exact accepted laws, central-sector symmetric raw layer probabilities")
print(f"Product twirl acceptance {mean:.12f}, one-energy encoding {central:.12f}")
print(f"Shared hidden energy, covariance of two completed acceptance flags {variance:.12f}")
assert variance>0

# The copy is a bijection on the full pair of records. No cloning of
# the pre-readout superposition is assumed.
perm = [(a,(a+b)%R) for a in range(R) for b in range(R)]
assert len(set(perm))==R**2
assert all(perm[R*a]==(a,a) for a in range(R))
print(f"PASS full copy permutation, bare launch dimension {2*17*L*D*R**2:,}")

# Exact propagation reduces to a single 24-site path, independent of arm
# and energy. Check the dressed evolution directly in a small instance too.
path = np.diag(np.ones(D-1),1)+np.diag(np.ones(D-1),-1)
vals,V = np.linalg.eigh(path)
avg = (V**2)@(V[0]**2)
expected = np.full(D,1/(D+1))
expected[[0,-1]] *= 1.5
close(avg,expected)
close(avg[3:].sum(),float(readiness))
gap = np.min(np.diff(vals))
assert gap > .047
# g = 4 sin(3 pi / 50) sin(pi / 50), pi > 3.14159
x = F(314159,5000000)
assert 4*(3*x-(3*x)**3/6)*(x-x**3/6) > F(47,1000)
window_loss = 2*D/(100000*.047)
assert float(low)*(float(readiness)-window_loss)>.204
assert low*readiness>F(207,1000)
print(f"PASS path ready {float(readiness):.9f}, minimum gap/kappa {gap:.9f}")
print(f"Blank counted as failure, twirled yields {mean*float(readiness):.12f} and "
      f"{central*float(readiness):.12f}")
print(f"Finite uniform window 100000/kappa, conservative product yield "
      f"{float(low)*(float(readiness)-window_loss):.9f}")

# Verify the history identity with noncommuting links, including backtracking.
I = np.eye(2,dtype=complex)
links = [np.array([[1,1],[1,-1]])/sqrt(2), np.diag([1.,phase]),
         I[::-1]]+[I]*(D-4)
W = I
tot = np.zeros((2*D,2*D),complex)
gauge = np.zeros_like(tot)
for j in range(D):
    idx = slice(2*j,2*j+2)
    gauge[idx,idx] = W
    if j+1<D:
        nxt = slice(2*j+2,2*j+4)
        tot[nxt,idx], tot[idx,nxt] = links[j],links[j].conj().T
        W = links[j]@W
close(gauge.conj().T@tot@gauge,np.kron(path,I))
print("PASS static-link conjugation including reverse hops (small example)")
