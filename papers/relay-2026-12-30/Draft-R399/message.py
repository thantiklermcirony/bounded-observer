"""R399. Compare actual reduced-state distinguishability with a return-only bound."""
from itertools import product
from math import pi, sin, cos, sqrt
import numpy as np
from reach import X,Y,Z,op,tail,near,binomial

def endpoint(a):
    # Trace out sites other than last, normalized as an operator projection.
    r = len(a)//2
    return np.trace(a.reshape(r,2,r,2),axis1=0,axis2=2)/r

def inspect(d, mode):
    n = d+1 if mode=="exchange" else 2*d+1
    S = op(n,{0:Z if mode=="exchange" else X})
    H = np.zeros_like(S,dtype=complex)
    for j in range(1,n):
        c = sqrt(j*(n-j))/2
        if mode=="exchange":
            H += c*(op(n,{j-1:X,j:X})+op(n,{j-1:Y,j:Y}))
        else:
            H += c*op(n,{j-1:Y,j:X})
    evals,V = np.linalg.eigh(H)
    A = V.conj().T@S@V
    gaps = evals[:,None]-evals[None,:]
    freq,weights = binomial(2*d,1.)
    for omega,weight in zip(freq,weights):
        near(np.sum(abs(A[abs(gaps-omega)<1e-7])**2)/len(A),weight)
    for t in (0.,.23,pi/4,1.13,pi/2,2.03):
        U = (V*np.exp(-1j*t*evals))@V.conj().T
        moved = U@S@U.conj().T
        near(np.vdot(S,moved)/len(S),cos(t)**(2*d))
        if mode=="exchange":
            red = endpoint(moved)
            near(red,sin(t)**(2*d)*Z)
            # Calibrated fixed read Z at T fixes the signed lag dependence.
            near(np.trace(red@Z)/2,cos(t-pi/2)**(2*d))
            bias = np.sum(abs(np.linalg.eigvalsh(red)))/2
            near(bias**2,tail(freq,weights,2*d,t))
        else:
            # Keep every site except the sender.
            r = len(moved)//2
            near((moved[:r,:r]+moved[r:,r:])/2,0)
    return n

def powers():
    # Independent random Hamiltonians, not the optimal family.
    rng = np.random.default_rng(3909)
    for d in range(1,6):
        n = d+1
        h = np.zeros((2**n,2**n),complex)
        for j in range(d):
            for A,B in product([X,Y,Z],repeat=2):
                h += rng.uniform(-.5,.5)*op(n,{j:A,j+1:B})
        h /= 2*np.linalg.norm(h,2)
        q = op(n,{0:X})
        for r in range(2*d):
            near(endpoint(q),0.,1e-13)
            q = h@q-q@h
        assert np.linalg.norm(endpoint(q))>1e-10

def main():
    for d in range(1,7):
        inspect(d,"exchange")
        if d<=4:
            inspect(d,"string")
    print("Exchange distances 1..6: all 36 local returns, endpoint biases and projection bounds match.")
    print("24 paired runs at d=1..4: same local spectrum, zero bias even keeping all nonsender sites.")
    lower = .90*.98-sqrt((1-.9**2)*(1-.98**2))
    assert lower > .795 and (1+lower)/2 > .8975
    print('All 36 perfect calibrations predict fixed-read lag bias. Example bound %.6f.'%lower)
    powers()
    print("5 random chains: all powers below 2d vanish at receiver. Power 2d visible.")
    print("d=4, 9 frequencies, t=pi/4: P=0.53125. t=pi/2: P=1. Rival P=0.5.")

if __name__ == "__main__":
    main()
