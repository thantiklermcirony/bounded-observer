"""R457 synthetic finite line checks. Python 3.11 and NumPy, no input data.

Use dense propagators and the operator norm. Bond strength J is bounded
per bond at each instant. The on-site terms need no common small scale.
The single-edge bound used below follows by peeling one end at a time.
In the right boundary commutator subtract the evolution with just the
rightmost site removed, keeping the left boundary fixed. This gives
only one new crossing bond at each step. Repeat on the left separately.
Each path costs (2 J t)^(R+1)/(R+1)! before capping the total by 2.
"""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key] = "1"

from math import factorial, pi
import numpy as np

X = np.array([[0.,1.],[1.,0.]])
Z = np.diag([1.,-1.])
XX = np.kron(X,X)
ZX = np.kron(Z,X)
XZ = np.kron(X,Z)
tol = 2e-11


def opnorm(A):
    assert np.max(abs(A-A.conj().T)) < tol
    return max(abs(np.linalg.eigvalsh(A)))


def place(A, offset, n):
    right = (1 << (n-offset))//len(A)
    return np.kron(np.kron(np.eye(1 << offset),A),np.eye(right))


def evolved(A, start, lo, hi, schedule):
    # Use only the interval [lo,hi), dropping each crossing interaction.
    n = hi-lo
    U = np.eye(1 << n)
    for duration, fields, bonds in schedule:
        H = np.zeros(U.shape,complex)
        for i in range(lo,hi):
            H += place(fields[i],i-lo,n)
        for i in range(lo,hi-1):
            H += place(bonds[i],i-lo,n)
        e,V = np.linalg.eigh(H)
        step = (V*np.exp(-1j*duration*e)) @ V.conj().T
        U = step @ U
    B = place(A,start-lo,n)
    return U.conj().T @ B @ U


def check(label, A, start, schedule, radii):
    n = len(schedule[0][1])
    end = start+len(A).bit_length()-1
    assert 1 << (end-start) == len(A)
    full = evolved(A,start,0,n,schedule)
    scale = opnorm(A)
    assert abs(opnorm(full)-scale) < tol
    time = sum(dt for dt,_,_ in schedule)
    J = max(opnorm(h) for _,_,bonds in schedule for h in bonds)
    gaps = []
    for R in radii:
        lo,hi = max(0,start-R),min(n,end+R)
        inner = evolved(A,start,lo,hi,schedule)
        gap = opnorm(full-place(inner,lo,n))/scale
        sides = int(lo>0)+int(hi<n)
        k = R+1
        coarse = min(2.,(4*J*time)**k/factorial(k))
        peeled = min(2.,sides*(2*J*time)**k/factorial(k))
        assert gap <= peeled+tol and peeled <= coarse+tol
        gaps.append(gap)
        print(f"{label:11s} {n:2}  {R}    {sides}    {gap:12.6g}  {coarse:12.6g}  {peeled:12.6g}")
    return np.array(gaps)


def paths(n, center, layer=None):
    # X at the center, then a Z on each already-reached outer spin and
    # an X on its next neighbor. Consecutive bonds on one side anticommute.
    terms = []
    for i in range(n-1):
        distance = min(abs(i-center),abs(i+1-center))
        h = XX if distance==0 else (XZ if i<center else ZX)
        terms.append(h if layer is None or distance==layer else 0*h)
    return [0*Z]*n,terms


def small_time():
    # Each shortest commutator chain has norm 2^k. For a central Z the
    # two shortest paths at order k give commuting independent Pauli
    # strings, so the norm of their sum is twice the single-path norm.
    t = .01
    for center,sides,label in [(0,1,"end"),(3,2,"middle")]:
        schedule = [(t,*paths(7,center))]
        errors = check(label,Z,center,schedule,range(3))
        leading = np.array([sides*(2*t)**k/factorial(k) for k in (1,2,3)])
        ratios = errors/leading
        assert np.max(abs(ratios-1)) < .001
        print("  fraction of shortest-path coefficient:",*(f"{v:.7f}" for v in ratios))


def pulses():
    # Chronological order is outside in. Backward Heisenberg conjugation
    # therefore expands Z from the center to the two ends in three steps.
    schedule = [(pi/4,*paths(7,3,j)) for j in (2,1,0)]
    errors = check("pulses",Z,3,schedule,range(4))
    assert np.max(abs(errors-[2,2,2,0])) < tol


def changing_fields():
    rng = np.random.default_rng(457)
    def hermitian(d):
        A = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        H = A+A.conj().T
        return H/opnorm(H)

    schedule = []
    for dt in (.04,.13,.09):
        fields = [23*hermitian(2) for _ in range(8)]
        bonds = [hermitian(4) for _ in range(7)]
        schedule.append((dt,fields,bonds))
    first,second = (place(schedule[0][2][i],i,3) for i in (0,1))
    assert np.linalg.norm(first @ second-second @ first) > .1
    errors = check("fields",2.5*hermitian(4),2,schedule,range(5))
    assert min(errors[:-1]) > 1e-10
    assert errors[-1] < tol


if __name__ == "__main__":
    print("Synthetic qubit lines, J = 1. Error and bounds divided by observable norm.")
    print("case         n  R  sides           error       4J bound    per-side sum")
    small_time()
    pulses()
    changing_fields()
    print("Passed static, scheduled and strong on-site field checks.")
