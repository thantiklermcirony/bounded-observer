"""Flat phase with no reference. Spectral rank and short return comparisons."""
import numpy as np
from numpy.linalg import norm,eigvalsh
from meshes import complex_data
from resonance import matrix

def pair(n,theta,gain=1.):
    P,_,B,D,ef,t=complex_data('even',n)
    i,j,w=P[1:]
    X=B.astype(complex)
    Y=D.astype(complex)
    X[np.arange(len(X)),j]*=gain**w[:,0]*np.exp(1j*w[:,0]*theta)
    omega={(int(x),int(y)):a for x,y,a in zip(i,j,w[:,0])}
    omega.update({(y,x):-a for (x,y),a in list(omega.items())})
    for f,(a,b,c) in enumerate(t):
        ell={a:0,b:omega[a,b],c:omega[a,c]}
        for e in ef[f]:
            assert ell[j[e]]-ell[i[e]]==w[e,0]
            Y[e,f]*=gain**ell[i[e]]*np.exp(-1j*theta*ell[i[e]])
    assert norm(X.conj().T@Y)<1e-12
    return X,Y

def tested(n,theta):
    X,Y=pair(n,theta)
    X0,Y0=pair(n,0.)
    assert np.max(abs(abs(X)-abs(X0)))<1e-14
    assert np.max(abs(abs(Y)-abs(Y0)))<1e-14
    vals=eigvalsh(matrix(X,Y)/8)
    null=np.count_nonzero(abs(vals)<1e-10)
    assert null==(4 if not theta else 0)
    # All diagonal encoded vertex amplitudes at even powers. Odd ones vanish.
    L=X.conj().T@X/32-np.eye(n*n)
    a=np.eye(n*n)
    b=L
    row=[a.diagonal().real.copy(),b.diagonal().real.copy()]
    for _ in range(2,n+1):
        a,b=b,2*L@b-a
        row.append(b.diagonal().real.copy())
    W=1+0j
    for r in range(n):
        i,j=r*n,((r+1)%n)*n
        e=np.flatnonzero((X[:,i]!=0)&(X[:,j]!=0)).item()
        W*=-X[e,i]/X[e,j]
    assert abs(W-np.exp(-1j*theta))<1e-12
    a=np.arcsin(vals)/np.pi
    y=(np.sinc(18*a)/np.sinc(a))**8
    return np.asarray(row),float(y.sum()),null

if __name__=='__main__':
    for n in (3,4,5,6):
        a,_,_=tested(n,0.)
        b,_,_=tested(n,1.2)
        diff=abs(a-b)
        assert diff[:-1].max()<1e-13
        expected=4*(1-np.cos(1.2))*2**(2*n-1)/8**(2*n)
        assert np.max(abs(diff[-1]-expected))<1e-13
        print('side %d. First vertex amplitude difference at %d steps, %.10g.'%(n,2*n,expected))
    print('n=3. Clock N=18 s=4. Rank jumps while finite responses converge.')
    for th in (1.2,.1,.01,.001,.0001,0.):
        _,y,d=tested(3,th)
        print('angle %.4f  zero modes %d  success trace %.8f'%(th,d,y))
    print('Onsets and corner cancellation agree. One phase product detects the twist.')
