"""R368. Blind two-qubit reconstruction from synthetic unconditional records.
Keep adjacent to ../Draft-R367. Inference receives only the table function.
"""
import sys,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Draft-R367'))
import numpy as np
from scipy.linalg import expm,toeplitz,qr
from readback import I,X,Y,Z,sample,dagger
from timing import feasible
from scipy.linalg import schur

def half_generator(t,u):
    _,V=schur(t+(.37+.68j)*u,output='complex')
    x,y=[np.angle(np.diag(dagger(V)@a@V)) for a in (t,u)]
    intervals=feasible(list(zip(x/(2*np.pi),y/(2*np.pi))),err=1e-8)
    assert len(intervals)==1
    lo,hi=intervals[0]
    # For each first phase lift in the band, demand interval consistency
    # with a second phase lift. Refit by least squares after resolving all lifts.
    w=[]; v=[]; tol=2*np.pi*1e-8
    for a,b in zip(x,y):
        ok=[]
        for q in a+2*np.pi*np.arange(-7,8):
            if abs(q)>40+tol:continue
            for p in b+2*np.pi*np.arange(-20,21):
                if min((q-tol)*lo,(q-tol)*hi)<=p+tol and max((q+tol)*lo,(q+tol)*hi)>=p-tol:
                    ok.append((q,p))
        assert len(ok)==1
        q,p=ok[0]; w.append(q);v.append(p)
    ratio=np.dot(w,v)/np.dot(w,w)
    assert lo<=ratio<=hi
    A=(V*(1j*np.array(w)/2))@dagger(V)
    assert abs(A.imag).max()<1e-7
    assert max(np.linalg.norm(expm(2*s*A.real)-o) for o,s in [(t,1),(u,ratio)])<1e-7
    return A.real,ratio

P=[I,X,Y,Z]
basis=np.array([np.kron(a,b) for a in P for b in P])
def ptm(ks,base):
    B=np.array(base)
    m=sum((K@B@dagger(K)).reshape(len(B),-1)@B.conj().reshape(len(B),-1).T
          for K in ks).T/B.shape[-1]
    assert abs(m.imag).max()<1e-12
    return m.real

def device(h,r,kind,rng):
    if kind==0:
        # Z sensitivity, conditional damping and phase rotation.
        kraus=[]
        for p,q,a,b in [(.91,.22,.19,.41),(.09,.78,.28,-.74)]:
            R=expm(-1j*b*Z)@np.diag(np.sqrt([p,q]))
            kraus.append([np.diag([1,np.sqrt(1-a)])@R,np.array([[0,np.sqrt(a)],[0,0]])@R])
    else:
        A=rng.normal(size=(8,2))+1j*rng.normal(size=(8,2))
        Q,_=np.linalg.qr(A)
        kraus=[np.split(q,2) for q in np.split(Q,2)]
    M=np.array([ptm(ks,P) for ks in kraus])
    assert np.linalg.norm(M.sum(axis=0)[0]-np.eye(4)[0])<1e-12
    ops=[ptm([u],basis) for u in [expm(-1j*h),expm(-1j*r*h),np.kron(X,I),np.kron(Z,I)]]
    B=[np.kron(m,np.eye(4)) for m in M]
    flips=[np.eye(16),ops[2],ops[2]@ops[3],ops[3]]
    signs=np.array([1,-1,-1,1])/4
    out=np.array([f@B[0][:,0] for f in flips])
    read=np.array([B[0][0,:]@f for f in flips])
    def forward(w):
        t=np.eye(16)
        for j in w:t=ops[j]@t
        return t
    counts=[0,0]
    def table(prefix,suffix,middle=None):
        # At trace, both endpoint events plus. Optional middle branch.
        L=np.array([read@forward(w) for w in suffix])
        R=np.array([out@forward(w).T for w in prefix])
        if middle is not None:L=L@B[middle]
        raw=np.einsum("agd,bhd->agbh",L,R,optimize=True)
        assert raw.min()>-1e-9 and raw.max()<1+1e-9
        counts[int(middle is not None)]+=raw.size
        return np.einsum('agbh,g,h->ab',raw,signs,signs,optimize=True)
    return table,M,counts

def random_words(rng,n):
    return [tuple(rng.integers(0,4,size=rng.integers(12,38))) for _ in range(n)]

def recover(table):
    rng=np.random.default_rng(258)
    scale=table([()],[()])[0,0]
    assert abs(scale)>1e-6
    left=[()]+random_words(rng,40)
    right=[()]+random_words(rng,40)
    H=table(right,left)/scale
    l,s,r=np.linalg.svd(H,full_matrices=False)
    n=int(sum(s>1e-8))
    assert n==15 and s[n-1]>1e-4
    A=l[:,:n]*np.sqrt(s[:n])
    B=r[:n,:].T*np.sqrt(s[:n])
    lpinv,rpinv=np.linalg.pinv(A),np.linalg.pinv(B).T
    ops=[lpinv@(table([w+(j,) for w in right],left)/scale)@rpinv for j in range(4)]
    R=np.vstack([np.kron(op.T,op.T)-np.eye(n*n) for op in ops])
    _,sig,q=np.linalg.svd(R,full_matrices=False)
    assert sig[-2]>1e-6 and sig[-1]<1e-8
    G=q[-1].reshape(n,n)
    G=(G+G.T)/2
    G=G/(B[0]@G@B[0])
    a=np.linalg.cholesky(G).T
    ainv=np.linalg.inv(a)
    ops=[a@op@ainv for op in ops]
    assert max(np.linalg.norm(o.T@o-np.eye(n)) for o in ops)<1e-7
    origin=a@B[0]
    # Independent Gram check on each parent and its children.
    ids=qr(B.T,pivoting=True)[2][:n]
    words=[right[j] for j in ids]
    U=a@B[ids].T
    assert np.linalg.cond(U)<100
    names=words+[w+(j,) for j in range(4) for w in words]
    cols=np.column_stack([U]+[op@U for op in ops])
    def reverse(w):
        for m in [18,40,90,160]:
            ws=[w*j for j in range(m+1)]
            seq=(table(ws,[()])/scale)[0]
            gram=toeplitz(seq)
            b=np.linalg.lstsq(gram[1:,1:],seq[1:],rcond=2e-11)[0]
            weight=np.r_[-1.,b]
            score=weight@gram@weight
            if abs(score)<2e-12 and np.linalg.norm(b,1)<12:
                return b,ws[:-1]
        raise ValueError("unstable inverse weights")
    observed=[]
    for w in words:
        b,ws=reverse(w)
        observed.append(b@(table(names,ws)/scale))
    err=abs(np.array(observed)-U.T@cols).max()
    assert err<2e-6,err
    A,ratio=half_generator(*ops[:2])
    mid=[a@lpinv@(table(right,left,o)/scale)@rpinv@ainv for o in [0,1]]
    return ops[2:],A,ratio,origin,mid

def cross(v):
    x,y,z=v
    return np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
def unskew(A):return A[[2,0,1],[1,2,0]]
def signs():return itertools.product([1,-1],repeat=3)

def unfold(gates,A,origin,middle):
    X0,Z0=gates
    Id=np.eye(15)
    spaces=[]
    for p,q in [(1,1),(1,-1),(-1,-1),(-1,1)]:
        proj=(Id+p*X0)@(Id+q*Z0)/4
        ev,O=np.linalg.eigh(proj)
        spaces.append(O[:,ev>.5])
    hidden=spaces[0]
    assert [o.shape[1] for o in spaces]==[3,4,4,4]
    F=hidden.T@A@hidden
    remote=unskew(F)
    roots=[]; triples=[]; rows=[]
    for S in spaces[1:]:
        C=S.T@A@hidden
        D=S.T@A@S
        # The kernel direction and norm of C determine a bond row up to sign.
        _,s,V=np.linalg.svd(C)
        assert s[1]>1e-5 and s[-1]<1e-6
        row=s[0]*V[-1]; rows.append(row)
        G=cross(row)
        # T G=C and D T=T F determine T because F and G have different kernels.
        mat=np.vstack([np.kron(np.eye(4),G.T),np.kron(D,np.eye(3))-np.kron(np.eye(4),F.T)])
        T=np.linalg.lstsq(mat,np.r_[C.ravel(),np.zeros(12)],rcond=None)[0].reshape(4,3)
        assert np.linalg.norm(T.T@T-np.eye(3))<2e-5
        triples.append(S@T)
        roots.append(S@np.linalg.svd(T.T)[2][-1])
    assert abs(abs(roots[2]@origin)-1)<1e-5
    choices=[]
    for rsign in signs():
        u=[a*s for a,s in zip(roots,rsign)]
        field=np.array([u[(i+2)%3]@A@u[(i+1)%3] for i in range(3)])
        for tsign in signs():
            J=np.array(rows)*np.array(tsign)[:,None]
            Q=np.column_stack([hidden]+[np.column_stack([x,t*v]) for x,t,v in zip(u,tsign,triples)])
            target=np.zeros((16,16))
            target[:4,:4]=np.pad(F,((1,0),(1,0)))
            for i in range(3):
                g=cross(J[i])
                a=slice(4*i+4,4*i+8)
                target[a,1:4]=np.vstack([np.zeros(3),g])
                target[1:4,a]=-target[a,1:4].T
                target[a,a]=target[:4,:4]
                b=slice(4*((i+1)%3)+4,4*((i+1)%3)+8)
                c=slice(4*((i+2)%3)+4,4*((i+2)%3)+8)
                block=field[i]*np.eye(4)
                block[0,1:]=block[1:,0]=J[i]
                target[c,b]=block
                target[b,c]=-block
            if np.linalg.norm(Q.T@A@Q-target[1:,1:])>2e-5:continue
            M=[]
            for m in middle:
                full=np.pad(Q.T@m@Q,((1,0),(1,0)))
                branch=np.mean([full[j::4,j::4] for j in (1,2,3)],axis=0)
                assert np.linalg.norm(full[1:,1:]-np.kron(branch,np.eye(4))[1:,1:])<2e-5
                M.append(branch)
            choices.append((field,remote,J,np.array(M)))
    return choices

def validate(choices,f,b,M):
    for u,v,J,R in choices:
        found=False
        for sg in signs():
            S=np.diag(sg)
            eps=np.prod(sg)
            T=np.linalg.solve(b,eps*S@J)
            D=np.diag([1,*sg])
            loss=sum(np.linalg.norm(x) for x in [
                T.T@T-np.eye(3),np.linalg.det(T)-eps,u-eps*S@f[0],
                v-eps*f[1]@T,R-D@M@D])
            if loss<3e-5:found=True
        assert found,"unexplained solution"
    assert choices

def main():
    rng=np.random.default_rng(13689)
    for k,r in enumerate([np.sqrt(2),np.sqrt(5),np.sqrt(3),np.sqrt(7)]):
        h,f,J=sample(2,[(0,1)],rng)
        table,M,counts=device(h,r,k%2,rng)
        if k%2==0:assert np.linalg.norm(M[:,0,1:3])+np.linalg.norm(M[:,1:3,0])<1e-12
        gates,A,ratio,origin,mid=recover(table)
        assert abs(r-ratio)<1e-6
        choices=unfold(gates,A,origin,mid)
        validate(choices,f,J[0,1],M)
        print("Case",k+1,"Z-only" if k%2==0 else "general", "ratio %.7f"%ratio,
              "frames",len(choices),"Gram residual <2e-6")
    print("Both fields, complete bond, both detector branches matched in every returned frame.")
    print("Raw pair and triple probability evaluations, last case (including repeats)",*counts)
if __name__=="__main__":main()
