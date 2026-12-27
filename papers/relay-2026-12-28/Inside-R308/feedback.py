"""Partner feedback tests, with and without a readable Bell record."""
import numpy as np
from math import sqrt

def ops(d):
    X=np.roll(np.eye(d),1,axis=0)
    Z=np.diag(np.exp(2j*np.pi*np.arange(d)/d))
    return [np.linalg.matrix_power(X,i)@np.linalg.matrix_power(Z,j)
            for i in range(d) for j in range(d)]

def half(Y):
    return sum(abs(np.linalg.eigvalsh(Y)))/2

def direct(p,d,v,g):
    # Compare after explicitly tracing out the old packet A and the pointer.
    u=ops(d)
    n=v.shape[1]
    a=np.array([sqrt(x/d)*np.kron(U.T,z[:,None].T) for x,U,z in zip(p,u,v)])
    rho=np.einsum('iaj,kah,ik->jh',a,a.conj(),g,optimize=True)
    assert abs(np.trace(rho)-1)<1.e-12
    r=np.trace(rho.reshape(d,n,d,n),axis1=0,axis2=2)
    diff=rho-np.kron(np.eye(d)/d,r)
    return half(diff)

def opt(f,d):
    m=d*d-1
    a=(m-1)*(1-f)/m
    return (a+sqrt(a*a+4*f*(1-f)))/2

def main():
    gen=np.random.default_rng(308)
    for d in (2,3,4):
        m=d*d
        for _ in range(12):
            p=gen.dirichlet(np.ones(m))
            for z in (np.eye(m),np.ones((m,1)),
                      gen.normal(size=(m,3))+1j*gen.normal(size=(m,3))):
                z=z/np.linalg.norm(z,axis=1)[:,None]
                g=z@z.conj().T
                k=np.outer(np.sqrt(p),np.sqrt(p))*g-np.diag(p)
                assert abs(direct(p,d,np.eye(m),g)-half(k))<1.e-11
                v=gen.normal(size=(m,5))+1j*gen.normal(size=(m,5))
                v=v/np.linalg.norm(v,axis=1)[:,None]
                assert direct(p,d,v,g)<=half(k)+1.e-11
                if z.shape[1]==1:
                    assert half(k)<=opt(p.max(),d)+1.e-11
                    assert abs(np.sum(p/(p+half(k)))-1)<1.e-11
        print("d =",d,"12 nonuniform histograms and three tag choices passed")
    print("qubit f     no tag     half overlap   full reading")
    for f in (.25,.50,.75,.90,.95,.99,1.):
        p=np.array([f]+[(1-f)/3]*3)
        r=[direct(p,2,np.eye(4),a*np.ones((4,4))+(1-a)*np.eye(4)) for a in [1,.5,0]]
        assert np.allclose(r,[opt(f,2),opt(f,2)/2,0],atol=1.e-12,rtol=0)
        print(" %.2f       %.8f   %.8f     %.8f"%(f,*r))

if __name__=='__main__':
    main()
