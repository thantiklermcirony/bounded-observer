"""Check the endpoint, postselection and doubled-loop examples."""
import numpy as np
from tolerance import I,X,Y,Z,kron
if not __debug__:raise RuntimeError('Enable assertions')

def entangled():
    # Registers ordered: spectator A, spectator B, A0, A1, B1, B0
    # with index 0 denoting a home, index 1 denoting a middle register.
    def bits(i,n=6):
        return [int(b) for b in format(i,'0%db'%n)]
    def pos(v):return int(''.join(map(str,v)),2)
    W=np.zeros((64,64))
    a=np.zeros_like(W)
    for i in range(64):
        u,v,x,y,z,w=bits(i)
        W[pos([u,v,y,x,w,z]),i]=(-1)**(x*w)
        a[pos([u,v,x^u,y,z,w]),i]=1
    b=kron(I,I,I,I,I,(X+Z)/np.sqrt(2)).real
    minus=kron(I,I,I,I,I,(I-X)/2).real
    ref=np.zeros(64)
    ref[[0,48]]=1/np.sqrt(2)
    assert np.allclose(W@ref,ref)
    for T in [a,b]:
        x=T@ref
        assert abs(x@W@x-.5)<1e-14
        assert abs(x@W@W@x-1)<1e-14
    for gate,ans in [(np.eye(64),0.),(a,.5)]:
        out=W@W@gate@b@ref
        assert abs(out@minus@out-ans)<1e-14
    print('Entangled witness: isolated lags (1/2, 1), Bob minus probabilities 0 and 1/2 at tick 2.')
    filt=kron((I+Z)/np.sqrt(2),I,I,I,I,I).real
    meter=kron(I,Z,I,I,I,I).real
    assert abs(ref@meter@ref)<1e-14
    assert abs(ref@filt@meter@filt@ref-1)<1e-14
    assert abs(ref@a@meter@a@ref)<1e-14
    print('A selective filter changes the conditional mean. An unconditional local flip does not.')

def doubled():
    for d in range(1,4):
        m=2*d
        D=2**m
        W=np.eye(D)[:,[(i>>1)+((i&1)<<(m-1)) for i in range(D)]]
        A=kron(X,*([I]*(m-1))).real
        B=kron(*([I]*d),Z,*([I]*(d-1))).real
        # Vectorization of the identity represents the stationary pair state.
        o=np.eye(D)/np.sqrt(D)
        assert np.allclose(W@o@W.T,o) and np.allclose(o@o.T,np.eye(D)/D)
        cols=[]
        u=A@o
        bit=A[:,0]
        for t in range(m):
            cols.append(u.ravel())
            assert abs(bit@B@bit-(-1 if t==d else 1))<1e-14
            u=W@u@W.T
            bit=W@bit
        assert np.allclose(u,A@o)
        g=np.stack(cols)
        assert np.allclose(g@g.T,np.eye(m))
    print('Doubled shifts: 2, 4, 6 orthogonal directions. Perfect transmissions at 1, 2, 3.')
if __name__=='__main__':
    entangled()
    doubled()
