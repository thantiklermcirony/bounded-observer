"""Static memory audit, Python 3.10+ and NumPy. No experimental data."""
from fractions import Fraction as F
from math import comb
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

d=17
eye=np.eye(d,dtype=complex)
j=np.arange(d)
omega=np.exp(2j*np.pi/d)
Fourier=omega**(j[:,None]*j[None,:])/np.sqrt(d)
phi=eye.reshape(-1)/np.sqrt(d)
rng=np.random.default_rng(91)

def close(x,y):
    assert np.max(np.abs(x-y))<2.e-11

def iso(rows,cols):
    assert rows>=cols
    a=rng.normal(size=(rows,cols))+1j*rng.normal(size=(rows,cols))
    v=np.linalg.qr(a,mode="reduced")[0]
    close(v.conj().T@v,np.eye(cols))
    return v

def prepare_and_test():
    # L is the fixed-energy pair, R is a private degenerate register.
    assert all(k+(16-k)==16 for k in j)
    close(Fourier.conj().T@Fourier,eye)
    launch=np.outer(Fourier[:,0],eye[:,0])
    state=np.array([np.roll(row,k) for k,row in enumerate(launch)])
    close(state.reshape(-1),phi)
    # Arbitrary 17 -> 13 memory with inaccessible dimension 3. A decoder
    # isometry writes a 17-label guess or an explicit failure, keeping junk.
    m,r=13,3
    channel=iso(m*r,d).reshape(m,r,d)
    for U in (eye,Fourier):
        decoder=iso(m*(d+1),m).reshape(m,d+1,m)
        # Memory first, rotate R by U^T, decode on M with no R input.
        stored=np.einsum("mej,jl->mel",channel,state)
        after=stored@U
        outcomes=np.einsum("aom,mek->aoek",decoder,after)
        joint=np.sum(abs(outcomes)**2,axis=(0,2))
        close(joint.sum(axis=0),np.full(d,1/d))
        assert joint[-1].sum()>0
        for k in range(d):
            direct=np.einsum("aom,mej,j->aoe",decoder,channel,U[:,k])
            close(joint[:,k]*d,np.sum(abs(direct)**2,axis=(0,2)))
    print("PASS energy 16, private source, all 34 delayed choices and direct memory statistics")

def bell_audit():
    P=[]
    for U in (eye,Fourier):
        cols=np.column_stack([np.kron(U[:,k].conj(),U[:,k]) for k in j])
        P.append(cols@cols.conj().T)
    close(P[0]@P[1],np.outer(phi,phi.conj()))
    # W_ab = X^a Z^b. Columns carry (I x W_ab)|Phi>.
    W=np.array([np.roll(np.diag(omega**(b*j)),a,axis=0)
                for a in range(d) for b in range(d)])
    states=W.transpose(0,2,1).reshape(d*d,d*d).T/np.sqrt(d)
    close(states.conj().T@states,np.eye(d*d))
    for h,projector in enumerate(P):
        close(projector@states,states*((np.arange(d*d)//d if h==0 else np.arange(d*d)%d)==0))
    # Check correction convention and all 289^2 Weyl phases. Conjugation
    # by W_ab^* contributes omega^(a*v+b*u) for error W_uv.
    labels=np.arange(d*d)
    a,b=labels//d,labels%d
    phase=omega**((a[:,None]*b+b[:,None]*a)%d)
    close(phase.conj().T@phase,np.eye(d*d)*d*d)
    for i in range(d*d):
        close(W[i].T@W@W[i].conj(),phase[i,:,None,None]*W)
    # Teleport a random state through a coherent superposition of Bell errors.
    state=iso(d,1).ravel()
    amp=iso(d*d,1).ravel()
    pair=(states@amp).reshape(d,d)
    uncorrected=np.einsum("ijk,j,kl->il",states.T.reshape(d*d,d,d).conj(),state,pair)
    corrected=np.einsum("ijk,ij->ik",W,uncorrected)
    errors=W@state
    close(corrected.T@corrected.conj(),(errors.T*abs(amp)**2)@errors.conj())
    print("PASS commuting tests, Bell spectrum, 83521 Weyl corrections and a coherent input")
    # Two correlated pairs. Directly project the tested pair and calculate
    # the joint pass and bad-retained weight, without Bell dephasing.
    def joint_bad(psi):
        total=0.
        for a in (psi,psi.T):
            for projector in P:
                passed=projector@a
                bad=passed-(passed@phi.conj())[:,None]*phi
                total+=np.vdot(bad,bad).real/4
        return total
    coeff=iso(d**4,1).reshape(d*d,d*d)
    psi=states@coeff@states.T
    prob=((a==0).astype(float)+(b==0).astype(float))/2
    notideal=(labels!=0).astype(float)
    bound=np.outer(prob,notideal)
    close(joint_bad(psi),np.sum(abs(coeff)**2*(bound+bound.T)/2))
    # The phase-shifted resource is orthogonal to Phi. It always loses X.
    attack=np.outer(states[:,1],phi)
    close(joint_bad(attack),.5)
    # If the first slot is known to be retained, it can be sabotaged alone.
    close(np.vdot(phi,states[:,1]),0)
    for projector in P:
        close(projector@attack.T,attack.T)
    print("PASS two-pair joint calculation, tight phase attack and retained-index leak")

def audit_bound(n,r):
    # k bad pairs, k-1 tested if the withheld one is bad.
    return max((F(k*sum(comb(k-1,l) for l in range(min(r,k-1)+1)),
                   n*2**(k-1)),k) for k in range(1,n+1))

def attacks():
    for n in range(2,49):
        assert audit_bound(n,0)[0]==F(1,n)
        for r in range(n):
            assert audit_bound(n,r)[0]<=min(1,F(2*(r+1),n))
    # Enumerate sectors of N=8 pairs. Z/X tests pass nonideal
    # sectors with probability 1/2 or 0, depending on the sector.
    n=8
    for r in range(n):
        worst=F(0)
        for half in range(n+1):
            for zero in range(n-half+1):
                joint=F(0)
                for probability,qty in ((0,zero),(1,half)):
                    if qty==0:
                        continue
                    bad=zero-(probability==0)
                    fair=half-(probability==1)
                    joint+=F(qty*sum(comb(fair,l) for l in range(fair+1) if bad+l<=r),
                             n*2**fair)
                worst=max(worst,joint)
        assert worst==audit_bound(n,r)[0]
    # Dephase in leaked basis. Perfect corresponding test and 1/d fidelity.
    for U in (eye,Fourier):
        pair=np.column_stack([np.kron(U[:,k].conj(),U[:,k]) for k in j])
        rho=pair@pair.conj().T/d
        close(np.trace(rho@pair@pair.conj().T),1)
        close(np.vdot(phi,rho@phi),1/d)
    assert F(1,2)*0+F(1,2)*F(16,17)==F(8,17)
    assert (1+F(1,d**100))/2>F(1,2)
    print("PASS sharp bound for 8-pair sectors, finite sweeps and basis leak")
    for r in (0,1,2):
        bound,k=audit_bound(100,r)
        print(f"N=100, r={r}, sharp pass times Bell infidelity {bound}, attained at k={k}")

def registers():
    # N=10, memory output 17, environment 1, 30 idle sites in each design.
    n=10
    for links,dimension,flag in [
        (5*n+1,17**2*(2*17*17*18)**n*(n+1)*(n+2),n+2),
        (4*n+1,17**2*17**(2*n)*2**(n-1)*n*n*(n+1),n+1)]:
        D=links+1+30
        path=np.diag(np.ones(D-1),1)+np.diag(np.ones(D-1),-1)
        vals,U=np.linalg.eigh(path)
        avg=(U**2)@(U[0]**2)
        ready=1-F(2*links+1,2*(D+1))
        close(avg[links:].sum(),float(ready))
        # Publication permutation leaves a unique readable symbol per tally.
        moves=[(a,(b+a+1)%flag) for a in range(flag-1) for b in range(flag)]
        assert len(set(moves))==len(moves)
        assert all(moves[a*flag]==(a,a+1) for a in range(flag-1))
        print(f"N=10, {links} links, {D} sites, global dimension needs {(dimension*D-1).bit_length()} bits, ready {ready}")

if __name__=="__main__":
    prepare_and_test()
    bell_audit()
    attacks()
    registers()
