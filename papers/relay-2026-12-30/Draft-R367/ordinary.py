"""R367. Ordinary binary records only. No cross-history interference in the simulator.
The 512 setting demonstration is special to the full two-slot span example.
"""
import numpy as np
from scipy.linalg import expm
from readback import I,X,Y,Z,PAULI,dagger,contacts,generator,size,twirl,sample
B=[I,X,Y,Z]
def P(n):return (I+sum(a*b for a,b in zip(n,PAULI)))/2
def orbit(A):return [b@A@b for b in B]

def acquire(h,axis,r):
    # Sequential Lüders projectors with independent Pauli flips before/after.
    d=len(h)
    root=lambda a:np.kron(a,np.eye(d//2))
    q=root(P(axis))
    flips=list(map(root,B))
    freq=[]
    for g in flips[1:]:
        W=q@g@q
        freq.append(np.linalg.norm(W,'fro')**2/np.trace(q).real)
    tables=[]
    for t1,t2 in [(1+r,1+r),(1,r)]:
        u,v=expm(-1j*t1*h),expm(-1j*t2*h)
        prob=np.zeros((4,4,4,4))
        for x,y,z,w in np.ndindex(prob.shape):
            word=q@flips[w]@v@flips[z]@q@flips[y]@u@flips[x]@q
            prob[x,y,z,w]=np.linalg.norm(word,'fro')**2/d
        tables.append(prob)
    return np.array(freq),tables

def gram(freq,prob):
    # Choose the all-positive representative. Remaining ambiguity is conjugation.
    effects=orbit(P(np.sqrt(freq)))
    overlap=np.array([[np.trace(a@b).real for b in effects] for a in effects])
    assert np.linalg.matrix_rank(overlap)==4
    dual=[sum(c*A for c,A in zip(row,effects)) for row in np.linalg.inv(overlap)]
    inp=np.empty((4,4,4),complex)
    out=np.empty_like(inp)
    mid=np.empty((4,4,4,4),complex)
    for i,j,k in np.ndindex(inp.shape):
        inp[i,j,k]=np.trace(dual[k]@B[j]@B[i])
        out[i,j,k]=np.trace(dual[k]@B[i]@B[j])
        for l in range(4):
            mid[i,j,k,l]=np.trace(dual[l]@B[j]@dual[k]@B[i])
    return np.einsum('aix,bjyz,ckw,xyzw->abcijk',inp,mid,out,prob,optimize=True).reshape(64,64)

def infer(freq,tables):
    g,m=[gram(freq,t) for t in tables]
    rows=np.array([16*i+4*j for i in range(4) for j in range(4)])
    old=g[np.ix_(rows,rows)]
    outside=np.array([16*i+j for i in range(4) for j in range(4)])
    assert np.max(abs(old-m[np.ix_(outside,outside)]))<1e-10
    val,v=np.linalg.eigh(old)
    assert min(val)>1e-7 and np.linalg.matrix_rank(g,tol=1e-8)==16
    basis=np.sqrt(val)[:,None]*dagger(v)
    inv=np.linalg.inv(basis)
    coords=dagger(inv)@g[rows,:]
    lifted=dagger(inv)@m[outside,:]
    assert np.linalg.norm(dagger(lifted)@lifted-m)<1e-7
    G=coords[:,:16]@inv
    assert size(dagger(G)@G-np.eye(16))<1e-8
    R=[]
    for b in B:
        rot=np.array([[np.trace(d@a@b)/2 for a in B] for d in B])
        R.append(basis@np.kron(rot,np.eye(4))@inv)
    def right(x):
        return sum(c*R[i]@G@R[j]@dagger(G) for (i,j),c in zip(np.ndindex(4,4),inv@x))
    first=lifted[:,[0,4,8,12]]
    alpha=np.column_stack([right(first[:,i])@G@first[:,j] for i,j in np.ndindex(4,4)])@inv
    beta=G@dagger(alpha)
    assert max(size(dagger(t)@t-np.eye(16)) for t in (alpha,beta))<1e-8
    K,ratio=generator(alpha,beta)
    E=[a.T for a in R[1:]]
    a=contacts([E],K)
    fields=np.array([np.trace(z).real/16 for z in a])
    a=[z-c*np.eye(16) for z,c in zip(a,fields)]
    product=np.array([[np.trace(x@y).real/16 for x in a] for y in a])
    # Recover hidden frame from the first two contact rows.
    f=a[0]/size(a[0])
    b=a[1]-f*product[0,1]/size(a[0])
    b=b/size(b)
    hidden=[f,b,-1j*f@b]
    remote=np.array([np.trace(z@K).real/16 for z in hidden])
    J=np.array([[np.trace(z@q).real/16 for q in hidden] for z in a])
    assert abs(np.linalg.det(J))>1e-7
    return ratio,fields,product,remote,J

def main():
    rng=np.random.default_rng(36745)
    for idx,r in enumerate([np.sqrt(7),np.sqrt(3),np.sqrt(2)]):
        h,f,d=sample(2,[(0,1)],rng)
        a=np.array([2.,3.,4.])/np.sqrt(29.)
        data=acquire(h,a,r)
        rate,fields,c,rem,b=infer(*data)
        J=d[0,1]
        assert abs(rate-r)<1e-7 and np.linalg.norm(fields-f[0])<1e-7
        assert np.linalg.norm(c-J@J.T)<1e-7
        M=np.linalg.solve(J,b)
        assert np.linalg.norm(M@M.T-np.eye(3))<1e-6 and np.linalg.det(M)>0
        assert np.linalg.norm(rem-f[1]@M)<1e-6
        # Global conjugation reverses H and the Y axis of the detector.
        twin=acquire(-h.conj(),a*[1,-1,1],r)
        assert all(np.max(abs(np.asarray(x)-np.asarray(y)))<1e-12 for x,y in zip(data,twin))
        print('Model',idx+1,'ratio %.7f'%rate,'full fields and bond recovered in matched frames.')
    print('All 3 conjugate twins matched every binary setting.')
    for n in [[0,0,1],[.6,0,.8]]:
        assert np.linalg.matrix_rank(np.array([w.ravel() for w in orbit(P(n))]))<4
    print('Two incomplete detector orbits correctly fail the span condition.')
if __name__=='__main__':main()
