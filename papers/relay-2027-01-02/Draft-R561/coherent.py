"""Coherent two-block walk, no classical list of intermediate routes."""
from carried import np, mat, td, five, wave
from math import pi
if not __debug__: raise RuntimeError("Enable assertions")
def dag(a):return a.conj().T

def walk(V):
    D,q,_=V.shape
    s=np.ones(D)/np.sqrt(D)
    E=np.kron(s[:,None],np.eye(q))
    A=2*E@dag(E)-np.eye(q*D)
    B=np.einsum('ij,iab->iajb',np.eye(D),V).reshape(q*D,q*D)
    return B@A@dag(B)@A,E

def operator_test():
    rng=np.random.default_rng(562)
    for dim in (3,4,5,6):
        for q in (2,3):
            for _ in range(3):
                U=np.array([np.linalg.qr(rng.normal(size=(q,q))+1j*rng.normal(size=(q,q)))[0] for j in range(dim)])
                Q=np.array([np.kron(x,x.conj()) for x in U])
                a=Q.mean(0)
                width=np.eye(q*q)-a@dag(a)
                A,E=walk(Q)
                current=np.eye(q*q)
                k=np.eye(q*q)-2*width
                prev=k
                y=E
                for n in range(18):
                    assert np.linalg.norm(dag(E)@y-current)<2e-10
                    current,prev=2*k@current-prev,current
                    y=A@y
                singlet=np.eye(q).ravel()/np.sqrt(q)
                assert np.linalg.norm(A@E@singlet-E@singlet)<1e-12
                phase=np.exp(1j*rng.uniform(-pi,pi,dim))
                Q1=[np.kron(z*u,(z*u).conj()) for z,u in zip(phase,U)]
                assert np.linalg.norm(Q1-Q)<1e-12
    print('24 noncommuting webs, 432 compressed powers, 24 invariant references and phase changes passed.')

def cyclic(C,L,n,W):
    # C is the bare, fully coherent two-block walk. W is a pair of static calibrations.
    m,d,_=W.shape
    D=len(C)//d
    x=np.zeros((m,D,L,d),complex)
    x[:,:,0,0]=1/np.sqrt(D*m)
    C4=C.reshape(D,d,D,d)
    for _ in range(n):
        x[:,:,0,:]=np.einsum('mab,mib->mia',W,x[:,:,0,:])
        # Matrix application includes both coins and both door passages.
        x=np.einsum('iajb,mjlb->mila',C4,x)
        x[:,:,0,:]=np.einsum('mba,mib->mia',W.conj(),x[:,:,0,:])
        if L>1:
            x[:,:,:,1:]=np.roll(x[:,:,:,1:],1,axis=2)
            x[:,:,1:,0]=np.roll(x[:,:,1:,0],1,axis=2)
    assert abs(np.linalg.norm(x)-1)<1e-9
    return mat(x)

def columns(first):
    T=np.column_stack([first,np.eye(len(first))])
    Q=np.linalg.qr(T)[0]
    # first column has a physically irrelevant constant phase
    assert abs(abs(np.vdot(first,Q[:,0]))-1)<1e-10
    return Q

def target(n):
    # eigenphase 2 arccos |(4+exp(i epsilon))/5|
    e=pi/(.8*n)
    w=2*np.arccos(abs(4+np.exp(1j*e))/5)
    return (1-np.cos(n*w))/2

def main():
    operator_test()
    H=five()
    W=np.array([columns(np.eye(3).ravel()/np.sqrt(3)),columns(np.eye(9)[:,2])])
    minus=np.array([1.,-1.])/np.sqrt(2)
    print('Return count, slots, ideal minus probability, actual minus probability, absolute error')
    for n in (16,64,256,1024):
        e=pi/(.8*n)
        U=np.array([wave(h,e) for h in H])
        Q=np.array([np.kron(x,x.conj()) for x in U])
        C,E=walk(Q)
        ideal=target(n)
        for L in (1,int(np.sqrt(n))):
            rho=cyclic(C,L,n,W)
            p=(minus@rho@minus).real
            print(n,L,*['%.7f'%z for z in (ideal,p,abs(p-ideal))])
        assert -1e-9<=p<=1+1e-9
    assert p>.9
    # Permutation-symmetric complex scatterer with no matched degeneracy.
    s=np.ones(5)/np.sqrt(5)
    G=np.eye(5)+(1j-1)*np.outer(s,s)
    print('Unmarked i-phase scatterer versus two reflections, leakage of the uniform port after n cycles')
    for n in (16,64,256,1024):
        e=pi/(1.6*n)
        Z=np.diag(np.exp(1j*e*np.array([1.,0.,0.,0.,0.])))
        reflection,E=walk(np.diag(Z)[:,None,None])
        r=1-abs(s@np.linalg.matrix_power(reflection,n)@s)**2
        c=1-abs(s@np.linalg.matrix_power(Z@G@dag(Z)@G,n)@s)**2
        print(n,'%.10f %.10f'%(c,r))
    assert c<1e-4 and r>.99999
if __name__=='__main__':main()
