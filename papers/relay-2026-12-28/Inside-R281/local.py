"""Four preparation labels. Two local arms. No external entangled reference.
All probability statements below concern synthetic inputs and ideal measurements.
"""
from witness import score,t
from steer import close,cn,adj
import numpy as np
from math import sqrt
from scipy.stats import beta
I=np.eye(4)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
ps=np.array([0,1,1,0])/sqrt(2)
plus=np.ones(4)/2
uniform=np.ones(3)/sqrt(3)
wrong=(3*I-np.kron(X,X)-np.kron(Y,Y)+np.kron(Z,Z))/6
Q=[I-np.outer(I[0],I[0]),I-np.outer(ps,ps),I-np.outer(I[3],I[3]),I-np.outer(plus,plus)]
def measure(F):
    y=[F[:,0],F[:,1],F[:,2],F@uniform]
    q=[np.vdot(v,p@v).real for p,v in zip(Q,y)]
    err=(q[0]+np.vdot(y[1],wrong@y[1]).real+q[2]+q[3])/4
    l,d,_=score([F],[np.zeros(3)])
    r=np.linalg.norm(F)**2/4
    close(l+d,4*r)
    assert d<=(3+sqrt(6))*sum(q)+1e-9
    assert d<=33*err+1e-9
    return r,err
def fixed_local(n,basisAB,error,aa,alpha=.05):
    # Error may overlap basisAB. Counts are unconditional on all starts.
    assert min(basisAB,error,aa)>=0 and max(basisAB+aa,error)<=n
    e=alpha/3
    lo=lambda x:0. if x==0 else beta.ppf(e,x,n-x+1)
    hi=lambda x:1. if x==n else beta.isf(e,x+1,n-x)
    return 4*lo(basisAB)-1353*hi(error)-3072*hi(aa)-.25
def main():
    close(wrong,(2/3)*Q[1])
    E=np.eye(3)
    W=sum(np.kron(np.outer(x,x),p) for x,p in zip([*E,uniform],Q))
    d,V=np.linalg.eigh(W)
    close(d[0],0.)
    close(d[1],1-sqrt(2/3))
    close(abs(np.vdot(V[:,0],t.T.reshape(-1))),1.)
    close(np.array(measure(t)),[.25,0.])
    rng=np.random.default_rng(28109)
    for j in range(1000):
        F=cn(rng,4,3)
        measure(t+10**rng.uniform(-5,0)*F)
    # Construct real orthogonal rotations on the Gaussian frame for a full test.
    J=np.fliplr(np.diag([1,-1,1,-1,-1,1,-1,1])).astype(complex)
    A=(np.eye(8)+J)/2+1j*(np.eye(8)-J)/2
    for _ in range(300):
        O=np.linalg.qr(rng.normal(size=(8,8)))[0]
        O[:,0]*=np.linalg.det(O)
        U=A@O@adj(A)[:,1:4]
        close(U.T@J@U,0.)
        r,err=measure(U[2:6])
        aa=np.linalg.norm(U[1])**2/4
        assert 4*r<=1353*err+3072*aa+.25+1e-9
    print('Single kernel direction and gap %.9f. Pauli disagreement operator verified.'%d[1])
    print('1000 perturbed output maps and 300 Gaussian frames. Ideal local probability 0.25, error 0.')
    print('Synthetic starts, basis AB, wrong, basis AA and 95 percent lower margin')
    for n,r,b,a in [(20000,5000,0,0),(30000,7500,0,0),(30000,7500,1,2),
                    (100000,25000,3,2),(100000,25000,30,10)]:
        print(n,r,b,a,'%.7f'%fixed_local(n,r,b,a))
    assert fixed_local(20000,5000,0,0)<0 and fixed_local(30000,7500,0,0)>0
    assert fixed_local(30000,7500,1,2)<0
if __name__=='__main__': main()
