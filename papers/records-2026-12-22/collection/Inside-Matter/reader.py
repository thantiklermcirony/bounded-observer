"""Finite state Hamiltonian with a moving colour, parked partner and physical bit.
One local cell per bond, restricted to its two matched sectors. This code never
uses a singlet probability to build, run or reduce the Hamiltonian."""
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import expm
from math import sqrt, pi, comb

rng = np.random.default_rng(241)
def close(a,b):
    np.testing.assert_allclose(a,b,atol=2e-10,rtol=3e-10)

def rotation(n):
    return np.linalg.qr(rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)))[0]

def link(n):
    C=np.eye(n)
    J=np.zeros((n**3,n))
    for i in range(n):
        for j in range(n):
            J[i*n*n+i*n+j,j]=1/sqrt(n)
    h,t=rotation(n),rotation(n)
    close(np.kron(np.kron(h,h.conj()),t)@J,J@t)
    close(J.T@J,C)
    # Clock and shift trip Gram, an input test valid even for a composite n
    X=np.roll(C,1,axis=0)
    D=np.diag(np.exp(2j*pi*np.arange(n)/n))
    mat=np.linalg.matrix_power
    G=np.array([(mat(X,j)@mat(D,k)).ravel() for j in range(n) for k in range(n)])
    close(G.conj()@G.T,n*np.eye(n*n))
    # Arbitrary histories before the last link and arbitrary isometric enlargement afterwards
    A=rng.normal(size=(n,n,7))+1j*rng.normal(size=(n,n,7))
    R=rotation(n*n+3)[:,:n*n]
    T=(R/sqrt(n)).reshape(-1,n,n)
    B=np.einsum('zij,rjx->irzx',T,A)
    Y=np.einsum('iizx->zx',B)/sqrt(n)
    gram=lambda a: a.reshape(-1,7).conj().T@a.reshape(-1,7)
    close(gram(B),gram(A))
    close(gram(Y),gram(A)/n**2)
    print('n=%d | full trip Gram, local covariance, isometry, correlated history passed'%n)

def apparatus(n,cost,preload,bias=0):
    L=len(cost)
    N=L+1
    # Coordinates = position, mobile, parked, L local cells, record.
    d=1+n*n
    dims=(N+1,n,n)+(d,)*L+(2,)
    idx=np.arange(np.prod(dims)).reshape(dims)
    D=idx.size
    I=np.eye(n*n)
    om=np.eye(n).reshape(-1)/sqrt(n)
    P=np.outer(om,om)
    U=np.kron(P,np.eye(2)[::-1])+np.kron(I-P,np.eye(2))
    close(U.T@U,np.eye(2*n*n))
    g=rotation(n)
    G=np.kron(np.kron(g,g.conj()),np.eye(2))
    close(U@G,G@U)
    H=sp.csr_matrix((D,D))
    launch=np.zeros(dims)
    launch[(0,slice(None),slice(None))+(0,)*L+(0,)]=om.reshape(n,n)
    path=[launch.ravel()]
    h=np.zeros((N+1,N+1))
    potential=np.zeros(dims)
    all_=slice(None)
    for k in range(N):
        dst,src,val=[],[],[]
        def insert(i,j,w):
            if abs(w)<1e-14:return
            dst.append(i.ravel())
            src.append(j.ravel())
            val.append(np.full(i.size,w))
        if k<L:
            def selection(pos,a,cell):
                block=[all_]*len(dims)
                block[0],block[1],block[3+k]=pos,a,cell
                return tuple(block)
            potential[selection(all_,all_,0)]+=preload[k]
            potential[selection(all_,all_,slice(1,None))]+=cost[k]
            for i in range(n):
                for j in range(n):
                    insert(idx[selection(k+1,i,1+i*n+j)],idx[selection(k,j,0)],1/sqrt(n))
        else:
            for a,b in zip(*np.nonzero(U)):
                i,r,u=a//(2*n),a//2%n,a%2
                j,s,v=b//(2*n),b//2%n,b%2
                insert(idx[k+1,i,r,...,u],idx[k,j,s,...,v],U[a,b])
        gate=sp.csr_matrix((np.concatenate(val),(np.concatenate(dst),np.concatenate(src))),
                           shape=(D,D))
        w=-sqrt((k+1)*(N-k))
        H=H+w*(gate+gate.T)
        path.append(gate@path[-1])
        h[k+1,k]=h[k,k+1]=w
    for k in range(N+1):
        h[k,k]=sum(cost[:k])+sum(preload[k:])
    potential[N,...,1]+=bias
    H=H+sp.diags(potential.ravel())
    assert (H-H.T).nnz==0
    V=np.column_stack(path)
    close(V.T@V,np.eye(N+1))
    leak=np.linalg.norm(H@V-V@h)
    if not bias:close(leak,0)
    else:assert leak>0.1
    def trial(t):
        psi=expm_multiply((-1j*t)*H,path[0])
        close(np.vdot(psi,psi),1)
        close(np.vdot(psi,H@psi),h[0,0])
        clicks=np.sum(np.abs(psi.reshape(dims)[N].reshape(-1,2))**2,axis=0)
        p=sum(clicks)
        r=clicks[1]/p
        if not bias:
            close(psi,V@expm(-1j*t*h)[:,0])
            close(r,1/n**2)
            if cost==preload:close(p,np.sin(t)**(2*N))
        else:assert abs(r-1/n**2)>0.008
        print('%d  %d  %6d  %9.6f  %10.7f  %10.7f  %10.7f  %10.7f'%
              (n,L,D,leak,t,p,clicks[1],r))
    trial(pi/2)
    if bias and L==2:
        from scipy.sparse.linalg import spsolve
        def readings(rev,extra):
            # In swapped coordinates conjugate by X only at N, then relabel
            # the two terminal energies. Port 1 always denotes logical yes.
            delta=np.zeros(dims)
            if rev:
                delta[N,...,1]=-bias
                delta[N,...,0]=bias
            delta[N,...,1]+=extra
            HH=H+sp.diags(delta.ravel())
            def pair(a):
                v=np.sum(abs(a.reshape(dims)[N].reshape(-1,2))**2,axis=0)
                return v[0]/v[1]
            t=pi/2
            raw=pair(expm_multiply((-1j*t)*HH,path[0]))
            filt=[]
            for z in [sum(preload)+.63+.4j, sum(preload)-.82+.1j]:
                operator=z*sp.eye(D,format='csc')-HH.tocsc()
                resp=spsolve(operator,path[0])
                close(operator@resp,path[0])
                filt.append(pair(resp))
            return np.array([raw]+filt)
        q=readings(False,0.)
        r=readings(True,0.)
        recovered=1/(1+np.sqrt(q*r))
        close(recovered[1:],1/n**2)
        assert abs(recovered[0]-1/n**2)>1e-5
        fail=1/(1+np.sqrt(q*readings(True,.35)))
        assert abs(fail[1]-1/n**2)>1e-4
        print('  no/yes odds   snapshot  frequency1  frequency2')
        for title,a in [('usual',q),('swapped',r),('corrected p',recovered),
                        ('drifted p',fail)]:
            print('  %11s %11.7f %11.7f %11.7f'%((title,)+tuple(a)))

    if not bias:trial(0.8)

for n in [2,3,4,5]:
    link(n)
print('n  L     dim     defect          Jt     arrival    yes mass   given end')
for n in (2,3):
    for cells in ([2.,3.],[0.,0.]):
        apparatus(n,[2.,3.],cells)
    apparatus(n,[2.,3.],[2.,3.],3.)
apparatus(3,[1.,4.,2.],[1.,4.,2.])
print('Long-window arrival at matched L=3: %.7f'%(comb(8,4)/4**4))
