"""R330. Nearest-neighbour tape switched by one projector. NumPy only."""
from compare import paths, evolve, adj, alias_case, mismatch
from math import sqrt,pi
import numpy as np
def jacobi(m,gamma):
    j=np.arange(m)
    theta=(j+.5)*pi/m
    F=sqrt(2/m)*np.cos(np.outer(j,theta))
    F[0,:]=1/sqrt(m)
    volt=gamma*(1-np.cos(theta))
    h=np.ones(m-1)/2
    h[0]=1/sqrt(2)
    G=gamma*(np.eye(m)-np.diag(h,1)-np.diag(h,-1))
    assert np.allclose(F@F.T,np.eye(m)) and np.allclose((F*volt)@F.T,G)
    return volt,F,G
def tape(A,B,m=16,g=pi/2,gamma=1.):
    d=len(A)
    D,P=paths(A,B,g)
    volt,F,G=jacobi(m,gamma)
    E,U=np.linalg.eigh(D+volt[:,None,None]*P)
    X=np.eye(3*d,d)/sqrt(d)
    # (memory mode, eigenvalue, internal output, purifying label)
    coeff=(U.swapaxes(1,2)[:,:,:,None]*(U.conj().swapaxes(1,2)@X)[:,:,None,:])/sqrt(m)
    return E,F,coeff
def distribution(spec,t):
    E,F,c=spec
    v=(np.exp(-1j*t*E)[:,:,None,None]*c).sum(axis=1)
    r=np.sum(abs(np.einsum('jk,kab->jab',F,v))**2,axis=(1,2))
    assert np.isclose(sum(r),1.)
    return r
def cesaro(spec,tol=1e-9):
    # Numerical grouping for the listed models only.
    E,F,c=spec
    q=np.exp(-1j*E).ravel()
    ind=[i for i in range(len(q)) if np.linalg.norm(c.reshape(len(q),-1)[i])>1e-10]
    groups=[]
    while ind:
        s=ind[0]
        group=[i for i in ind if abs(q[s]-q[i])<tol]
        ind=[i for i in ind if i not in group]
        groups.append(group)
    m,b=E.shape
    sums=np.zeros((m,))
    for cluster in groups:
        H=sum(F[:,k//b,None,None]*c[k//b,k%b][None,:,:] for k in cluster)
        sums+=np.sum(abs(H)**2,axis=(1,2))
    assert np.isclose(sums.sum(),1.)
    return sums
def avg(spec,N):
    return sum(distribution(spec,t) for t in range(N))/N
def direct(A,B,m,t):
    D,P=paths(A,B,pi/2)
    _,_,G=jacobi(m,1.)
    H=np.kron(np.eye(m),D)+np.kron(G,P)
    d=len(A)
    y=evolve(H,t,np.eye(3*d*m,d)/sqrt(d))
    return np.sum(abs(y.reshape(m,3*d,d))**2,axis=(1,2))
if __name__=='__main__':
    rng=np.random.default_rng(33008)
    for size in (2,3,4,10,16,40):jacobi(size,1.)
    for d in range(1,6):
        for _ in range(6):
            A,B=alias_case(d,d,rng)
            m=7
            S=tape(A,B,m)
            assert np.allclose(distribution(S,1.234),direct(A,B,m,1.234))
            null=tape(A,A,m)
            assert np.isclose(distribution(null,83.)[0],1.)
    print('30 direct autonomous Hamiltonians and null tests passed.')
    print('Integer times, 24 sites. Mean chance of reaching 1, 4 and 12 marks.')
    A=np.zeros((1,1))
    B=np.array([[2*pi]])
    S=tape(A,B,24)
    r=cesaro(S)
    assert np.allclose(r,1/24)
    for n in [10,100,1000,10000]:
        y=avg(S,n)
        print('%5d'%n, *(f'{sum(y[j:]):.7f}' for j in (1,4,12)))
    print('limit',*(f'{sum(r[j:]):.7f}' for j in (1,4,12)))
    d=3
    A=np.diag([-2*pi/3,0.,2*pi/3])
    B=A+np.diag([2*pi,0.,0.])
    r=cesaro(tape(A,B,24))
    assert np.allclose(r[1:],1/72)
    print('One shifted energy among three. Long-run flag %.8f.'%sum(r[1:]))
    print('Noncommuting. Rotation, 100-tick hit, 1000-tick hit, long-run hit.')
    A=np.diag([0.,2*pi])
    for a in [1.,.2,.05,.01]:
        Q=np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]])
        B=Q@A@Q.T
        S=tape(A,B,8)
        r=cesaro(S,1e-10)
        assert np.allclose(r,1/8,atol=2e-6)
        print('%4.2f'%a,*(f'{1-avg(S,n)[0]:.7f}' for n in [100,1000]),f'{1-r[0]:.7f}')
    print('At zero rotation the flag stays blank for all times.')
