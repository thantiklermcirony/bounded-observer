"""Static reverse paths. Full calibration block verified separately on its invariant line."""
import numpy as np
from scipy.linalg import expm
from device import local,alt
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
I=np.eye(2)
rng=np.random.default_rng(33944)
def close(x,y):
    assert np.linalg.norm(x-y)<5e-10
def move(orders,t):
    d=len(orders[0])
    K=np.zeros((4*d,4*d),complex)
    for j,A in enumerate(orders):
        K[j*d:(j+1)*d,(j+1)*d:(j+2)*d]=A
    return expm(-1j*t*(K+K.conj().T))[-d:,:d]
def point(v,mixed,t,report):
    d=4
    U=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    J=Z if mixed else I
    ops=np.array([np.kron(X,I),np.kron(Y,I),np.kron(Z,J)])
    A=alt(d)
    K=[]
    for a,offset in zip(v,[.45,-.62,1.17]):
        h=U@np.einsum('i,ijk->jk',a,ops)@U.conj().T+offset*np.eye(d)
        S=sum(local(h,j,d,d) for j in range(d))
        close(S@A,d*offset*A)
        K.append(h-offset*np.eye(d))
    lengths=np.linalg.norm(v,axis=1)
    G=(v@v.T)/np.outer(lengths,lengths)
    chain=move([np.array([[s]]) for s in lengths],t)[0,0]
    W=(move(K,t)-move(K[::-1],t))/2
    pred=abs(chain)**2*np.linalg.det(G)
    close(W.conj().T@W,pred*np.eye(d))
    final=(W@A.reshape(d,-1)).reshape([d]*d)
    success=np.linalg.norm(final)**2
    close(success,pred)
    if success<1.e-13:return
    sym=np.linalg.norm((final+final.swapaxes(0,1))/2)**2/success
    full=abs(np.vdot(A,final.ravel()))**2/success
    close(sym,2/3 if mixed else 0)
    close(full,0 if mixed else 1)
    if report:print('mixed %d  det G %.7f  arrival-minus %.7f  symmetric %.7f  full return %.7f'%(mixed,np.linalg.det(G),success,sym,full))
for v in [np.eye(3),np.array([[1,.5,.2],[.2,1,.4],[0,.1,.7]])]:
    for m in (False,True):point(v,m,3,True)
for _ in range(64):
    v=np.eye(3)+rng.normal(size=(3,3))*.3
    t=rng.uniform(.8,3.7)
    for m in (False,True):point(v,m,t,False)
print('132 path tests. Common calibration line, skew directions, phases and swap probabilities passed.')
