"""Coherent preparation at the edge of a finite source. No field or body integration."""
import numpy as np
from math import sqrt,pi
from itertools import product

D=2464
# T rows ordered 00,01,10,11. m.T H m = det(reshape(m)).
H=np.array([[0,0,0,1],[0,0,-1,0],[0,-1,0,0],[1,0,0,0]],complex)/2
def adj(x):return x.conj().T
def close(x,y,tol=4e-9):assert np.linalg.norm(x-y)<=tol,(x,y)
def cn(rng,*shape):return (rng.normal(size=shape)+1j*rng.normal(size=shape))/sqrt(2)
def corner(rng,k,N=D):
    # Haar k-frame, keeping seven measured rows. The rest enters only through
    # its column Gram, given by a complex Bartlett triangular factor.
    G=cn(rng,7,k)
    L=np.tril(cn(rng,k,k),-1)+np.diag(np.sqrt(rng.gamma(N-7-np.arange(k))))
    F=adj(np.linalg.cholesky(adj(G)@G+L@adj(L)))
    X=np.linalg.solve(F.T,G.T).T
    return X[:3],X[3:]
def null(Y):
    u,s,v=np.linalg.svd(Y,full_matrices=True)
    q=sum(s>1.e-11)
    return adj(v)[:,q:]
def det(x):return x[0]*x[3]-x[1]*x[2]
def conditional(x):
    return 2*abs(det(x))/np.vdot(x,x).real
def basis():
    # Real combinations are proportional to unitaries.
    return np.array([[1,1j,0,0],[0,0,1,1j],[0,0,-1,1j],[1,-1j,0,0]])/sqrt(2)
def dark(L,T):
    V=null(L)
    assert V.shape[1]>0
    B=T@V
    r=np.linalg.matrix_rank(B,tol=1.e-10)
    assert r>0
    Q,s,vh=np.linalg.svd(B,full_matrices=False)
    Q=Q[:,:r]
    # Max conditional concurrence by symmetric singular value.
    Z=Q.T@(2*H)@Q
    U,sZ,vhZ=np.linalg.svd(Z)
    if r>=3:
        G=basis()
        J=(np.eye(4)-Q@adj(Q))@G
        real=null(np.vstack([J.real,J.imag]))
        assert real.shape[1]>=2*r-4
        y=G@real[:,0]
        close(abs(det(y)),.5)
    else:
        A,D=Z.real,Z.imag
        vec=np.linalg.eigh(np.block([[A,-D],[-D,-A]]))[1][:,-1]
        y=Q@(vec[:r]+1j*vec[r:])
    x=V@np.linalg.pinv(B)@y
    x/=np.linalg.norm(x)
    close(L@x,np.zeros(L.shape[0]))
    close(conditional(T@x),sZ[0])
    return x

def calibrate(Y):
    # Reconstruct Y*Y using occupation probabilities only.
    k=Y.shape[1]
    E=np.eye(k,dtype=complex)
    def prob(x):return np.linalg.norm(Y@x)**2
    diag=np.array([prob(e) for e in E])
    G=np.diag(diag).astype(complex)
    for i in range(k):
        for j in range(i+1,k):
            m=(diag[i]+diag[j])/2
            G[i,j]=prob((E[i]+E[j])/sqrt(2))-m-1j*(prob((E[i]+1j*E[j])/sqrt(2))-m)
            G[j,i]=G[i,j].conjugate()
    close(G,adj(Y)@Y)
    return G

def exact():
    # Isometry with rational amplitudes, completed by unused orthogonal outputs.
    # Input 4 is dark for both lower blocks. Emission probability = 1/8.
    L=np.zeros((3,4),complex)
    L[:3,:3]=.5*np.eye(3)
    T=np.zeros((4,4),complex)
    T[[0,3],3]=.25
    X=np.vstack([L,T,np.diag(np.sqrt([.75]*3+[.875]))])
    close(adj(X)@X,np.eye(4))
    W=np.array([[1,1],[1,-1]],complex)/sqrt(2)
    W=np.kron(W,W)
    L,T=L@W,T@W
    G=calibrate(L)
    x=np.linalg.eigh(G)[1][:,0]
    close(np.abs(x),np.full(4,.5))
    close(L@x,0)
    close(conditional(T@x),1.)
    close(np.linalg.norm(T@x)**2,1/8)
    print("Four equal input magnitudes. Dark port AB probability 1/8, conditional concurrence 1.")

def main():
    exact()
    T=np.eye(4)[:,[0,3]]
    # Degenerate singular values, a product basis spans a Bell direction.
    x=dark(np.zeros((3,2)),T)
    close(conditional(T@x),1.)
    rng=np.random.default_rng(28101)
    for k in (1,2,3,4,5,6,7):
        n=4000 if k==4 else 300
        rate=[]
        best=[]
        for j in range(n):
            L,T=corner(rng,k)
            if j<10:calibrate(L)
            assert null(L).shape[1]==max(0,k-3)
            if k<=3:continue
            x=dark(L,T)
            p=np.linalg.norm(T@x)**2
            rate.append(p)
            best.append(conditional(T@x))
            if k==4 and j<30:
                y=np.linalg.eigh(calibrate(L))[1][:,0]
                close(abs(np.vdot(y,x)),1)
            if k==7:
                Z=null(L)
                U=Z@np.linalg.inv(T@Z)
                close(L@U,0)
                close(T@U,np.eye(4))
        if k<=3:print('k',k,n,'full-column lower maps.');continue
        assert min(best)>0 and max(best)<1+1e-10
        print('k',k,'tested',n,'mean best conditional concurrence %.7f'%np.mean(best))
        if k==4:
            rate=np.array(rate)
            assert abs(rate.mean()-4/(D-3))<6*rate.std()/sqrt(n)
            assert abs(np.mean(best)-3*pi/16)<6*np.std(best)/sqrt(n)
            print('Mean AB probability %.9f, prediction %.9f'%(rate.mean(),4/(D-3)))
            print("Concurrence above 1/2",int(np.sum(np.array(best)>.5)),"of",n)
        if k>=6:close(np.array(best),np.ones(n))
    print('Six controls forced a Bell direction. Seven gave arbitrary prescribed outputs.')
if __name__=='__main__':main()
