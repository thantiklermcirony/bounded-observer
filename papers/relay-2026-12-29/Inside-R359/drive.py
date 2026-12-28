"""R359 synthetic checks. Finite shells, controlled questions and a cyclic clock."""
from fractions import Fraction as F
from itertools import product
from math import sqrt, pi, sin
import numpy as np


def check(a, b):
    assert np.max(np.abs(np.asarray(a)-np.asarray(b))) < 2e-11


def spectrum(k):
    h = k/(2*(k-9))
    return [h if i == j == 0 else ((F(3,4)-h)/3 if min(i,j) == 0 else (h-F(1,2))/9)
            for i,j in product(range(4), repeat=2)]


def generate(k):
    # One seed of size 9. For each pair of labels there are 16 extra uniform
    # signal/record states at launch. Final signals and records must all be zero.
    p = spectrum(F(k))
    assert sum(p) == 1 and max(p)/min(p) == k
    counts = [int(144*u) for u in p]
    assert [F(n,144) for n in counts] == p
    m = 16*max(p)
    assert m == F(8*k,k-9) and m == int(m)
    for b in [1,2,4,16,64]:
        target = int(16*m)**b
        steps = (target-1).bit_length()
        assert 2**(steps-1) < target <= 2**steps
        if b == 1:
            assert steps == 8
    # Hot source and cold receiving groups lie in distinct sectors with equal
    # total bare energy. Pair each hot direction with its indicated cold image.
    hot = 256*9
    for capacity in (int(16*m), 256):
        group = 9*capacity
        swap = np.arange(hot+16*group)
        target = []
        for j, n in enumerate(counts):
            assert 16*n <= group
            target.extend(range(hot+j*group,hot+j*group+16*n))
        swap[:hot] = target
        swap[target] = np.arange(hot)
        assert np.array_equal(swap[swap],np.arange(len(swap)))
        freq = np.bincount((swap[:hot]-hot)//group,minlength=16)
        assert [F(int(x),hot) for x in freq] == p
    print(f"K={k}. Shell multiplicity {int(16*m)}. {hot} hot directions mapped exactly.")
    return np.array(p,float).reshape(4,4)


def projector(weights):
    # Diagonal of a projection by plane rotations. Integral entries are frozen.
    p = np.array(weights, float)
    moves = []
    while True:
        live = np.flatnonzero((p>1e-12) & (p<1-1e-12))
        if len(live) < 2:
            break
        i,j = live[:2]
        total = p[i]+p[j]
        high,low = min(1.,total), max(0.,total-1)
        c2 = (p[i]-low)/(high-low)
        moves.append((i,j,sqrt(c2),sqrt(1-c2)))
        p[i],p[j] = high,low
    check(p,np.rint(p))
    a = np.eye(len(p))[:,p>.5]
    for i,j,c,s in reversed(moves):
        a[[i,j]] = np.array([[c,-s],[s,c]]) @ a[[i,j]]
    check(a.T @ a,np.eye(a.shape[1]))
    check(np.sum(a*a,axis=1),weights)
    return a


def interpolation():
    # Smaller label-only resource test with nonrational endpoints.
    for k in [33+sqrt(2),45+sqrt(3),81-sqrt(5)]:
        p = np.array(spectrum(k),float)
        m = int(np.ceil(16*p.max()))
        iso = projector(np.repeat(16*p/m,m))
        assert iso.shape == (16*m,16)
        rho = (iso @ iso.T/16).reshape(16,m,16,m).trace(axis1=1,axis2=3)
        channels = []
        for ctrl in range(16):
            signs = np.array([(-1)**((ctrl & j).bit_count()) for j in range(16)])
            channels.append(signs[:,None]*rho*signs[None,:])
        check(np.mean(channels,axis=0),np.diag(p))
    print("Three intermediate ratios. Real rotations and uniform dephasing checked.")


I = np.eye(2,dtype=complex)
X = I[::-1]
P = [X,np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.])]
S = np.array([[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])


def prepare(col):
    x,y,z = col/sqrt(3)
    a = sqrt((1+z)/2)
    b = (x+1j*y)/(2*a)
    mat = np.array([[a,-b.conjugate()],[b,a]])
    check(mat.conj().T @ mat,I)
    return mat[:,0]


def rotation(q,j):
    op = sqrt((1+3*q)/4)*I+1j*sqrt((1-q)/4)*sum(s*u for s,u in zip(S[:,j],P))
    check(op.conj().T @ op,I)
    return op


def response():
    rows,signs = [],[]
    for src,reader,key,axis in product(range(2),range(2),range(4),range(3)):
        v = prepare(S[:,key])
        flip = src == reader == 1
        signs.append((-1 if flip and axis == 0 else 1)*S[axis,key])
        probs = []
        for label in range(4):
            copy = label ^ (not flip) if label < 2 else label
            mirror = copy == 0
            gamma = P[axis]*(-1 if mirror and axis == 0 else 1)
            gate = np.kron((I+gamma)/2,I)+np.kron((I-gamma)/2,X)
            check(gate.conj().T @ gate,np.eye(4))
            pr = 0
            for j in range(4):
                if label == 0:
                    op = I
                elif mirror == flip:
                    op = rotation(1/3,j)
                else:
                    op = X @ rotation(-1/3,j)
                result = gate @ np.kron(op @ v,I[0])
                pr += np.vdot(result[::2],result[::2]).real/4
            probs.append(pr)
        rows.append(probs)
    return np.array(rows),np.array(signs)


def answers():
    r,s = response()
    for k in (33,45,81):
        p = generate(k)
        single = r @ p.sum(axis=1)
        check(single,.5+5*s/(12*sqrt(3)))
        both = r @ p @ r.T
        cov = both-np.outer(single,single)
        check(cov,np.outer(s,s)*(81-k)/(432*(k-9)))
        print(f"All {cov.size} pairs. Absolute covariance {abs(cov[0,0]):.10f}.")


def clock():
    pad = 64
    n = 8+2*pad
    positions = np.arange(n)
    f = np.exp(2j*pi*np.outer(positions,positions)/n)/sqrt(n)
    energies = 2*pi*positions/n
    hc = (f*energies) @ f.conj().T
    check(hc,hc.conj().T)
    # Resolve a charged direction and its matching spent direction as a
    # two-dimensional data block. Unfold the shared total energy degeneracy.
    valid = (positions>=1) & (positions<n)
    change = np.zeros((n,2,2),complex)
    change[valid] = X
    change[~valid] = I
    transform = np.einsum('jk,jab->jakb',np.eye(n),change).reshape(2*n,2*n)
    # In this test set clock interval, excitation energy and rung energy to 1.
    hot = np.kron(np.eye(n),np.diag([8.,0.]))
    spent = np.kron(np.eye(n),np.diag([0.,8.]))
    bare = hot+spent+19*np.eye(2*n)
    h = bare+transform @ np.kron(hc,I) @ transform.T.conj()
    check(h @ bare,bare @ h)
    check(h,h.conj().T)
    ev,vec = np.linalg.eigh(h)
    a = vec[0].conj()
    check(np.abs(a)**2 @ ev,27+pi*(n-1)/n)
    check(np.abs(a)**2 @ (ev-(27+pi*(n-1)/n))**2,pi*pi*(1-1/n**2)/3)
    for moment in (0,1,2,3,4,68,132,133,134,135,136):
        state = vec @ (np.exp(-1j*moment*ev)*a)
        j = moment % n
        check(np.abs(state[2*j+int(valid[j])])**2,1)
    bound = 7/(n*sin(pi*(pad+.5)/n))**2
    worst = 0.
    for t in np.linspace(n/2-.5,n/2+.5,121):
        amp = f @ np.exp(-1j*t*energies)/sqrt(n)
        bad = np.sum(abs(amp[(positions<4)|(positions>n-4)])**2)
        worst = max(bad,worst)
    assert worst < bound and 6*bound < 1/216
    print(f"Clock {n} positions. Direct exponentiation in a {2*n}-state conversion block.")
    print(f"Timing error bound {bound:.10f}. Largest of 121 samples {worst:.10f}.")


if __name__ == "__main__":
    answers()
    interpolation()
    clock()
