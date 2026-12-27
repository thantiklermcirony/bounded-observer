"""Direct channel tester for comparison with the reduced two- and fifteen-setting solutions."""
from frames import operators
from bell import *
import cvxpy as cp
import sphere,two,noisy
def event(O):
    return sum(outer(A.ravel()) for A in O)/len(O)
def solve(full,targets):
    T=cp.Variable((16,16),hermitian=True)
    rho=cp.Variable((4,4),hermitian=True)
    col=np.eye(4).ravel()
    val=cp.Variable()
    p=cp.Parameter()
    tau=cp.Parameter()
    tr=lambda A,X:cp.real(cp.trace(A@X))
    C0=[T>>0,rho>>0,cp.trace(rho)==1,tr(outer(phi(I)),rho)==p,
        T[:8,:8]+T[8:,8:]==cp.kron(I,rho)/2]
    if targets[0][1]==1:
        C0.append(T@col==cp.kron(np.eye(4),rho)@col)
    else:C0.append(tr(outer(col),T)>=tau)
    basislist=sum(operators(),[]) if full else [actions(I),actions(C)]
    C0.extend(tr(event(D),T)>=val for D in basislist)
    trial=cp.Problem(cp.Maximize(val),C0)
    for a,skip,ref in targets:
        p.value=a;tau.value=skip
        v=trial.solve(solver='SCS',eps=1.e-8,max_iters=60000)
        assert trial.status =='optimal'
        assert max(np.max(x.violation()) for x in C0)<2.e-6
        assert abs(v-ref)<2.e-6,(a,v,ref)
        print(f'{len(basislist):2d} settings at p={a:.3f}, skip floor {skip:.3f}.  Matched {ref:.6f} within 2e-6.',flush=True)
if __name__=='__main__':
    solve(False,[(p,1.,two.value(p)) for p in (.25,.625,.7,.75,.8,.95)])
    solve(True,[(p,1.,sphere.value(p)) for p in (.01,.1,.5,.65,.7,.75,.8,.95)])
    solve(True,[(p,t,noisy.optimize(p,t)) for p in (.7,.8,.95) for t in (.99,.95,0.)])
