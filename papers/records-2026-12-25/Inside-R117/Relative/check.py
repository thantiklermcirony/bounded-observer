"""R117 relational carrier checks. Run Python 3.10+ with NumPy and assertions."""
import math
import numpy as np

def adj(M):
    return M.conj().T

def same(A,B):
    assert np.allclose(A,B,atol=2e-12,rtol=2e-12),np.max(np.abs(A-B))

def unitary(A):
    same(adj(A)@A, np.eye(len(A)))

def check_charge(U,E):
    same((E[:,None]-E[None,:])*U,0)
    unitary(U)

def scalar(A):
    return np.trace(A)/len(A)*np.eye(len(A))

def daggered_basis(q,cols):
    return np.eye(q,dtype=complex)[:,cols]

I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],dtype=complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
Had=(X+Z)/np.sqrt(2.)
P0=(I+Z)/2
P1=(I-Z)/2
T=np.kron(Had,I)
controls=[I,1j*X,1j*Y,1j*Z]
CNOT=np.kron(P0,I)+np.kron(P1,X)

def carrier(split):
    A=np.array([1,1,2])
    B=np.array([1,4,2,5]) if split else A.copy()
    Q=(A[:,None]+B[None,:]).reshape(-1)
    delay=np.repeat(A,len(B))
    d=len(Q)
    left=[2,7] if split else [2,5]
    right=[8,9] if split else [6,7]
    V=daggered_basis(d,left+right)
    W=(V@T)[:,:2]
    same(adj(W)@W,I)
    same(Q[:,None]*W,W*np.array([3,6 if split else 3]))
    # Exact resonant swap from a supplied physical qubit into the code.
    source=np.array([0,3 if split else 0])
    zero=np.kron(I[:,0:1],W)
    blank=np.kron(I,W[:,0:1])
    dif=blank[:,1]-zero[:,1]
    SWAP=np.eye(2*d)-np.outer(dif,dif.conj())
    check_charge(SWAP,(source[:,None]+Q[None,:]).reshape(-1))
    same(SWAP@blank,zero)
    # Exact reduced fidelities are not needed. A single imperfect pair suffices.
    def marg(psi,side):
        M=psi.reshape(len(A),len(B))
        return M@adj(M) if side==0 else M.T@M.conj()
    plusminus=W@Had
    for side in [0,1]:
        delta=marg(plusminus[:,0],side)-marg(plusminus[:,1],side)
        distance=np.abs(np.linalg.eigvalsh(delta)).sum()/2
        same(distance,0 if split and side==0 else 0.5)

    def extend(U):
        return np.eye(d)+V@(U-np.eye(4))@adj(V)
    # Include both degenerate bits F,G. G is never used after the copy.
    charge=np.repeat(Q,4)
    H0=np.kron(np.eye(d),np.kron(Had,I))
    Copy=np.kron(np.eye(d),CNOT)
    a,k=2*np.pi,np.pi/6
    rel=np.kron(delay,np.array([1,1,-1,-1]))
    path=np.diag(np.exp(-1j*(a*charge+k*rel)))
    for gate in (H0,path,Copy):
        check_charge(gate,charge)
    initial=np.kron(W,np.eye(4)[:,0:1])
    full=[]
    for U in (controls[:1] if split else controls):
        Urel=np.block([[I,0*I],[0*I,U]])
        MU=(np.block([[I,adj(U)],[U,-I]])/np.sqrt(2.))@adj(T)
        entry=extend(MU)
        check_charge(entry,Q)
        step=np.kron(adj(entry),np.eye(4))@Copy@H0@path@H0@np.kron(entry,np.eye(4))
        check_charge(step,charge)
        # Extract the full comparison on the four-dimensional occupied subspace.
        bare=step[:,::4].reshape(d,4,d)
        same(bare[:,1:3],0)
        operators=[adj(V@T)@bare[:,b,:]@V@T for b in (0,3)]
        full.append(operators)
        recorded=(step@initial).reshape(d,4,2)
        same(recorded[:,1:3,:],0)
        recovered=[]
        for b in [0,1]:
            # Each reported flag block counts all input amplitudes.
            K=recorded[:,3*b,:]
            same(adj(K)@K,0.5*I)
            for E in np.unique(Q):
                target=W[Q==E]
                branch=K[Q==E]
                same(adj(branch)@branch,0.5*(adj(target)@target))
            slow=(entry@K)[delay==1]
            same(adj(slow)@slow,(3 if b==0 else 1)/8*I)
            theta=(-1)**b*np.pi/12
            c,s=np.cos(theta),np.sin(theta)
            R=np.kron(np.array([[c,-s],[s,c]]),I)
            repair=extend((1j**b)*adj(MU)@Urel@R@adj(Urel)@MU)
            check_charge(repair,Q)
            same(repair@K,W/np.sqrt(2))
            recovered.append(repair)
        controlled=np.kron(recovered[0],np.kron(P0,I))+np.kron(recovered[1],np.kron(P1,I))
        check_charge(controlled,charge)
        # Operator equality checks all encoded inputs including entanglement.
        expected=np.kron(W,np.array([[1],[0],[0],[1]])/np.sqrt(2.))
        same(controlled@step@initial,expected)
    print(f"{len(A)} by {len(B)} carriers, {4*d} with flags. "
          f"{len(full)} settings. Source, charge, local losses, both flags and exact return passed.")
    return full

def words(full):
    generators=[np.block([[0*I,adj(U)],[U,0*I]]) for U in controls]
    eye4=np.eye(4)
    for i,A in enumerate(generators):
        for j,B in enumerate(generators):
            same(A@B+B@A,2*int(i==j)*eye4)
        same(adj(full[i][0])@full[i][0],0.5*eye4+0.25*A)
    for i,j in np.ndindex(4,4):
        joint=(full[j][0]@full[i][0])[:,:2]
        same(adj(joint)@joint,(0.25+int(i==j)/16)*I)
    print("Joint first-port probabilities 5/16 at equal settings and 1/4 at distinct ones passed.")
    basis=[eye4]
    for A in generators:
        basis += [P@A for P in basis]
    table=np.array([U.reshape(16) for U in basis])
    same(table@adj(table),4*np.eye(16))
    W=eye4[:,:2]
    cross=adj(W)@adj(full[0][0])@full[1][0]@W
    assert abs(cross[0,1]) > 1.e-3
    print("Sixteen orthogonal products span the full matrix algebra.")
    print(f"Unreported setting, cross overlap {abs(cross[0,1]):.8f}.")
    outcomes=np.array(full).reshape(8,4,4)
    branches=[W]
    total=0
    for n in range(1,6):
        branches=(outcomes[:,None]@np.asarray(branches)[None]).reshape(-1,4,2)
        gram=branches.conj().transpose(0,2,1)@branches
        probs=gram[:,0,0].real
        same(gram,probs[:,None,None]*I)
        same(probs.sum(),4**n)
        assert np.min(probs)>0
        total+=len(branches)
    print(f"{total} reported histories of lengths 1 through 5 have scalar compression.")
    # Recover a sample of length-five words explicitly by unitary completion.
    for branch in branches[::317]:
        v=branch/np.linalg.norm(branch[:,0])
        comp=np.linalg.qr(v,mode='complete')[0][:,2:]
        repair=adj(np.column_stack((v,comp)))
        unitary(repair)
        same(repair@v,W)
    print("Sample deferred decoders passed.")
    # Changing one generator to X instead of iX passes single comparisons
    # and fails the two-comparison condition.
    Abad=np.block([[0*I,X],[X,0*I]])
    c,d=math.sqrt(3)/2,0.5
    bad=(c+d)/2*eye4+(c-d)/2*Abad
    compressed=adj(W)@adj(bad)@bad@W
    same(compressed,scalar(compressed))
    double=bad@full[0][0]@W
    eig=np.linalg.eigvalsh(adj(double)@double)
    assert eig[1]-eig[0]>0.01
    print(f"Control outside the family, two-step probability spread {eig[1]-eig[0]:.8f}.")

def affinity():
    def root(rho):
        w,V=np.linalg.eigh(rho)
        return (V*np.sqrt(w.clip(min=0.0)))@adj(V)
    def overlap(a,b):
        return np.trace(root(a)@root(b)).real
    p=np.array([.25,.5,.25])
    E=np.arange(3)
    weights=np.array([p*(E%2==b) for b in range(2)])
    same(weights@E,weights.sum(axis=1))
    # A coherent mixed reference cancels in the exact orbit ratio.
    tau=np.array([[0.55,0.16j],[-0.16j,0.45]])
    for t in [0.001,0.2,0.4,1.0,2.0]:
        phase=np.exp(-1j*t*E)
        phases=np.diag(phase[:2])
        r=overlap(tau,phases@tau@adj(phases))
        before=abs(p@phase)**2*r
        after=(abs(weights@phase)**2/weights.sum(axis=1)).sum()*r
        same((after-before)/r,0.25*(1-np.cos(t))**2)
    print("Equal conditional means and a fourth-order time-orbit obstruction passed.")

if __name__=="__main__":
    assert __debug__
    words(carrier(False))
    carrier(True)
    affinity()
