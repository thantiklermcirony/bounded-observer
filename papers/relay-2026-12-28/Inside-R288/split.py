"""R288. Exact last-contact synthesis by splitting a pair of Gram matrices.
Numerical realization with independent path compression and physical oracle.
The proof of zero in Split.md uses analytic bounds, not a tolerance here.
"""
from probe import sectors,superop,realign
from compress import merge
from math import sqrt,sin,cos,pi,ceil
import numpy as np

def split(S,m=314,theta=.01,full=True):
    D=S+1
    N=D*D
    U=sectors(S)
    H,K=[superop(U[:,p]) for p in (0,1)]
    J=lambda T:realign(T,D)/D
    g=np.exp(1j*theta)
    a,b=np.linalg.matrix_power(H,m),np.linalg.matrix_power(K,m)
    R=J((a+b)/2)
    c=(a+b*g**m)/2
    y=np.linalg.solve(H-g*K,H@c)
    z=c-y
    assert np.linalg.norm(H@z+g*K@y)<1.e-11
    # Gram index order (hypothesis, final store, initial store).
    M=lambda v:np.block([[R/2,J(v).conj().T],[J(v),R/2]])
    pieces=[M(z),M(y)]
    G=sum(pieces)
    eig=min(np.linalg.eigvalsh(P)[0] for P in pieces)
    if not full or eig<=0:return eig
    def root(A):
        w,V=np.linalg.eigh(A)
        return (V*np.sqrt(w))@V.conj().T
    x,q=merge(U[:,0],m)
    v,_=merge(U[:,1],m)
    A=np.block([[x,x],[v,g**m*v]])/sqrt(2)
    assert np.linalg.norm(A.T@A.conj()-G)<2.e-10
    # On the accessible amplitudes alone, same isometry in both worlds.
    L=np.vstack([root(P).T for P in pieces])@np.linalg.inv(A)
    assert np.linalg.norm(L.conj().T@L-np.eye(2*N))<2.e-9
    assert np.linalg.norm(L[np.tile(q,4)[:,None]!=np.tile(q,2)[None,:]])<2.e-9
    B=(L@A).reshape(2,2*N,2,D,D)
    states=[]
    for h in range(2):
        # Reader retains the h/k tag. Act on the actual final input.
        out=np.einsum('xaji,arib,a->arxjb',U[:,:2],B[:,:,h,:,:],[1,g**h])
        F=out.reshape(-1,N)
        states.append(F)
        assert abs(np.linalg.norm(F)-1)<1.e-10
        # Supports at fixed total accessible charge, one for each initial-final pair.
        labels=(np.tile(q,4)[:,None]+[0,0,-1,1]).reshape(-1)
        assert np.linalg.norm(F[labels[:,None]!=q])<1.e-9
    W0,W1=states
    assert np.linalg.norm(W0.conj().T@W1)<1.e-10
    Q,r=np.linalg.qr(W0,mode='reduced')
    assert min(abs(np.diag(r)))>1.e-7
    # One discriminator works on every starting density, not just its average.
    assert np.linalg.norm(Q@(Q.conj().T@W0)-W0)<1.e-10
    assert np.linalg.norm(Q.conj().T@W1)<1.e-10
    return eig

def resource(S,m,theta):
    D=S+1
    a=pi/(S+2)
    eta=2+2*cos(a)
    z=1/(sqrt(eta)-1)
    low=(2-2*cos(a))/eta
    r=max((2+2*cos(pi/(S+1)))/eta,abs(1-z*z*(1-low)))
    e=D*r**m/(2*sin(a)**2/(S+2))
    margin=(1-e)/2-abs(cos(m*theta/2))/(2*sin(theta/2))-e/sin(theta)
    return e,margin

if __name__=='__main__':
    print('314 preliminary contacts and one final input, angle 0.01')
    print('S  crude tail     sufficient margin   minimum split eigenvalue    slots before readout')
    for S in range(1,7):
        e,margin=resource(S,314,.01)
        x=split(S)
        if S<=5:assert x>0
        print('%d  %.9f   %16.8f       %18.10f     %4d'%(S,e,margin,x,4*(S+1)**2))
    print('Only positive split eigenvalue rows construct a reader. Negative is inconclusive.')
    print('For every constructed reader the complete accessible supports are orthogonal to tolerance.')
