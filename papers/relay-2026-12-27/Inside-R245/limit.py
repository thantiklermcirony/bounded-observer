"""Finite periodic translations converging on fixed tests. Fixed norm before gain."""
import numpy as np
import math
from itertools import product
from scipy.integrate import quad
def atoms(N,c=1.):
    M=4*N*N
    z=(np.arange(2*N)+.5)/N-1
    phi=np.pi*(np.arange(2*N)+.5)/N
    u,v=np.meshgrid(z,phi)
    u=u.ravel();v=v.ravel()
    f=np.sqrt(1-u*u)
    xyz=np.array([f*np.cos(v),f*np.sin(v),u]).T
    r=(np.arange(N*N)+.5)/N
    k=np.rint(N*r[:,None,None]*xyz[None,:,:]).astype(int)
    e=np.maximum(1,np.floor(c*N*r+0.5+1e-11).astype(int))
    w=2*np.pi*r/N
    assert max(e)<=M//4 and np.max(abs(k))<=M//4
    assert abs(w.sum()/(np.pi*N*N)-1)<1.e-13
    return e,k,w
def test(N,c):
    e,k,w=atoms(N,c)
    r=e/N
    diag=np.dot(w,np.exp(-r**2)*r)
    a=2*np.pi*quad(lambda t:c*t*t*np.exp(-(c*t)**2),0,np.inf)[0]
    # Angular average after translating in the first spatial direction
    j=np.mean(np.cos(k[:,:,0]/N),axis=1)
    ang=np.dot(w,np.exp(-r**2)*r*j)
    b=2*np.pi*quad(lambda t:c*t*np.sin(t)*np.exp(-(c*t)**2),0,np.inf)[0]
    return [abs(diag-a),abs(ang-b)]
def DFTcheck(N):
    M=4*N*N
    e,k,w=atoms(N)
    idx=np.concatenate((np.broadcast_to(e[:,None,None],k.shape[:2]+(1,)),k),axis=2).reshape(-1,4)
    weights=np.repeat(w/k.shape[1],k.shape[1])
    F=np.zeros([M]*4,dtype=complex)
    np.add.at(F,tuple((idx%M).T),weights)
    np.add.at(F,tuple((-idx%M).T),-weights)
    moved=np.fft.ifftn(F)*M**4
    assert np.max(abs(moved.real))<1e-10
    for x in product(range(3),repeat=4):
        direct=np.dot(weights,2j*np.sin(2*np.pi*(idx@np.array(x))/M))
        assert abs(moved[x]-direct)<1e-10
    assert np.max(abs(np.fft.fftn(moved)/M**4-F))<1e-10
    # nearest integral phases unwrap along coordinate links
    for v in range(4):
        step=2*np.pi*idx[:,v]/M
        assert np.max(abs(step))<=np.pi/2+1e-13
        assert np.max(abs(np.angle(np.exp(1j*step))-step))<1e-13
    print("DFT",M**4,"points. 81 direct responses, spectral inversion and four link directions passed.")
DFTcheck(2)
for c in (1.,.5):
    print("speed",c,"N, number of basis states, gain, errors of two spectral tests")
    for N in (2,4,8,16,24):
        vals=test(N,c)
        print(N,1+4*N**4,'%.5f'%(np.pi*N**2),'%.7g %.7g'%tuple(vals))
        if N==2:init=vals
    assert max(vals)<.1 and max(vals)<max(init)/3
p=np.array([.5,1,0,0]);q=np.array([.5,-1,0,0])
x=np.array([1,1,0,0]);z=np.array([1,0,1,0])
assert np.prod([p@x,p@z,q@x,q@z])==-3/16
print("Two speed limit, rectangle product -3/16.")
