"""R468. A finite two-state word matching all eight corners and the first derivative."""
import numpy as np
from itertools import product

I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
S=np.stack([X,Y,Z])
def quat(k):
    k=np.asarray(k)
    a=np.cos(k).sum(-1)-2
    b=np.sin(k)
    q=np.concatenate((a[...,None],b),-1)
    return q/np.linalg.norm(q,axis=-1,keepdims=True)

def su(q):
    return q[...,0,None,None]*I+1j*np.einsum("...a,aij->...ij",q[...,1:],S)

def g(k):return su(quat(k))

def phase(t,s):
    return (np.cos(t)[...,None,None]*I+1j*np.sin(t)[...,None,None]*s)
def plate(t,s):
    return I+(np.exp(1j*t)-1)[...,None,None]*(I+s)/2
def adj(A):return A.swapaxes(-1,-2).conj()
def comm(a,b):return a@b@adj(a)@adj(b)
def short(k):
    return phase(k[...,0],X)@phase(k[...,1],Y)@phase(k[...,2],Z)

def mimic(k):
    x,y,z=k[...,0],k[...,1],k[...,2]
    a,b,c=plate(x,X),plate(y,Y),plate(z,Z)
    u,v=plate(y,(X+Y)/np.sqrt(2)),plate(z,X)
    return short(k)@comm(a,b)@comm(a,c)@comm(b,c)@comm(comm(a,u),v)

def run():
    nodes=np.array(list(product([0.,np.pi],repeat=3)))
    assert np.max(abs(g(nodes)-mimic(nodes)))<1.e-13
    assert np.sum(np.linalg.norm(short(nodes)-g(nodes),axis=(-1,-2))>1.e-10)==3
    signs=[]
    for k in nodes:
        pole=1 if quat(k)[0]>0 else -1
        signs.append(int(np.sign(pole*np.prod(np.cos(k)))))
    assert signs[0]==sum(signs[1:])==1
    print("8 corner values match the longer word. The short word misses 3.")
    print("Target local signs at +I and -I",signs[0],signs[1:])
    h=1.e-5
    for fun in [g,short,mimic]:
        for j,k in enumerate(np.eye(3)*h):
            assert np.linalg.norm((fun(k)-fun(-k))/(2*h)-1j*S[j])<2.e-9
    print("All 9 first-derivative checks agree with i times the Pauli matrix.")
    mesh=np.moveaxis(np.indices((12,12,12)),0,-1)*2*np.pi/12
    gap=np.linalg.norm(mimic(mesh)-g(mesh),ord=2,axis=(-1,-2))
    assert gap.max()>1.90
    print("Largest mismatch on 12^3 grid %.6f out of 2"%gap.max())
    for fun in [mimic,g,short]:
        T=fun(mesh)
        assert abs(np.linalg.det(T)-1).max()<1.e-13
        assert abs(T@adj(T)-I).max()<1.e-13
    print("All determinant and unitarity checks passed.")

if __name__=="__main__":run()
