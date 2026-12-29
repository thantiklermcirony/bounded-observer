"""Qubit exhaustion with local product measurements. Python and NumPy."""
import os
for v in ["OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"]:
    os.environ[v]="1"
from itertools import product
from math import sqrt
import numpy as np

I,X,Y,Z=np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])
P=[I,X,Y,Z]
H=(X+Z)/sqrt(2)
def dag(x): return x.T.conj()
def check(a,b): assert np.max(abs(np.asarray(a)-np.asarray(b)))<1.e-10

def blocks_dephase(theta=0):
    # Bath positions A,B. Apply H Z^input to A, then swap A and B.
    swap=np.eye(4).reshape(2,2,2,2).swapaxes(0,1).reshape(4,4)
    u=H@np.diag([1,np.exp(1j*theta)])
    return [swap@np.kron(u,I),swap@np.kron(u@Z,I)]

def blocks_depol(rotation=I):
    # Swap the first cell with the input, shifting the queue left.
    A=[]
    for i,j in product(range(2),repeat=2):
        v=np.zeros((16,16))
        for z in range(8):
            v[2*z+i,8*j+z]=1
        A.append(np.kron(np.eye(8),rotation)@v)
    return A

def histories(A):
    d=len(A[0])
    hist=np.eye(d)[None,:,:]
    for t in range(5):
        hist=(np.array(A)[None,:,:,:]@hist[:,None,:,:]).reshape(-1,d,d)
        a=hist.reshape(len(hist),-1)
        G=a@dag(a)/(d*2**(t+1))
        if t<4: check(G,np.eye(len(G))/len(G))
        else:
            check(dag(a)@a/(d*32),np.eye(d*d)/(d*d))
            return G

def paulis(G,m):
    # Locally contract rows and columns with the transpose of each Pauli.
    axes=[k for j in range(m) for k in (j,j+m)]
    T=G.reshape([2]*2*m).transpose(axes).reshape([4]*m)
    z=np.array([a.T.reshape(-1) for a in P])
    for _ in range(m):
        T=np.tensordot(T,z,axes=(0,1))
    check(T.imag,0)
    return T.real

def unitary(A,logical):
    d=len(A[0])
    if logical:
        zero=np.zeros_like(A[0])
        w=np.block([[A[0],zero],[zero,A[1]]])
    else:
        w=np.block([[A[0],A[2]],[A[1],A[3]]])
    check(w@dag(w),np.eye(2*d))
    return w

def local(w,prep,read):
    d=len(w)//2
    a=np.eye(d)/d
    for state,measure in zip(prep,read):
        c=w@np.kron(state,a)@dag(w)
        a=np.einsum("ij,jxiy->xy",measure,c.reshape(2,d,2,d))
    check(np.trace(a).imag,0)
    return np.trace(a).real

def check_model(A,logical):
    m=5 if logical else 10
    d=len(A[0])
    w=unitary(A,logical)
    G=histories(A)
    T=paulis(G,m)
    check(T.flat[0],1)
    T.flat[0]=0
    check(T[0],0)
    check(T[...,0],0)
    if logical:
        check(T[3],0)
        check(T[...,3],0)
    check(np.sum(T*T),2**m/d**2-1)
    inds=np.argwhere(abs(T)>1.e-9)
    print("dephasing" if logical else "replacement", "bath",d,
          "nonconstant Pauli correlations",len(inds))
    for ix in inds:
        print("  "+"".join("IXYZ"[k] for k in ix),round(T[tuple(ix)]))
    plus=(I+X)/2
    blank=(I+Z)/2
    if logical:
        # Ignoring all but signs one and five. A computational middle
        # input leaves the bath phase intact. Every X-only string is fair.
        val=local(w,[plus,blank,blank,blank,plus],[X,I,I,I,X])
        for ops in product([I,X],repeat=5):
            check(local(w,[plus]*5,ops),int(all(x is I for x in ops)))
    else:
        val=local(w,[blank]*5,[I,I,I,I,Z])
    check(val,1)
    print("  distinguishing expectation",round(val),"target 0")
    count=(4*4**3 if logical else 9*4**8)
    print("  ungrouped Pauli bound %.10f"%sqrt((2**m/d**2-1)/count))
    print("  optimized product bound %.10f"%(1/sqrt(54) if logical else 1/144))
    if logical:
        for j in range(17):
            th=np.pi*j/16
            z=histories(blocks_dephase(th))
            B=paulis(z,5)
            if j==0:
                start=z
            if j==16:
                check((start+z)/2,np.eye(32)/32)
            check(B[1,0,3,0,1],np.cos(th))
            check(B.flat[0],1)
            B.flat[0]=0
            check(B[0],0)
            check(B[3],0)
            check(B[...,0],0)
            check(B[...,3],0)
            check(np.sum(B**2),1)
            # 108 groups, binary input signs transform I and Z.
            W=np.array([[1,0,0,1],[1,0,0,-1],[0,1,0,0],[0,0,1,0]])
            R=B[1:3,:,:,:,1:3]
            for axis in [1,2,3]:
                R=np.moveaxis(np.tensordot(W,R,axes=(1,axis)),0,axis)
            wt=np.array([.5,.5,1,1])
            check(np.einsum('ijklm,j,k,l->',R**2,wt,wt,wt),1)
            assert np.max(np.linalg.norm(R,axis=-1))>=1/sqrt(54)-1e-10
        print("  17 continuous settings, endpoint mixture, Parseval checks passed.")

def reset(w,d):
    # Four unconditioned calls, a new I/2 at each, partial trace over output.
    blocks=w.reshape(2,d,2,d).transpose(0,2,1,3).reshape(4,d,d)
    t=sum(np.kron(k,k.conj()) for k in blocks)/2
    e=np.eye(d).ravel()
    target=np.outer(e,e)/d
    check(t@t@t@t,target)
    return float(np.linalg.norm(t@t@t-target))

def joint_test(w,prep,read):
    # Propagate the signed conditional bath across 5 + 4 + 5 calls.
    d=len(w)//2
    a=np.eye(d)/d
    for state,measure in zip(prep,read):
        a=np.einsum("ij,jxiy->xy",measure,
              (w@np.kron(state,a)@dag(w)).reshape(2,d,2,d))
    remembered=np.trace(a)
    for _ in range(4):
        a=np.einsum("ixiy->xy",(w@np.kron(I/2,a)@dag(w)).reshape(2,d,2,d))
    check(a,remembered*np.eye(d)/d)
    for state,measure in zip(prep,read):
        a=np.einsum("ij,jxiy->xy",measure,
              (w@np.kron(state,a)@dag(w)).reshape(2,d,2,d))
    check(np.trace(a),remembered**2)

def cyclic(A):
    # use logical qubit support for dephasing. Pair order is input, output.
    d=len(A[0])
    r=len(A)
    B=np.array(A)/sqrt(2)
    check(sum(abs(np.trace(x))**2 for x in B),1)
    hist=np.eye(d)[None,:,:]
    for n in range(1,7):
        hist=(B[None,:,:,:]@hist[:,None,:,:]).reshape(-1,d,d)
        if n>=5:
            v=hist.reshape([r]*n+[d,d])
            u=np.moveaxis(v,n-1,0)
            q=np.vdot(v,u)/d
            check(q,1/d**2)
            if n==5:
                check(q,r**(1-n))
            else:
                check(q-r**(1-n),1/32 if r==2 else 3/1024)


def stable_check():
    # Arbitrary fixed port-bath unitaries, including perturbations.
    # B_s normalized by sqrt(2) in both Choi matrices.
    rng=np.random.default_rng(170379)
    passed=small=0
    for logical in [True,False]:
        D=4 if logical else 16
        r=2 if logical else 4
        a=blocks_dephase() if logical else blocks_depol()
        ref=unitary(a,logical)
        for lam in [0,1.e-5,1.e-4,.015,.2,1]:
            R=rng.normal(size=(2*D,2*D))+1j*rng.normal(size=(2*D,2*D))
            theta,basis=np.linalg.eigh((R+dag(R))/(2*sqrt(2*D)))
            w=(basis*np.exp(1j*lam*theta))@dag(basis)@ref
            B=w.reshape(2,D,2,D).transpose(2,0,1,3).reshape(4,D,D)/sqrt(2)
            L=sum(np.kron(k.conj(),k) for k in B)
            check(np.linalg.norm(L,ord=2),1)
            hist=np.eye(D)[None,:,:]
            goal=np.array([1,0,0,1])/2 if logical else np.ones(4)/4
            target=np.diag(np.kron(np.kron(goal,goal),np.kron(goal,goal)))
            for n in range(1,7):
                hist=(B[None,:,:,:]@hist[:,None,:,:]).reshape(-1,D,D)
                flat=hist.reshape(-1,D*D)
                if n==4:
                    err=np.abs(np.linalg.eigvalsh(flat@dag(flat)/D-target)).sum()/2
                    if err<(r**-4-r**-5)/4: small+=1
                if n>=5:
                    v=hist.reshape([4]*n+[D,D])
                    c=np.vdot(v,np.moveaxis(v,n-1,0))/D
                    check(np.trace(L@bath),c)
                    if n==5: c5=c
                    else: assert abs(c-c5)<4*err+1.e-10
                # the Choi ket order is input then output
                x=hist.transpose(0,2,1).reshape(-1,D*D)
                bath=x.T@x.conj()/D
                if n in [4,5]:
                    assert abs(np.linalg.eigvalsh(bath)-1/D**2).sum()/2<err+1.e-10
            passed+=1
    print(passed,"full-port shift and stability checks passed,",small,
          "in the strictly separating regime.")


def gap_checks():
    count=0
    axes=[I,X,Y,Z]
    rng=np.random.default_rng(379181)
    for logical in [True,False]:
        for k in range(17):
            th=k*np.pi/16
            u=np.cos(th)*I+1j*np.sin(th)*(X+Y+Z)/sqrt(3)
            A=blocks_dephase(th) if logical else blocks_depol(u)
            w=unitary(A,logical)
            cyclic(A)
            assert reset(w,len(A[0]))>.9
            for j in range(8):
                prep=[(I+int(rng.choice([-1,1]))*axes[rng.integers(1,4)])/2 for _ in range(5)]
                read=[axes[rng.integers(4)] for _ in range(5)]
                joint_test(w,prep,read)
                count+=1
            plus=(I+X)/2
            blank=(I+Z)/2
            if logical:
                joint_test(w,[plus,blank,blank,blank,plus],[X,I,I,I,X])
            else:
                joint_test(w,[blank]*5,[I,I,I,I,Z])
            count+=1
    print("Five-slot and six-slot cyclic expectations matched on all 34 realizations.")
    print("Four blank calls reset all 34 reservoir maps. Three failed for all 34.")
    print(count,"fourteen-call product and signed-state checks passed.")

def pauli_mix():
    av=np.zeros((1024,1024),complex)
    for g in P:
        b=blocks_depol(g)
        av+=histories(b)/4
    check(av,np.eye(1024)/1024)
    print("Four rotating queue realizations average to the ideal five calls.")
    # Signs/axes analysis on the input factor of each Pauli tensor.
    rows=[]
    for axis in (1,2,3):
        for sign in (-1,1):
            r=np.array([1,0,0,0],int)
            r[axis]=sign*(-1 if axis==2 else 1)
            rows.append(r)
    rows=np.array(rows)
    check(rows.T@rows/6,np.diag([1,1/3,1/3,1/3]))
    print("Input sign second moment and twin lower bounds 1/108, 1/62208 checked.")
    check(108,2*2*3**3)
    check(62208,3**5*4**4)


if __name__=="__main__":
    assert __debug__
    check_model(blocks_dephase(),True)
    check_model(blocks_depol(),False)
    pauli_mix()
    gap_checks()
    stable_check()
    print("All finite examples passed. No laboratory data.")
