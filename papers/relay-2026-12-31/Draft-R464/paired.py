"""R464. Paired scalar readings, arbitrary input bases, no coordinate observations."""
from itertools import combinations
import numpy as np
from finite import examples,S,acoustic
from erasure import tree,labels

rng=np.random.default_rng(46433)

def close(x,y):
    assert np.max(np.abs(x-y))<5.e-10

def readings(A,W,U):
    E=np.array([A[labels.index(i)]+A[labels.index(j)] for i,j in tree])
    x=np.einsum('ni,ij,nj->n',U,W,U)
    y=np.einsum('ni,mij,nj->mn',U,E,U)
    return x,y

def test(x,y):
    c=y@x/(x@x)
    pairs=y[:,:,None]*x[None,None,:]-x[None,:,None]*y[:,None,:]
    D=.5*(pairs**2).mean(axis=(1,2))
    close(D,np.mean(x*x)*np.mean((y-c[:,None]*x)**2,axis=1))
    return c,D

def metric(c):
    a,b,c,d,e,f=c
    return np.array([[a+e,d,e],[d,b+d,f],[e,f,c+f]])

def gl(d):
    Q=np.linalg.qr(rng.normal(size=(d,d)))[0]
    R=np.linalg.qr(rng.normal(size=(d,d)))[0]
    return (Q*rng.uniform(.4,1.6,size=d))@R

def run():
    count=0
    for d in range(2,8):
        for i in range(20):
            basis=gl(d)
            U=np.vstack([*basis,*(u+v for u,v in combinations(basis,2))])
            assert len(U)==d*(d+1)//2
            J=gl(d)
            W=J.T@J
            k=rng.uniform(.1,.5,size=7)
            H=rng.normal(size=(d,d))
            H=.01*(H+H.T)/np.linalg.norm(H)
            A=J.T@(k[:,None,None]*np.eye(d)+(-1.)**(S.sum(axis=1)+1)[:,None,None]*H)@J
            assert np.linalg.eigvalsh(A).min()>0
            x,y=readings(A,W,U)
            c,D=test(x,y)
            close(D,0.)
            G=metric(c)
            close(G,(S.T*k)@S)
            for p in rng.normal(size=(5,3)):
                close(acoustic(A,p),(p@G@p)*W)
            close(test(1.9*x,rng.uniform(.5,2,(6,1))*y)[1],0.)
            A[labels.index("1")]+=J.T@np.diag([.05]+[0.]*(d-1))@J
            z=test(*readings(A,W,U))[1]
            assert z[0]>1.e-12
            close(z[1:],0.)
            count+=1
    print("unknown inertia, anisotropic source, metric and singleton controls",count)
    A=examples()["split"]
    basis=np.eye(2)
    D=test(*readings(A,basis,basis))[1]
    close(D,0.)
    print("two basis inputs missed split")
    U=np.vstack([basis,[1.,1.]])
    D=test(*readings(A,basis,U))[1]
    assert D[0]>0.
    print("adding their sum, first determinant %.9f"%D[0])
    U=np.array([[1.,0.],[0.,1.],[1.,1.],[1.,-1.]])
    x=(U**2)@[1.,2.]
    y=(U**2)@[2.,1.]
    close(np.sort(x),np.sort(y))
    det=test(x,y[None,:])[1][0]
    assert det>0.
    print("matching histograms with paired determinant %.7f"%det)

if __name__=="__main__":
    run()
