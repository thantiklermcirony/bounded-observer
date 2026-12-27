"""R288 finite sequential reader for the R288 controlled h/k experiment.
Uses only the nominal gate. A phase before k changes no decoding isometry.
"""
from probe import sectors,superop,norm_overlap
import numpy as np
from math import sqrt,sin

def block(M,rows,cols):
    # Remove numerical cross-charge noise; preserve the full register slots.
    keep=rows[:,None]==cols
    assert np.linalg.norm(M[~keep])<2.e-9
    return M*keep

def merge(K,n):
    D=K.shape[1];N=D*D
    # Physical memory row slots indexed (final,initial), with excess i-j.
    labels=np.array([i-j for j in range(D) for i in range(D)])
    ext=(labels[:,None]+[0,0,-1,1]).reshape(-1)
    state=np.zeros((N,D,D))
    state[0]=np.eye(D)
    for step in range(1,n+1):
        # Pending output letters, columns are pair of endpoints.
        raw=np.einsum('rli,xjl->rxji',state,K).reshape(N*4,N)
        raw=block(raw,ext,labels)
        new=np.zeros((N,N));decoder=np.zeros((N,N*4))
        rank=0
        for j in range(1-D,D):
            a=np.where(labels==j)[0];b=np.where(ext==j)[0]
            A=raw[np.ix_(b,a)]
            assert len(b)>=len(a)
            U,s,V=np.linalg.svd(A,full_matrices=False)
            # Map the columns of U to (memory,h), extend on their complement.
            decoder[np.ix_(a,b)]=U.T
            new[np.ix_(a,a)]=s[:,None]*V
            rank+=int(np.count_nonzero(s>1.e-11))
        assert np.linalg.norm(decoder@decoder.T-np.eye(N))<2.e-10
        assert np.linalg.norm(decoder@raw-new)<2.e-10
        assert np.linalg.norm(decoder.T@new-raw)<2.e-10
        state=new.reshape(N,D,D)
        assert abs(np.linalg.norm(state)**2-D)<1.e-10
        if step>=D:assert rank==N
    return state.reshape(N,N)/sqrt(D),labels

if __name__=='__main__':
    tests=0
    print('S   uses    dim + control   width      coherence   difference at 0.01 rad')
    for S in range(1,6):
        U=sectors(S)
        H,K=[superop(U[:,p]) for p in (0,1)]
        for n in (1,2,S+2,15,100,314):
            x,q=merge(U[:,0],n);y,_=merge(U[:,1],n)
            cross=block(x@y.T,q,q)
            value=sum(np.linalg.svd(cross,compute_uv=False))
            overlap=norm_overlap(H,K,S+1,n)
            assert abs(overlap-value)<2.e-7
            theta=.01
            branch=np.vstack((x,y))/sqrt(2)
            changed=np.vstack((x,np.exp(1j*theta*n)*y))/sqrt(2)
            diff=changed@changed.conj().T-branch@branch.T
            answer=np.abs(np.linalg.eigvalsh(diff)).sum()/2
            assert abs(answer-value*abs(sin(theta*n/2)))<2.e-10
            tests+=1
            if n==314:print('%d   %4d       %6d        %3d       %.8f      %.8f'%(S,n,2*(S+1)**2,2*S,value,answer))
    print(tests,'cases checked. Decoder is charge preserving on the occupied space.')

    from tester import process,basis
    U=sectors(4)
    W=U.astype(complex)
    W[:,1]*=np.exp(1j*.01)
    P,c=basis(process(U,3)[3])
    y=process(W,3)[3]
    fail=np.linalg.norm(y-P@(P.T@y))**2
    x=sin(.005)**2
    assert fail<=1-(1-.75*x)**3
    bound=sqrt(1-(1-.75*x)**314)
    print('S=4, three-cell Bell probe failure %.10f, 314-cell Bell distance at most %.8f'%(fail,bound))
    print('Best equal-prior identification with those 314 Bell inputs at most %.6f%%'%(50+50*bound))
