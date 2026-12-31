"""Check the two phase grids on all low-degree gain monomials for k<=6."""
from itertools import combinations_with_replacement,product
import numpy as np
from math import sin,pi,comb
from tensors import I,X,Y,Z
close=lambda x,y:np.testing.assert_allclose(x,y,rtol=2e-10,atol=4e-14)

def grids(k,m):
    beta=pi/(2*k)
    t=2*pi*np.arange(m)[:,None]/m+pi*np.arange(k)[None,:]/k
    return np.sin(beta)*np.sin(t),np.sin(beta)*np.sin(t+beta)

def monomials(k,m,a,b):
    total=0
    # Compare with common prefactor removed to avoid tiny absolute monomial sizes.
    x=np.vstack((a,b))/sin(pi/(2*k))
    for deg in range(m):
        terms=np.array(list(combinations_with_replacement(range(k),deg)),dtype=int)
        vals=x[:,terms].prod(axis=2)
        close(vals[:m].mean(axis=0),vals[m:].mean(axis=0))
        total+=len(terms)
    assert total==comb(k+m-1,k)
    return total

def choi(k,gains):
    qubits=k.bit_length()
    mats=[]
    for tup in product((I,X,Y,Z),repeat=qubits):
        p=np.ones((1,1))
        for elem in tup:p=np.kron(p,elem)
        mats.append(p)
        if len(mats)==k+1:break
    d=len(mats[0])
    for row in gains:
        J=np.eye(d*d,dtype=complex)
        for p,g in zip(mats[1:],row):
            J+=g*np.kron(p.T,p)
        J/=d
        assert np.linalg.eigvalsh(J).min()>=-1e-12
        close(np.trace(J.reshape(d,d,d,d),axis1=1,axis2=3),np.eye(d))

def main():
    print('k  calls  monomials  min_gain    volume_readout')
    for k in range(1,7):
        for m in [k,2*k]:
            a,b=grids(k,m)
            for g in (a,b):
                assert np.max(np.abs(g).sum(axis=1))<=1+1e-13
                choi(k,g)
            assert ((np.abs(a)<1e-13).sum(axis=1)==1).all()
            beta=pi/(2*k)
            close(np.min(abs(b),axis=1),sin(beta)**2)
            E=2**(1-k)*sin(beta)**k
            close(np.prod(a,axis=1)/E,0)
            close((np.prod(b,axis=1)/E)**(m//k),1)
            count=monomials(k,m,a,b)
            print(f'{k:1d}  {m:5d}  {count:9d}  {sin(beta)**2:.7f}  {E**(m//k):.8g}')
    for k in (7,15,63):
        for m in [k,2*k]:
            a,b=grids(k,m)
            assert np.max(np.abs(b).sum(axis=1))<=1+1e-13
            close(np.min(abs(b),axis=1),sin(pi/(2*k))**2)
            close(np.log(abs(b)).sum(axis=1),(1-k)*np.log(2)+k*np.log(sin(pi/(2*k))))
    print('Larger grids checked for k=7,15,63.')
if __name__=='__main__':main()
