"""Build the physical Hamiltonian in one fixed source/receiver/clock basis."""
from itertools import product
from math import pi,log,sinh,exp
import numpy as np

def theory(k,m,t,W):
    a=pi*(1-1/k)/t
    assert W+1e-12>=2*a
    return log(sinh(pi/t)/sinh(pi/(t*k))+k*(m-1)*exp(a-W))

def location(i,y,j,m,k):
    return (i*m+y)*k+j

def generator(table,m,t,W):
    d,k=table.shape
    assert np.all(table[:,0]==0) and np.all((table>=0)&(table<m))
    n=d*m*k
    # Zero ground energy. Inactive states placed at the top.
    H=np.eye(n,dtype=complex)*W
    l=np.arange(k)
    ladder=2*pi*l/(k*t)
    Fourier=np.exp(2j*pi*np.outer(l,l)/k)/np.sqrt(k)
    block=(Fourier*ladder)@Fourier.conj().T
    for i in range(d):
        idx=location(i,table[i],l,m,k)
        H[np.ix_(idx,idx)]=block
    assert np.max(abs(H-H.conj().T))<1e-11
    return H

def solve(H,d,m,k):
    # Independent diagonalization in physical coordinates, with no program as input.
    E,V=np.linalg.eigh(H)
    Z=np.exp(-E).sum()
    idx=[location(i,0,0,m,k) for i in range(d)]
    D=H.diagonal().real[idx].mean()+np.log(Z)-np.log(d)
    def state(u):
        return (V*np.exp(-1j*u*E))@V[idx].conj().T
    return E,D,state

def test(table,m,t,W):
    d,k=table.shape
    H=generator(table,m,t,W)
    E,D,state=solve(H,d,m,k)
    assert abs(D-theory(k,m,t,W))<2e-11
    assert abs(E[-1]-E[0]-W)<2e-11 or m==1
    for j in range(k+1):
        observed=abs(state(j*t))**2
        for i in range(d):
            row=location(i,table[i,j%k],j%k,m,k)
            assert abs(observed[row,i]-1)<3e-11
    for s in [.08,.25,.5,.73,.99]:
        observed=abs(state(s*t))**2
        for i in range(d):
            for j in range(k):
                row=location(i,table[i,j],j,m,k)
                predicted=(np.sin(pi*(s-j))/(k*np.sin(pi*(s-j)/k)))**2
                assert abs(observed[row,i]-predicted)<3e-11
    return E,D,H,state

if __name__=='__main__':
    print(" K  M  inputs  programs     t      Wt    minimum   same spectrum   same cost")
    for k,m,d,t,theta in [(2,2,2,1,pi),(2,2,2,1,2*pi),(3,2,2,.75,2*pi),(4,2,2,1,2*pi),
                          (3,3,2,.9,5.),(5,2,2,1.15,7.),(6,2,2,1,2*pi)]:
        N=0
        for bits in product(range(m),repeat=(k-1)*d):
            table=np.zeros((d,k),int)
            table[:,1:]=np.array(bits).reshape(d,k-1)
            E,D,H,state=test(table,m,t,theta/t)
            if N==0:
                ref,old=E,D
            assert np.allclose(E,ref,atol=1e-11,rtol=0) and abs(D-old)<2e-11
            N+=1
        print(f"{k:2d} {m:2d} {d:6d} {N:9d} {t:6.2f} {theta:7.4f}  {D:9.6f}       yes            yes")
    print("Two positions, two laps. Only the input changes between trials.")
    for name,table in [('copy',np.array([[0,0,0,0],[0,1,1,1]])),('ignore',np.zeros((2,4),int))]:
        E,D,H,state=test(table,2,1,2*pi)
        probs=[np.round((abs(state(m))**2).reshape(2,2,4,2)[:,1,:,:].sum((0,1))).astype(int)
               for m in range(5)]
        print(name, 'receiver bits by tick for inputs 0/1:', ' '.join(str(i)+str(j) for i,j in probs))
    print("Checks passed for every input, every scheduled reading, return, and five partial steps.")
