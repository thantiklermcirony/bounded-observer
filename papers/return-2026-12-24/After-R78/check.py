"""Sharp isolated record threshold. Interval certificates and direct model tests."""
import math
import numpy as np
from flint import arb as R, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 240
one = R(1)
q = 1 / R(3).sqrt()

def x(z):
    return z.cos()/z.cosh()

def d(z):
    return (z.sinh()-z.sin())/z.cosh()

def slope(z):
    return (1-z.cos()*z.cosh()+z.sin()*z.sinh())/(z.sin()*z.cosh()+z.cos()*z.sinh())

def root(a,b,P):
    lo,hi = R(a),R(b)
    assert P(lo)<0<P(hi)
    for _ in range(164):
        m=(lo+hi)/2
        y=P(m)
        if y<0:
            lo=m
        else:
            assert y>0
            hi=m
    return lo.union(hi)

def pair(c):
    u=root('0.6','0.75',lambda z:slope(z)-c)
    t=root('3.5','3.7',lambda z:slope(z)+c)
    return u,t

def mean(u,t):
    return (x(u)*d(t)+x(t)*d(u))/(d(u)+d(t))

def certify():
    lo,hi = R('0.36678622834600027607704088049'),R('0.36678622834600027607704088050')
    ul,tl=pair(lo)
    uh,th=pair(hi)
    assert mean(ul,tl)>q>mean(uh,th)
    c=lo.union(hi)
    u,t=ul.union(uh),th.union(tl)
    assert u>0 and u<R.pi()/2 and t>R.pi() and t<3*R.pi()/2
    U,L=d(u)+c*x(u),-d(t)+c*x(t)
    e=(U-c*q)/(U-L)
    assert (e-d(u)/(d(t)+d(u))).contains(0)
    assert R('0.07580169028808961246938639')<e<R('0.07580169028808961246938640')
    assert U<R('.315') and L<R('-1.040')
    assert c>U and c<R('.367')
    amp=(one+c*c).sqrt()/R(5).cosh()
    assert R(5).tanh()-amp>R('.98') and -1-amp>R('-1.015')
    assert 3*R.pi()/2<R(5)<7*R.pi()/4 and slope(R(5))>c
    assert slope(R('0.6'))<lo<hi<slope(R('0.75'))
    assert slope(R('3.5'))< -hi < -lo < slope(R('3.7'))
    print('Supporting coefficient',c)
    print('Positive and reflected contacts',u,t)
    print('Minimum on the half line and on the line',U,L)
    print('Exact optimum enclosed',e)
    for b in ['0.5773','0.577','0.576','0.575']:
        a=R(b)
        print('Common contrast',b,'lower bound', max(0.,float((U-c*a-(2-6*a*a).sqrt())/(U-L))))
    p=R.pi()/2
    k0=root('2.36','2.37',lambda z:-z.sinh()*z.cos()-z.cosh()*z.sin())
    K=-k0.cosh()/k0.cos()
    S,C=p.sinh(),p.cosh()
    N=(K*K+S*S).sqrt()
    ell=(one-(C/N)**2).sqrt()
    a=(ell-(one-((K-S)/(2*N))**2).sqrt())/(1+ell)
    assert R('0.00232603706483')<a<R('0.00232603706484')
    print('Separate lower bound for a=b=1/2',a)
    return tuple(map(float,(c,u,t,U,L,e)))

I=np.eye(2)
X=np.array([[0.,1],[1.,0]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1])
def close(a,b):
    np.testing.assert_allclose(a,b,atol=2e-12,rtol=2e-12)

def build(c,u,t,U,L,e):
    q0=1/math.sqrt(3)
    mats=[]
    for g in (1,-1):
        for z,p in [(g*u,(1-e)/2),(-g*t,e/2)]:
            M=np.diag(np.exp((1+1j)*z*np.array([1.,-1])/2))*math.sqrt(p/math.cosh(z))
            mats.append(M)
    close(sum(M.conj().T@M for M in mats),I)
    # Each orthogonal flag block carries a purification of a two-state ensemble.
    targets=[]
    for s in (1,-1):
        rho=(I+q0*(X+s*(Z-Y)))/2
        ev,V=np.linalg.eigh(rho)
        close(ev,[0.,1.])
        targets.append(V[:,1])
    prob=np.empty((2,2))
    maps={s:[] for s in (1,-1)}
    for k in [0,1]:
        A=np.column_stack([np.diag(mats[2*k+j]) for j in (0,1)])
        rho=A@A.conj().T
        close(np.trace(rho),1)
        close(np.trace(X@rho),q0)
        close(np.trace((Y+Z)@rho),0.)
        m=np.trace(Z@rho).real
        prob[k]=[(1+m/q0)/2,(1-m/q0)/2]
        assert min(prob[k])>0
        B=np.column_stack(targets)*np.sqrt(prob[k])
        close(B@B.conj().T,rho)
        W=np.linalg.solve(A,B)
        close(W.conj().T@W,I)
        for j,s in enumerate([1,-1]):
            maps[s].append(sum(mats[2*k+h]*W[h,j] for h in (0,1)))
    # Check every terminal effect as a matrix for all input states.
    for s in [1,-1]:
        for r in [1,-1]:
            E=sum(M.conj().T@((I+r*X)/2)@M for M in maps[s])
            close(E,(I+q0*(s*Z+r*X+s*r*Y))/4)
            close(np.linalg.eigvalsh(E),[0,.5])
    priors=np.array([np.trace(M.conj().T@M).real/2 for M in mats]).reshape(2,2)
    close(priors,[[.5*(1-e),.5*e]]*2)
    close(1-priors.max(axis=1).sum(),e)
    close((1-e)*U+e*L,c*q0)
    print('Four filters complete. Two unitary flag blocks and four full input effects matched.')
    print('Best guess from the two orthogonal group labels has success %.12f.'%(1-e))

def stress(c,u,t,U,L,e):
    rng=np.random.default_rng(78241)
    K=7.526918518432732
    S=math.sinh(math.pi/2)
    N=math.hypot(K,S)
    H=(-K*Y-S*Z)/N
    ell=math.sqrt(1-(math.cosh(math.pi/2)/N)**2)
    for n in [2,4,8]:
        for _ in range(125):
            defs=rng.uniform(-6,6,size=n//2)
            z=np.r_[defs,-defs]
            p=rng.dirichlet(np.ones(n//2))
            p=np.r_[p,p]/2
            env=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            env/=np.linalg.norm(env,axis=1,keepdims=True)
            # Ket axes are flag, environment guess and logical Choi qubit.
            r=np.exp((1+1j)*z[:,None]*np.array([1.,-1])/2)/np.sqrt(2*np.cosh(z))[:,None]
            psi=env[:,:,None]*r[:,None,:]*np.sqrt(p)[:,None,None]
            P=np.abs(env)**2*p[:,None]
            err=1-P.trace()
            R0=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            R0=R0+R0.conj().T
            F=R0/np.linalg.norm(R0,2)
            def ex(M,A):
                return np.einsum('ijk,il,km,ljm->',psi.conj(),M,A,psi).real
            a,b,v=ex(F,Z),-ex(F,Y),ex(np.eye(n),X)
            D=np.einsum('ijk,j,km,ijm->',psi.conj(),np.sign(z),Y+Z,psi).real
            close(c*v+D,(P*(c*np.cos(z)[:,None]+(np.sinh(z)-np.sin(z))[:,None]*np.sign(z)[None,:])/np.cosh(z)[:,None]).sum())
            assert D+c*v>=(1-err)*U+err*L-1e-12
            assert (a+b)**2+2*v*v+D*D<=2+1e-12
            w=(K*b-S*a)/N
            close(w,ex(F,H))
            h=np.einsum('ij,jk,ik->i',r.conj(),H,r).real
            T=(2*np.einsum('ij,ik->ijk',r,r.conj())-I-h[:,None,None]*H)/np.sqrt(1-h*h)[:,None,None]
            Q=np.einsum('ijk,jkm,ijm->',psi.conj(),T,psi).real
            assert Q>=(1-err)*ell-err-1e-12
            assert w*w+Q*Q<=1+1e-12
    print('Both bounds passed 375 constructions with nonorthogonal environmental states.')

if __name__=='__main__':
    constants=certify()
    build(*constants)
    stress(*constants)
