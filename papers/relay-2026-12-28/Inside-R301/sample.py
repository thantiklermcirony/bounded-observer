"""R301. A numerical 1012-dimensional realization, independent of the existence proof."""
import numpy as np
D=252
R=[D,210,210,120,120,45,45,10]
c=D/sum(R)
def blocks(ns):
    b=np.cumsum([0]+ns)
    return [slice(i,j) for i,j in zip(b,b[1:])]
def projection_sample():
    n=[42,42,88,88,45,45,10]
    s=[-1,-1,1,1,1,1,1]
    rng=np.random.default_rng(1)
    def ortho(x):
        return x@np.linalg.inv(np.linalg.cholesky(x.T@x).T)
    I=np.eye(188)
    X=[np.linalg.qr(rng.standard_normal((188,r)),mode='reduced')[0] for r in n]
    Y=[x.copy() for x in X]
    for i in range(1300):
        F=sum(sign*(x@x.T) for x,sign in zip(X,s))-48/47*I
        P=[ortho(x-.18*sign*(F@x)) for x,sign in zip(X,s)]
        X=[ortho(u+(i/(i+4))*(u-v)) for u,v in zip(P,Y)]
        Y=P
    assert np.linalg.norm(F)<1e-5
    vs=[]
    for j,x in enumerate(X):
        h=np.linalg.qr(x,mode='complete')[0][:,42:] if j<2 else x
        l=np.eye(64) if j<2 else np.eye(64)[:,0:32] if j==2 else np.eye(64)[:,32:] if j==3 else np.eye(64)[:,:0]
        q=np.zeros((l.shape[1]+h.shape[1],D))
        q[:l.shape[1],:64]=l.T
        q[l.shape[1]:,64:]=h.T
        vs.append(np.sqrt(c)*q)
    L=np.vstack(vs)
    S=np.linalg.cholesky(np.eye(D)-L.T@L).T
    V=np.vstack([S,L])
    assert np.allclose(V.T@V,np.eye(D),rtol=0,atol=1e-11)
    E=S.T@S
    cv=np.linalg.norm(E/c-np.eye(D))/np.sqrt(D*(D+1))
    assert abs(cv-np.sqrt(16/47195379))<1e-10
    assert max(np.linalg.norm(q@q.T-c*np.eye(len(q))) for q in vs)<1e-10
    return V,cv

def other_columns(V):
    rng=np.random.default_rng(99)
    C=np.linalg.qr(V,mode='complete')[0][:,D:]
    C=C@np.linalg.qr(rng.normal(size=(len(C.T),)*2))[0]
    outs=blocks(R)
    widths=R[1:]
    cols=blocks(widths)
    for _ in range(12):
        # Center the 7 by 6 independent trace errors. Rotate different input
        # sectors into one another using the minimum-norm linearized solution.
        B=np.stack([C[i].T@C[i] for i in outs[:-1]])
        E=np.array([np.trace(B[:,a,a],axis1=1,axis2=2) for a in cols[:-1]])
        E-=np.outer(widths[:-1],R[:-1])/sum(R)
        if np.max(np.abs(E))<1e-10:break
        H=np.zeros((7,7,7,7))
        for i,aa in enumerate(cols):
            for j,bb in enumerate(cols[:i]):
                G=2*B[:,bb,aa].reshape(7,-1)
                gram=G@G.T
                H[i,:,i,:]+=gram
                H[j,:,j,:]+=gram
                H[i,:,j,:]-=gram
                H[j,:,i,:]-=gram
        lam=np.zeros((7,7))
        lam[:-1]=np.linalg.solve(H[:6,:,:6,:].reshape(42,42),-E.ravel()).reshape(6,7)
        K=np.zeros((C.shape[1],)*2)
        for i,aa in enumerate(cols):
            for j,bb in enumerate(cols[:i]):
                K[bb,aa]=2*np.einsum('i,ijk->jk',lam[i]-lam[j],B[:,bb,aa])
                K[aa,bb]=-K[bb,aa].T
        C+=C@np.linalg.solve(np.eye(len(K))-K/2,K)
    return np.column_stack([V,C])
def build():
    V,cv=projection_sample()
    U=other_columns(V)
    err=np.linalg.norm(U.T@U-np.eye(len(U)))
    assert err<1e-10
    probs=np.array([[np.linalg.norm(U[i,j])**2/r for j,r in zip(blocks(R),R)] for i in blocks(R)])
    assert np.max(abs(probs-np.array(R)[:,None]/sum(R)))<1e-10
    return U,cv
if __name__=='__main__':
    U,cv=build()
    print("Order",len(U),"orthogonality error below 1e-10 in Frobenius norm.")
    print("All 64 sector means within 1e-10.")
    print("Seven light row Grams within 1e-10 of (63/253) I.")
    print("Relative SD of silence %.9f"%cv)
