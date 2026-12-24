"""Finite readout and route recovery. Arb at 240 bits, then independent matrix tests."""
import numpy as np
import mpmath as mp
from flint import arb as A, ctx

if not __debug__:
    raise RuntimeError('Enable assertions')
ctx.prec=240
mp.mp.dps=70

def X(z):
    return z.cos()/z.cosh()
def d(g,z):
    return (z.sinh()-g*z.sin())/z.cosh()
def f(g,c,z):
    return d(g,z)+c*X(z)
def den(z):
    return z.sin()*z.cosh()+z.cos()*z.sinh()
def h(g,c,z):
    return 1+g*(z.sin()*z.sinh()-z.cos()*z.cosh())-c*den(z)
def hh(g,c,z):
    return 2*z.cosh()*(g*z.sin()-c*z.cos())
def v(g):
    return 1/(2+g*g).sqrt()
def det(g,u,t):
    return (X(u)-v(g))*d(g,t)+(X(t)-v(g))*d(g,u)
def rise(a,b,F,n=150):
    lo,hi=A(a),A(b)
    assert F(lo)<0<F(hi),(a,b,F(lo),F(hi))
    for _ in range(n):
        z=(lo+hi)/2
        y=F(z)
        if y>0:
            hi=z
        elif y<0:
            lo=z
        else:
            break
    return lo.union(hi)
def chop(a,b,n):
    for i in range(n):
        yield (a+(b-a)*i/n).union(a+(b-a)*(i+1)/n)

def continuum():
    # Every g in [0.90096,1]. Corners suffice for the affine h.
    a,b=A('.90096'),A(1)
    p,r=A('.36'),A('.39')
    for g in (a,b):
        for c in (p,r):
            assert h(g,c,A('.55'))<0<h(g,c,A('.74'))
            assert h(g,c,A('-3.64'))<0<h(g,c,A('-3.54'))
            assert f(g,c,A('.575'))<c
            assert f(g,c,A('-3.6'))<A('-1.03')
    assert (r/a).atan()<A('.55')
    # At fixed c the root for each intermediate g lies between the two endpoint roots.
    for c,sign in [(p,1),(r,-1)]:
        end=None
        for j in range(129):
            g=a+(b-a)*j/128
            u=rise('.55','.74',lambda z:h(g,c,z),48)
            t=rise('3.54','3.64',lambda z:-h(g,c,-z),48)
            if end is not None:
                g0,u0,t0=end
                assert sign*det(g.union(g0),u.union(u0),t.union(t0))>0
            end=g,u,t
    assert (A.pi()/7).cos()>a
    assert 1+(A('1.25')/A(5).cosh())<A('1.017') and A(5).tanh()-A('1.25')/A(5).cosh()>A('.98')
    print('All D >= 6. Two contact branches bracketed over 128 closed intervals of visibility.')

def start(D,flat):
    # Only to find brackets. All subsequent existence and sign checks use Arb.
    g=mp.cos(mp.pi/(D+1)) if D else mp.mpf(1)
    w=1/mp.sqrt(2+g*g)
    x=lambda z:mp.cos(z)/mp.cosh(z)
    y=lambda z:mp.tanh(z)-g*mp.sin(z)/mp.cosh(z)
    H=lambda z,c:1+g*(mp.sin(z)*mp.sinh(z)-mp.cos(z)*mp.cosh(z))-c*(mp.sin(z)*mp.cosh(z)+mp.cos(z)*mp.sinh(z))
    initial={2:(1.39,3.05,.71),3:(1.,3.3,.58),4:(.79,3.44,.48),5:(.656,3.53,.408)}[D] if flat else {2:(.43,3.06,.69),3:(.53,3.39,.47),4:(.58,3.5,.414),5:(.61,3.545,.392)}.get(D,(.65,3.59,.375))
    def system(u,t,c):
        return H(u,c),H(-t,c),y(u)+c*(x(u)-1) if flat else (x(u)-w)*y(t)+(x(t)-w)*y(u)
    return tuple(A(mp.nstr(s,48)) for s in mp.findroot(system,initial))

def contact(D,flat):
    g=(A.pi()/(D+1)).cos() if D else A(1)
    u0,t0,c0=start(D,flat)
    C=lambda z:h(g,A(0),z)/den(z)
    r=A('1e-28')
    u=(u0-r).union(u0+r)
    c=C(u)
    assert den(u)>0 and 0<c<A('.73') and c.contains(c0)
    t=(t0-A('1e-23')).union(t0+A('1e-23'))
    assert h(g,c,-t0-A('1e-23'))<0<h(g,c,-t0+A('1e-23'))
    assert hh(g,c,-t)>0
    def residual(z):
        k=C(z)
        b=rise('2.97','3.82',lambda a:-h(g,k,-a))
        return f(g,k,z)-k if flat else det(g,z,b)
    assert residual(u0-r)*residual(u0+r)<0
    assert 0<u<A.pi()/2 and 0<t<4
    assert f(g,c,-t)<A('-1.018')
    if flat:
        assert hh(g,c,u)>0
        U=c
    else:
        U=f(g,c,u)
        if D==0 or D>=6:
            assert hh(g,c,u)>0 and U<c
    L=f(g,c,-t)
    e=(U-c*v(g))/(U-L)
    assert 0<e<A('.3')
    if flat:
        p=e*d(g,t)/d(g,u)
        assert p>0 and p+e<1
        assert ((1-p-e)+p*X(u)+e*X(t)-v(g)).contains(0)
        assert p*u.tanh()-e*t.tanh()>0
    else:
        assert (e-d(g,u)/(d(g,t)+d(g,u))).contains(0)
    return g,u,t,c,e

def exact_label(row):
    g,u,t,c,e=row
    # A better single label in a conditional ensemble would require z inside this window.
    lo=u-A('.025')
    hi=u+A('.12')
    assert (1-e)*X(lo)-e*A('.14')>v(g)
    assert (1-e)*d(g,hi)>e*(1+g*g).sqrt()
    assert hi<A.pi()/2 and d(g,hi)<A.pi().tanh()-1/A.pi().cosh()
    k=A('1.2')
    lower,upper=c-k*(hi-u),c-k*(lo-u)
    assert A('.23')<lower<upper<A('.74')
    # Enclose the unique minimum on the negative half-line for all slopes in this range.
    def bound_t(lam):
        return rise('2.88','3.85',lambda z:-h(g,lam,-z),58)
    for lam in (lower,upper):
        assert f(g,lam,A('-3.65'))<A('-1.018')
    # Curvature includes the optimum of the wrong guesses. L''=-(X')^2/f''.
    for z in chop(lo,hi,48):
        sl=c-k*(z-u)
        a=bound_t(sl.lower()).union(bound_t(sl.upper()))
        assert a>0 and den(-a)>0 and hh(g,sl,-a)>0
        prime=-den(z)/z.cosh()**2
        second=(hh(g,sl,z)-2*h(g,sl,z)*z.tanh())/z.cosh()**2
        loss=den(-a)**2/(a.cosh()**2*hh(g,sl,-a))
        assert (1-e)*(second-2*k*prime)-e*k*k*loss>0,(z,sl,a)
        assert f(g,sl,z)>0
    assert (e*d(g,t)-(1-e)*d(g,u)).contains(0)

I=np.eye(2)
PX=np.array([[0.,1],[1.,0]])
PY=np.array([[0.,-1j],[1j,0.]])
PZ=np.diag([1.,-1])
def close(a,b):
    np.testing.assert_allclose(a,b,rtol=3e-12,atol=3e-12)

def relative_x(D,g):
    if not D:
        return PX
    # Joint observable commutes with number. Its two singletons return a fair sign.
    r=np.sin(np.pi*np.arange(1,D+1)/(D+1))*np.sqrt(2/(D+1))
    J=np.zeros((2*D,2*D))
    for j in range(1,D):
        J[j,D+j-1]=J[D+j-1,j]=1
    total=np.diag(np.r_[np.arange(D),1+np.arange(D)])
    close(total@J,J@total)
    assert np.linalg.eigvalsh(J)[-1]<=1+1e-12
    T=np.kron(I,r[:,None])
    H=T.T@J@T
    close(H,g*PX)
    close(np.linalg.eigvalsh(np.diag(np.ones(D-1)/2,1)+np.diag(np.ones(D-1)/2,-1))[-1],g)
    return H

def apparatus(D,row,delta=None):
    g,u,t,c,e=map(float,row)
    v0=1/np.sqrt(2+g*g)
    q=g*v0
    H=relative_x(D,g)
    if delta is None:
        zz=np.array([u,-t])
        p=np.array([1-e,e])
    else:
        zz=np.array([delta,u,-t])
        p=np.linalg.solve(np.array([np.ones(3),np.cos(zz)/np.cosh(zz),
                np.tanh(zz)-g*np.sin(zz)/np.cosh(zz)]),[1,v0,0])
        assert 0<delta<u and p.min()>0 and p[-1]>e
    mats=[]
    active=[]
    for side in [1,-1]:
        z=zz*side
        A0=np.exp((1+1j)*np.array([1.,-1])[:,None]*z/2)*np.sqrt(p/(2*np.cosh(z)))
        rho=A0@A0.conj().T
        close(np.trace(rho),1.)
        close(np.trace(rho@PX),v0)
        close(np.trace(rho@(PZ+g*PY)),0.)
        m=np.trace(rho@PZ).real
        # Desired ensemble padded by a zero column for the three-path case.
        B=np.zeros_like(A0)
        assert abs(m)<q
        for j,s in enumerate((1,-1)):
            pure=(I+v0*PX+s*(q*PZ-v0*PY))/2
            vals,V=np.linalg.eigh(pure)
            close(vals,[0.,1.])
            B[:,j]=np.sqrt((1+s*m/q)/2)*V[:,1]
        close(B@B.conj().T,rho)
        # Unitary polar factor mapping A0 to B.
        U,_,Vh=np.linalg.svd(A0.conj().T@B)
        W=U@Vh
        close(W@W.conj().T,np.eye(len(p)))
        close(A0@W,B)
        for j in range(len(p)):
            M=np.diag(A0[:,j])
            mats.append(M)
            close(np.trace(M.conj().T@M)/2,p[j]/2)
        active.append([np.diag((A0@W)[:,j]) for j in range(2)])
    close(sum(M.conj().T@M for M in mats),I)
    for j,s in enumerate([1,-1]):
        for r in [1,-1]:
            E=sum(M[j].conj().T@((I+r*H)/2)@M[j] for M in active)
            close(E,(I+q*(s*PZ+r*PX+s*r*PY))/4)
    return p[-1]

def checks():
    continuum()
    assert -1/A(5).cosh()>A('-.14')
    for z in chop(A(0),A(5),512):
        assert X(z)>A('-.14')
    print('D     gamma          q              u              t              c           sign error     label error')
    for D in [2,3,4,5,6,7,8,9,10,12,16,20,32,50,100,0]:
        both=contact(D,False)
        if D and D<=5:
            sign=contact(D,True)
            exact_label(both)
            assert both[-1]>sign[-1]
            errs=[apparatus(D,sign,z) for z in [1e-3,1e-5,1e-7]]
            assert errs[0]>errs[1]>errs[2]>float(sign[-1]) and errs[2]-float(sign[-1])<1e-6
        else:
            sign=both
        g,u,t,c,e=sign
        assert e.rad()<A('1e-19') and both[-1].rad()<A('1e-19')
        close(apparatus(D,both),float(both[-1]))
        print('%3s'%str(D or 'inf'),*(('%14.11f'%float(n)) for n in (g,g*v(g),u,t,c,e,both[-1])))
    print('For D=2 through 5 the sign contacts include the origin. Full-label contacts instead:')
    for D in range(2,6):
        g,u,t,c,e=contact(D,False)
        print(D,'u, t, c',*(('%14.11f'%float(n)) for n in (u,t,c)),'error',e)
    print('Four constrained curvature tests passed in 48 closed slices per case.')
    print('28 complete devices matched all four operator effects, including 12 approaches to the sign infimum.')
    print('Energy, eigenvalue and matrix checks use floating point. Contact, separation and curvature tests use Arb.')

if __name__=='__main__':
    checks()
