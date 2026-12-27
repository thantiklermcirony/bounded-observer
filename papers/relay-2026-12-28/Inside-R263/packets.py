"""Narrow-band examples. Direct finite evolution, no velocity formula in detector."""
import numpy as np
from meet import coin

def packet(c,u,index,sigma):
    k = np.arccos(u*np.sqrt(1-c*c)/(c*np.sqrt(1-u*u)))
    U = np.diag([np.exp(1j*k),np.exp(-1j*k)])@coin(c)
    values,cols = np.linalg.eig(U)
    psi = cols[:,np.argmax(values.real)]
    assert abs(abs(psi[0])**2-abs(psi[1])**2-u)<1e-12
    f = np.exp(-1j*k*index-.25*(index/sigma)**2)
    return np.outer(psi,f/np.linalg.norm(f))

def direct(u,v,L,T,a=.8,b=.8):
    # All offsets even. All branches start with x1 < x2.
    r = L//3
    n = 2*r+1
    h = 2*np.arange(-r,r+1)
    left = packet(a,u,h,L/5)
    right = packet(b,v,h,L/5)
    w = np.einsum('ix,jy->ijxy',left,right).reshape(4,n,n)
    C = np.kron(coin(a),coin(b))
    record = 0.
    for t in range(1,T+1):
        mix = np.einsum('ij,jxy->ixy',C,w)
        w = np.zeros((4,n+1,n+1),complex)
        for h,(i,j) in enumerate(((1,1),(1,0),(0,1),(0,0))):
            w[h,i:i+n,j:j+n] = mix[h]
        n += 1
        if n>L:
            j = np.arange(n-L)
            record += np.sum(abs(w[1,j+L,j])**2)
            w[1,j+L,j] = 0
    assert abs(record+np.sum(abs(w)**2)-1)<1e-11
    return record

if __name__=="__main__":
    print("Both coins 0.8. Read through T=7L. Finite Gaussian packets are illustrative.")
    print("       u          v     L=12       L=24       L=48       narrow band limit")
    for u,v in ((.5,0),(.25,-.25),(.2,-1/3),(0.,.5)):
        K = max(0,2*(u-v)/((1+u)*(1-v)))
        z = [direct(u,v,L,7*L) for L in (12,24,48)]
        print(" ".join("%10.6f"%x for x in (u,v,*z,K)))

        # Retrospective local regression check after inspecting these four rows.
        assert abs(z[-1]-K)<.02
