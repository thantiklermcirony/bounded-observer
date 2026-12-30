"""R421. Autonomous record window, synthetic checks. Python 3.11 with NumPy and SciPy."""
from math import exp, log, pi, sqrt
import numpy as np
from scipy.linalg import eigh_tridiagonal, expm


X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])


def selector(M, r):
    return [((2*j-1)/M**2, (2/r)*log(M/j)) for j in range(1, M+1)]


def limits(n, M, drive, r):
    # t_* = 1. First permissible inspection time is 3/2.
    clock = 2*sqrt(2/pi)*drive/(r*sqrt(n))
    edge = (exp(-n*pi**2/64)
            + sqrt(2)*pi*(n+1)/16*exp(-(n-1)*pi**2/64))
    return clock + edge, drive/(r*M)


def writer(axis):
    # label order blank, +, -
    plus, minus = (np.eye(2)+axis)/2, (np.eye(2)-axis)/2
    return (np.kron(plus, np.eye(3)[[1,0,2]]) +
            np.kron(minus, np.eye(3)[[2,1,0]]))


def record(n, d, drive, tau, axis, dense=False):
    """Joint label probabilities at 3/2 and 2. One selector branch."""
    N = n+1
    cut = N//2
    links = np.array([pi/4*sqrt(j*(n+1-j)) for j in range(1,N)])
    drift = np.array([[0., drive/2], [drive/2, -d]])*tau
    gate = writer(axis)
    start = np.zeros((N,2,3,1), complex)
    start[0,0,0,0] = 1
    if dense:
        # Independent full Hamiltonian in the laboratory basis.
        matrix = np.zeros((6*N,6*N), complex)
        for j in range(N):
            s = slice(6*j,6*j+6)
            if j<cut:
                matrix[s,s] = np.kron(drift,np.eye(3))
            if j:
                p = slice(6*j-6,6*j)
                matrix[s,p] = links[j-1]*(gate if j==cut else np.eye(6))
                matrix[p,s] = matrix[s,p].conj().T
        assert np.allclose(matrix,matrix.conj().T)

        def advance(v,t):
            return (expm(-1j*t*matrix)@v.reshape(6*N,-1)).reshape(v.shape)
    else:
        # Undo the writing link. In the drift eigenbasis only two real
        # tridiagonal clock Hamiltonians remain. Restore the link at exit.
        levels, basis = np.linalg.eigh(drift)
        systems = [eigh_tridiagonal(np.r_[np.full(cut,e),np.zeros(cut)],links)
                   for e in levels]

        def change(v):
            out = v.copy()
            out[cut:] = (gate@v[cut:].reshape(cut,6,-1)).reshape(v[cut:].shape)
            return out

        def advance(v,t):
            z = np.einsum('ij,njak->niak',basis.T,change(v))
            for i,(w,U) in enumerate(systems):
                a = U.T @ z[:,i].reshape(N,-1)
                z[:,i] = (U @ (np.exp(-1j*t*w[:,None])*a)).reshape(z[:,i].shape)
            return change(np.einsum('ij,njak->niak',basis,z))

    before = advance(start,1.5)
    # Separate columns are the three mutually exclusive first readings.
    branches = before*np.eye(3)[None,None,:,:]
    after = advance(branches,0.5)
    probabilities = np.sum(abs(after)**2,axis=(0,1)).T
    assert abs(probabilities.sum()-1)<2e-10
    return probabilities


def target(d, drive, r):
    den = r*r + drive*drive + d*d
    return np.array([drive*d/den, -drive*r/den, 1-drive**2/den])


def quadrature(d, drive, schedule):
    omega = sqrt(d*d+drive*drive)
    z = sum(w*np.exp(1j*omega*t) for w,t in schedule)
    return np.array([drive*d*(1-z.real)/omega**2, -drive*z.imag/omega,
                     1-drive**2*(1-z.real)/omega**2])


def ideal(mean):
    return np.diag([0., (1+mean)/2, (1-mean)/2])


def main():
    drive, r = 0.5, 1.
    small = []
    for axis in (X,Y,Z):
        for d in (-1.2,0.,2.5):
            args = (5,d,drive,1.4,axis)
            small.append(abs(record(*args)-record(*args,dense=True)).max())
    assert max(small)<1e-11
    print("9 full Hamiltonian comparisons with reduced evolution passed at 1e-11")
    print("drive=0.5 rate=1 midpoint=1 | first label at 1.5, last label at 2")
    print("n M auxiliary_dimension   clock_bound   law_bound   total_bound")
    for n,M in ((127,16),(4095,64),(65535,256)):
        clock, law = limits(n,M,drive,r)
        print(f"{n:5} {M:3} {6*(n+1)*M:12} {clock:13.8f} {law:11.8f} {clock+law:13.8f}")
    n, M = 127,16
    schedule = selector(M,r)
    assert abs(sum(w for w,t in schedule)-1)<1e-15
    assert sum(w*t*t for w,t in schedule)<=2/r**2
    assert 0<=1/r-sum(w*t for w,t in schedule)<=2/(r*M)
    clock, law = limits(n,M,drive,r)
    print("n=127 M=16 | worst over X,Y,Z | TV on two recorded labels")
    print("d         vs exponential    vs finite law   blank or disagree")
    for d in (0.,-1.,3.,1000.):
        q = quadrature(d,drive,schedule)
        p = target(d,drive,r)
        assert abs(q-p).max()/2 < law
        errors = []
        for i,Q in enumerate((X,Y,Z)):
            joint = sum(w*record(n,d,drive,t,Q) for w,t in schedule)
            bad = joint.copy()
            bad[1,1] = bad[2,2] = 0
            errors.append([abs(joint-ideal(p[i])).sum()/2,
                           abs(joint-ideal(q[i])).sum()/2, bad.sum()])
        worst = np.max(errors,axis=0)
        assert worst[0]<=clock+law and worst[1]<=clock and worst[2]<=clock**2
        print(f"{d:7g}   {worst[0]:14.9f}   {worst[1]:14.9f}   {worst[2]:14.9f}")
    print("all numerical checks passed")


if __name__ == "__main__":
    main()
