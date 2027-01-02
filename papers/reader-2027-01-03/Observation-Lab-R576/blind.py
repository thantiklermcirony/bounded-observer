"""Two falsifiable control tests for modular measurements. Purely synthetic."""
from functools import reduce
from itertools import combinations
import numpy as np
from scipy.linalg import expm, eigh

I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.])

def op(n, sites):
    return reduce(np.kron, [sites.get(i,I) for i in range(n)])

def partial(rho, keep, n=5):
    order = list(keep)+[i for i in range(n) if i not in keep]
    a,b = 2**len(keep), 2**(n-len(keep))
    t = rho.reshape([2]*2*n).transpose(order+[i+n for i in order])
    return np.einsum('abcb->ac',t.reshape(a,b,a,b))

def mod(rho):
    d,w = eigh(rho)
    assert min(d)>0
    return (w*(-np.log(d)))@w.conj().T

def blind():
    # Every proper subset has at most one full Pauli string.
    S=[s for m in range(1,6) for s in combinations(range(5),m)]
    A=op(5,{0:X,1:X,2:X})
    ref=None
    print("Five qubits. Angle, RMS commutator, simpler XXX readout, global purity")
    for deg in [0,15,30,45,60,75,90,180]:
        t=np.deg2rad(deg)
        B=op(5,{2:np.cos(t)*X+np.sin(t)*Z,3:X,4:X})
        rho=(np.eye(32)+0.4*(A+B))/32
        assert np.min(eigh(rho,eigvals_only=True))>0
        assert abs(np.trace(rho)-1)<1e-13
        red={s:partial(rho,s) for s in S}
        if ref is None: ref=red
        for s in S:
            if len(s)<=2:
                np.testing.assert_allclose(red[s],np.eye(2**len(s))/2**len(s),atol=1e-13)
            if len(s)<5:
                np.testing.assert_allclose(eigh(red[s],eigvals_only=True),eigh(ref[s],eigvals_only=True),atol=1e-13)
            assert abs(np.trace(red[s]@red[s])-np.trace(ref[s]@ref[s]))<1e-13
        L=np.kron(mod(red[0,1,2]),np.eye(4))
        R=np.kron(np.eye(4),mod(red[2,3,4]))
        score=np.linalg.norm(L@R-R@L,'fro')/np.sqrt(32)
        simpler=np.trace(rho@op(5,{2:X,3:X,4:X}))
        assert abs(score-2*np.arctanh(.4)**2*abs(np.sin(t)))<1e-12
        assert abs(simpler-.4*np.cos(t))<1e-12
        print('%3d   %.10f   % .10f   %.8f'%(deg,score,simpler,np.trace(rho@rho)))
    print('All 15 one/two-site states, 30 proper spectra and 31 purities agree.')
    print('This is a separation from specific summaries only. A known-axis triple also distinguishes 0 and 90.')

def corners():
    edges = [(u,v) for u in range(9) for v in (u+1,u+3) if v<9 and (v==u+3 or u%3<2)]
    H = -sum(op(9,{i:Z,j:Z}) for i,j in edges)-3.044*sum(op(9,{i:X}) for i in range(9))
    psi = np.kron(eigh(H,subset_by_index=[0,0])[1][:,0],[1.,0.])
    corners = [0,2,8,6]
    def x_read(v):
        return np.array([np.vdot(v,np.flip(v.reshape([2]*10),axis=i).ravel()).real for i in corners])
    def core(v):
        mat=v.reshape([2]*10).transpose([1,3,4,5,7]+corners+[9]).reshape(32,32)
        return mat@mat.conj().T
    baseline=x_read(psi)
    print('Paper 4 control. Corner X reference',baseline)
    U=expm(-.65j*(np.kron(X,Y)+np.kron(Z,Z)))
    for c in corners:
        order=[c,9]+[i for i in range(9) if i!=c]
        v=psi.reshape([2]*10).transpose(order).reshape(4,256)
        state=(U@v).reshape([2]*10).transpose(np.argsort(order)).ravel()
        np.testing.assert_allclose(core(state),core(psi),atol=1e-13)
        pred=baseline.copy()
        pred[corners.index(c)]*=np.cos(1.3)
        xx=x_read(state)
        np.testing.assert_allclose(xx,pred,atol=1e-12)
        guess=corners[np.argmax(abs(xx-baseline))]
        print('Actual',c,'readings',xx,'guess',guess)
        assert c==guess
    print('4/4 with corner X means alone and direct corner access. No finite-shot claim.')

if __name__=='__main__':
    blind()
    corners()
