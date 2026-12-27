"""Small semidefinite optimization when the untouched check has a success floor."""
import cvxpy as cp
from sphere import *

def optimize(p,floor):
    J=cp.Variable((3,3),symmetric=True)
    H=np.eye(2)-3*J[:2,:2]
    c=(2-3*J[2,2])/5
    z=np.array([sqrt(p),sqrt(1-p)])
    k=np.array([sqrt(p),-sqrt(1-p)/3])
    tr=lambda A,y:cp.trace(A@np.outer(y,y))
    ok=tr(H,z)
    a=tr(H,k)+8*(1-p)*c/9
    b=tr(J,np.r_[k,sqrt(2*(1-p))/3])+2*(1-p)*c/3
    f=cp.Variable()
    cons=[H>>0,J>>0,c>=0,ok>=floor,ok+3*a>=4*f,ok+3*b>=4*f]
    pr=cp.Problem(cp.Maximize(f),cons)
    opt=pr.solve(solver='CLARABEL',tol_feas=1.e-9,tol_gap_abs=1.e-9,tol_gap_rel=1.e-9)
    assert pr.status=='optimal'
    assert max(np.max(x.violation()) for x in cons)<1.e-7
    Q=S@H.value@dag(S)+sum(t@J.value@dag(t) for t in T)+c.value*P2
    assert min(np.linalg.eigvalsh(Q))>-1.e-7
    close(np.trace(Q.reshape(2,8,2,8),axis1=0,axis2=2),np.eye(8)/2)
    psi=source(p)
    close(score(Q,psi),ok.value)
    close(angular(Q,psi,I,I)[0],a.value)
    close(angular(Q,psi,I,C)[0],b.value)
    assert value(p)-1.e-7<=opt<=.5000001
    return opt
if __name__=='__main__':
    print('Guarantee with a minimum untouched pass rate')
    print(' outside     100%       99%       95%       0%')
    for p in [.5,.7,.75,.8,.95,.999]:
        ls=[value(p)]+[optimize(p,t) for t in [.99,.95,0.]]
        assert min(np.diff(ls))>=-1.e-7
        print(f'{p:8.3f}',*(f'{x:.6f}' for x in ls))
