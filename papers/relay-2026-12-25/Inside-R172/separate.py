"""Reproduce the independent-clock exchange and its failure controls.

Python 3 + NumPy. No external inputs. Normalized return time tau=1.
"""
from fractions import Fraction as R
from itertools import product
from math import comb, cos, log2, pi, sin, sqrt
import numpy as np


def unitary(H, time=1.0):
    val, vec = np.linalg.eigh(H)
    return (vec*np.exp(-1j*time*val)) @ vec.conj().T


def tensor(*factors):
    a = np.array(1.0)
    for b in factors:
        a = np.kron(a,b)
    return a


def close(a,b):
    assert np.max(np.abs(np.array(a)-b)) < 1e-10


def clock(m,g):
    length = 2*m-1
    B = np.eye(m)*(length/2)
    B[-1,-1] -= g*m/2
    for i in range(m-1):
        B[i,i+1] = B[i+1,i] = -sqrt((i+1)*(length-i))/2
    return B


def miss(m,t):
    r = sin(pi*t/2)**2
    d = 2*m-1
    return sum(comb(d,j)*r**j*(1-r)**(d-j) for j in range(m))


def check_clocks():
    count = 0
    for m in range(2,15):
        d = 2*m-1
        A,B = clock(m,1),clock(m,-1)
        v = np.eye(m)[:,0]
        u,w = v.copy(),v.copy()
        for k in range(m):
            close(u,w)
            u,w = A@u,B@w
        assert np.linalg.norm(u-w) > 0.1
        for P,s in [(A,0),(B,1)]:
            eig,U = np.linalg.eigh(P)
            close(eig,np.arange(s,2*m,2))
            close(U[0]**2,[comb(d,j)/2**(d-1) for j in range(s,2*m,2)])
            close(unitary(pi*P),(-1)**s*np.eye(m))
        for k in range(d):
            assert sum((-1)**j*comb(d,j)*j**k for j in range(d+1)) == 0
        for t in [0,0.15,0.40,0.5,0.77,0.91,0.95,1,1.05,1.12]:
            left,right = (unitary(pi*P,t)@v for P in (A,B))
            close(np.linalg.norm((left+right)/2)**2,miss(m,t))
            r = sin(pi*t/2)**2
            for state in (left,right):
                close(abs(state[0])**2,r**d+(1-r)**d)
            count+=1
    print(count,"folded propagator checks. Dimensions 2 to 14. Exact moment identities.")
    print("levels  flip-miss probability  clock away from home  bandwidth/pi")
    for m in [2,3,4,6,8]:
        t = 1.05
        d = 2*m-1
        r = sin(pi*t/2)**2
        print("%6d  %21.7e  %20.7e  %12d"%(m,miss(m,t),1-r**d-(1-r)**d,d))


def flat_graph():
    # Check the actual three-port reflection on the one-excitation hopping sector.
    # Five sites with four edges in a tree. Each site has three real ports.
    eye = [[R(int(i==j)) for i in range(3)] for j in range(3)]
    M = [[R(2,3)-x for x in row] for row in eye]
    assert [sum(row) for row in M] == [1]*3
    assert [[sum(M[i][j]*M[j][k] for j in range(3)) for k in range(3)]
            for i in range(3)] == eye
    v = [R(1),R(-1),R(0)]
    assert [sum(x*y for x,y in zip(row,v)) for row in M]==[-x for x in v]
    edges = [(0,1),(1,2),(2,3),(1,4)]
    records = {}
    for s in product([0,1],repeat=5):
        tag = tuple(s[i]^s[j] for i,j in edges)
        # An edge carries I or M. Its matrix element in the odd polarization
        # reads the signed product of the endpoint labels.
        for (i,j),bit in zip(edges,tag):
            block = M if bit else eye
            amp = sum(v[a]*block[a][b]*v[b] for a,b in product(range(3),repeat=2))/2
            assert amp == (-1)**(s[i]+s[j])
        records[tag]=records.get(tag,0)+1
    assert len(records)==16 and set(records.values())=={2}
    print(len(records),"distinct tree tags for 32 local choices, two each.")
    p=0.01
    print("At relative tag error 0.1, lower bound in bits per tree edge %.6f"%(
        1+p*log2(p)+(1-p)*log2(1-p)))


def network(with_links=True, rates=(1.0,1.0,1.0), witness=False):
    # Quantum Ising signal, two physical edge bits and three clocks.
    # Basis order S0,S1,S2,E01,E12,C0,C1,C2. Keep unused edge bits for control.
    I=np.eye(2)
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    one=np.diag([0.,1.])
    n=8+int(witness)
    whole=np.eye(2**n)
    def site(i,operator):
        return tensor(*(operator if j==i else I for j in range(n)))
    flip=[site(i,X) for i in range(n)]
    z=[site(i,Z) for i in range(n)]
    signals=np.eye(8)
    H0=np.zeros((8,8))
    H=np.zeros_like(whole)
    for i,h in enumerate((0.17,0.21,0.24)):
        H+=h*(whole-flip[i])
        H0+=h*(signals-tensor(*(X if j==i else I for j in range(3))))
    for i,J in enumerate((0.63,0.48)):
        term=z[i]@z[i+1]
        if with_links:
            term=term@z[3+i]
        H+=J*(whole-term)
        H0+=J*(signals-tensor(*(Z if j in (i,i+1) else I for j in range(3))))
    gate=tensor(X,X,X)
    close(gate@H0,H0@gate)
    full=H.copy()
    for i in range(3):
        G=flip[i].copy()
        if i==0 and witness:
            G=G@flip[8]
        if with_links:
            for j in range(2):
                if i==j or i==j+1:
                    G=G@flip[3+j]
            close(G@H,H@G)
        full+=pi*rates[i]*(1.5*whole-sqrt(3)/2*flip[5+i]-site(5+i,one)@G)
    U=unitary(full)
    if with_links and not witness and rates==(1.0,1.0,1.0):
        close(U,unitary(H)@tensor(gate,np.eye(32)))
        assert np.linalg.eigvalsh(full).min()>-1e-10
        print("All 256 columns agree with the target operator to 1e-10.")
    init=tensor(np.array([1.,1.])/sqrt(2),np.array([1.,1.])/sqrt(2),np.array([1.,0.]))
    target=unitary(H0)@gate@init
    if witness:
        free=unitary(H0)
        # Every column from an arbitrary signal and fresh controllers.
        block=U[:,::64].reshape((8,2,2,8,2,8))
        total=0
        for b in product((0,1), repeat=3):
            x,y,q=b
            branch=block[:,x^y,y^q,:,x,:]
            sig=tensor(*(X if j else I for j in b))@free
            amplitudes=np.einsum('abc,ac->b', branch,sig.conj())/8
            close(branch,np.einsum('b,ac->abc',amplitudes,sig))
            prob=sum(abs(amplitudes)**2)
            want=np.prod([1-miss(2,t) if j else miss(2,t) for j,t in zip(b,rates)])
            close(prob,want)
            total+=prob
            if b==(1,1,1):
                print("Witness. Target probability %.7f, with home clocks %.7f"%
                      (prob,abs(amplitudes[0])**2))
                close(abs(amplitudes[0])**2,np.prod([sin(pi*t/2)**6 for t in rates]))
        close(total,1)
        print("All eight conditional transformations checked for every input column.")
        return
    joint=tensor(init,np.eye(32)[0])
    final=U@joint
    ideal=tensor(target,np.eye(32)[0])
    fid=abs(np.vdot(ideal,final))**2
    if with_links:
        errors=[]
        for i in range(2):
            observed=(1-np.vdot(final,z[3+i]@final).real)/2
            a,b=miss(2,rates[i]),miss(2,rates[i+1])
            close(observed,a+b-2*a*b)
            errors.append(observed)
        if rates==(1.0,1.0,1.0):
            close(final,ideal)
            B=target.reshape((2,4))
            rho=B@B.conj().T
            purity=np.trace(rho@rho).real
            assert purity < 0.95
            print("First-spin purity after the ideal transfer %.7f"%purity)
            # Joint spin correlation on edge 01. Check the full observable
            # compressed to initial blank links and clocks at intermediate times.
            raw=z[0]@z[1]
            dressed=raw@z[3]
            eig,basis=np.linalg.eigh(full)
            launch=basis.conj().T[:,::32]
            peak=0
            for t in [0.18,0.37,0.5,0.64,0.83]:
                evolved=basis@(np.exp(-1j*t*eig)[:,None]*launch)
                free=unitary(H0,t)
                want=free.conj().T@tensor(Z,Z,I)@free
                close(evolved.conj().T@dressed@evolved,want)
                peak=max(peak,np.linalg.norm(evolved.conj().T@raw@evolved-want,2))
                if t==0.5:
                    # Receiver S={0,1} can read E01, ignores S2, E12 and clocks.
                    # Compare the reduced maps on a complete input operator basis.
                    def instrument(W):
                        Y=W.reshape((4,2,2,2,8,8))
                        return np.einsum('abcdej,fbcdek->cafjk',Y,Y.conj())
                    close(instrument(evolved),instrument(evolved@gate))
                    print("Midpoint local readout invariant on all 64 input matrix units.")
            assert peak>0.5
            print("Dressed two-spin correlation at five times passes. Peak bare error %.7f"%peak)
        else:
            print("Detuned run. Edge error probabilities %.7f %.7f"%tuple(errors))
            assert min(errors)>1e-5
    else:
        print("Ignoring edge compensation. Joint squared overlap %.7f"%fid)
        assert fid < 0.999


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    check_clocks()
    flat_graph()
    network()
    network(rates=(0.9,1.07,1.12))
    network(rates=(0.9,1.07,1.12),witness=True)
    network(with_links=False)
    print("PASS")
