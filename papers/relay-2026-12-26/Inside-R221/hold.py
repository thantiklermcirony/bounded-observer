"""Finite autonomous copier checks. Only Python and NumPy, no files or randomness."""
import math as m
import numpy as np


def lines(l, a):
    # Half the trace of (exp((a/l)S) diag(e^{-iu},e^{iu}))^l.
    # Expand positive path weights, tracked by the number of negative steps.
    A = m.cosh(a/l)
    B = m.sinh(a/l)
    mat = np.array([[A,B],[B,A]])
    p = np.eye(2)[None,:,:]
    for _ in range(l):
        t = p @ mat
        p = np.zeros((len(p)+1,2,2))
        p[:-1,:,0] += t[:,:,0]
        p[1:,:,1] += t[:,:,1]
    w = np.trace(p,axis1=1,axis2=2)/(2*m.cosh(a))
    assert abs(w.sum()-1)<3e-13 and min(w)>0
    return w/w.sum()


def design(s, M, d):
    k = d-1
    assert k in (0,1) and M>=3
    r = (s+k)*m.pi/2
    beta = s/(s+k)
    l = M*s
    a = l*m.acosh(1/m.cos(beta*r/l))
    w = lines(l,a)
    x = np.linspace(-beta,beta,l+1)
    if k:
        # Add one fair sign. The two sublattices coincide up to a shift M.
        w = (np.pad(w,(M,0))+np.pad(w,(0,M)))/2
        x = np.linspace(-1,1,len(w))
    var = beta**2*m.tanh(a)/(l*m.tanh(a/l)) + k*(m.pi/(2*r))**2
    assert abs(w@x)<1e-12 and abs(w@(x*x)-var)<1e-12
    return r,beta,l,a,x,w,var


def band(s,M,d):
    r,beta,l,a,x,w,var = design(s,M,d)
    t = np.linspace(r,M*r,1601)
    amp = np.exp(-1j*t[:,None]*x) @ np.stack([w,w*x],axis=1)
    arg = np.clip(np.cos(beta*t/l)*m.cosh(a/l),-1,1)
    expected = np.cos(l*np.arccos(arg))/m.cosh(a)
    expected *= np.cos(m.pi*t/(2*r))**(d-1)
    assert np.max(abs(amp[:,0]-expected))*m.cosh(a)<1e-7
    err = abs(amp[:,0])**2 + (d-1)*abs(amp[:,1])**2/var
    bound = (1+(d-1)*(m.pi**2/2+m.pi/(2*r))**2/var)/m.cosh(a)**2
    assert err.max()<=bound*(1+1e-9)
    assert abs(abs(np.exp(-2j*M*r*x)@w)-1)<1e-10
    N = M+1
    for q in range(1,5):
        assert m.comb(len(w)+q-1,q)*(1+(N-1)*bound**q)>=N
    print('%d %3d %.6f %.6g %.6g %.6f'%(d,len(w),r,err.max(),bound,r*var))


def closed_copy():
    # Local Jacobi realization by explicitly orthogonalizing the multiplication matrix.
    r,_,_,_,x,w,var = design(2,4,2)
    n = len(x)
    basis = [np.sqrt(w)]
    for _ in range(n-1):
        v = basis[-1]*x
        for _ in range(2):
            for q in basis:
                v -= (q@v)*q
        basis.append(v/np.linalg.norm(v))
    U = np.array(basis)
    J = (U*x)@U.T
    assert np.max(abs(J-np.triu(np.tril(J,1),-1)))<1e-12

    # Source is a conserved symbol. Simulate both source sectors of the same machine.
    for b in (1,2):
        # Blank=0, the two written symbols are numbered 1,2.
        D = np.zeros((9*n,9*n))
        for j in range(n):
            for i in range(9):
                row=9*j+i
                D[row,row]=J[j,j]
                if not j:continue
                z=[b,i//3,i%3]
                if j<=2 and z[j-1] and z[j] in (0,z[j-1]):
                    z[j]=z[j-1]-z[j]
                prev=9*(j-1)+z[1]*3+z[2]
                D[row,prev]=D[prev,row]=J[j,j-1]
        E,V=np.linalg.eigh(D)
        assert max(abs(E))<1+1e-12
        for t in [0,.3*r,r,1.21*r,2*r,4*r,8*r]:
            psi=(V@(np.exp(-1j*E*t)*V[0])).reshape(n,9)
            p=abs(psi)**2
            assert abs(p.sum()-1)<1e-12
            good=[0,3*b]+[4*b]*(n-2)
            assert abs(p[np.arange(n),good].sum()-1)<1e-12
            amp=w*np.exp(-1j*t*x)
            fail=abs(amp.sum())**2+abs(amp@x)**2/var
            assert abs(p[:,4*b].sum()+fail-1)<1e-12
            if t==8*r:assert p[0,0]>1-1e-12
    print('Both input sectors, two local copies and exact return checked numerically.')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions are required.')
    print('copies lines r grid_max_error interval_bound r*variance')
    for d in (1,2):
        for s in (3,5,7):
            band(s,24,d)
    closed_copy()
