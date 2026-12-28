"""Independent real-space matrices and finite-size scaling. Requires NumPy."""
import numpy as np
from itertools import product
from fractions import Fraction as F
from flat import S, energy

steps = [(1,0),(0,1),(-1,1)]
unit = np.exp(1j*np.arange(3)*np.pi/3)
weights = [F(1,2), F(7,10), F(1,1), F(7,5)]


def compare(m,n):
    V = m*n
    def site(x,y):
        return (x%m)*n+y%n
    edges,faces = [],[]
    for x,y in product(range(m),range(n)):
        a,b,c,d = site(x,y),site(x+1,y),site(x,y+1),site(x+1,y+1)
        faces.extend([[a,b,c],[d,c,b]])
        for (i,j),u in zip(steps,unit):
            edges.append((a,site(x+i,y+j),u,(x+i)//m,(y+j)//n))
    number = {(a,b):k for k,(a,b,*_) in enumerate(edges)}
    d0 = np.zeros((3*V,V))
    d1 = np.zeros((2*V,3*V))
    for (a,b),k in number.items():
        d0[k,a],d0[k,b]=-1,1
    for row,f in enumerate(faces):
        for a,b in zip(f, f[1:]+f[:1]):
            if (a,b) in number:
                d1[row,number[a,b]]=1
            else:
                d1[row,number[b,a]]=-1
    assert not np.any(d1@d0)
    v = np.linalg.svd(d0, compute_uv=False).sum()
    w = np.linalg.svd(d1, compute_uv=False).sum()
    adj = 6*np.eye(V)-d0.T@d0
    assert np.all(np.diag(np.linalg.matrix_power(adj,4))==(92 if m==4 else 90))
    for r,tx,ty in product(weights,[0,1],[0,1]):
        h = float(r)
        H = np.diag(np.tile([3*h,-3*h],V)).astype(complex)
        for a,b,u,i,j in edges:
            block = (-1)**(i*tx+j*ty) * np.array([[-h,u.conjugate()],[-u,h]])/2
            H[2*a:2*a+2,2*b:2*b+2] += block
            H[2*b:2*b+2,2*a:2*a+2] += block.conj().T
        E=8*v+6*np.sqrt(7.1)*w-45*.816*np.linalg.svd(H,compute_uv=False).sum()/2
        exact=energy(m,n,tx,ty,r)
        assert exact.a/S-1e-9<E<exact.b/S+1e-9
    print(m,n,"real-space spectrum matches 16 enclosures")

def regular(m,n,r):
    a=2*np.pi*np.arange(m)[:,None]/m
    b=2*np.pi*np.arange(n)/n
    t=4*(np.sin(a/2)**2+np.sin(b/2)**2+np.sin((b-a)/2)**2)
    w = abs(np.sin(a)+unit[1]*np.sin(b)+unit[2]*np.sin(b-a))**2
    vals = 8*np.sqrt(t)+6*np.sqrt(7.1*(6+2*np.sqrt(t)))-45*.816*np.sqrt(r*r*t*t/4+w)
    return vals.sum()


if __name__=="__main__":
    for m,n in [(4,12),(6,8)]:
        compare(m,n)
    print("Equal area aspect change. n times total difference, n/4 x 4n minus n x n")
    for n in [32,64,128,256,512]:
        print(n,*["%.3f"%(n*(regular(n//4,4*n,float(r))-regular(n,n,float(r)))) for r in weights])
