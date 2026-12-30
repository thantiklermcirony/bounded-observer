"""R440. Synthetic one-period Weyl tests. Python 3.11.9 and NumPy.
Ordinary squared Frobenius norms. No hypothesis U**d=I in the main test.
"""
from itertools import combinations_with_replacement, permutations
from math import pi, sin
import numpy as np


def check(x,y):
    np.testing.assert_allclose(x,y,rtol=2e-11,atol=2e-11)


def target(d,N):
    a = min(N % d,(-N) % d)
    return 4*sin(pi/d)**2*a


def cost(d,Z,U):
    return np.linalg.norm(Z@U-np.exp(2j*pi/d)*U@Z)**2


def extremal(d,N):
    q,k = divmod(N,d)
    labels = list(range(d))*q
    pi_idx = [j-j%d+(j+1)%d for j in range(q*d)]
    if 2*k <= d:
        labels.extend([0]*k)
        pi_idx.extend(range(q*d,N))
    else:
        increments = [1]*(2*k-d)+[2]*(d-k)
        labels.extend(np.cumsum([0]+increments[:-1]))
        pi_idx.extend(q*d+(j+1)%k for j in range(k))
    return np.diag(np.exp(2j*pi*np.array(labels)/d)),np.eye(N)[:,pi_idx]


def exhaustive():
    # Simultaneous basis permutations allow sorted root labels.
    tests = cases = 0
    for d in range(2,9):
        price = abs(np.exp(2j*pi*np.arange(d)/d)-1)**2
        for N in range(1,7):
            best = float("inf")
            labels = np.array(list(combinations_with_replacement(range(d),N)))
            choices = np.array(list(permutations(range(N))))
            for i in range(0,len(labels),64):
                L = labels[i:i+64]
                diff = (L[:,choices]-L[:,None,:]-1) % d
                best = min(best,price[diff].sum(axis=2).min())
            check(best,target(d,N))
            cases += 1
            tests += len(labels)*len(choices)
    print(tests,"multiset and permutation assignments in",cases,"small dimension pairs.")


def residue_paths():
    cases = 0
    for d in range(2,61):
        labels = np.arange(d)
        prices = 4*np.sin(pi*labels/d)**2
        edge = prices[(labels[None,:]-labels[:,None]) % d]
        best = np.full(d,np.inf)
        best[0] = 0
        for N in range(1,101):
            best = (best[:,None]+edge).min(axis=0)
            check(best[(-N)%d],target(d,N))
            cases += 1
    print(cases,"residue minima passed for d=2..60 and N=1..100.")


def random_unitary(rng,N):
    Q,R = np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))
    return Q*(np.diag(R)/abs(np.diag(R)))


def matrices():
    rng = np.random.default_rng(440)
    count = 0
    for d in range(2,13):
        for N in range(1,25):
            E = np.eye(N)
            Z,U = extremal(d,N)
            check(np.linalg.matrix_power(Z,d),E)
            check(U.conj().T@U,E)
            check(cost(d,Z,U),target(d,N))
            second = np.linalg.norm(np.linalg.matrix_power(U,d)-E) < 1e-10
            assert second == (2*(N%d) <= d)
            # Unrestricted comparison using a nearest N-th root phase.
            j = (2*N+d)//(2*d)
            free_Z = np.diag(np.exp(2j*pi*j*np.arange(N)/N))
            free_U = np.roll(E,1,axis=0)
            free = 4*N*sin(pi*min(N%d,(-N)%d)/(d*N))**2
            check(cost(d,free_Z,free_U),free)
            assert free <= target(d,N)+1e-10
            # General unitaries and an independent dense change of basis.
            labels = rng.integers(0,d,N)
            V = random_unitary(rng,N)
            Z = V@np.diag(np.exp(2j*pi*labels/d))@V.conj().T
            check(np.linalg.matrix_power(Z,d),E)
            assert cost(d,Z,random_unitary(rng,N)) >= target(d,N)-1e-10
            count += 1
    print(count,"explicit optimizers, unrestricted witnesses and dense complex samples.")


def example():
    d,N = 3,2
    Z,U = extremal(d,N)
    H = np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    V = H@Z@H.conj().T
    check(np.linalg.matrix_power(V,d),np.eye(N))
    check(cost(d,Z,U),3.)
    check(cost(d,Z,V),15/4)
    free = np.diag([1.,-1.])
    check(cost(d,free,U),2.)
    print("d=3, N=2. Squared minima for neither, first and both periods are 2, 3 and 15/4.")
    print("d=5, N=5q+4. Squared defects for the explicit minimizing pairs")
    print(" N    unrestricted    Z period five")
    for n in (4,9,24,99):
        print(f"{n:2d}      {4*n*sin(pi/(5*n))**2:.8f}       {target(5,n):.8f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    exhaustive()
    residue_paths()
    matrices()
    example()
