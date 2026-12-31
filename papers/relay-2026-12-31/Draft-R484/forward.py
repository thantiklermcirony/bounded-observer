"""Check the arbitrary forward clock with explicit alternating tensors."""
import numpy as np
from clock import operator, contract, limit


def test(name, gates, weights, sectors, k):
    d = len(gates[0])
    assert len(weights)==len(gates) and min(weights)>0 and abs(sum(weights)-1)<1e-12
    M = sum(w*np.kron(g,g.conj()) for g,w in zip(gates,weights))
    I = np.eye(d*d)
    u,s,vh = np.linalg.svd(M-I)
    fixed = vh.conj().T[:,s<1e-10]
    assert fixed.shape[1]==sum(m*m for n,m in sectors)
    P = fixed@fixed.conj().T
    rho = np.linalg.norm(M-P,2)
    h = float(limit(sectors,k))
    a = operator(d,k)
    assert abs(contract(a,P,True)-h)<1e-10

    def squared(q):
        # Direct propagation and swap contraction by matrix trace
        y = a
        r = 2*k-1
        for j in range(r):
            x = np.moveaxis(y,[j,j+r],[0,1])
            y = np.moveaxis((q@x.reshape(d*d,-1)).reshape(x.shape),[0,1],[j,j+r])
        z = y.reshape(d**r,-1)
        pair = (-1)**(k-1)*(z*z.T).sum()/np.vdot(a,a)
        ret = contract(a,q.conj().T@q,True)
        assert abs(pair-ret)<1e-9 and ret>=h-1e-9
        return ret

    values,raw = [],[]
    for t in range(9):
        q = np.linalg.matrix_power(M,t)
        raw.append(contract(a,q,True))
        values.append(squared(q))
        if t:
            assert values[-1]<=values[-2]+1e-9
            assert values[-1]<=h+(1-h)*rho**(4*t)+1e-9
    # Energy minimization is unnecessary. Check the polynomial on the complement.
    W = vh.conj().T[:,s>=1e-10]
    coeff = np.poly(W.conj().T@M@W).real
    Q = np.zeros_like(I,dtype=complex)
    for c in coeff/sum(coeff):
        Q = Q@M+c*I
    assert np.linalg.norm(Q-P)<1e-7 and abs(squared(Q)-h)<1e-8
    squared(2*I-M)
    print(name,'k',k,'| nonnormal',np.linalg.norm(M.T.conj()@M-M@M.T.conj())>1e-9)
    print('  raw first three',*[format(x,'.6f') for x in raw[:3]])
    print('  norm first three',*[format(x,'.6f') for x in values[:3]],'| projected',str(limit(sectors,k)))
    return raw,values


if __name__=='__main__':
    I = np.eye(2)
    X = I[::-1]
    Z = np.diag([1,-1])
    raw,v = test('negative return',[I,X,Z,X@Z],[.04,.32,.32,.32],[(2,1)],2)
    assert raw[1]<0<raw[2]
    s = np.eye(3)[[1,2,0]]
    t = np.eye(3)[[1,0,2]]
    for k in [2,3]:
        test('biased forward',[np.eye(3),s,t],[.3,.48,.22],[(1,1),(2,1)],k)
    test('repeated sector',[np.eye(4),np.kron(X,I),np.kron(Z,I)],[.2,.5,.3],[(2,2)],2)
    raw,v = test('periodic',[s],[1.],[(1,1)]*3,2)
    assert min(v)>1-1e-9
    print('All forward-clock checks passed.')
