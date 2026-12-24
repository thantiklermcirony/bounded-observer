"""Finite dual-rail instrument. Direct real hopping matrix plus exact clock fractions."""
from fractions import Fraction
from math import sqrt, cosh, comb, pi, sin, factorial
from itertools import product
import numpy as np
from flint import arb, acb, ctx
from scipy import sparse
from scipy.sparse.linalg import expm_multiply

if not __debug__:
    raise RuntimeError("Enable assertions")

# Contact settings from After-R78, rounded here. This is a replay, not the contact proof.
u, t, eta = 0.6780643368442693, 3.6120218933171794, 0.07580169028808961
q = 1/sqrt(3)
I = np.eye(2)
X = np.array([[0,1],[1,0.]])
Z = np.diag([1.,-1])
J = np.array([[0.,-1],[1,0]])
Y = 1j*J
H = (Z+X)/sqrt(2)
ref = np.array([1.,-1j])/sqrt(2)
B = np.array(list(product(range(2),repeat=6)))
# Wire order Q,G,D,M,S,R (signal, group, path in group, remote, local, final).
def close(a,b):
    np.testing.assert_allclose(a,b,rtol=1e-11,atol=1e-11)

def tensor(*args):
    a=args[0]
    for b in args[1:]:
        a=np.kron(a,b)
    return a

def cn(i,j):
    A=np.eye(64)
    for k,row in enumerate(B):
        A[:,k]=np.eye(64)[:,k ^ (int(row[i]) << (5-j))]
    return A

def extend(first):
    # Deterministic unitary completion by projecting out preceding columns.
    cols=[first]
    for b in np.eye(len(first)):
        v=b.astype(complex)
        for w in cols:
            v-=w*np.vdot(w,v)
        if np.linalg.norm(v)>1.e-8:
            cols.append(v/np.linalg.norm(v))
        if len(cols)==len(first):
            break
    U=np.column_stack(cols)
    close(U.conj().T@U,np.eye(len(first)))
    return U

def recipe(phase):
    M=np.array([np.exp((1+1j)*z*np.array([1.,-1])/2)*sqrt(p/cosh(z))
                for g in (1,-1) for z,p in [(g*u,(1-eta)/2),(-g*t,eta/2)]])
    close(np.sum(abs(M)**2,axis=0),[1,1])
    load=sparse.block_diag([extend(M[:,j]) for j in range(2)]).toarray()
    blocks=[]
    for k in range(2):
        A=M[2*k:2*k+2].T
        rho=A@A.conj().T
        h=np.trace(rho@Z).real
        targets=[]
        for s in [1,-1]:
            effect=(I+q*(X+s*(Z-Y)))/2
            ket=effect[:,0]/np.sqrt(effect[0,0])
            targets.append(ket*sqrt((1+s*h/q)/2))
        rotate=np.linalg.solve(A,np.column_stack(targets)).T
        close(rotate.conj().T@rotate,I)
        blocks.append(rotate)
    read=sparse.block_diag(blocks).toarray() if phase else np.eye(4)
    gates=[tensor(load,np.eye(8)),cn(1,3),tensor(I,read,np.eye(8)),
           tensor(H if phase else I,np.eye(32)),cn(2,4),cn(0,5)]
    for U in gates:
        close(U.conj().T@U,np.eye(64))
    return gates,M

def lift(U):
    return np.kron(U.real,I)+np.kron(U.imag,J)

def run(op,initial,theta):
    return expm_multiply((-1j*theta)*op,initial,traceA=0.)

def terminal(phase,prepared=None,L=24):
    gates,M=recipe(phase)
    if prepared is not None:
        gates.insert(0,tensor(prepared,np.eye(32)))
    m=len(gates)
    assert L>=m
    # Explicit real symmetric, time-independent Hamiltonian in this program block.
    blocks=[sparse.csr_matrix(lift(G)) for G in gates]
    blocks.extend([sparse.eye(128,format='csr')]*(L-m))
    forward=sparse.block_diag([sqrt((j+1)*(L-j))*A for j,A in enumerate(blocks)],
                              format='csr')
    down=sparse.vstack([sparse.csr_matrix((128,128*L)),forward])
    down=sparse.hstack([down,sparse.csr_matrix((128*(L+1),128))],format='csr')
    op=down+down.T
    assert op.dtype.kind=='f' and (op-op.T).nnz==0
    # Both orientations and both basis inputs. Columns span arbitrary signals.
    V=np.eye(64)[:,[0,32]]
    basis=np.column_stack([np.kron(V,o[:,None]) for o in (ref,ref.conj())])
    branches=[basis]
    for j,A in enumerate(blocks):
        branches.append(A@branches[-1])
        if j<m:
            V=gates[j]@V
        close(branches[-1],np.column_stack([np.kron(V,ref[:,None]),
                                             np.kron(V.conj(),ref.conj()[:,None])]))
    state=np.zeros(((L+1)*128,4),complex)
    state[:128]=basis
    for theta in (pi/6,pi/2,pi):
        actual=run(op,state,theta)
        target=np.vstack([sqrt(comb(L,j))*(np.cos(theta)**(L-j))*
                          ((-1j*np.sin(theta))**j)*v for j,v in enumerate(branches)])
        close(actual,target)
        if theta==pi/2:
            end=actual[-128:]/((-1j)**L)
            close(end,branches[-1])
    out=end.reshape(64,2,4)
    # Read out only physical rails, without using any circuit amplitudes as predictions.
    effects={}
    for h,r in product([0,1],repeat=2):
        selected=out[(B[:,4]==h)&(B[:,5]==r)].reshape(-1,4)
        E=selected.conj().T@selected
        close(E[:2,2:],np.zeros((2,2)))
        close(E[:2,:2].conj(),E[2:,2:])
        if phase:
            s,z=1-2*h,1-2*r
            expected=(I+q*(s*Z+z*X+s*z*Y))/4
            if prepared is not None:
                expected=prepared.conj().T@expected@prepared
                close(E[0,0],E[2,2])
            close(E[:2,:2],expected)
        effects[h,r]=E
    close(sum(effects.values()),np.eye(4))
    close(out[(B[:,1]!=B[:,3])|(B[:,2]!=B[:,4])|(B[:,0]!=B[:,5])],0.)
    remote=[]
    for g in [0,1]:
        # The remote copy exists before either mode choice acts.
        v2=branches[2+int(prepared is not None)].reshape(64,2,4)
        A=v2[B[:,3]==g].reshape(-1,4)
        Bm=out[B[:,3]==g].reshape(-1,4)
        close(A.conj().T@A,Bm.conj().T@Bm)
        remote.append(Bm.conj().T@Bm)
        if not phase:
            for d in [0,1]:
                rows=out[(B[:,3]==g)&(B[:,4]==d)].reshape(-1,4)
                E=rows.conj().T@rows
                close(E[:2,:2],np.diag(abs(M[g*2+d])**2))
                close(np.trace(E[:2,:2]).real,eta if d else 1-eta)
    return effects,remote

def carry(effects):
    y0=np.array([1,1j])/sqrt(2)
    paths=[]
    for orientation in (0,1):
        y=np.kron(I[orientation],y0)
        p=np.array([(y.conj()@E@y).real for E in effects.values()])
        paths.append(p)
    parity=np.array([1,-1,-1,1])
    p,m=paths
    close([p@parity,m@parity],[q,-q])
    joint=(np.outer(p,p)+np.outer(m,m))/2
    reset=np.outer((p+m)/2,(p+m)/2)
    close(joint.sum(axis=0),reset.sum(axis=0))
    close(parity@joint@parity,1/3)
    close(parity@reset@parity,0.)
    # All possible words of three externally fixed +Y inputs. Same unknown rail.
    for k in range(1,4):
        law=(tensor(*([p]*k))+tensor(*([m]*k)))/2
        close(law.sum(),1.)
        close(law@tensor(*([parity]*k)),0 if k%2 else q**k)
    print('External +Y. Shared unknown orientation gives pair product 1/3. Fresh independent signs give 0.')

def average(L,m):
    return Fraction(sum(comb(2*j,j)*comb(2*(L-j),L-j) for j in range(m,L+1)),4**L)

def clock():
    for L,m in [(24,6),(48,12),(72,18),(96,6)]:
        p=average(L,m)
        assert average(L,0)==1
        # L+1 equispaced samples integrate the degree-L trigonometric polynomial.
        s=0.
        for j in range(L+1):
            x=sin(pi*(j+.5)/(L+1))**2
            s+=sum(comb(L,k)*x**k*(1-x)**(L-k) for k in range(m,L+1))/(L+1)
        close(float(p),s)
        window=Fraction(sum(comb(L,k) for k in range(m,L+1)),2**L)
        print(f'Edges {L:2d}, work {m:2d}, unknown-age completion {float(p):.12f}, worst central miss {float(1-window):.8e}')

def hold():
    # Initial ready observations are allowed anywhere from the protected edge onward.
    # Compare the whole operator block, not a preferred initial clock site.
    for L,m,k,budget in [(24,6,6,2),(96,6,12,4)]:
        e=np.arange(1,L+1)
        hop=np.sqrt(e*(L+1-e))
        A=sparse.diags([hop,hop],[-1,1],format='csr')/L
        V=np.eye(L+1)[:,m+k:]
        for _ in range(k+1):
            close(V[:m],0.)
            V=A@V
        cap=Fraction(budget**(k+1),factorial(k+1))**2
        for theta in np.linspace(0,budget,5):
            B=run(A,np.eye(L+1)[:,m+k:],theta)[:m]
            assert np.linalg.norm(B,ord=2)**2<=float(cap)+1.e-12
        print(f'Protected threshold {m+k} of {L}, unknown-age pass {float(average(L,m+k)):.12f}, escape bound {float(cap):.12f} over {budget} / norm')

def interval():
    # Outwardly rounded from the certified After-R78 contacts.
    ctx.prec=200
    a=arb('0.67806433684426926158050255010','1e-27')
    b=arb('3.61202189331717940495771177149','1e-27')
    e=arb('0.0758016902880896124693863907','1e-27')
    Q=1/arb(3).sqrt()
    h=[((1+Q)/2).sqrt(),acb(1,-1)*((1-Q)/4).sqrt()]
    def route(x,p):
        return [acb(s*x/2,s*x/2).exp()*(p/(2*x.cosh())).sqrt() for s in (1,-1)]
    v,w=route(a,1-e),route(-b,e)
    def det(v,w):
        return v[0]*w[1]-v[1]*w[0]
    z=-det(v,h)/det(w,h)
    def trace(v):
        return sum(s.conjugate()**2 for s in v)
    rho=abs(trace(v)+(z.conjugate()/z)*trace(w))
    assert abs(z)>0 and arb('0.74867304921614945395197')<rho<arb('0.74867304921614945395199')
    print('Full-route overlap per trial',rho)
    return float(rho)

def consume(V,rho):
    # Real joint isometry on an orientation rail and signal. Complete on blank cells.
    close(V.conj().T@V,I)
    close(V.conj().T@V.conj(),rho*I)
    def token(k):
        return np.array([sqrt((1+rho**k)/2),-1j*sqrt((1-rho**k)/2)])
    for k in (1,2,3,7,31):
        x=np.kron(token(k)[:,None],I)
        y=np.kron(token(k-1)[:,None],V)
        A=np.column_stack([x,x.conj()])
        B0=np.column_stack([y,y.conj()])
        close(A.conj().T@A,B0.conj().T@B0)
        T=B0@np.linalg.inv(A)
        close(T.imag,0.)
        close(T.T@T,np.eye(4))
        Q0=np.linalg.qr(T.real,mode='complete')[0]
        O=np.column_stack([T.real,Q0[:,4:]])
        close(O.T@O,np.eye(len(O)))
        close(O[:,:4]@A,B0)

def overlap():
    rho=interval()
    gates,M=recipe(True)
    U=gates[2][:32:8,:32:8]
    delta=np.angle(U[0,1]/U[0,0])
    phase=np.tile(np.array([1,np.exp(1j*delta)]),2)
    W=U*phase.conj()[None,:]
    row=np.angle(np.r_[W[:2,0],W[2:,2]])
    orth=np.exp(-1j*row[:,None])*W
    close(orth.imag,0.)
    close(orth.T@orth,np.eye(4))
    A=M*phase[:,None]
    C=np.sum(A.conj()**2,axis=0)
    close(C[0],C[1])
    close(abs(C[0]),rho)
    A*=np.exp(1j*np.angle(C[0])/2)
    # Indices encode (g,d,Q), followed by a separate real copy of g.
    V=np.vstack([np.diag(v) for v in A])
    consume(V,rho)
    # No change in a history effect or in either full phase effect inside each group.
    close(abs(A),abs(M))
    close(abs(orth@A),abs(U@M))
    for a,b in zip(orth@A,U@M):
        close(np.outer(a,a.conj()),np.outer(b,b.conj()))
    # Product overlap at three trials.
    V3=tensor(V,V,V)
    close(V3.conj().T@V3.conj(),rho**3*np.eye(8))
    a,b=(1+q)/2,(1-q)/2
    d=sqrt(a*a+b*b)
    rows=[]
    for s in [1,-1]:
        c=(a-1j*b)/d if s==1 else (b+1j*a)/d
        for r in [1,-1]:
            v=np.exp(-1j*np.angle(c)/2)*np.array([sqrt((1+s*q)/2),
                    r*np.exp(-1j*s*pi/4)*sqrt((1-s*q)/2)])/sqrt(2)
            close(np.outer(v.conj(),v),(I+q*(s*Z+r*X+s*r*Y))/4)
            rows.append(v)
    consume(np.array(rows),d)
    print('Real one-rail programs passed both tasks for 1, 2, 3, 7, 31 remaining trials.')
    print(f'Largest overlap at three trials. Terminal {d**3:.12f}, prescribed routes {rho**3:.12f}.')

if __name__=='__main__':
    close(J@ref,1j*ref)
    a,m0=terminal(False)
    b,m1=terminal(True)
    close(m0,m1)
    print('Real Hamiltonians in both program sectors passed all 25 clock locations at three times.')
    print('Exact targets checked as effects. Remote copy preserved. History success %.12f.'%(1-eta))
    carry(b)
    internal,_=terminal(True,prepared=np.diag([1,1j])@H)
    for key,E in internal.items():
        s,r=1-2*key[0],1-2*key[1]
        close(E[0,0],(1+s*r*q)/4)
        close(E[2,2],E[0,0])
    print('Internal +Y preparation and readout agree for either orientation.')
    clock()
    hold()
    overlap()
