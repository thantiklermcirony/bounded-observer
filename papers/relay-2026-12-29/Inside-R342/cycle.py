"""R342. Check three alternatives and the minimum clock structure.
Run with python -B cycle.py PATH_TO_R341. No data are fitted.
"""
from small import np, near, schedules, machine, Path, sys

def ring(axes, final):
    # Each pair receives its rank-one query before advancing.
    # final acts at the last crossing back to the initial pair.
    m=len(axes)
    S=np.roll(np.eye(2*m,dtype=complex),2,axis=0)
    S[:2,-2:]=final
    Q=np.zeros_like(S)
    for i,v in enumerate(axes):
        Q[2*i:2*i+2,2*i:2*i+2]=np.outer(v,v.conj())
    near(S.conj().T@S,np.eye(2*m))
    near(Q@Q,Q)
    near(Q,Q.conj().T)
    return S@(np.eye(2*m)-Q),S@Q

def advance(pair,u,z):
    a,b=pair
    return a@u+(b@u)*z

def perpendicular(v):
    return np.array([-v[1].conjugate(),v[0].conjugate()])

def test(seq,z):
    n=len(seq)-1
    e=np.eye(2)
    x0=seq[0]
    y0=perpendicular(x0)
    port=ring(seq[1:],np.column_stack((y0,x0)))
    two=ring([*seq[1:],e[0]],e)
    echo=ring([*seq[1:],*[perpendicular(a) for a in reversed(seq[1:])]],e)
    # Launch every case on all phases.
    def initial(d):
        v=np.zeros((d,len(z)),complex)
        v[:2]=x0[:,None]
        return v
    u=initial(2*n)
    w=initial(4*n)
    t=np.zeros((2*n+2,2*len(z)),complex)
    t[0,:len(z)]=1
    t[1,len(z):]=1
    for j in range(n):
        near(y0.conj()@u[:2],0)
        near(w[2*n:2*n+2],0)
        near(t[-2:],0)
        u=advance(port,u,z)
        w=advance(echo,w,z)
        t=advance(two,t,np.tile(z,2))
    near(t[:-2],0)
    near(w[:2*n],0)
    if n>1:near(w[2*n+2:],0)
    match=x0[0]*t[-2:,:len(z)]+x0[1]*t[-2:,len(z):]
    near(w[2*n:2*n+2],match)
    near(y0.conj()@u[:2],match[0])
    near(x0.conj()@u[:2],match[1])
    for _ in range(n):
        w=advance(echo,w,z)
    near(w,initial(4*n)*(z**n))

    launch,U,Q,F,_=machine(seq)
    D=len(launch)
    y,r=F.T
    # Check the identities used in the non-reset argument for the minimum clock.
    for phase in z[:3]:
        V=U@(np.eye(D)+(phase-1)*Q)
        Y=np.linalg.matrix_power(V,n)
        near(np.trace(Y),n*np.vdot(y,Y@y))
        near(abs(np.vdot(y,Y@y)),abs(np.vdot(r,Y@launch)))
        # The launch is cyclic when the y component is nonzero.
        v=launch
        rows=[]
        for _ in range(D):
            rows.append(v)
            v=V@v
        K=np.stack(rows,axis=1)
        near(abs(np.linalg.det(K)),abs(np.vdot(y,Y@launch))**n)
        # One column at each time first, then the other column at the same time.
        # The pair spaces, including the final space, are mutually orthogonal.
        pairs=[launch[:,None]]
        layer=np.column_stack((launch,y))
        for j in range(n):
            layer=V@layer
            pairs.append(layer)
        W=np.column_stack(pairs)
        near(W.conj().T@W,np.eye(D))
        near(layer@layer.conj().T,F@F.conj().T)

if __name__=="__main__":
    if not __debug__ or len(sys.argv)!=2:raise RuntimeError("Supply R341 path. Keep assertions enabled.")
    src=Path(sys.argv[1])
    count=0
    for name,seq in schedules(src):
        phi=np.loadtxt(src/(name+".csv"),delimiter=",",skiprows=1)[:,0]
        test(seq,np.exp(1j*phi))
        count+=len(phi)
    assert count==273
    rng=np.random.default_rng(8421)
    for n in range(1,12):
        for _ in range(4):
            seq=rng.normal(size=(n+1,2))+1j*rng.normal(size=(n+1,2))
            seq/=np.linalg.norm(seq,axis=1)[:,None]
            test(seq,np.exp(1j*rng.uniform(-np.pi,np.pi,7)))
    print("Eight archived schedules on 273 phases plus 44 random schedules on 308 phases.")
    print("2N silent port, 2N+2 two launches and 4N reversal all matched.")
    print("2N+1 trace, orbit volume and orthogonal layers checked on 156 individual runs.")
    print("Maximum allowed discrepancy 2e-12. No external pointer or readout in the reversal.")
