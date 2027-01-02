"""Finite implicit pressure test with Lorentz rows. Python 3.11 + NumPy."""
from itertools import combinations, combinations_with_replacement
import numpy as np
from numpy.linalg import svd, norm

edges=list(combinations(range(4),2))
R=[ij for ij in combinations_with_replacement(range(6),2) if ij!=(2,3)]
S=list(combinations_with_replacement(range(4),2))
I=np.eye(4,dtype=np.int64)
g=np.diag([1,-1,-1,-1])
stress=np.array([np.outer(I[i],I[j])+int(i!=j)*np.outer(I[j],I[i]) for i,j in S])
idx=tuple(zip(*S))
ixr=tuple(zip(*R))
skew=np.array([np.outer(I[i],I[j])-np.outer(I[j],I[i]) for i,j in edges])
dual=skew[::-1]*np.array([1,-1,1,1,-1,1])[:,None,None]

def ric(U):
    G=np.einsum('ij,iac,cd,jbd->ab',U,skew,g,skew)
    return G

def ricmap():
    out=[]
    for i,j in R:
        M=np.zeros((6,6),dtype=int)
        M[i,j]=M[j,i]=1
        M[2,3]=M[3,2]=M[1,4]-M[0,5]
        out.append(ric(M)[idx])
    return np.array(out).T

def symbol(n):
    A=dual@n
    E=A@stress[4:]@A.T
    return E[(slice(None),*ixr)].T

def tangent(U):
    for i,j in edges:
        Z=np.zeros_like(g)
        Z[i,j]=1
        Z[j,i]=-g[i,i]*g[j,j]
        W=(Z@skew+skew@Z.T)[(slice(None),*tuple(zip(*edges)))].T
        X=(W@U+U@W.T)[ixr]
        Y=(Z@stress+stress@Z.T)[(slice(None),*idx)].T
        yield X,Y

def rows(A,B):
    # A maps d vertical directions into m ambient entries, B maps test variables.
    m,d=A.shape
    if not d:return B
    def pair(i,j):
        return A[i,0]*A[j,1]-A[i,1]*A[j,0]
    if d==1:return np.array([A[i,0]*B[j]-A[j,0]*B[i] for i,j in combinations(range(m),2)])
    return np.array([pair(i,j)*B[k]+pair(j,k)*B[i]+pair(k,i)*B[j] for i,j,k in combinations(range(m),3)])

def rank(A):
    p=1009
    a=A.copy()%p
    k=0
    for j in range(a.shape[1]):
        found=np.flatnonzero(a[k:,j])
        if not len(found):continue
        i=k+found[0]
        a[[k,i]]=a[[i,k]]
        r=a[k,j:]*pow(int(a[k,j]),-1,p)%p
        loc=k+1+np.flatnonzero(a[k+1:,j])
        a[loc,j:]=(a[loc,j:]-a[loc,j,None]*r)%p
        k+=1
    return k

def exact(U,V,ns):
    G=ricmap()
    A=np.vstack([rows(V,np.hstack([np.kron(np.eye(10,dtype=int),X),-Y])) for X,Y in tangent(U)])
    blocks=[A]
    for n in ns:
        C=symbol(n)
        B=(stress@n).T
        L=rows(B@V,B)
        assert rank(B@V)==V.shape[1]
        blocks.append(np.pad(np.kron(L,C.T),((0,0),(0,10))))
    A=np.vstack(blocks)
    proof=np.stack([np.r_[G.ravel(),ric(U)[idx]],np.r_[np.zeros(200,dtype=int),g[idx]]])
    assert not (A@proof.T).any()
    if V.shape[1]:assert not (A[:,:200]@np.kron(V,np.eye(20,dtype=int))).any()
    return [rank(np.vstack(blocks[:i+1])) for i in range(6,len(ns)+1)]
U=np.array([[2,1,0,0,0,0],[1,3,1,0,0,0],[0,1,5,0,0,0],
            [0,0,0,7,1,0],[0,0,0,1,11,1],[0,0,0,0,1,13]],dtype=np.int64)
V0=np.stack([g[idx],ric(U)[idx]],axis=1)
N=np.array([[16,-8,5,3],[16,-1,-1,7],[16,-8,4,-6],[16,-8,1,9],[16,4,5,4],
            [16,5,0,-7],[16,6,-1,0],[16,-2,-6,8],[16,5,3,-2],[16,6,1,-1],
            [16,-1,-5,-8],[16,1,7,-8],[16,7,6,-4],[16,3,-6,5],[16,4,-3,-8],[16,9,-1,7]])

def left(A):
    return svd(A,full_matrices=True)[0][:,A.shape[1]:].T
def spectrum(A):
    return svd(A,compute_uv=False)
def ortho(C):
    return np.linalg.qr(C)[0]

def condition(U,V,N):
    # Direct projected pressure and Lorentz operator, orthonormal stress coordinates.
    D=np.diag(norm(stress,axis=(1,2)))
    Di=np.linalg.inv(D)
    F=left(D@V)
    V=ortho(D@V)
    metric=D@g[idx]
    L=D@ricmap()
    blocks=[]
    for X,Y in tangent(U):
        blocks.append(np.hstack([np.kron(np.eye(len(F)),X),-F@D@Y@Di]))
    C=[]
    Qs=[]
    for x in N:
        n=x/norm(x)
        c=ortho(symbol(n))
        C.append(c)
        B=(stress@n).T@Di
        Q=left(B@V)
        Qs.append(Q)
        blocks.append(np.pad(np.kron(Q@B@F.T,c.T),((0,0),(0,10))))
    A=np.vstack(blocks)
    truth=np.r_[(F@L).ravel(),D@ric(U)[idx]]
    cosm=np.r_[np.zeros(F.shape[0]*20),metric]
    assert norm(A@truth)<1e-10 and norm(A@cosm)<1e-10
    X=np.hstack(C)
    B=np.vstack([(Q@((L@x).T@Di@stress.reshape(10,16)).reshape(-1,4,4)).reshape(-1,4)
                 for Q,x in zip(Qs[:2],C[:2])])
    assert A.shape[0]>=A.shape[1]
    return spectrum(A)[-3],spectrum(X)[-1],spectrum(B)[-1],norm(F@L,2)

def main():
    assert all(n@g@n>0 for n in N)
    for d,m in enumerate([8,8,10]):
        V=V0[:,:d]
        ranks=exact(U,V,N[:10])
        assert ranks[m-6]==208-20*d and ranks[m-7]<208-20*d
        assert rank(np.hstack([symbol(n) for n in N[:m]]))==20
        assert all(rank(ricmap()@symbol(n))==6 for n in N[:m])
        print('d',d,'rank mod 1009, normals 6..10',ranks,'curvature 20 pressures 6')
    print('tilt scale   joint gap    curvature gap     two-normal gradient gap')
    gaps=[]
    for scale in [1.,.5,.2,.1,.05]:
        a,b,c,j=condition(U,V0,N*[1.,scale,scale,scale])
        print(f'{scale:6.2f} {a:15.6e} {b:15.6e} {c:20.6e}')
        gaps.append((a,b,c))
    assert all(x>y>0 for old,new in zip(gaps,gaps[1:]) for x,y in zip(old,new))
    assert condition(np.zeros_like(U),V0,N)[0]<1e-12
    # Fixed-calibration, ideal central readings with conservative derivative intervals.
    # C_i orthonormal and y_i=L x_i. Block-level errors bound each of X,Y in Frobenius.
    a,b,c=gaps[0]
    print('sample error   amplitude     derivative radius     joint bound')
    for noise in (1.e-6,1.e-9,1.e-12,1.e-15):
        h=(3*noise)**(1/3)
        f=noise/h+h*h/6
        # V fixed. ||P Yhat||op <= ||P L||op ||Xhat||op <= j sqrt(16).
        z=(j*4+4*f)/(b-4*f)
        error=4*(1+z)*f/(1-f)/a
        print(f'{noise:12.0e} {h:14.6e} {f:18.6e} {error:16.6e}')
        assert b>4*f and f<1
    # Sharpness of central regularity bound for one column.
    for noise in (1.e-9,1.e-12):
        h=(3*noise)**(1/3)
        D=lambda t:t+t**3/6
        slope=(D(h)+noise-D(-h)+noise)/(2*h)
        assert abs(slope-1-(noise/h+h*h/6))<1e-14
    # Direct contraction check of the projected gradient inequality.
    grad=np.array([.6,-.3,.2,.5])
    assert norm(grad)>0 and c>.5
    L=ricmap()
    F=ortho(V0)
    B=[]
    for n in N[:2]:
        C=ortho(symbol(n))
        Q=left((stress@n).T@F)
        for X in C.T:
            dotG=np.einsum('i,iab->ab',L@X,stress)
            assert norm(dotG@n)<1e-12
            B.append(Q@dotG)
    B=np.vstack(B)
    assert abs(spectrum(B)[-1]-c)<1e-12
    assert norm(B@grad)>=c*norm(grad)
    print('Zero-curvature rank loss, centered error sharpness and gradient inequality checked')

    # Calibrate two extra vertical changes with bounded synthetic measurement error.
    X=np.hstack([ortho(symbol(n)) for n in N])
    D=np.diag(norm(stress,axis=(1,2)))
    Y=D@L@X
    P=ortho(D@V0)
    W=left(X.T).T
    assert norm(Y@W)<1.e-10
    X=np.hstack([X,np.zeros((20,2))])
    Y=np.hstack([Y,P])
    rng=np.random.default_rng(593)
    def noise(M,e):
        z=rng.normal(size=M.shape)
        return M+z*(e/norm(z))
    for e in [1.e-3,1.e-5,1.e-7]:
        Ahat,Bhat=noise(X,e),noise(Y,e)
        j=(norm(Bhat,2)+e)/(spectrum(Ahat)[-1]-e)
        null=left(Ahat.T).T
        _,sing,Vh=svd(Bhat@null,full_matrices=False)
        B=null@Vh.T[:,:2]
        A=Bhat@B
        bound=(e+j*e)/sing[1]
        angle=norm(left(P)@ortho(A),2)
        assert bound<1 and angle<=bound
        print(f'Vertical calibration, noise {e:.0e}, sine {angle:.4e}, bound {bound:.4e}')

if __name__=='__main__':main()
