"""Check the ground-root normalization and the charged trials independently."""
from math import pi,cos,sin,tan
import numpy as np
import spectrum as s
from multiplet import chain

Z=9*pi/10
Y=2*pi-2*Z

def integ(x,t):
    return np.arctan(np.tanh(x)/tan(t/2))/pi

def kernel(x,t):
    return sin(t)/(pi*(np.cosh(2*x)-cos(t)))

def density(x):
    return 1/(2*Z*np.cosh(pi*x/Z))

def energy(L,m):
    n=L//2-m
    u=(np.arange(n)-(n-1)/2)/L
    x=Z/pi*np.arcsinh(np.tan(2*pi*u))
    for _ in range(40):
        dx=x[:,None]-x
        F=integ(x,Z)+integ(dx,Y).sum(axis=1)/L
        if np.max(abs(F-u))<5.e-15:break
        W=kernel(dx,Y)/L
        jac=np.diag(kernel(x,Z)+W.sum(axis=1))-W
        x+=np.linalg.solve(jac,u-F)
    else:raise AssertionError((L,m))
    assert np.all(np.diff(x)>0) and np.max(abs(x+x[::-1]))<1.e-10
    return L*cos(Z)/4-pi*sin(Z)*kernel(x,Z).sum()

def untwisted(L,m):
    # Include the inverse fermion sign in the occupation-matrix seam.
    return s.ground(L,m,-m*pi/s.THETA)

def trial(L,a,b,momentum):
    P=0.; gap=0.; bound=0.
    for N,T in ((a,b),(b,-a)):
        phi=s.THETA*T
        alpha=(phi+pi*N+pi)%(2*pi)-pi
        E,_,basis,ref=untwisted(L,N)
        assert abs(E-energy(L,abs(N)))<1.e-10
        ref=ref/ref[np.argmax(abs(ref))]
        assert np.min(ref.real)>0 and np.linalg.norm(ref.imag)<1.e-10
        P+=(phi-alpha)/2-alpha*N/L
        state=np.zeros_like(ref)
        for x,i in basis.items():
            phase=-alpha/L*sum(j*((x>>j)&1) for j in range(L))
            state[i]=abs(ref[i])*np.exp(1j*phase)
        state/=np.linalg.norm(state)
        eig,V,shift,_=chain(L,N,T,0,True)
        expect=np.exp(-1j*((phi-alpha)/2-alpha*N/L))
        assert np.linalg.norm(shift@state-expect*state)<1.e-10
        val=eig@abs(V.conj().T@state)**2
        assert val>=eig[0]-1.e-10
        gap+=val-E
        bound+=alpha**2/(4*L)
    assert abs(np.exp(1j*(P-pi*momentum/L))-1)<1.e-12
    assert 0<gap<=bound and abs(bound-pi*pi/(20*L))<1.e-12
    return gap

def run():
    nodes,weights=np.polynomial.legendre.leggauss(480)
    x=20*nodes
    bulk=cos(Z)/4-pi*sin(Z)*20*np.sum(weights*density(x)*kernel(x,Z))
    print("Root energies, relative to common bulk. Numerical diagnostics only.")
    print(" L        L(E0-Le)     L(E1-Le)     L(E2-Le)    seam trial cost times L")
    for L in (6,10,14,18,34,66,130,258):
        E=[energy(L,m) for m in range(3)]
        assert E[0]<E[1]<E[2]
        if L<=10:
            for m in range(3):assert abs(untwisted(L,m)[0]-E[m])<1.e-10
            costs=[trial(L,a,b,p) for a,b,p in [(2,-1,1-L//2),(1,2,1+L//2),
                                               (2,1,-1-L//2),(-1,2,-1+L//2)]]
            assert np.ptp(costs)<1.e-10
            tag=f"{L*costs[0]:12.7f}"
            s.ground.cache_clear()
        else:tag="           -"
        print(f"{L:3d}",*(f"{L*(e-L*bulk):12.7f}" for e in E),tag)
    print("Untwisted dense diagonalization and trial vectors, L=6 and 10, passed.")

if __name__=='__main__':run()
