"""Autonomous contact experiments for R582. Python 3 + NumPy. No network calls."""
from itertools import product, combinations
from fractions import Fraction as F
from math import log, ceil, pi
import numpy as np

def at_least(n,k,a,b):
    """Exact binomial upper tail with success probability a/b."""
    v=(b-a)**n
    below=0
    for j in range(k):
        below+=v
        v,rem=divmod(v*a*(n-j),(j+1)*(b-a))
        assert rem==0
    return F(b**n-below,b**n)

def times_test():
    miss=lambda m:F(3,4)**m+F(7,8)**m-F(5,8)**m
    assert miss(34)>F(1,100)>miss(35)
    print("Noiseless uniform trials. Rank shortfall at 34,35: %.10f %.10f"%(miss(34),miss(35)))
    per=ceil(2*log(162/.01)/.04**2)
    print("One-cell matrix calibration: 27 groups times",per,"=",27*per,"for error .04 at 99% simultaneous coverage")
    enough=at_least(5500,550,3,25)
    fair=at_least(550,303,1,2)
    power=at_least(550,303,3,5)
    assert fair<F(1,100) and enough*power>F(99,100)
    print("5500 cap, 550 conversions, 303 forward. Enough %.10f, fair tail %.10f, false alarm %.10f, detection %.10f"%(
          enough,fair,enough*fair,enough*power))

def rates():
    # x=(i,j,k) ordered with the first site as high bit, H0=n1+n2+2n3.
    strings=np.array(list(product(range(2),repeat=3)))
    E=np.diag(strings@np.array([1.,1.,2.]))
    flips=[(4,2),(5,3),(1,6)]
    H=E.copy()
    for a,b in flips:H[a,b]=H[b,a]=1/3
    assert np.allclose(H@E,E@H)
    eig,W=np.linalg.eigh(H)
    assert np.allclose(eig,np.array([0,2,4,5,7,8,10,12])/3)
    # Integral over dwell t in [0,3pi]. Average conjugation uses the exact spectral phases.
    t=3*pi
    arg=(eig[:,None]-eig[None,:])*t/2
    phases=np.sinc(arg/pi)*np.exp(-1j*arg)
    def contact(sigma):
        return W@(phases*(W.conj().T@sigma@W))@W.conj().T
    X=np.array([[0,1],[1,0]])
    Y=np.array([[0,-1j],[1j,0]])
    Z=np.diag([1.,-1.])
    basis=[np.kron(np.kron(np.eye(2**j),a),np.eye(2**(2-j))) for j in range(3) for a in (X,Y,Z)]
    M=np.array([[np.trace(b@contact((np.eye(8)+a)/8)).real for a in basis] for b in basis])
    L=np.eye(9)-(M+M.T)/2
    ev=np.linalg.eigvalsh(L)
    assert np.allclose(ev,[0,.75]+7*[1])
    Q=np.zeros(9);Q[2::3]=[1,1,2]
    assert np.linalg.norm(L@Q)<1e-12
    print("Symmetric return defect eigenvalues:",' '.join('%.2f'%abs(z) for z in ev))
    # Independent finite-time unitary checks of the exact integral.
    for k in range(1,23):
        u=(W*np.exp(-1j*eig*(3*pi*k/23)))@W.conj().T
        assert np.allclose(u.conj().T@u,np.eye(8))
        assert np.allclose([abs(u[i,j])**2 for i,j in flips],np.sin(pi*k/23)**2)
    P=np.column_stack([contact(np.diag(x)).diagonal().real for x in np.eye(8)])
    P0=np.eye(8)
    for a,b in flips:P0[a,a]=P0[b,b]=P0[a,b]=P0[b,a]=.5
    assert np.allclose(P,P0)
    Wdark=H.copy()
    Wdark[1,6]=Wdark[6,1]=0
    Wdark+=np.diag(.1*strings[:,0]*strings[:,2])
    assert np.allclose(Wdark@basis[-1],basis[-1]@Wdark)
    assert not np.allclose(H@basis[-1],basis[-1]@H)
    print("Fixed Hamiltonian: 22 time samples and dark third-charge control passed")
    # Check arbitrary product states with no diagonality assumption.
    rng=np.random.default_rng(582)
    for _ in range(96):
        rho=np.ones((1,1),dtype=complex)
        for j in range(3):
            v=rng.normal(size=3);v*=rng.uniform(0,.8)/np.linalg.norm(v)
            rho=np.kron(rho,(np.eye(2)+v[0]*X+v[1]*Y+v[2]*Z)/2)
        w,U=np.linalg.eigh(rho)
        A=(U*(-np.log(w)))@U.conj().T
        a=np.array([np.trace(b@A).real/8 for b in basis])
        assert np.allclose(A,np.trace(A)/8*np.eye(8)+sum(x*b for x,b in zip(a,basis)))
        eps=np.trace(A@(contact(rho)-rho)).real
        assert eps+1e-12>=8*w.min()*(a@L@a)
    print("96 general product preparations passed entropy stability inequality")
    return strings,P

def parity(strings,P):
    p=F(2,5)
    def law(n):
        return [p**int(x.sum())*(1-p)**(3-int(x.sum()))+F(n*(-1)**int(x.sum()),125) for x in strings]
    A,C=law(0),law(3)
    marginal=lambda probs,idx,vals:sum(q for x,q in zip(strings,probs) if tuple(x[list(idx)])==vals)
    for m in (1,2):
        for indices in combinations(range(3),m):
            for vals in product(range(2),repeat=m):
                assert marginal(A,indices,vals)==marginal(C,indices,vals)
    for n,v in enumerate((A,C)):
        assert min(v)>0 and sum(v)==1
        assert v[1]+v[6]==F(6,25)
        prob=v[1]/(v[1]+v[6])
        assert prob==[F(3,5),F(1,2)][n]
        delta=strings.T@(P@np.array(v,float)-np.array(v,float))
        assert np.allclose(delta,[[.024,.024,-.024],[0,0,0]][n])
        print(['fresh      ','correlated '][n],"x125:",[int(125*q) for q in v],"forward",prob,
              "mean change",' '.join('%.3f'%(0 if abs(f)<1e-13 else f) for f in delta))
    for group in [(4,2,5,3),(1,6)]:assert sum(C[i] for i in group)==sum(A[i] for i in group)
    assert C[4]+C[2]!=A[4]+A[2]
    print("Same proper marginals and each undirected exchange type pooled over spectators.")
    print("Conditioning the first exchange on the spectator separates them. Correlated law stationary.")
    Gibbs=[F(1,1+2**v) for v in [1,1,2]]
    g=np.array([np.prod([float(q if b else 1-q) for b,q in zip(x,Gibbs)]) for x in strings])
    assert np.allclose(P@g,g)
    print("Gibbs control excitation probabilities",Gibbs,"stationary")

def compile_ratio(p,q):
    # Each row equates two bits or converts two lower excitations to one higher.
    # Distinct helper cells need not have distinct gaps.
    gaps=[1,1];rows=[([0],1)]
    def add(i,j):
        k=len(gaps)
        if j is None:rows.append(([i],k));gaps.append(gaps[i])
        else:
            assert i!=j
            rows.append(([i,j],k));gaps.append(gaps[i]+gaps[j])
        return k
    def build(a):
        i=0
        for bit in bin(a)[3:]:
            j=1 if i==0 else add(i,None)
            i=add(i,j)
            if bit=='1':i=add(i,0)
        return i
    left=build(p);right=build(q)
    n=len(gaps)
    assert gaps[left]==p and gaps[right]==q
    assert n<=2+3*((p.bit_length()-1)+(q.bit_length()-1))
    assert len(rows)==n-1
    for k,(idx,z) in enumerate(rows,1):
        assert max(idx)<z and z==k and gaps[z]==sum(gaps[i] for i in idx)
    return n
def resources():
    for p in range(1,65):
        for q in range(1,65):compile_ratio(p,q)
    print("Binary constructions verified for all 4096 ordered target pairs from 1 to 64")
    for p,q in [(2,1),(7,5),(355,113),(1000001,1000000)]:
        n=compile_ratio(p,q)
        print("Target %d/%d: %d cells, %d independent exchanges"%(p,q,n,n-1))
if __name__=='__main__':
    times_test()
    parity(*rates())
    resources()
