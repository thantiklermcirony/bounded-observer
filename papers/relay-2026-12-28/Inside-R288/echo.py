"""R288. A one-qubit echo using a dark carrier direction.

Promise
-------
The interface is the sine reflection U or U D, fixed for the run.
D multiplies the incoming k by exp(i theta), fixing h,u,d. The alternatives
and theta are known. Use S>=1 and 0<|theta|<=pi. All processing accesses
the carrier coherently before and after each use. The memory between
uses is one control qubit in degenerate charge levels. Every released
carrier can be discarded immediately. No feedback, store preparation,
absolute charge phase or retained reference sequence is required.

Dark symmetry
-------------
Write t=(2+2 cos(pi/(S+2)))^-1/2, m=1-t, l=sqrt(t^2+m^2). In the
one-pair input plane define

    |dark>   = (t |h> + m |k>)/l
    |bright> = (m |h> - t |k>)/l.

The columns defining U=I-(E-C)(E-C)^*/m have one-pair part
m|h>-t|k>. Consequently U fixes the whole dark subspace pointwise,
on every store state, and commutes with

    W = I + (exp(i alpha)-1) |dark><dark|.

W fixes u,d. Its action is a relative phase in a degenerate sector.
Choose a normalized carrier psi in the h,k plane with

    D^* W D W^* psi = exp(i phi) psi.

Start the control in (|0>+|1>)/sqrt(2). At every contact prepare the
same psi, apply W^* conditional on 1, call the unknown device, and apply
W conditional on 1. Under U both branches give U psi. Under U D the
second branch gives exp(i phi) times U D psi. These are operator
identities on the store, so tracing the outgoing carrier does no harm.
The control factors out from everything else after each use, even for
arbitrary initial store states entangled with an inaccessible reference.
The discarded material may still distinguish the alternatives.

Exact tuning
------------
On the h,k plane the commutator has determinant one and half-trace

    cos phi = 1 - 2 rho^2 sin^2(theta/2) sin^2(alpha/2),
    rho = 2 t m / (t^2+m^2).

Indeed W D W^* rotates D's phase projector, and the transition
amplitude |<h|W|k>| is rho |sin(alpha/2)|. Expanding the two rank-one
phase factors gives the trace. Use the positive eigenangle. After n
queries the pure control states have overlap magnitude |cos(n phi/2)|.
Their trace distance is |sin(n phi/2)|. The positive spectral subspace
of their difference is a binary qubit measurement with equal-prior
success (1+distance)/2.

Let phi_max=2 asin(rho |sin(theta/2)|). The first perfectly separating
query number in this echo family is ceil(pi/phi_max). For a given n set
phi=min(phi_max, pi/n). Take alpha=pi when using phi_max and otherwise
set sin(alpha/2)=sin(pi/(2n))/(rho |sin(theta/2)|). Use this SAME
setting and eigenvector every time. The tuned distance is

    sin(min(n phi_max, pi)/2).

Even interleaved known qubit controls cannot exceed this in the echo
family. The angular distance arccos |<x|y>| between two pure states
is invariant under common unitaries, and a qubit eigenphase split phi
changes this distance by at most |phi|/2 by the triangle inequality.
This gives the claimed first threshold. One logical dimension carries
no relative phase. This is not a memory lower bound on general testers.

Scope of the rate
-----------------
The same single-use maximum holds for any clean two-branch echo using
pure h,k inputs psi_0, psi_1 and carrier-only charge-preserving output
unitaries. Here clean means that in each hypothesis the two full
output maps, including the store, agree up to a scalar phase for every
store input. Write Q for the relative post-unitary so that

    Q U D_j psi_1 = exp(i omega_j) U D_j psi_0,     D_j=I,D.

The one-pair compression F of U is identity on dark and t(1-2t)/m on
bright, tensored with the identity on the store. It is invertible for
finite S. The outgoing u block is a nonzero store map times <bright|.
Let q be Q's phase on u. Comparing u components and then taking the
bright component of the one-pair equation gives

    <bright| Q F D_j psi_1 = q <bright| F D_j psi_1.

If the two D_j psi_1 span the plane, the one-pair Q is therefore q W
for some alpha. It commutes with F, so cancelling F forces exactly the
commutator eigenproblem above with phi=omega_1-omega_0. Otherwise both
inputs are phase eigenvectors. The u output norms for h and k differ
since m!=t, so the two inputs have the same eigenvalue and give zero
phase gain. This argument does not address larger codes or echoes that
retain an output register.

At S=4, theta=1/100, t=sqrt(2-sqrt(3)) and rho>0.9975. Thus

    rho (0.005 - 0.005^3/6) > pi/630,    314/100 < pi.

These inequalities certify the first echo threshold 315 exactly.
The numerical replay below separately constructs the full reflection,
checks both branch maps and iterates the reduced control-store cross
block, discarding the carrier each time. The controls need calibrated
relative phases and a stable two-hypothesis promise. For a per-contact
operator-norm mismatch at most delta in the full controlled unitary,
the error of any terminal outcome probability is at most n delta by
telescoping on a purification. The exact threshold is not a laboratory
error guarantee.
"""

from fractions import Fraction as F
from math import asin, ceil, cos, pi, sin, sqrt

import numpy as np


def close(x, y, tol=2e-11):
    np.testing.assert_allclose(x, y, atol=tol, rtol=0)


def device(s):
    # Tensor order carrier then store. Construct U from emission columns.
    n = s+1
    v = np.sin(np.arange(1, n+1)*pi/(s+2))
    t = 1/sqrt(2+2*cos(pi/(s+2)))
    e = np.zeros((4*n, n))
    e[:n] = np.eye(n)
    c = np.zeros_like(e)
    for i in range(n):
        for x, step in enumerate((0, 0, 1, -1)):
            j = i+step
            if 0 <= j < n:
                c[x*n+j, i] = t*sqrt(v[j]/v[i])
    u = np.eye(4*n)-(e-c) @ (e-c).T/(1-t)
    close(u.T @ u, np.eye(4*n))
    close(u @ e, c)
    return t, u


def setting(t, theta, queries):
    m = 1-t
    rho = 2*t*m/(m*m+t*t)
    scale = rho*abs(sin(theta/2))
    phi_max = 2*asin(scale)
    threshold = ceil(pi/phi_max)
    phi = min(phi_max, pi/queries)
    alpha = pi if phi == phi_max else 2*asin(sin(phi/2)/scale)
    dark = np.array([t, m, 0, 0])/sqrt(m*m+t*t)
    w = np.eye(4) + (np.exp(1j*alpha)-1)*np.outer(dark, dark)
    d = np.diag([1, np.exp(1j*theta), 1, 1])
    comm = d.conj().T @ w @ d @ w.conj().T
    close(np.trace(comm[:2, :2])/2, cos(phi))
    vals, vecs = np.linalg.eig(comm[:2, :2])
    psi = np.r_[vecs[:, np.argmax(vals.imag)], 0, 0]
    close(comm @ psi, np.exp(1j*phi)*psi)
    return rho, threshold, phi, alpha, w, d, psi


def experiment(s, theta, queries):
    t, u = device(s)
    rho, threshold, phi, alpha, w, d, psi = setting(t, theta, queries)
    n = s+1
    post = np.kron(w, np.eye(n))
    close(post @ u, u @ post)
    states = []
    for phase, gate in ((0., np.eye(4)), (phi, d)):
        left = u @ np.kron((gate @ psi)[:, None], np.eye(n))
        right = post @ u @ np.kron((gate @ w.conj().T @ psi)[:, None], np.eye(n))
        close(right, np.exp(1j*phase)*left)
        # For control block (1,0) the discarded output contraction uses
        # right on the ket side and left on the bra side.
        cross = np.eye(n)/n
        bra = left.reshape(4, n, n).conj().transpose(0, 2, 1)
        ket = right.reshape(4, n, n)
        for _ in range(queries):
            cross = (ket @ cross @ bra).sum(axis=0)
        visibility = np.trace(cross)
        close(visibility, np.exp(1j*queries*phase))
        states.append(np.array([[1, visibility.conjugate()], [visibility, 1]])/2)
    diff = states[1]-states[0]
    vals, vecs = np.linalg.eigh(diff)
    read = np.outer(vecs[:, -1], vecs[:, -1].conj())
    success = (1+np.trace(read @ diff).real)/2
    close(success, (1+sin(queries*phi/2))/2)
    return rho, threshold, alpha, success


def certify():
    # Rational bounds. Machin's identity for pi follows by the tangent
    # addition law. Consecutive alternating truncations bracket arctan.
    def atan(q, count):
        return sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(count))
    lower = 16*atan(5, 8)-4*atan(239, 5)
    upper = 16*atan(5, 9)-4*atan(239, 4)
    t_bound = F(517639, 10**6)
    assert 0 < 2-t_bound**2 and (2-t_bound**2)**2 < 3
    r = (2*t_bound-1)**2
    assert (1-r)/(1+r) > F(9975, 10000)
    x = F(1, 200)
    assert F(9975, 10000)*(x-x**3/6) > upper/630
    assert F(314, 100) < lower


if __name__ == "__main__":
    certify()
    print("theta=0.01. S=4 first perfect echo at 315 by rational inequalities.")
    print(" S      rho         success at 314    first perfect    tuned alpha")
    for size in (1, 2, 3, 4, 5, 8, 16):
        gain, first, _, prob = experiment(size, 0.01, 314)
        _, _, angle, exact = experiment(size, 0.01, first)
        close(exact, 1.)
        print(f"{size:2}  {gain:.9f}    {prob:.10f}     {first:8}       {angle:.8f}")
    for phase_angle in (-pi, -0.43, 0.17, 1.9):
        experiment(4, phase_angle, 7)
    print("All branch identities and discarded-carrier recursions passed.")
