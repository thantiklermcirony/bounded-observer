"""Deadline game on the eight-site ring. Floating search with separate integer checks."""
from delay import np,effects


def simplex(y):
    z=np.sort(y)[::-1]
    t=np.max((np.cumsum(z)-1)/np.arange(1,len(z)+1))
    return np.maximum(y-t,0)


def factors(E):
    d,U=np.linalg.eigh(E)
    d=np.clip(d,0,1)
    d[d<1.e-12]=0
    d[d>1-1.e-12]=1
    return np.stack([(U*np.sqrt(d)[:,None,:])@U.conj().swapaxes(1,2),
                     (U*np.sqrt(1-d)[:,None,:])@U.conj().swapaxes(1,2)],axis=1)


def bounds(A,X):
    U,d,V=np.linalg.svd(A@X)
    W=(U@V).conj().swapaxes(-1,-2)
    P=W@A
    a=d.sum(-1)
    f=(a*a).sum(1)
    H=(a[:,:,None,None]*P).sum(1)
    G=H+H.conj().swapaxes(-1,-2)
    return f,G,P,a


def aggregate(p,G):
    return (p[:,None,None]*G).sum(0)


from fractions import Fraction as F
from ring import Q, adj
from effect import exact_effects

N=70
B=10**17
eye=np.eye(N,dtype=object)


def grid(M):
    return tuple(np.rint(v*B).astype(np.int64).astype(object) for v in (M.real,M.imag))


def product(A,C):
    a,b=A
    c,d=C
    return a@c-b@d,a@d+b@c


def norm(A):
    return int(sum((a*a).sum() for a in A))


def gram(T,E):
    a,b=product(adj(T),T)
    c,d=E
    assert norm((Q*a-B**2*c,Q*b-B**2*d))*10**26 < B**4*Q**2


def upper(T,X,tr,P,Y):
    # Nuclear norm upper bound from a balanced product and a Frobenius error.
    U,d,V=np.linalg.svd(P@Y)
    L,R=grid(U*np.sqrt(d)),grid(np.sqrt(d)[:,None]*V)
    a,b=product(T,X)
    c,e=product(L,R)
    assert norm((B*a-tr*c,B*b-tr*e))*10**22 < B**4*tr**2
    return F(norm(L)+norm(R),2*B**2)+F(1,10**10)


def propose(As):
    X=np.eye(N)/N
    p=np.ones(5)/5
    for k in range(900):
        h,H,_,_=bounds(As[3:],X)
        p=simplex(p+5*h)
        G=aggregate(p,H)
        l=np.linalg.eigvalsh(G)[0]
        W=np.eye(N)-2.55*(G-np.eye(N)*l)
        X=W@X@W.conj().T
        X=X/np.trace(X)
        X=X*(1-1e-8)+1.e-8*np.eye(N)/N
    return X


def fixed(E,early):
    r,i=E
    C=(r.astype(float)+1j*i.astype(float))/float(Q)
    _,U=np.linalg.eigh(C)
    x=grid(U[:,0:1])
    y=grid(U[:,-1:])
    def test(v):
        return F(int(product(adj(v),product(E,v))[0][0,0]),norm(v)*Q)
    # The thresholds suffice at all eight times (a common upper bound).
    assert test(x)<F('0.0110110')-F(1,10**14)
    if early:
        assert test(y)>F('.50')+F(1,10**14)
    assert test(y)>F('0.4033502')+F(1,10**14)


def positive(E):
    r,i=E
    C=(r.astype(float)+1j*i.astype(float))/float(Q)
    L=grid(np.linalg.cholesky(C))
    a,b=product(L,adj(L))
    assert norm((Q*a-B**2*r,Q*b-B**2*i))*10**22 < Q**2*B**4


def fixed_bounds(rows):
    assert len(rows)==8
    for t,E in enumerate(rows):
        fixed(E,t<7)
    r,i=rows[7]
    positive((r-1101096*(Q//10**8)*eye,i))
    positive((40335025*(Q//10**8)*eye-r,-i))
    # Rational comparisons against the endpoint overlap by squaring twice.
    def side(a,b,y):
        l,h,target=F(a),F(b),2*F(y)-1
        m,n=l*h,(1-l)*(1-h)
        z=target**2-m-n
        assert z>0
        return z*z-4*m*n
    assert side('.0110110','.50','.89')>0
    assert side('.0110110','.4033502','.917405')>0
    assert side('.01101095','.40335026','.917404')<0
    print("Fixed count, best through eight: 0.917404 to 0.917405 at packet eight.")


def main():
    rows=list(exact_effects())
    fixed_bounds(rows)
    As=factors(effects(8))
    Y=propose(As)
    f,G,P,a=bounds(As,Y)
    J=grid(np.linalg.cholesky(Y))
    X=product(J,adj(J))
    tr=int(X[0].trace())
    assert tr>0
    prob=[0,0,0,13954,92169,211001,223022,459854]
    D=10**6
    assert sum(prob)==D and min(prob)==0
    h,k=np.zeros_like(eye),np.zeros_like(eye)
    for t,(E,p) in enumerate(zip(rows,prob)):
        values=[]
        h0,k0=np.zeros_like(eye),np.zeros_like(eye)
        for b,M in enumerate([E,(Q*eye-E[0],-E[1])]):
            T=grid(P[t,b])
            gram(T,M)
            values.append(upper(T,X,tr,P[t,b],Y))
            a0=int(round(a[t,b]*B))
            h0+=(a0*(T[0]+T[0].T)-a0**2*eye)
            k0+=a0*(T[1]-T[1].T)
        h+=p*h0
        k+=p*k0
        if p:
            trial=(h0.astype(float)+1j*k0.astype(float))/float(B**2)
            floor=int(np.floor(1000*np.linalg.eigvalsh(trial)[0]))-1
            target=h0-floor*(B**2//1000)*eye
            M=grid(np.linalg.cholesky(trial-floor*np.eye(N)/1000))
            r,s=product(M,adj(M))
            assert norm((r-target,s-k0))*10**20 < B**4
            print("time",t+1,"individual lower matrix floor in thousandths:",floor)
        assert sum(v*v for v in values)<F('.9506185')
    # One lower bound tested against every input.
    h-=950614*B**2*eye
    L=grid(np.linalg.cholesky((h.astype(float)+1j*k.astype(float))/float(D*B**2)))
    c,d=product(L,adj(L))
    assert norm((D*c-h,D*d-k))*10**20 < D**2*B**4
    print("Schedules, weights per million:",*prob)
    print("16 branch Gram checks and 16 nuclear norm bounds passed.")
    print("Uniform lower bound from one positive matrix residual passed.")
    print("Secret independent schedule, optimum: 0.950612 to 0.950620.")


if __name__=='__main__':
    main()
