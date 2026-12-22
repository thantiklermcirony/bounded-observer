"""Direct matrix checks of both controls on the R36 energy-31 input. Requires NumPy."""
from counts import rows, classify
from collections import Counter
import numpy as np
from math import sqrt

def basis():
    # Order the two heavy, two middle, four light rows by weight.
    blocks=rows(7)
    chosen=sorted([(sum(c.total() for c in v.values()),s,t,v)
        for (s,t),v in blocks.items() if s+t==31 and classify([sum(v.values(),Counter())])==8],reverse=True)
    w=np.array([u[0] for u in chosen])//8
    assert list(w)==[3,3,2,2,1,1,1,1]
    pieces=[]
    for i,(weight,s,t,v) in enumerate(chosen):
        for charge,z in sorted(v.items()):
            # Different offsets give 8 orthogonal Fourier vectors on every piece.
            A=np.exp(-2j*np.pi/8*np.outer(list(z.elements()),np.arange(8)))/sqrt(z.total())
            assert np.linalg.norm(A.conj().T@A-np.eye(8))<1e-12
            pieces.append((i,charge[0],sqrt(z.total()/weight)))
    V=np.zeros((10,8))
    for j,(i,_,a) in enumerate(pieces):V[j,i]=a
    assert np.linalg.norm(V.T@V-np.eye(8))<1e-13
    return w,V,np.array([x[1] for x in pieces])

def free_control():
    # Use the same offset-independent direct sum, expressed one block at a time.
    w,V,N=basis()
    A=np.kron(V,np.eye(8))
    P=V@V.T
    rho=(V*w)@V.T/14
    init=np.outer(w,np.arange(8)<2).ravel()
    B=np.array([[3,1,1,1],[3,1,1,1],[3,1,0,0],[3,1,0,0]]+[[2,0,0,0]]*4)
    mask=(np.repeat(N,8)[:,None]!=np.repeat(N,8)[None,:])
    S=A*np.sqrt(init/28)
    transfers=[]
    for d in range(8):
        target=np.roll(np.pad(B,((0,0),(0,4))),d,axis=1).ravel()
        order=np.empty(64,dtype=int)
        order[np.argsort(target,kind='stable')]=np.argsort(init,kind='stable')
        U=A@np.eye(64)[order]@A.T+np.eye(80)-A@A.T
        assert np.linalg.norm(U.T@U-np.eye(80))<1e-12
        M=U@S
        back=np.einsum('iyjy->ij',(M@M.T).reshape(10,8,10,8))
        assert np.linalg.norm(back-rho)<1e-13
        off=(U*mask)@S
        transfer=np.linalg.norm(off)**2
        transfers.append(transfer)
        protected=np.linalg.norm(P@M[d::8,:])**2
        assert abs(protected-5/7)<1e-13
        assert np.linalg.norm(P@(M-off)[d::8,:])**2<=.5+1e-12
        assert sqrt(protected)<=sqrt(.5)+sqrt(transfer)+1e-12
    print('Unrestricted. All 8 offsets pass with exact return to floating precision.')
    print('Protected success %.9f. Mean charge-change probability in the separate test %.9f.'%(5/7,np.mean(transfers)))

def partial_swap():
    # The same logical action in every projected piece preserves charge exactly.
    # X is controlled addition. S swaps the offset and answer labels.
    X=np.zeros((64,64)); S=X.copy()
    for d in range(8):
        for j in range(8):
            X[8*d+(d+j)%8,8*d+j]=1
            S[8*j+d,8*d+j]=1
    for t in (0,.1,3/7,.5,.75,1):
        U=(sqrt(1-t)*np.eye(64)+1j*sqrt(t)*S)@X
        assert np.linalg.norm(U.conj().T@U-np.eye(64))<1e-12
        for R in range(1,9):
            for d in range(8):
                M=U[:,8*d:8*d+R]/sqrt(R)
                back=np.einsum('iyjy->ij',(M@M.conj().T).reshape(8,8,8,8))
                delta=back-np.diag(np.arange(8)==d)
                err=sum(abs(np.linalg.eigvalsh(delta)))/2
                hit=np.linalg.norm(M[d::8,:])**2
                both=np.linalg.norm(M[9*d,:])**2
                assert abs(err-(1-1/R)*t)<1e-12 and abs(hit-1/R-err)<1e-12
                assert abs(both-1/R)<1e-12
        print('R=2. t %.9f   hit %.9f   error %.9f   hit and pass 0.500000000'%(t,.5+.5*t,.5*t))
    print('384 restricted cases checked across eight ranks and offsets.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    free_control()
    partial_swap()
