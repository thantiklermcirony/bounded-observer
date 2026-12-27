"""Interacting non-Clifford example and gate accounting."""
import numpy as np
from turn import I,X,Y,Z

def sample(m,rounds):
    N = 2**m
    w = np.zeros((2,N),complex)
    w[0,0] = w[1,N-1] = 1/np.sqrt(2)
    idx = np.arange(N)
    parity = np.array([i.bit_count()%2 for i in idx])
    # Unitary exp(i t P_j P_k) on successive nearest-neighbour bonds.
    for r in range(rounds):
        for j in range(m-1):
            k = j+1
            mask = (1<<j)|(1<<k)
            sign = 1-2*(((idx>>j)^(idx>>k))&1)
            for typ,angle in enumerate((.231,.147,.344)):
                t = angle + .009*r+.007*j
                h = (w[:,idx^mask],-sign*w[:,idx^mask],sign*w)[typ]
                w = np.cos(t)*w+1j*np.sin(t)*h
    assert abs(np.sum(abs(w)**2)-1)<1e-11
    xscore = abs(np.vdot(w,w[::-1,::-1]))
    zscore = abs(np.vdot(w,Z@w*(1-2*parity)))
    # XOR the parity into a blank and flip all data bits if that bit is one.
    y = np.zeros((2,2,N),complex)
    y[:,parity,idx^(parity*(N-1))] = w
    bell = np.sum(abs(y[0,0]+y[1,1])**2)/2
    assert abs(xscore-1)<1e-11
    assert abs(zscore-m%2)<1e-11
    assert abs(bell-(1 if m%2 else .25))<1e-11
    return xscore,zscore,bell,np.sum(abs(w[:,1:-1])**2)

if __name__=='__main__':
    J = np.kron(X,X)
    U = np.eye(4)*np.cos(.231) + 1j*J*np.sin(.231)
    act = U@np.kron(Z,I)@U.conj().T
    assert abs(act - np.cos(.462)*np.kron(Z,I)-np.sin(.462)*np.kron(Y,X)).max()<1e-12
    assert abs(np.linalg.det(U[:,0].reshape(2,2)))>.1
    print("One gate entangles. A single Pauli becomes two nonzero Pauli terms.")
    print("m  pair gates   global X   global Z   Bell      weight away from original strings")
    for m in range(3,12):
        x,z,b,h = sample(m,6)
        assert h>.1
        print("%2d    %3d        %.3f      %.3f     %.3f          %.7f"%(m,18*(m-1),x,z,b,h))
    print("Even cases test this decoder only. They do not exclude other decoders.")
    print("Ten sites. Unheld  query cost  calls  forward cost  turn and undo")
    for l,M in enumerate((3,7,13,25)):
        g = 80+4*sum(range(max(2,l+1),10))
        assert g*M==(768,1792,3224,5900)[l]
        print("%17d  %9d   %4d   %8d       %8d"%(l,g,M,g*M,2*g*M))
