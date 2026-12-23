"""Static flag tests. Python 3.12 with NumPy. All examples use the sign of R43."""
import numpy as np
from math import pi,sqrt
from functools import reduce

def tensor(*m):
    return reduce(np.kron,m)

X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
I=np.eye(2)
g=1/(2*sqrt(3))
c=1/(2*sqrt(2))
plus=np.ones(2)/sqrt(2)
minus=Z@plus

def fields(m,n):
    return g+np.arange(m)/(32*m), -g+np.arange(n)/(32*66*m*n)

def matrix(a,b):
    return np.array([[0,c,c,0],[c,-2*a,0,c],[c,0,-2*b,-c],[0,c,-c,-2*(a+b)]])

def projector(k):
    return np.eye(k)-np.ones((k,k))/k

def energy_check(m,n,full=False):
    a,b=fields(m,n)
    ev,rot=np.linalg.eigh(np.array([matrix(x,y) for x in a for y in b]))
    assert abs(ev).max()<1
    assert abs(ev-np.array([-3*g,-g,g,3*g])).max()<.125
    gap=np.min(np.diff(np.sort(ev.ravel())))
    assert gap>=1/(34848*m*n)
    for neg in ([1,3],[2,3]):
        assert np.sum(rot[:,neg,:]**2,axis=1).min()>=1/33
    p=(1-1/m)*(1-1/n)
    print('m,n = %2d,%2d   min gap %.9g   limiting detection %.9f   success %.9f'%(m,n,gap,p,(1+p)/2))
    if full:
        # Integrate exactly in the eigenbasis for windows at different offsets.
        # v[label,energy,visible basis] is the corresponding projected vector.
        v=np.swapaxes(rot,1,2)*rot[:,0,:,None]
        e=ev.ravel()
        F=tensor(projector(m),projector(n))
        for start,L in [(0,500),(13000,1e5),(0,1e6),(5e5,1e7)]:
            freq=e[:,None]-e[None,:]
            gram=v.reshape(-1,4)@v.reshape(-1,4).T
            z=np.exp(2j*pi*freq*(start+L/2))*np.sinc(freq*L)*gram/(m*n)
            rho=z.reshape(m*n,4,m*n,4).sum(axis=(1,3))
            assert abs(np.trace(rho)-1)<1e-10
            got=np.trace(F@rho).real
            bound=12*p/(pi*gap*L)
            assert abs(got-p)<bound+1e-10
            print(' window [%g,%g]   P(hit|Q) %.9f   bound on absolute error %.6g'%(start,start+L,got,bound))

def direct():
    # Form the full two-data, two-hidden, two-flag matrix in the physical basis.
    # Use a coherent purification on a four-dimensional external reference.
    rng=np.random.default_rng(44)
    h=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    h=h/np.linalg.norm(h)
    inp=tensor(plus,plus).reshape(4,1,1)*h[None,:,:]
    init=np.repeat(inp.reshape(16,1,4),4,axis=1).reshape(64,4)/2
    a,b=fields(2,2)
    for q in (False,True):
        S=tensor(Z,I)
        T=tensor(X,I) if q else tensor(I,Z)
        H=(tensor(Z,I,S+T)+tensor(I,Z,S-T))/4
        H=tensor(H,np.eye(4))+tensor(X-I,I,np.eye(4),np.diag(a),I)+tensor(I,X-I,np.eye(4),I,np.diag(b))
        e,U=np.linalg.eigh(H)
        small=[np.linalg.eigh(matrix(x,y)) for x in a for y in b]
        F=tensor(projector(2),projector(2))
        for t in [0.,.15,.9,5.,247.,1819.,2843.]:
            y=(U@((U.T@init)*np.exp(2j*pi*t*e[:,None]))).reshape(16,4,4)
            rho=np.einsum('air,ajs->irjs',y,y.conj())
            flag=np.trace(rho,axis1=1,axis2=3)
            prob=np.trace(F@flag).real
            if not q:
                assert abs(prob)<1e-10
            else:
                vec=np.array([w@(np.exp(2j*pi*t*d)*w[0]) for d,w in small])/2
                predicted=vec@vec.conj().T
                assert abs(flag-predicted).max()<1e-10
                assert abs(rho-np.einsum('ij,rs->irjs',predicted,h.T@h.conj())).max()<1e-10
    print('Full physical matrices, coherent external reference and flag tests passed.')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    direct()
    for k in [2,4,8,16,32,64]:
        energy_check(k,k,k in (2,8))

