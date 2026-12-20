"""An indistinguishable pair for any six preselected momenta.
The exact argument is in the paper. This pilot uses floating point arithmetic.
"""
import numpy as np
import csv
from itertools import combinations

X = np.array([[0,1],[1,0]],complex)
Y = np.array([[0,-1j],[1j,0]],complex)
Z = np.diag([1.,-1.])
I2, I4 = np.eye(2),np.eye(4)
P = np.stack([X,Y,Z])
def pauli(v): return np.einsum("i,ijk->jk",v,P)
def right_null(A):
    return np.linalg.svd(A,full_matrices=True)[2][-1]
def construct(points,eps=.12):
    # Split homogeneous coordinates x into (t,y) along x_1 and orthogonal to x_1.
    z = np.column_stack((np.ones(6),points))
    O = np.linalg.qr(z[0,:,None],mode='complete')[0].T
    coords = z @ O.T
    W = np.eye(4)[1:]
    con = []
    for x in coords[1:]:
        a,b,c = W@x
        con.extend(np.kron(np.array([[0,-c,b],[c,0,-a],[-b,a,0]]),x))
    V = right_null(np.vstack((con,W.ravel()))).reshape(3,4)
    assert np.linalg.norm(V.ravel()@W.ravel())<2e-12
    assert max(np.linalg.norm(np.cross(W@x,V@x)) for x in coords)<2e-11*(1+np.linalg.norm(z)**2)
    # Implicit normalization: top row of aa^T determined by I-e^2 V^T S V.
    S=np.eye(3)
    for _ in range(24):
        R=np.eye(4)-eps**2*V.T@S@V
        a=R[0]/np.sqrt(R[0,0])
        S=R[1:,1:]-np.outer(a[1:],a[1:])
    L=np.linalg.cholesky(S).T
    assert np.linalg.norm(np.outer(a,a)+W.T@S@W+eps**2*V.T@S@V-np.eye(4))<1e-12
    standard=lambda x: x[0]*np.kron(Z,I2)+np.kron(X,pauli(x[1:]))
    def alt(x):
        t=O@x
        return ((a@t)*np.kron(Z,I2)+np.kron(X,pauli(L@W@t))
                -eps*np.kron(Y,pauli(L@V@t)))
    G=np.array([alt(x) for x in np.eye(4)])
    A=np.vstack([np.kron(I4,H)-np.kron(H.T,I4) for H in G])
    assert np.linalg.matrix_rank(A,tol=1e-9)==15
    # Uniform positive gap by comparison with the undeformed orthogonal pencil.
    diff=np.array([alt(x)-standard(O@x) for x in np.eye(4)])
    assert np.linalg.norm(diff)<.5
    def stats(x):
        H=alt(x)
        r2=x@x
        Q=H@H
        z1=O@x
        cross=np.cross(L@W@z1,L@V@z1)
        np.testing.assert_allclose(Q,r2*I4+2*eps*np.kron(Z,pauli(cross)),rtol=3e-12,atol=2e-11)
        delta=np.linalg.norm(Q-r2*I4)**2/4
        spec=np.max(abs(np.linalg.eigvalsh(H)-np.linalg.eigvalsh(standard(x))))
        return float(delta),float(spec)
    samples=np.array([stats(x) for x in z])
    assert samples[:,0].max()<1e-19 and samples[:,1].max()<5e-12
    seven=[np.zeros(3),*np.eye(3),*(a+b for a,b in combinations(np.eye(3),2))]
    test=np.array([stats(np.r_[1.,p]) for p in seven])
    assert test[:,0].max()>1e-8
    return samples.max(axis=0),test[:,0]

def main():
    rng=np.random.default_rng(12102026)
    r=np.eye(3)
    stencil=np.array([np.zeros(3),*r,*(a+b for a,b in combinations(r,2))])
    examples=[np.delete(stencil,i,axis=0) for i in range(7)]
    examples += [np.zeros((6,3)),np.linspace([0,0,0],[1,2,3],6)]
    examples += [rng.normal(size=(6,3)) for _ in range(91)]
    rows=[]
    for i,points in enumerate(examples):
        (defect,spec),v=construct(points)
        if i<7: assert v[i]>1e-8
        rows.append([i,format(defect,'.5g'),format(spec,'.5g'),int(np.argmax(v)),format(max(v),'.10g')])
    with open('six.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['set','largest_six_variance','max_spectrum_error','best_seventh_index','best_seventh_variance']);w.writerows(rows)
    print('PASS',len(rows),'six-setting designs, including each omission, repeated and collinear points.')
    print('Worst spectrum discrepancy on 600 probes',max(float(x[2]) for x in rows))
    print('Smallest detected maximum variance on seven-point design',min(float(x[4]) for x in rows))
if __name__=='__main__':main()
