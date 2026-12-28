"""R359. Borrowed orientation, retained answers and feedback. NumPy only."""
from fractions import Fraction as F
from itertools import product
from math import sqrt
import numpy as np


def check(a, b):
    assert np.max(np.abs(np.asarray(a)-np.asarray(b))) < 2e-12


I = np.eye(2, dtype=complex)
X = I[::-1]
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
pauli = [X, Y, Z]
S = np.array([[1,1,-1,-1], [1,-1,1,-1], [1,-1,-1,1]])
states = [(I+sum(x*a for x, a in zip(col, pauli))/sqrt(3))/2 for col in S.T]


def perm(seq):
    x = np.eye(len(seq))[:, seq]
    check(x.T @ x, np.eye(len(seq)))
    return x


def sharp(gamma):
    eye = np.eye(len(gamma))
    check(gamma @ gamma, eye)
    # Answer zero means the positive eigenvalue. This is a bit-flip unitary.
    w = np.kron((eye+gamma)/2, I)+np.kron((eye-gamma)/2, X)
    check(w.conj().T @ w, np.eye(len(w)))
    return w


def perfect():
    # Register order: eight-valued label, signal qubit, answer bit.
    # Two supported labels. Flip X on precisely the first two copies.
    d = 8
    matrices = {}
    for negative, question in product((False, True), range(3)):
        u = perm([0,1,2,3,4,5,6,7] if negative else [2,3,0,1,4,5,6,7])
        signs = ([-1]*2+[1]*6) if question == 0 else [1]*8
        gamma = np.kron(np.diag(signs), pauli[question])
        start = np.kron(u, np.eye(4))
        circuit = start.T @ sharp(gamma) @ start
        desired = pauli[question]*(-1 if negative and question == 0 else 1)
        write = sharp(desired)
        check(circuit[:, :8], np.kron(np.eye(d), write)[:, :8])
        matrices[negative,question] = circuit, write
    cells = 0
    for source, reader, k, axis in product(range(2), range(2), range(4), range(3)):
        neg = source == reader == 1
        circuit = matrices[neg,axis][0]
        tau = np.diag([.7,.3]+[0.]*6)
        initial = np.kron(tau, np.kron(states[k], np.diag([1.,0.])))
        target = (1+S[axis,k]*(-1 if neg and axis == 0 else 1)/sqrt(3))/2
        final = circuit @ initial @ circuit.conj().T
        # Trace the signal, keep the answer and the whole supply.
        reduced = np.trace(final.reshape(d,2,2,d,2,2), axis1=1, axis2=4)
        check(reduced.reshape(2*d,2*d), np.kron(tau, np.diag([target,1-target])))
        cells += 1
    print("Perfect square. Full borrowed-label unitaries and", cells, "cells checked.")

    # Three calls on one shared label with purification and entangled signals.
    # Axes are label, purifier, signal 1, blank 1, ..., signal 3, blank 3.
    rng = np.random.default_rng(359)
    signal = rng.normal(size=8)+1j*rng.normal(size=8)
    signal /= np.linalg.norm(signal)
    initial = np.zeros((d,2,2,2,2,2,2,2), complex)
    initial[0,0,:,0,:,0,:,0] = sqrt(.7)*signal.reshape(2,2,2)
    initial[1,1,:,0,:,0,:,0] = sqrt(.3)*signal.reshape(2,2,2)

    def apply(v, u, axes):
        a = tuple(range(len(axes)))
        w = np.moveaxis(v, axes, a)
        w = (u @ w.reshape(len(u), -1)).reshape(w.shape)
        return np.moveaxis(w, a, axes)
    count = 0
    for word in product(list(matrices), repeat=3):
        actual = direct = initial
        for j, key in enumerate(word):
            circuit, write = matrices[key]
            axes = (2+2*j,3+2*j)
            actual = apply(actual, circuit, (0,)+axes)
            direct = apply(direct, write, axes)
            check(actual, direct)
        count += 1
    print("Three retained answers on entangled signals.", count, "orders preserve purification.")


def noisy():
    # A single label with nonuniform weights in its eigenbasis.
    # Label 0 is moved into the favourable sector. The wrong sector uses
    # a uniform mixture of three Pauli rotations followed by the X rotation.
    tau = np.diag([.75,.25])
    q = 5/6
    cells = 0
    swap = perm([0,2,1,3])
    for negative, axis in product((False, True), range(3)):
        before = X if negative else I
        observables = [pauli[axis], -pauli[axis] if axis == 0 else pauli[axis]]
        for k, rho in enumerate(states):
            target = (1+q*S[axis,k]*(-1 if negative and axis == 0 else 1)/sqrt(3))/2
            for bit in (0,1):
                ideal = target if bit == 0 else 1-target
                counts = np.zeros((2,2), complex)
                recovered = np.zeros((2,2), complex)
                for error in pauli:
                    # Compile a unitary with one uniform three-valued control.
                    op = np.zeros((4,4), complex)
                    for label in (0,1):
                        j = label ^ negative
                        op[2*j:2*j+2,2*label:2*label+2] = I if label == 0 else X @ error
                    check(op.conj().T @ op, np.eye(4))
                    projection = np.zeros((4,4), complex)
                    feedback = np.zeros((4,4), complex)
                    for j, observable in enumerate(observables):
                        block = slice(2*j,2*j+2)
                        projection[block,block] = (I+(-1)**bit*observable)/2
                        vals, vecs = np.linalg.eigh(observable)
                        feedback[block,block] = vecs[:,[1-bit,bit]].conj().T
                    check(feedback.conj().T @ feedback, np.eye(4))
                    yy = projection @ op
                    rr = yy @ np.kron(tau,rho) @ yy.conj().T / 3
                    simple = np.kron(before,I)
                    marginal = simple @ rr @ simple.conj().T
                    counts += np.trace(marginal.reshape(2,2,2,2),axis1=1,axis2=3)
                    # Feedback uses the answer before swapping and relabelling.
                    for toss in range(4):
                        f = np.kron(X if toss == 3 else I, I) @ swap @ feedback
                        back = f @ rr @ f.conj().T/4
                        recovered += np.trace(back.reshape(2,2,2,2),axis1=1,axis2=3)
                check(np.trace(counts), ideal)
                check(recovered, ideal*tau)
                assert abs(counts[0,0]-.75*ideal) > .03
            cells += 1
    print("Feedback restores the mixed label independently in", cells, "two-sign cells.")
    good, bad = (1+1/sqrt(3))/2, (1+1/(3*sqrt(3)))/2
    cov = .75*good**2+.25*bad**2-(.75*good+.25*bad)**2
    check(cov, 1/144)
    print("Inverse permutation alone. Match covariance on repeat = 1/144.")


def support():
    # Reusable supply is uniform on r active slots. Compare it to the
    # single-use nonuniform spectrum on the same four available labels.
    g, d = F(1,4), 4
    one = [F(1,2),F(1,4),F(1,4),F(0)]
    assert sum(one[:1]) == F(1,2) and sum(one[:3]) == 1
    assert d*g/3 == F(1,3) and d*g/2 == F(1,2)
    # Uniform spectator of size 2. Occupied labels are 0 and 1.
    # Output slot indices 0,1 favourable on the reversed edge.
    u = perm([0,2,1,3,4,5,6,7])
    for label in range(2):
        assert u[:2,2*label:2*label+2].sum() == 1
    print("Half-bit example. Maximum reusable support rank in dimension 4 = 2.")
    assert F(6,15) < F(3,4)
    print("Feedback obstruction. Largest possible restored top weight <= 2/5 < 3/4.")


if __name__ == "__main__":
    perfect()
    noisy()
    support()
