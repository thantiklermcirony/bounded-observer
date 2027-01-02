"""R590. Contact clocks and coherent order exchange on a line.

Finite matrices and a sparse three-body evolution, followed by separate
checks of the limiting transport argument. No provider or file inputs.
"""
from itertools import product
from math import pi, sin, cos, sqrt, exp, log
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply


def shell(p,h,m):
    b=2*sin(h*p/2)/h
    e=sqrt(m*m+b*b)
    return e,m/e,b/(e+m),b*cos(h*p/2)/e


def molecular():
    tests=0
    for h,m,p in product([.1,.3,.5],[1.,1.8,2.5],[0.,.25,-.45,.8,1.6]):
        e,C,z,v=shell(p,h,m)
        R=56
        D=np.zeros(2*R+1); D[R]=m
        diag=np.ones(2*R)*sin(h*p/2)/h
        E,B=eigh_tridiagonal(D,diag)
        expected=sqrt(C)*z**np.abs(np.arange(-R,R+1))
        assert abs(E[-1]-e)<1e-12
        assert abs(B[R,-1]**2-C)<1e-11
        assert abs(abs(np.dot(B[:,-1],expected))-1)<1e-11
        assert abs(v*v-(1-C*C)*cos(h*p/2)**2)<1e-12
        assert abs((shell(p,h,m+1e-5)[0]-shell(p,h,m-1e-5)[0])/2e-5-C)<2e-9
        tests+=1
    print(tests,'finite relative-coordinate eigenpairs, overlap, rate and speed identities')
    h=.2; m=1.; v=.6
    a=(m*h/2)**2
    d=sqrt((1-v*v)**2-4*a*v*v)
    for s in [1,-1]:
        C=sqrt((1+2*a-v*v+s*d)/(2*(1+a)))
        p=2*np.arcsin(m*h/2*sqrt(1/C**2-1))/h
        e,b,z,w=shell(p,h,m)
        assert abs(w-v)<1e-12 and abs(C-b)<1e-12
        print('v %.3f at hp %.8f, measured clock fraction %.8f'%(w,h*p,b))
    # Two-speed theorem with noncommuting matrices. Zero-rest spread is excluded.
    rng=np.random.default_rng(590)
    for _ in range(60):
        Y=rng.normal(size=(2,5,5))+1j*rng.normal(size=(2,5,5))
        A,B=Y+Y.conj().transpose(0,2,1)
        var=lambda k: np.var(np.linalg.eigvalsh(k))
        D=lambda r:var(A+r*B)-r*r*var(A+B)
        p,q=.8,.6
        estimate=(q*D(p)/(1-p)-p*D(q)/(1-q))/(q-p)
        assert abs(estimate-var(A))<1.e-10
    # A clock can even be designed to pass one exact *gap* test.
    assert abs(abs(-8/9+.8)-.8*abs(-8/9+1))<1e-12
    assert abs(abs(-8/9+.6)-.6*abs(-8/9+1))>.2
    print('60 two-rate inversions, one counterfeit passing only one speed')


def beat():
    # Momentum-fibre integration with exact transverse eigenstates of the bare pair.
    # Switch the on-contact energy for clock level 1. Compute Ramsey amplitude
    # from the *full* relative spectral sum including the continuum approximation.
    for m in [10.,30.,90.,270.]:
        v=.45; h=1/m**2
        p0=m*v/sqrt(1-v*v)
        R=32
        D=np.zeros(2*R+1); D[R]=m+1
        grid=np.linspace(-.4,.4,41)
        w=np.cos(pi*grid/.8)**2; w/=sum(w)
        phase=0j; T=9.
        for offset,weight in zip(grid,w):
            p=p0+offset
            e,b,z,_=shell(p,h,m)
            base=sqrt(b)*z**np.abs(np.arange(-R,R+1))
            vals,B=eigh_tridiagonal(D,np.full(2*R,sin(h*p/2)/h))
            phase+=weight*np.sum(abs(B.T@base)**2*np.exp(-1j*(vals-e)*T))
        err=abs(phase-np.exp(-1j*sqrt(1-v*v)*T))
        if m>10:assert err<prev
        prev=err
        print('m %3d   Ramsey visibility %.8f   error vs proper phase %.8f'%(m,abs(phase),err))
    assert err<.005


def sparse_collision():
    # A bound pair + unbound signal on a finite open chain.
    # A, B and S denote three distinguishable carriers. A and S exchange
    # their active label at every collision. In the one-label sector
    # basis 0 means on A, 1 on S. The vacuum sector is an idle reference.
    N=30; m=2.; omega=.11; T=17.
    x,y,s=np.indices((N,N,N))
    above=x>s
    site=np.arange(N**3).reshape(x.shape)
    rows=[];cols=[]
    for axis in range(3):
        cut=[slice(None)]*3
        cut[axis]=slice(0,-1)
        k=site[tuple(cut)].ravel()
        rows.extend((k,k+N**(2-axis)))
        cols.extend((k+N**(2-axis),k))
    i,j=np.concatenate(rows),np.concatenate(cols)
    eq=(x==y).ravel().astype(float)
    H=coo_matrix((np.full(len(i),-.5),(i,j)),shape=(N**3,N**3)).tocsr()
    H.setdiag(eq*m)
    cross=above.ravel()[i]^above.ravel()[j]
    I0=np.r_[2*i,2*i+1]
    J0=np.r_[2*j+cross,2*j+1-cross]
    G=coo_matrix((np.full(len(I0),-.5),(I0,J0)),shape=(2*N**3,2*N**3)).tocsr()
    G.setdiag((eq[:,None]*np.array([m+omega,m])).ravel())
    assert (G-G.T).nnz==0
    assert np.all(np.abs(x.ravel()[i[cross]]-s.ravel()[i[cross]])<=1)
    perm=np.arange(2*N**3)^np.repeat(above.ravel(),2).astype(int)
    K=G[perm,:][:,perm]
    for bit in (0,1):
        L=(K[bit::2,bit::2]-H).tocsr()
        assert abs(L.diagonal()-omega*eq*(above.ravel()==bit)).max()<1e-12
        L.setdiag(0);L.eliminate_zeros();assert not L.nnz
    assert K[0::2,1::2].nnz==0
    A,B=np.indices((N,N))
    pair=np.zeros((N,N),complex)
    for p in np.linspace(-.94,1.38,151):
        _,c,z,_=shell(p,1.,m)
        pair+=(exp(-3.8*(p-.22)**2)*np.exp(1j*(pi+p)*((A+B)/2-12.5))
               *sqrt(c)*z**abs(A-B))
    sig=np.exp(1j*pi*np.arange(N)/2-((np.arange(N)-4)/3.)**2)
    st=np.kron(pair.ravel(),sig);st/=np.linalg.norm(st)
    ref=expm_multiply(-1j*T*H,st)
    full=expm_multiply(-1j*T*G,np.kron(st,[1.,0.]))
    assert abs(np.linalg.norm(full)-1)<1.e-11
    prob=np.linalg.norm(full[1::2])**2
    # First-order coherence on S for the superposition of vacuum and label.
    coherence=abs(np.vdot(ref,full[1::2]))
    print('Finite collision dimension',G.shape[0],
          'arrival %.7f, coherence %.7f'%(prob,coherence))
    print('Position A mean %.5f to %.5f, signal %.5f to %.5f'%tuple(
        np.dot(abs(u)**2,pos.ravel()) for pos in [x,s] for u in [st,ref]))
    assert prob>.88 and coherence>.85


def relay(u,w,L):
    # Ballistic centres used in the proof, no clock controls at the encounters.
    v=.25
    t1=L
    t2=t1+L/(u-v)
    t3=t2+1.
    t4=t3+L/(w+v)
    # O and A are station heads, F and R are the two signal carriers.
    rays={'O':(0,v),'A':(L,v),'F':((v-u)*t1,u),'R':(L+(w+v)*t3,-w)}
    def order(t):
        return sorted(rays,key=lambda i:rays[i][0]+t*rays[i][1])
    assert ''.join(order(0))=='FOAR' and ''.join(order(7*L))=='ROAF'
    cuts=[0,7*L]
    for i,(x,d) in rays.items():
        for j,(y,e) in rays.items():
            if j>i and e!=d:cuts.append((x-y)/(e-d))
    cuts.sort()
    assert 0<cuts[1] and cuts[-2]<7*L
    for t in (0,7*L):
        assert min(abs(x+d*t-y-e*t) for i,(x,d) in rays.items()
                   for j,(y,e) in rays.items() if i>j)>=L/4-1e-8
    route=[];time=0.
    for i,j in zip(cuts,cuts[1:]):
        carries=order((i+j)/2)[1]
        route.append(carries)
        if carries in 'OA':time+=j-i
    delta=7*L-time
    assert ''.join(route)=='OFAARO'
    assert abs(delta/L-(1/(u-v)+1/(w+v)))<1.e-12
    c0=sqrt(1-v*v)
    phi=delta*c0/L
    print('speed pair %.1f %.1f  slot %s  measured phase %.8f'%(u,w,''.join(route),phi))
    return phi


def check_bounds():
    L=10000
    packets=1000/L**3
    # Use log L < 10 for the stated L. All errors are upper estimates.
    encounter=(8/L)*((5*48*(1+20)+42)/L+7*L*packets)
    endpoints=360/L**2+288/L**2
    total=packets+encounter+endpoints+1/L**3
    assert exp(10)>L and total<.00042
    print('L',L,'analytic norm budget with log L rounded up to ten %.10f'%total)
    p=relay(1.,.5,L)
    q=relay(.5,1.,L)
    x=relay(1.,1.,L)
    y=relay(.5,.5,L)
    assert abs((q-p)/sqrt(15/16)-32/15)<1e-12
    tune=pi/((32/15)*sqrt(15/16))
    assert tune<2 and abs((q-p)*tune-pi)<1e-12
    # Relative phase with one shared excitation, initially at the sender.
    kets=[]
    for delta in [p,q]:
        s=tune*delta
        S=np.array([0,np.exp(1j*s),1,0])/sqrt(2);kets.append(S)
        assert abs(np.linalg.norm(S)-1)<1e-12
    assert abs(np.vdot(*kets))<1e-12
    print('Opposite mixed routes differ by 32/15 in scaled time and pi at the tuned frequency')
    print('Flight integrals only. The full six-particle guarantee uses the written proof.')


def profiles():
    # A relabelled two-state clock whose interactions depend on separation.
    I=np.eye(2); X=np.fliplr(I); Z=np.diag([1.,-1.])
    Y=1j*X@Z
    R=3
    v=.4
    K={-1:-X,0:Z+.3*Y,1:X}
    for m in (5,20,80,320):
        h=1/m**2
        p=m*v/sqrt(1-v*v)
        E,C,z,_=shell(p,h,m)
        N=18
        r=np.arange(-N,N+1)
        base=np.diag(sin(h*p/2)/h*np.ones(2*N),1)
        base=base+base.T
        base[N,N]=m
        H=np.kron(base,I).astype(complex)
        for offset,field in K.items():
            i=2*(N+offset)
            H[i:i+2,i:i+2]+=field
        V=np.kron((sqrt(C)*z**abs(r))[:,None],I)
        B=C*K[0]
        assert np.linalg.norm(V.conj().T@H@V-E*I-B)<1e-10
        t=3.2
        e,U=np.linalg.eigh(H)
        f,W=np.linalg.eigh(B)
        err=np.linalg.norm((U*np.exp(-1j*(e-E)*t))@U.conj().T@V -
                           V@(W*np.exp(-1j*f*t))@W.conj().T,2)
        if m>5:assert err<prev
        prev=err
        print('m %3d  odd field residual at time 3.2  %.8f'%(m,err))
    # Deterministic degree check of squared polynomial readout.
    A=.1*Z; laws=[X+Y,Z-X,.1*Y,X+.3*Z]
    def Q(x):
        return (1+x)*A+(1-x)*sum((op*x**j for j,op in enumerate(laws)))
    def D(x):return np.linalg.norm(Q(x))**2-(1-x)**2*np.linalg.norm(Q(0))**2
    grid=np.linspace(0,.7,2*R+3)
    coeff=np.polynomial.polynomial.polyfit(grid,[D(x) for x in grid],2*R+2)
    assert abs(np.polynomial.polynomial.polyval(1.,coeff)-4*np.linalg.norm(A)**2)<1e-8
    assert abs(coeff[-1]-np.linalg.norm(laws[-1])**2)<1e-8
    print('Range three, nine exact-data settings sufficient by degree, interpolation checked numerically')


def selection():
    from fractions import Fraction as F
    for gamma in (0.,.4,1.):
        for v in np.linspace(0,.24,25):
            data=[]
            for speed in [1.,.5]:
                C=sqrt(1-(v/speed)**2)
                op=sqrt(1-gamma*speed**2)*np.fliplr(np.eye(2))+speed*sqrt(gamma)*C*np.diag([1.,-1.])
                data.append(np.var(np.linalg.eigvalsh(op)))
            assert max(abs(k-(1-gamma*v*v)) for k in data)<1e-12
    print('75 equal-gap controls with unequal free speeds, including a pure-contact fast clock')
    # Direct signed product using pairs (rational coefficient of 1 or each radical).
    # Every sample uses exact rational arithmetic in the formal quadratic extension.
    def mul(A,B,k):
        C=[F(0)]*4
        for i,u in enumerate(A):
            for j,v in enumerate(B):
                both=i&j
                C[i^j]+=u*v*(k[0] if both&1 else 1)*(k[1] if both&2 else 1)
        return C
    def square(A,k):return mul(A,A,k)
    def value(t):
        k=[1-t,1-4*t]
        z=[F(1)]+[F(0)]*3
        for a,b in product([-1,1],repeat=2):
            # Scalar Z fields with range one on both sides.
            # B1=C1*(1+3x1), B2=C2*(1-2x2), rest gaps normalized.
            L=mul([-2*k[0],4*a,0,0],[1,0,b,0],k)
            R=mul([3*k[1],0,-b,0],[1,a,0,0],k)
            z=mul(z,[x-y for x,y in zip(square(L,k),square(R,k))],k)
        assert z[1:]==[0]*3
        return z[0]
    vals=[value(F(i,500)) for i in range(16)]
    assert vals[0]==0 and any(vals)
    for _ in range(13):vals=[b-a for a,b in zip(vals,vals[1:])]
    assert all(x==0 for x in vals)
    print('Signed product at 16 rational settings. Thirteenth differences vanish exactly.')


def main():
    molecular()
    beat()
    sparse_collision()
    check_bounds()
    profiles()
    selection()

if __name__=='__main__':main()
