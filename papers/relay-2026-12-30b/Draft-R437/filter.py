"""R437 coherent quiet-sector filter. Python 3.11.9 and NumPy.
Small synthetic matrices, with the positive defect spectrum supplied to
the filter designer. Eigenvectors enter validation only. No gate is built
from a hidden eigenvector or the desired projector.
"""
import os
from math import pi, sin, cos, asin, sqrt, floor
from itertools import product

for env in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[env] = "1"
import numpy as np


H2 = np.array([[1.,1.],[1.,-1.]])/sqrt(2)


def dag(X):
    return X.conj().T


def check(x,y):
    np.testing.assert_allclose(x,y,atol=2e-10,rtol=2e-10)


def direct_sum(*matrices):
    dim = sum(len(a) for a in matrices)
    U = np.zeros((dim,dim),complex)
    lo = 0
    for M in matrices:
        U[lo:lo+len(M),lo:lo+len(M)] = M
        lo += len(M)
    return U


def fourier(n):
    j = np.arange(n)
    return np.exp((2j*pi/n)*np.outer(j,j))/sqrt(n)


def comparison(A,B,controls,b):
    """Coherent uniform selector, controlled g, interferometer with A,B.
    Ancilla order within each fresh visit is selector, response.
    """
    n, c = len(A), len(controls)
    E = np.eye(n)
    check(controls[0],E)
    for M in (A,B,*controls):
        check(dag(M)@M,E)
    beam = np.kron(H2,E)
    interferometer = beam@direct_sum(A,B)@beam
    step = direct_sum(*(interferometer@np.kron(np.eye(2),g) for g in controls))
    step = step@np.kron(fourier(c),np.eye(2*n))
    a = 2*c
    V, old = E, 1
    quiet = E
    kraus = [(A+B)@g/2 for g in controls]
    for _ in range(b):
        # Prepend an untouched ancilla, then act on it and on the same data.
        apply = np.einsum("iajb,kl->ikajlb",step.reshape(a,n,a,n),np.eye(old))
        V = apply.reshape(a*old*n,a*old*n)@np.kron(np.eye(a),V)
        old *= a
        quiet = sum(dag(M)@quiet@M for M in kraus)/c
    check(dag(V)@V,np.eye(len(V)))
    red = [any(j%2 for j in record) for record in product(range(a),repeat=b)]
    Ered = np.kron(np.diag(red),E)
    clean = np.eye(len(V),n)
    P0 = clean@dag(clean)
    defect = dag(V)@Ered@V
    D = dag(clean)@defect@clean
    check(D,E-quiet)
    W = (2*P0-np.eye(len(V)))@(np.eye(len(V))-2*defect)
    check(dag(W)@W,np.eye(len(V)))
    check(dag(clean)@W@clean,E-2*D)
    return W,clean,D


def weights(values):
    """Convolve independent power choices and combine identical exponents."""
    law = {0:1.}
    degree = 0
    for v in values:
        assert 0 < v <= 1
        theta = 2*asin(sqrt(v))
        ratio = pi/theta
        if abs(ratio-round(ratio)) < 1e-9:
            k = round(ratio)
            part = {0:.5,k:.5}
        else:
            j = floor(ratio)
            k = j+1
            part = {0:sin(theta),j:-sin(k*theta),k:sin(j*theta)}
            denom = sum(part.values())
            part = {r:p/denom for r,p in part.items()}
        assert min(part.values()) > 0
        check(sum(p*np.exp(1j*r*theta) for r,p in part.items()),0.)
        combined = {}
        for i,p in law.items():
            for j,q in part.items():
                combined[i+j] = combined.get(i+j,0.)+p*q
        law = combined
        degree += k
    check(sum(law.values()),1.)
    assert max(law) == degree
    return dict(sorted(law.items()))


def filter_unitary(W,law):
    """Prepare the power selector, control W by its label, undo preparation.
    Matrix powering speeds the simulation only. Each branch needs j uses
    of W in a repeated-query implementation. There is no free power oracle.
    """
    amplitude = np.sqrt(list(law.values()))
    v = np.eye(len(law))[:,0]-amplitude
    R = np.eye(len(law))
    if len(law) > 1:
        R -= 2*np.outer(v,v)/(v@v)
    check(R[:,0],amplitude)
    prep = np.kron(R,np.eye(len(W)))
    bank = direct_sum(*(np.linalg.matrix_power(W,j) for j in law))
    return dag(prep)@bank@prep


def run(name,A,B,controls,b,values,expected,stable=True):
    W,C,D = comparison(A,B,controls,b)
    # Values is supplied independently of any eigenbasis command.
    law = weights(values)
    U = filter_unitary(W,law)
    n = len(A)
    launch = np.eye(len(U),n)
    # A fresh bit records whether the power selector returned to zero.
    # Its two blocks are combined coherently before the inverse circuit.
    out = U@launch
    yes = np.zeros_like(out)
    yes[:len(W)] = out[:len(W)]
    no = out-yes
    final = np.vstack((dag(U)@no,dag(U)@yes))
    check(yes,launch@expected)
    check(final,np.vstack((launch@(np.eye(n)-expected),launch@expected)))
    check(dag(final)@final,np.eye(n))
    # Validate the plane rotations and the spectrum, with no eigenvectors
    # fed back into the circuit above.
    eig,V = np.linalg.eigh(D)
    for val in values:
        assert min(abs(eig-val)) < 1e-10
    for j,ev in enumerate(eig):
        val = min([0.,*values],key=lambda x:abs(ev-x))
        check(val,ev)
        v = C@V[:,j]
        theta = 2*asin(sqrt(val))
        if val == 0 or val == 1:
            check(W@v,(1-2*val)*v)
        else:
            w = (W@v-cos(theta)*v)/sin(theta)
            check(np.linalg.norm(w),1.)
            check(dag(C)@w,np.zeros(n))
            check(W@w,-sin(theta)*v+cos(theta)*w)
    check(V[:,eig<1e-12]@dag(V[:,eig<1e-12]),expected)
    if stable:
        for M in (A,B,*controls):
            check(M@expected,expected@M)
        check((A-B)@expected,np.zeros_like(A))
    else:
        assert np.linalg.norm(A@expected-expected@A) > .1
    print(f"{name:21s} {n:2d} {b:2d}    {len(values):2d}      {round(np.trace(expected).real):2d}"
          f"      {max(law):5d}      {len(law):2d}")
    return law


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    print("Coherent filters. Degree counts forward W uses before reversing.")
    print("case                   N  b   roots   rank     degree    powers")
    E = np.eye(2)
    U = fourier(2)
    run("all agree",U,U,[E,H2],2,[],E)
    run("all opposite",E,-E,[E],1,[1.],0*E)
    # A marked input moves round a three-cycle. At depth two the surviving
    # space is transient. At depth three no surviving vector remains.
    shift = np.roll(np.eye(3),1,axis=0)
    marked = shift@np.diag([-1,1,1])
    run("transient kernel",shift,marked,[np.eye(3)],2,[1.],np.diag([0,1,0]),False)
    run("cycle stabilized",shift,marked,[np.eye(3)],3,[1.],np.zeros((3,3)))

    # A common left factor does not change the one-step effect. Repeated
    # defects, a zero, an endpoint, and nonintegral pi/theta are all present.
    vals = [.25,.5,.71,1.]
    A = direct_sum(np.array([[1j]]),fourier(5))
    angles = [2*asin(sqrt(v)) for v in [0.,.25,.25,.5,.71,1.]]
    B = A@np.diag(np.exp(1j*np.array(angles)))
    assert np.linalg.norm(A@B-B@A) > .1
    run("mixed angles",A,B,[np.eye(6)],1,vals,np.diag([1,0,0,0,0,0]))

    # A,B agree on the first state. On the other two, A=I, B=Z.
    # Controls choose I or a complex quarter turn. After one success
    # the bright block lives in its first coordinate, with next pass 3/4.
    A = np.eye(3)
    B = np.diag([1,1,-1])
    g = direct_sum(np.array([[1j]]),np.array([[1,1j],[1j,1]])/sqrt(2))
    # The one-step success effect is half the sum of two rank-one
    # projections with overlap 1/sqrt(2), scaled by 3/4 for two visits.
    vals = [1-.75*(1+sign/sqrt(2))/2 for sign in (1,-1)]
    run("coherent controls",A,B,[A,g],2,vals,np.diag([1,0,0]))

    theta = pi/4096
    B = np.diag([1.,np.exp(1j*theta)])
    law = run("small angle",E,B,[E],1,[sin(theta/2)**2],np.diag([1,0]))
    assert law == {0:.5,4096:.5}
    # Keep the original power law while the physical phase is 1% too large.
    W,C,_ = comparison(E,np.diag([1.,np.exp(1.01j*theta)]),[E],1)
    old = filter_unitary(W,law)
    launched = np.zeros(len(old))
    launched[1] = 1
    wrong = np.linalg.norm((old@launched)[:len(W)])**2
    check(wrong,sin(.01*pi/2)**2)
    print(f"Small-angle false quiet with 1% phase drift {wrong:.10f}")
    print("All direct dilation, rotation, clean projection and coherent reversal checks passed.")


if __name__ == "__main__":
    main()
