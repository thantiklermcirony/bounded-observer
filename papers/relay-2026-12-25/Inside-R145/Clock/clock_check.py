"""Synthetic checks for Clock.md. Python 3, NumPy and SciPy."""
from math import pi, sqrt
import numpy as np
from scipy.linalg import expm

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def norm(x):
    return np.linalg.norm(x)


def close(a,b,tol=2e-10):
    err=norm(a-b)
    assert err < tol, err


def skew(n):
    lower=np.diag(np.full(n-1,2.),-1)
    return lower-lower.T


def support_basis(m,seed):
    """Reverse block order, with SVD rank detection and full reorthogonalization."""
    blocks=[seed]
    while True:
        prior=np.column_stack(blocks)
        if prior.shape[1]==len(m):
            break
        v=m@blocks[-1]
        for _ in range(2):
            v-=prior@(prior.T@v)
        u,s,_=np.linalg.svd(v,full_matrices=False)
        rank=int(sum(s>1e-11))
        if not rank:
            break
        assert rank<=blocks[-1].shape[1]
        # The weakest retained singular directions may lose relative precision.
        # Refresh orthogonality before the next Krylov step.
        new=u[:,:rank].copy()
        new-=prior@(prior.T@new)
        blocks.append(np.linalg.qr(new)[0])
    z=np.column_stack(blocks[::-1])
    close(z.T@z,np.eye(z.shape[1]))
    reduced=z.T@m@z
    close(m@z,z@reduced)
    label=np.repeat(np.arange(len(blocks)),[b.shape[1] for b in blocks[::-1]])
    close(reduced[abs(label[:,None]-label[None,:])>1],0)
    return z,reduced


def envelope(x,w):
    return np.where(abs(x)<w,np.cos(pi*x/(2*w))**4,0.)/sqrt(35*w/64)


def test_echo():
    for w in (3,4,5,8,12,16,24,32):
        for y in np.linspace(-1,1,101):
            x=np.arange(-w-1,w+2)-y
            a=pi*x/w
            s=np.sin(a)
            t=np.sin(2*a)
            mask=(abs(x)<w)/sqrt(35*w/64)
            close(norm(envelope(x,w)),1)
            close(norm(mask*(s/2+t/4)*pi/w),2*pi/(sqrt(7)*w))
            close(norm(mask*(s/2+t)*(pi/w)**3),4*pi**3/(sqrt(7)*w**3))
    print('808 sets of shifted normalization and derivative norms passed.')
    for w in (5,6,8,10,12,16,24,32):
        m=skew(4*w+2)
        m[:2,:2]=0.  # inert coordinate
        u=np.arange(-4*w-1,1)
        launch=envelope(u+2*w,w)
        read=-(-1.)**(u-1)*launch
        inert,boundary=np.eye(len(m))[[0,-1]]
        seed=np.column_stack([inert,launch,read,boundary])
        close(seed.T@seed,np.eye(4))
        z,reduced=support_basis(m,seed)
        close((z.T@seed)[:-4],0)
        close(z.T@boundary,np.eye(z.shape[1])[-1])
        assert norm(m@read)<=8*pi/(sqrt(7)*w)+1e-10
        assert abs(reduced).max()<=4+1e-10
        for d in (4,24,66):
            ext=d+1
            Z=np.zeros((len(m)+ext,z.shape[1]+ext))
            Z[:len(m),:z.shape[1]]=z
            Z[len(m):,z.shape[1]:]=np.eye(ext)
            a=np.pad(launch,(0,ext))
            b=np.pad((-1)**d*read,(0,ext))
            T=(2*d+3+4*w)/4
            for h in (0,1):
                full=skew(len(m)+ext)
                full[:len(m),:len(m)]=m
                if h==0:
                    full[-2:,-2:]=0.
                small=Z.T@full@Z
                before=expm(T*full)@a
                after=Z@(expm(T*small)@(Z.T@a))
                close(before,after)
                ceiling=8*sqrt(2)*pi**3*T/(3*sqrt(7)*w**3)+2*pi/(sqrt(7)*w)
                assert norm(before-(-1)**h*b)<=ceiling+1e-10
    print('Eight reversed block bases and 48 echo settings passed, including the midpoint bound.')


def test_even():
    x=np.array([[0.,1.],[1.,0.]])
    z=np.diag([1.,-1.])
    rng=np.random.default_rng(145)
    for n in (3,4,5,6):
        seq=[]
        for j in range(n):
            seq.append(np.kron(np.kron(np.diag((-1.)**np.array([i.bit_count() for i in range(2**j)])),x),np.eye(2**(n-j-1))))
        # Explicitly check the Pauli strings in the chosen ordering.
        for j in range(n):
            mat=np.ones((1,1))
            for k in range(n):
                mat=np.kron(mat,z if k<j else x if k==j else np.eye(2))
            close(mat,seq[j])
        for _ in range(5):
            m=rng.normal(size=(n,n))
            m=m-m.T
            m[0,:]=m[:,0]=0.
            H=sum(0.5j*m[j,k]*(seq[j]@seq[k]) for j in range(n) for k in range(j+1,n))
            eye=np.eye(len(H))
            def D(v):
                return 1j*seq[0]@sum(c*o for c,o in zip(v,seq))
            a,b=rng.normal(size=(2,n))
            a[0]=b[0]=0.
            a/=norm(a)
            b/=norm(b)
            close(D(a)@D(a),eye)
            close(np.trace(D(a)),0)
            close(-1j*(H@D(b)-D(b)@H),D(m@b))
            close(np.linalg.norm(H@D(b)-D(b)@H,ord=2),norm(m@b))
            t=rng.uniform(0,2)
            V=expm(-1j*t*H)
            rho=(eye+D(a))/len(H)
            p=np.trace(V@rho@V.conj().T@(eye+D(b)))/2
            close(p,(1+b@expm(t*m)@a)/2)
    print('20 direct spin matrices confirmed even preparation, readout and commutators.')


def test_gauge():
    rng=np.random.default_rng(144)
    x=np.array([[0.,1.],[1.,0.]])
    z=np.diag([1.,-1.])
    Wp=np.eye(3)[[1,0,2]]
    Wm=np.eye(3)[[2,1,0]]
    U=np.kron((np.eye(2)+z)/2,Wp)+np.kron((np.eye(2)-z)/2,Wm)
    for n in (2,4,6,8):
        # An engineered path chosen to have weight on both sides of the cut.
        j=np.arange(1,n)
        R=np.diag(np.sqrt(j*(n-j)),-1)
        K=R+R.T
        k=n//2
        Q=np.diag((np.arange(n)>=k).astype(float))
        W=np.kron(Q,U)+np.kron(np.eye(n)-Q,np.eye(6))
        close(W@W.conj().T,np.eye(6*n))
        dressed=W@np.kron(K,np.eye(6))@W.conj().T
        bond=np.kron(K,np.eye(6))
        bond[6*k:6*k+6,6*k-6:6*k]=K[k,k-1]*U
        bond[6*k-6:6*k,6*k:6*k+6]=K[k-1,k]*U.conj().T
        close(dressed,bond)
        T=pi/4
        for strength in (0.,.025,.1):
            for s in (1,-1):
                H0=rng.uniform(-1,1)*z+strength*x
                H=np.kron(H0,np.eye(3))
                delta=U.conj().T@H@U-H
                lam=np.linalg.norm(H0@z-z@H0,ord=2)
                assert np.linalg.norm(delta,ord=2)<=lam+1e-12
                total=dressed+np.kron(np.eye(n),H)
                close(W.conj().T@total@W,np.kron(K,np.eye(6))+np.kron(np.eye(n),H)+np.kron(Q,delta))
                blank=np.eye(3)[0]
                initial=np.kron(np.eye(2)[int(s<0)],blank)
                psi=np.kron(np.eye(n)[0],initial)
                mid=expm(-1j*T*H)@initial
                good=np.kron(np.eye(2),np.diag([0,int(s>0),int(s<0)]))
                e=norm((np.eye(6)-good)@U@mid)**2
                target=np.kron(np.eye(n),good)
                phi=psi.copy()
                total_fail=0.
                last=0.
                for t in (1.25*T,1.5*T,1.75*T,2*T,2.25*T):
                    live=expm(-1j*t*total)@psi
                    chi=expm(-1j*t*K)[:,0]
                    q=norm((np.eye(n)-Q)@chi)**2
                    compare=W@np.kron(chi,expm(-1j*(t-T)*(H+delta))@mid)
                    # The rotated trial state may have nonblank weight even
                    # on the left. Charge that entire component as a failure.
                    assert norm((np.eye(n*6)-target)@compare)**2<=q+(1-q)*e+2e-10
                    close(norm(np.kron(Q,np.eye(6)-good)@compare)**2,(1-q)*e)
                    # Endpoint-rule overestimate. Norm of each derivative
                    # is bounded by ||K||; each interval stays on one side of T.
                    area=0.
                    for start,end,proj in ((0.,T,Q),(T,t,np.eye(n)-Q)):
                        N=50
                        step=(end-start)/N
                        eig,vec=np.linalg.eigh(K)
                        packet=vec@(vec[0,:].conj()[:,None]*np.exp(-1j*eig[:,None]*np.linspace(start,end,N,endpoint=False)))
                        area+=step*sum(np.linalg.norm(proj@packet,axis=0))+step*(end-start)*max(abs(eig))/2
                    assert norm(live-compare)<=lam*area+2e-10
                    failure=norm(live-target@live)**2
                    assert failure<=(sqrt(q+(1-q)*e)+lam*area)**2+2e-10
                    total_fail+=failure
                    phi=target@expm(-1j*(t-last)*total)@phi
                    assert 1-norm(phi)**2<=4*total_fail+2e-10
                    last=t
    print('120 coupled snapshots and 24 sequences of five projective inspections passed.')
    print('Synthetic finite systems only.')


if __name__=='__main__':
    test_echo()
    test_even()
    test_gauge()
