"""R222. Coherent boundary data, fixed contact shells, and scale inversion.
Exact statements are in Pair.md. These examples use double precision.
"""
import numpy as np
from itertools import product

kron = np.kron
power = np.linalg.matrix_power
norm = np.linalg.norm


def adj(x):
    return x.T.conj()


def swap(n):
    return np.eye(n*n).reshape(n,n,n,n).transpose(1,0,2,3).reshape(n*n,n*n)


def free(h, xi=1):
    eye=np.eye(len(h))
    return kron(h,eye)+xi*kron(eye,h)


def moment(g,j,k):
    b=kron(np.eye(len(j)),j)
    return adj(b)@power(g,k)@b


def contact(ps):
    return sum(kron(p,p) for p in ps)


def algebras(h,ps):
    n=len(h)
    c=np.vstack([kron(x,np.eye(n))-kron(np.eye(n),x.T) for x in [h]+ps])
    return n*n-np.linalg.matrix_rank(c,tol=1e-10)


def chain():
    h=kron(np.diag([1.,1.],1)+np.diag([1.,1.],-1),np.eye(2))
    j=np.eye(6)[:,:2]
    a=[np.diag([float(i in s) for i in range(6)]) for s in ((0,1),(2,3),(4,5))]
    b=[np.diag([float(i in s) for i in range(6)]) for s in ((0,1),(2,5),(4,3))]
    g0,g1=free(h)+contact(a),free(h)+contact(b)
    for k in (0,1,2):
        assert norm(moment(g0,j,k)-moment(g1,j,k))<1e-12
    diff=moment(g0,j,3)-moment(g1,j,3)
    assert abs(norm(diff,ord=2)-1)<1e-12
    base=free(h)+kron(a[0],a[0])
    for ps,g in ((a,g0),(b,g1)):
        new=moment(g,j,3)-moment(base,j,3)
        eq=sum(kron(p,adj(j)@h@p@h@j) for p in ps[1:])
        assert norm(new-eq)<1e-12
    assert [algebras(h,x) for x in (a,b)]==[4,2]
    flip=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    action=kron(kron(np.eye(3),flip),flip)
    # Joint rotation symmetry holds for the original partition but fails already
    # at order three when the two blue orbitals are interchanged.
    for g,ok in [(g0,True),(g1,False)]:
        m3=moment(g,j,3)
        assert bool(norm(m3@action-action@m3)<1e-12)==ok
    X2=np.array([[0.,1.],[1.,0.]])
    relabel=kron(kron(np.eye(3),X2),X2)
    assert norm(m3@relabel-relabel@m3)<1e-12
    # Nonlocal interaction at a single scale. Every delay record agrees.
    hidden=np.eye(6)-a[0]
    U=np.eye(36)-2*kron(hidden,hidden)
    V=U@g0@U-free(h)
    X=kron(a[0],np.eye(6))
    assert norm(V@X-X@V)>1
    for k in range(10):
        assert norm(moment(free(h)+V,j,k)-moment(g0,j,k))<1e-12
    print('Both contact assignments match through order 2. Third difference norm 1.')
    print('Commutant dimensions 4 and 2. Double-hidden gauge matched 10 moments.')


def stability():
    from scipy.linalg import expm
    rng=np.random.default_rng(96)
    ps=[np.diag([float(i in s) for i in range(6)]) for s in ((0,1),(2,3),(4,5))]
    strengths=[1.,1.,-1.2]
    v=sum(g*kron(p,p) for g,p in zip(strengths,ps))
    for scale in (.0001,.001,.005):
        t=rng.normal(size=(6,6))+1j*rng.normal(size=(6,6))
        U=expm(scale*(t-adj(t)))
        qs=[U@p@adj(U) for p in ps]
        u=sum(g*kron(q,q) for g,q in zip(strengths,qs))
        delta=norm(u-v)
        assert delta<.5
        for p,q,g in zip(ps,qs,strengths):
            Y=np.einsum('aibj,ji->ab',u.reshape(6,6,6,6),p)/(g*np.trace(p))
            w,R=np.linalg.eigh(Y)
            Y1=R[:,w>.5]@adj(R[:,w>.5])
            assert norm(Y-p)<=delta/(abs(g)*np.sqrt(2))+1e-14
            assert norm(Y1-q)<1e-12 and norm(Y1-p,ord=2)<=2*delta
    print('Nine site matches under perturbation passed, including tied strengths.')


def sampled_moments(H,J,g,s,K):
    """Synthesize actual end-delay and overlap-delay data, then recover moments.
    H is diagonal with two distinct eigenvalues. We use its two end delays.
    G has known spectral nodes in this numerical subtest only.
    """
    from scipy.linalg import expm
    d=np.pi/(2*s)
    x=np.column_stack([expm(-1j*H*s*u)@J for u in [0.,d]])
    y=np.vstack([adj(J)@expm(-1j*H*s*v) for v in [0.,d]])
    assert max(np.linalg.cond(x),np.linalg.cond(y))<1.01
    A=kron(x,J)
    B=kron(y,adj(J))
    energies=np.linalg.eigvalsh(g)
    assert np.min(np.diff(energies))>.00001
    delta=2*np.pi/(1.2*np.ptp(energies))
    times=delta*np.arange(2*len(g))
    nodes=np.exp(-1j*np.outer(times,energies))
    observations=np.array([B@expm(-1j*g*t)@A for t in times])
    weights=np.linalg.lstsq(nodes,observations.reshape(len(times),-1),rcond=None)[0]
    left=kron(np.linalg.inv(y),np.eye(J.shape[1]))
    right=kron(np.linalg.inv(x),np.eye(J.shape[1]))
    for k in range(1,K+1):
        recover=left@((energies**k)@weights).reshape(observations.shape[1:])@right
        assert norm(recover-moment(g,J,k))<1e-7


def invert():
    # Two double eigenspaces. One port illuminates all four modes by free delays.
    H=np.diag([-1.,-1.,1.,1.])
    J=np.vstack((np.eye(2),np.eye(2)))/np.sqrt(2.)
    n=4
    energies=[-1.,1.]
    e=np.diag(H)
    h=len(energies)
    K=2*h-1
    rng=np.random.default_rng(222)
    W=rng.normal(size=(16,16))+1j*rng.normal(size=(16,16))
    S=swap(4)
    W=(W+adj(W))/9
    V=(W+S@W@S)/2
    assert norm(V-adj(V))+norm(V@S-S@V)<1e-12
    ratios=[.7,1.6]
    scales=[.5,1.,2.]
    # The unknown is a generic Hermitian exchange-symmetric interaction.
    rows=[]
    for xi in ratios:
        F=free(H,xi)
        for s in scales:
            if xi==ratios[0] and s==1:
                sampled_moments(H,J,s*F+V,s,K)
        for k in range(1,K+1):
            samples=np.array([moment(s*F+V,J,k)-s**k*moment(F,J,k) for s in scales])
            D=np.vander(scales,k,increasing=True)
            ck=np.linalg.lstsq(D,samples.reshape(len(scales),-1),rcond=None)[0][-1]
            rows.append((xi,k,ck.reshape(n,2,n,2)))
    recovered=np.full((n,n,n,n),np.nan+0j)
    smallest=1e9
    for phase in (1,2):
        for a,b in product(range(n),repeat=2):
            if (e[a]!=e[b])!=(phase==1):
                continue
            coeff=[]
            rhs=[]
            for xi,k,record in rows:
                A=e[a]+xi*np.asarray(energies)
                B=e[b]+xi*np.asarray(energies)
                mat=np.array([[sum(x**l*y**(k-1-l) for l in range(k))
                               for y in B] for x in A])
                # Both port restrictions are identity / sqrt(2).
                item=record[a,:,b,:]*2
                if phase==1:
                    coeff.append(mat.ravel())
                else:
                    coeff.append(np.diag(mat))
                    for i,j in [(0,1),(1,0)]:
                        sl=recovered[a,2*i:2*i+2,b,2*j:2*j+2]
                        item=item-mat[i,j]*sl
                rhs.append(item.ravel())
            coeff=np.array(coeff)
            smallest=min(smallest,np.linalg.svd(coeff,compute_uv=False)[-1])
            entries=np.linalg.lstsq(coeff,rhs,rcond=None)[0]
            for z,x in enumerate(entries):
                i,j=divmod(z,2) if phase==1 else (z,z)
                recovered[a,2*i:2*i+2,b,2*j:2*j+2]=x.reshape(2,2)
                if phase==1:
                    recovered[2*i:2*i+2,a,2*j:2*j+2,b]=x.reshape(2,2)
    assert norm(recovered.reshape(V.shape)-V)<1e-10
    assert smallest>1e-3
    print('Two rates, three scales. Degenerate 4-mode system. All 256 entries recovered.')
    print('Block solves minimum singular value %.7f.'%smallest)
    print('End-delay data with supplied spectral nodes matched the first three moments.')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required.')
    chain()
    stability()
    invert()
