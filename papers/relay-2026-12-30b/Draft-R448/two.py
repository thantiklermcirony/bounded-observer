"""R448, two independent locations. Compare every prefix to exact time averages."""
from pathlib import Path
import runpy
from math import exp, cos, sin
import numpy as np

wave = runpy.run_path(str(Path(__file__).with_name("wave.py")))
X, Z, Gate = wave["X"], wave["Z"], wave["Gate"]
start = wave["plus"]
I = np.eye(2)
P = np.outer(start, start)
H = (X+Z)/np.sqrt(2)


def parity(U, R, p):
    T = U@R@U.conj().T
    return (1-p)*T+p*Z@T@Z


def distance(A,B):
    return abs(np.linalg.eigvalsh(A-B)).sum()/2


def run(N,M,w,lam=.4):
    # Controlled port phase is the product over the two clock coordinates.
    gate = Gate(M,w,N)
    U = cos(.9/N)*I-1j*sin(.9/N)*H
    one = np.outer(start,gate.start).astype(complex)
    two = np.outer(start,np.outer(gate.start,gate.start).ravel()).reshape(2,M,M).astype(complex)
    D = np.outer(gate.D,gate.D)
    S = np.outer(gate.shift,gate.shift)
    # B_j(t) sums histories with exactly j labelled events
    # independently assigned to ticks 1 through t, repetitions allowed.
    counts = [P, np.zeros((2,2)), np.zeros((2,2))]
    true = P
    peak2 = peak = 0.
    for t in range(1,N+1):
        true = parity(U,true,-expm1_safe(lam,N)/2)
        rows = [U@r@U.conj().T for r in counts]
        a,b,c = rows
        counts = [a, b+Z@a@Z, c+2*Z@b@Z+a]  # two at this tick cancel
        ref1 = (counts[1]+(N-t)*counts[0])/N
        ref2 = (counts[2]+2*(N-t)*counts[1]+(N-t)**2*counts[0])/N**2
        assert abs(np.trace(ref2)-1)<2e-12
        if t==1:
            assert distance(ref2,parity(U,P,2*(N-1)/N**2))<2e-12
        one = gate.advance(U@one)
        two = (U@two.reshape(2,-1)).reshape(2,M,M)
        two[1] *= D.conj()
        two = np.fft.ifft2(np.fft.fft2(two,axes=(1,2))*S,axes=(1,2))
        two[1] *= D
        B = two.reshape(2,-1)
        sim2 = B@B.conj().T
        assert abs(np.trace(sim2)-1)<2e-12
        peak2 = max(peak2,distance(ref2,sim2))
        # Direct-sum implementation. All counts >2 are sent to sector zero.
        w1,w2 = exp(-lam)*lam, exp(-lam)*lam**2/2
        sim = (1-w1-w2)*counts[0]+w1*(one@one.conj().T)+w2*sim2
        d = distance(sim,true)
        assert d <= 1-exp(-lam)-w1-w2+w1*distance(one@one.conj().T,ref1)+w2*distance(sim2,ref2)+2e-12
        peak = max(peak,d)
    print(f"{N:3d} {M:3d} {1+M+M*M:6d} {w:.6f} {peak2:.7f} {peak:.7f}")
    return peak2, peak


def expm1_safe(lam,n):
    return np.expm1(-2*lam/n)


if __name__=="__main__":
    assert __debug__
    print("N M private width conditional-two maximum   full maximum")
    small = run(32,65,1/8)
    run(32,129,1/16)
    large = run(32,257,1/32)
    assert large[0]<small[0]
    run(145,65,1/8)
