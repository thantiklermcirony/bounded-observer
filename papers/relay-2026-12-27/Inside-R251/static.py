"""Ground-energy curvature by independent recomputation with actual static fields."""
import numpy as np
from math import pi,sin,cos
from twins import free

def ground(H,L):
    return np.linalg.eigvalsh(H)[:L//2].sum()
def bend(H,L,R,t):
    b=ground(H,L)
    return (2*b-ground(H+t*R,L)-ground(H-t*R,L))/(t*t)
if __name__=="__main__":
    print(' L lambda   response from energy    exact       spread from three readings')
    for L in [12,24,48,64]:
        p,V,P=free(L)
        k=2*pi/L
        f=np.exp(1j*k*np.arange(L))
        B,C=map(np.diag,[f.real,f.imag])
        for lam in [0,.5,.9,1.]:
            H=(V*(np.sin(p)*(1+lam*np.cos(p))))@V.conj().T
            gap=2*sin(k/2)*(1-lam*cos(k/2))
            t=.04*gap
            # Central finite differences at two step sizes, removing leading bias.
            K=sum((4*bend(H,L,R,t/2)-bend(H,L,R,t))/3 for R in [B,C])
            # Many-body variance of a one-body observable in the filled sea.
            S=2*sum(np.trace(P@R@(np.eye(L)-P)@R).real for R in [B,C])
            F=sum((np.trace(P@((z[:,None]*H)*z.conj()[None,:]-H))).real for z in [f,f.conj()])
            X=k*K
            exact=k/(sin(k/2)*(1-(lam*cos(k/2))**2))
            spread=1-S*S/(K*F)
            assert abs(S-2)<1e-10 and abs(F-4*sin(k/2))<1e-11
            assert abs(X/exact-1)<1e-4 and abs(spread-(lam*cos(k/2))**2)<1e-4
            print(f'{L:2d} {lam:4.1f}      {X:12.5f}    {exact:10.5f}   {spread:+.7f}')
    print('16 fixed-particle tests. Maximum allowed relative response error 1e-4.')
