"""Optional independent QuTiP + CVXPY replay. This file does not import probe.py."""
from math import pi,sqrt,sin
import warnings
import numpy as np
import cvxpy as cp
with warnings.catch_warnings():
    warnings.filterwarnings("ignore", "matplotlib not found: Graphics will not work.")
    import qutip as qt

X,Z,I=qt.sigmax(),qt.sigmaz(),qt.qeye(2)
def site(op,k):return qt.tensor(*[op if k==j else I for j in range(4)])
def dynamics(shared,dt):
    # Two visible sites then two hidden sites. The idle fifth site is omitted.
    S=site(Z,2)
    L=site(X,2) if shared else site(Z,3)
    F=(site(Z,0)*(S+L)+site(Z,1)*(S-L))/4+(site(X,0)-site(X,1))/(2*sqrt(3))
    return (2j*pi*dt*F).expm()

def reduced(U):
    # Construct the Choi state by propagating two Bell pairs and tracing out
    # both hidden qubits. The input reference precedes the output.
    v=sum(qt.tensor(qt.basis(2,i),qt.basis(2,j),qt.basis(2,i),qt.basis(2,j))
          for i in range(2) for j in range(2))/2
    joint=qt.tensor(v.proj(),I/2,I/2)
    gate=qt.tensor(I,I,U)
    return 4*(gate*joint*gate.dag()).ptrace([0,1,2,3]).full()

def best(diff):
    # Binary channel tester including arbitrary reference-assisted inputs.
    rho=cp.Variable((4,4),hermitian=True)
    E=cp.Variable((16,16),hermitian=True)
    cap=cp.kron(rho,np.eye(4))
    task=cp.Problem(cp.Maximize(cp.real(cp.trace(E@diff))),
                    [rho>>0,cp.trace(rho)==1,E>>0,cap-E>>0])
    task.solve(solver="SCS",eps=1e-9,max_iters=75000,verbose=False)
    assert task.status=="optimal"
    assert abs(np.trace(rho.value)-1)<1e-7
    assert min(np.linalg.eigvalsh(m).min() for m in (rho.value,E.value,cap.value-E.value))>-1e-7
    return task.value
def run():
    T=sqrt(3)/2
    phi=(qt.basis(2,0)+qt.basis(2,1)).unit()
    target=qt.tensor(Z*phi,Z*phi).proj()
    origin=qt.tensor(phi.proj(),phi.proj(),I/2,I/2)
    print("QuTiP",qt.__version__,"CVXPY",cp.__version__)
    print("pieces   kept gap    short-step gap   best reset gap   best reset decision")
    for n in [1,2,3,4,8,16,32,64]:
        gate=[dynamics(k,T/n) for k in (False,True)]
        kept=[]
        for U in gate:
            # No change of state between steps. Propagate the full system.
            state=origin
            for _ in range(n):state=U*state*U.dag()
            kept.append(qt.expect(target,state.ptrace([0,1])))
        assert np.max(abs(np.array(kept)-[0,1]))<1e-11
        diff=reduced(gate[1])-reduced(gate[0])
        one=sin(pi/(2*n))**6
        # An independent numerical optimization checks the single-use factor.
        if n<=8:assert abs(best(diff)-one)<1e-7
        # Measure -- and start the next trial on a fresh pair. The event
        # that at least one pair reversed distinguishes the two hypotheses.
        scores=[]
        for U in gate:
            p=qt.expect(target,(U*origin*U.dag()).ptrace([0,1]))
            scores.append(1-(1-p)**n)
        gap=1-(1-one)**n
        assert abs(scores[1]-scores[0]-gap)<1e-12
        print("%3d      %.7f    %.9g    %.9g    %.9f"%(n,kept[1]-kept[0],one,gap,(1+gap)/2))
    print("5 one-step tester optima within 1e-7. Eight retained and reset comparisons passed.")
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    run()
