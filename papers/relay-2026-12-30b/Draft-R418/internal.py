"""Two candidate spectra. The same static controller in both cases."""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh
from math import pi
T=6*pi/5
psi=np.ones(6)/np.sqrt(6)
R=np.eye(6)-2*np.outer(psi,psi)
spectra=np.array([[0.,1,4,10,12,17],[0.,1,8,11,13,17]])
def clock(n):
    assert n%2==1
    k=np.arange(1,n+1)
    b=np.sqrt(k*(n+1-k))*pi/(2*T)
    bare=sp.diags([b,b],[-1,1],format='csr')
    c=(k==(n+1)//2)*b
    crossing=sp.diags([c,c],[-1,1],format='csr')
    return (sp.kron(bare,sp.eye(6))+sp.kron(crossing,R-np.eye(6))).tocsr()
def calc(K,E):
    H=K+sp.kron(sp.eye(K.shape[0]//6),sp.diags(E))
    H=H.tocsr()
    init=np.zeros(H.shape[0])
    init[:6]=psi
    state=expm_multiply(-1j*T*H,init)
    assert abs(np.linalg.norm(state)-1)<1e-9
    if K.shape[0]<=196:
        w,r=eigh(H.toarray())
        assert np.linalg.norm(state-r@(np.exp(-1j*w*T)*(r.T@init)))<1e-10
    end=state[-6:]
    z=np.exp(-1j*E*T/2)
    ref=z*(R@(z*psi))
    return abs(psi@end)**2,np.linalg.norm(end)**2,np.linalg.norm(end/(-1j)**(len(state)//6-1)-ref)
def bound(n,E):
    H=np.diag(E)
    B=R@H@R-H
    return T*T*(2*np.linalg.norm(H@B-B@H,2)/pi**2+2*np.linalg.norm(B,2)**2/pi)/n

if __name__=='__main__':
    print('positions   joint A    joint B   end A      end B     amplitude errors A, B')
    for n in [1,3,5,7,13,23,31,63,127,255,511]:
        K=clock(n)
        a,b=(calc(K,E) for E in spectra)
        for E,x in zip(spectra,[a,b]):
            assert x[2]<=bound(n,E)
        print('%5d     '%(n+1)+' '.join('%.7f'%x for x in [a[0],b[0],a[1],b[1],a[2],b[2]]))
    for E in spectra:
        z=np.exp(-1j*E*T/2)
        print('ideal %.9f, upper bound on amplitude error %.5f/n'%(abs(psi@(z*(R@(z*psi))))**2,bound(1,E)))
