import numpy as np
def build(L,lam,g):
    T=np.eye(L,k=-1)
    T[0,-1]=-1
    A=.5j*(T-T.T)
    B=.25j*(T@T-T.T@T.T)
    D=np.zeros_like(T);D[0,0]=1.
    e,W=np.linalg.eigh(A+lam*B+g*D)
    C=W[:,:L//2]@W[:,:L//2].conj().T
    return C,A,B,D
def fields(C,L):
    def c(i,j):
        return ((-1)**(i//L+j//L))*C[i%L,j%L]
    U=.5j*(c(-1,1)-c(1,1)-c(0,2)+c(0,0))
    V=.25j*(c(-2,1)-c(2,1)-c(0,3)+c(0,-1))
    return U,V,c(0,1)

def area(x,y):return (x.conjugate()*y).imag
def identify(u,v,w,eps=0.):
    # Absolute error at most eps for each complex entry of the local C.
    det=area(v,w)
    lower=abs(det)-eps*(abs(v)+abs(w)+eps)
    if lower<=0:return None
    lam=-area(u,w)/det
    gamma=area(u,v)/det
    error=(2+abs(lam)+abs(gamma))*eps/lower
    return lam,gamma,error*(abs(w)+eps),error*(abs(v)+eps)
if __name__=='__main__':
    count=noisy=miss=0
    rng=np.random.default_rng(253)
    print('L=64, unit first harmonic. Local reading with deterministic per-entry error allowance 1e-5.')
    print('lambda  pin      inferred   estimate radius   weaker error control at 1e-3')
    for L in (6,8,10,12,16,24,32,48,64,96,128):
        for lam in (0.,.1,.25,.5,.75,.95,1.):
            for g in (.005,.02,.1,.32,.7,1.,2.,10.):
                C,A,B,D=build(L,lam,g)
                U,V,W=fields(C,L)
                for v,T in zip((U,V,W),(A,B,D)):
                    assert abs(v-(T[0]@C[:,1]-C[0]@T[:,1]))<1.e-12
                l,k,_,_=identify(U,V,W)
                assert abs(l-lam)<1.e-7 and abs(k-g)<1.e-7
                count+=1
                for eps in (1e-5,1e-3):
                    # Deliberately allow independent complex errors on matrix entries.
                    for _ in range(4):
                        i=np.array([-2,-1,0,1,2,3])%L
                        noisy_C=C.copy()
                        noisy_C[np.ix_(i,i)]+=eps*np.exp(2j*np.pi*rng.random((6,6)))
                        val=identify(*fields(noisy_C,L),eps)
                        if val is None:
                            miss+=1
                        else:
                            x,y,r,t=val
                            assert abs(x-lam)<=r+1e-10 and abs(y-g)<=t+1e-10
                            noisy+=1
                if L==64 and lam in (0,.5,1) and g in (.005,.32,2):
                    z=identify(U,V,W,1e-5)
                    z2=identify(U,V,W,.001)
                    fmt=lambda q:'unresolved' if q is None else f'{q[2]:.5g}'
                    print(f'{lam:<7.1f} {g:<8.3f} {l:8.5f}   {fmt(z):<17s} {fmt(z2)}')
    print(count,'noiseless local determinations.')
    print(noisy,'perturbed readings with both bounds valid,',miss,'flagged as unresolved.')
    for lam in (0.,.5,1.):
        C,*_=build(64,lam,0)
        assert identify(*fields(C,64),1.e-11) is None
    print('No pin. All three cases refused at tolerance 1e-11.')
