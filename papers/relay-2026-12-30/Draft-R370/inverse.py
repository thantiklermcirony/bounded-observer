"""R370. Blind two-qubit example from unconditional one-, two-, three-sign probabilities.
Run python -B inverse.py next to sibling Draft-R368 and Draft-R367 directories.
"""
import sys,os
from pathlib import Path
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[key]='1'
sys.dont_write_bytecode=True
parent=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(parent/'Draft-R368'),str(parent/'Draft-R367')]
import numpy as np
from scipy.linalg import expm
from axis import I,X,Y,Z,sample,dagger,basis,ptm,recover,cross,unskew,signs
norm=np.linalg.norm
Id=np.eye(4)

def observations(h,r,P):
    """Simulation only. Nothing except word probabilities is passed to infer."""
    gates=[ptm([g],basis) for g in (expm(-1j*h),expm(-1j*r*h),np.kron(X,I),np.kron(Z,I))]
    instruments=np.array([ptm([v],basis) for v in (P,Id-P)])
    count=[0,0,0]
    def forward(w):
        t=np.eye(16)
        for j in w:
            t=gates[j]@t
        return t
    def ask(prefix=None,suffix=None,middle=None):
        # Row index is a suffix, column index is a prefix.
        if prefix is None:
            count[0]+=1
            return float(instruments[0,0,0])
        left=np.array([instruments[0,0,:]@forward(w) for w in suffix])
        right=np.array([forward(w)@instruments[0,:,0] for w in prefix]).T
        if middle is not None:
            left=left@instruments[middle]
        raw=left@right
        assert 1e-14<raw.min() and raw.max()<1+1e-9,raw.min()
        count[1+int(middle is not None)]+=raw.size
        return raw
    return ask,count

def hamiltonian(f,g,J):
    return np.einsum('ij,ijab->ab',np.block([[np.zeros((1,1)),g[None]],
                                        [f[:,None],J]]),basis.reshape(4,4,4,4))

def half(h):
    c=-.5j*(h@basis[1:]-basis[1:]@h)
    return np.einsum('iab,jab->ij',basis[1:].conj(),c).real/4

def unfold(gates,A,origin,middle,p,t):
    # Generalize axis.unfold: no restriction on the support of the origin.
    X0,Z0=gates
    D=np.eye(15)
    spaces=[]
    for i,j in ((1,1),(1,-1),(-1,-1),(-1,1)):
        proj=(D+i*X0)@(D+j*Z0)/4
        vals,vecs=np.linalg.eigh((proj+proj.T)/2)
        spaces.append(vecs[:,vals>.5])
    assert [o.shape[1] for o in spaces]==[3,4,4,4]
    hidden=spaces[0]
    F=hidden.T@A@hidden
    g=unskew(F)
    roots=[]
    triples=[]
    rows=[]
    for S in spaces[1:]:
        C=S.T@A@hidden
        B=S.T@A@S
        _,s,V=np.linalg.svd(C)
        assert s[1]>1e-5 and s[-1]<1e-6
        row=s[0]*V[-1]
        rows.append(row)
        W=cross(row)
        # Fit T W=C and B T=T F. Requires nonparallel axes.
        mat=np.vstack([np.kron(np.eye(4),W.T),
                       np.kron(B,np.eye(3))-np.kron(np.eye(4),F.T)])
        T,_,rank,_=np.linalg.lstsq(mat,np.r_[C.ravel(),np.zeros(12)],rcond=None)
        T=T.reshape(4,3)
        assert rank==12 and norm(T.T@T-np.eye(3))<2e-5
        triples.append(S@T)
        roots.append(S@np.linalg.svd(T.T)[2][-1])
    out=[]
    for a in signs():
        u=[b*y for b,y in zip(a,roots)]
        f=np.array([u[(j+2)%3]@A@u[(j+1)%3] for j in range(3)])
        for b in signs():
            J=np.array(rows)*np.array(b)[:,None]
            Q=np.column_stack([hidden]+[np.column_stack([x,s*v]) for x,s,v in zip(u,b,triples)])
            h=hamiltonian(f,g,J)
            if norm(Q.T@A@Q-half(h))>2e-5:continue
            for orientation in (1,-1):
                R=orientation*Q
                w=R.T@origin
                P=p*Id+t*np.einsum('i,ijk->jk',w,basis[1:])
                if norm(P@P-P)>2e-5 or norm(dagger(P)-P)>2e-5:continue
                # Fill identity coefficients from the measured mean and normalized origin.
                branches=[]
                for j,s in enumerate((1,-1)):
                    M=np.zeros((16,16))
                    M[0,0]=p if j==0 else 1-p
                    M[0,1:]=M[1:,0]=s*t*w
                    M[1:,1:]=R.T@middle[j]@R
                    branches.append(M)
                if max(norm(M-ptm([K],basis)) for M,K in zip(branches,(P,Id-P)))>2e-5:continue
                out.append((f,g,J,P,np.array(branches)))
    assert out
    return out

def infer(ask):
    p=ask()
    assert 0<p<1
    t=np.sqrt(p*(1-p))
    def table(prefix,suffix,middle=None):
        # Single bare flips may exchange the two detector sectors.
        # For shifted Hankel blocks use nonempty parent words on each side.
        if middle is None and len(prefix[0])==1 and suffix[0]==() and len(suffix)>1:
            H=table([w[:-1] for w in prefix],suffix)
            pinv=np.linalg.pinv(H[1:,1:],rcond=1e-10)
            core=table(prefix[1:],suffix[1:])
            return H[:,1:]@pinv@core@pinv@H[1:,:]
        if middle is None:
            return (ask(prefix,suffix)-p*p)/t**2
        s=1 if middle==0 else -1
        ps=p if middle==0 else 1-p
        # Adjacent opposite signs on an empty word could have exactly
        # zero probability. Recover the empty borders by a rank-15 extension.
        assert prefix[0]==suffix[0]==()
        wr,vl=prefix[1:],suffix[1:]
        raw=ask(wr,vl,middle)
        core=(raw-p*p*ps)/t**2-s*p*(table(wr,[()])+table([()],vl))
        H=table(prefix,suffix)
        assert np.linalg.matrix_rank(H[1:,1:],tol=1e-8)==15
        pinv=np.linalg.pinv(H[1:,1:],rcond=1e-10)
        return H[:,1:]@pinv@core@pinv@H[1:,:]
    assert abs(table([()],[()])[0,0]-1)<1e-10
    gates,A,r,origin,mid=recover(table)
    return r,unfold(gates,A,origin,mid,p,t)

def validate(choices,fields,bond,P):
    # Ground truth enters only after reconstruction.
    expected=np.array([ptm([K],basis) for K in (P,Id-P)])
    weight=[]
    for f,g,J,Q,M in choices:
        matches=[]
        for sg in signs():
            S=np.diag(sg)
            eps=np.prod(sg)
            T=np.linalg.solve(bond,eps*S@J)
            D=np.diag([1,*sg])
            E=np.eye(4)
            E[1:,1:]=T.T
            L=np.kron(D,E)
            predicted=eps*S@fields[0],eps*fields[1]@T
            losses=[norm(T.T@T-np.eye(3)),abs(np.linalg.det(T)-eps),
                    norm(f-predicted[0]),norm(g-predicted[1]),
                    norm(J-eps*S@bond@T),norm(M-L@expected@L.T),
                    norm(ptm([Q],basis)-L@expected[0]@L.T)]
            matches.append(max(losses))
        assert min(matches)<3e-5,min(matches)
        # Squared weights of P on root, other site and joint terms.
        coeff=M[0,:,0].reshape(4,4)**2
        weight.append([coeff[1:,0].sum(),coeff[0,1:].sum(),coeff[1:,1:].sum()])
    assert np.max(np.ptp(weight,axis=0))<1e-6
    return weight[0]

def independent_check(h,r,P,ask,choices,ratio):
    # Held-out joint Born probabilities, outside inversion.
    acts=[expm(-1j*h),expm(-1j*r*h),np.kron(X,I),np.kron(Z,I)]
    rng=np.random.default_rng(370)
    def forward(w,acts):
        S=Id
        for j in w:S=acts[j]@S
        return S
    tests=[]
    for _ in range(12):
        w,v=(tuple(rng.integers(4,size=l)) for l in (9,13))
        A,B=forward(w,acts),forward(v,acts)
        for s,K in ((None,Id),(0,P),(1,Id-P)):
            exact=norm(P@B@K@A@P)**2/4
            assert abs(ask([w],[v],s)[0,0]-exact)<1e-11
            tests.append((w,v,s,exact))
    for f,g,J,Q,_ in choices:
        hh=hamiltonian(f,g,J)
        predicted=[expm(-1j*hh),expm(-1j*ratio*hh),*acts[2:]]
        for w,v,s,exact in tests:
            A,B=forward(w,predicted),forward(v,predicted)
            K=Id if s is None else (Q if s==0 else Id-Q)
            assert abs(norm(Q@B@K@A@Q)**2/4-exact)<2e-5

def main():
    v=np.array([1.,0.,0.,1.])/np.sqrt(2)
    rng=np.random.default_rng(37013)
    A,_=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))
    cases=[('remote Z',(Id+np.kron(I,Z))/2),('ZZ parity',(Id+np.kron(Z,Z))/2),
           ('Bell',np.outer(v,v)),('random',A[:,:2]@dagger(A[:,:2]))]
    for (name,P),r in zip(cases,np.sqrt([2,5,3,7])):
        h,f,J=sample(2,[(0,1)],rng)
        ask,count=observations(h,r,P)
        ratio,choices=infer(ask)
        assert abs(r-ratio)<1e-6
        weight=validate(choices,f,J[0,1],P)
        print('%-10s rank %d  ratio %.7f  frames %d  weights %.7f %.7f %.7f'%
              (name,round(np.trace(choices[0][3]).real),ratio,len(choices),*weight))
        print(' one/pair/triple probability evaluations:',*count)
        independent_check(h,r,P,ask,choices,ratio)
    print('All returned frames match the two fields, bond and both full branches up to gauge.')
    print('Gram residual <2e-6. Gauge checks <3e-5. All queried probabilities positive.')
    print('Held-out Born residual <1e-11 for simulation, <2e-5 for every reconstruction.')

if __name__=='__main__':
    main()
