"""R78 wall. Arb certificates plus separate finite model checks."""
from flint import arb as A, ctx
from math import pi,cos,sin,cosh,sinh,tanh,sqrt,atanh
from itertools import product
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions.")
ctx.prec=212
P=A.pi()/2
C,S=P.cosh(),P.sinh()


def enclose(f, mid):
    x,r=A(mid),A("1e-15")
    assert f(x-r)*f(x+r)<0,mid
    return A(mid,"1e-15")


def check(x,value):
    assert abs(x-A(value))<A("1e-12"), (x,value)


def certificate():
    d=enclose(lambda r:r.sinh()*r.cos()+r.cosh()*r.sin(),"2.3650203724313520")
    K=-d.cosh()/d.cos()
    assert P<d<2*P and K<(2*P).cosh()
    assert K>A("7.526") and S<A("2.302") and C<A("2.51")
    check(K,"7.52691851843273")
    print("Tangency distance",d,"K",K)
    assert ((2*d).cosh()*(2*d).cos()-1).contains(0)
    q=C/(K-S)
    check(q,"0.480168604487615")
    assert C/(K+S)<A(".256")
    # Contact feasibility and membership. The equalities at the roots
    # follow from the identities in the paper, not interval overlap.
    def contact(m,r,e,t):
        x,y=m+r,m-r
        w=(t-y.tanh())/(x.tanh()-y.tanh())
        assert 0<w<1
        b=w*(x+e).sin()/x.cosh()+(1-w)*(y-e).sin()/y.cosh()
        v=w*(x+e).cos()/x.cosh()+(1-w)*(y-e).cos()/y.cosh()
        assert (b-t).contains(0)
        return w,v
    w,v=contact(-P,d,A(0),q)
    check(v,"0.465811822225617")
    print("a=b",q,"upper mass",w,"v",v)
    m=enclose(lambda x:K*((-x).exp()*x.cos()-x.exp()*x.sin())-1,"-1.5855367967961002")
    q3=m.cosh()/(m.sinh()-K*(m.sin()+m.cos()))
    check(q3,"0.480016902940699")
    w,v=contact(m,d,A(0),q3)
    assert (v-q3).contains(0)
    print("a=b=v",q3,"center",m,"upper mass",w)
    # Perturbation budget. The m equation eliminates K at target 1/2.
    m2=enclose(lambda x:(x.cosh()-2*x.sinh())*(x.sin()+x.cos())-
               (x.sinh()-2*x.cosh())*(x.cos()-x.sin()),"-1.5848021515430141")
    for n,mid,goal in [(2,-P,"0.0284339800150794"),(3,m2,"0.0286356796374906")]:
        L=(mid.sinh()-2*mid.cosh())/(mid.cos()+mid.sin())
        r=(L**2).acosh()/2
        e=2*P-r.tanh().atan()-r
        check(e,goal)
        assert 0<e<A(".03") and P<r+e<2*P
        assert (2*P-e).cosh()>L
        w,v=contact(mid,r,e,A(1)/2)
        if n==3:
            assert (v-A(1)/2).contains(0)
        print(n,"equal halves. least phase allowance",e,"upper mass",w)
    partial=((K-S)/2-C)/((K*K+S*S).sqrt()-C)
    check(partial,"0.0193281300967131")
    print("General mixture. Necessary coherent fraction at a=b=1/2",partial)
    for q0,u0 in [(A(1)/2,"0.8237678331430197"),(1/A(3).sqrt(),"0.736218096418987")]:
        u=enclose(lambda x:x.cos()/x.cosh()-q0,u0)
        a,b=u.tanh(),u.sin()/u.cosh()
        h=q0*(a+b)/(1-q0*q0)
        k=q0*(a-b)/(1-q0*q0)
        assert (h*a-k*b-q0).contains(0) and (h*b+k*a-q0).contains(0)
        r=k/(1-h*h).sqrt()
        if q0==A(1)/2:
            check(r,"0.156467233521549")
        else:
            assert (r-1).contains(0)
        print("Coherent filter",u,"h",h,"k",k,"minimum flag visibility",r)
    check(P/2-(1/A(3).sqrt()).atanh(),"0.12691921493504")
    print("Arb checks use 212 bits and verified bracketing signs.")

I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.]).astype(complex)
axes=[I,Z,X,Y]
K=7.526918518432732
S0=sinh(pi/2)
C0=cosh(pi/2)


def close(x,y):
    np.testing.assert_allclose(x,y,atol=2e-12,rtol=2e-12)


def V(u):
    return np.vstack([np.diag(np.exp(s*(1+1j)*u*np.array([1.,-1.])/2))
                      for s in (1,-1)])/sqrt(2*cosh(u))


def pull(W,F,H):
    return W.conj().T@np.kron(F,H)@W


def coherent():
    for a,b,v in [(.5,.5,.5),(1/sqrt(3),)*3,(.2,-.7,.4),(-.6,.8,0.),(.1,.3,.9)]:
        l,r=0.,pi/2
        for _ in range(60):
            u=(l+r)/2
            if cos(u)/cosh(u)>v:
                l=u
            else:
                r=u
        u=(l+r)/2
        A,B=tanh(u),sin(u)/cosh(u)
        h=(A*a+B*b)/(1-v*v)
        k=(A*b-B*a)/(1-v*v)
        F=h*Z+k*Y
        W=V(u)
        close(W.conj().T@W,I)
        assert np.linalg.norm(F,2) < 1+1e-12
        for H in axes:
            close(pull(W,F,H),a*(Z@H+H@Z)/2-1j*b*(Z@H-H@Z)/2)
        close(pull(W,I,X),v*X)
        for visibility in np.linspace(0,1,21):
            visible=h*Z+visibility*k*Y
            aa=h*A-visibility*k*B
            bb=h*B+visibility*k*A
            for s,t in product([-1,1],repeat=2):
                E=pull(W,(I+s*visible)/2,(I+t*X)/2)
                close(E,(I+s*aa*Z+t*v*X+s*t*bb*Y)/4)
                assert np.linalg.eigvalsh(E)[0]>-1e-13
            assert K*bb-S0*aa<=C0+visibility*(sqrt(K*K+S0*S0)-C0)+1e-12
    print("Coherent dilation, signed action on a basis, and 420 terminal effects passed.")


def histories():
    rng=np.random.default_rng(7802)
    t=np.array([.31,-.47,.62])
    for _ in range(512):
        # Three steps, later settings and labels can use the full earlier transcript.
        paths=[(0.,1.,np.eye(2,dtype=complex))]
        for depth in range(3):
            more=[]
            for u,w,M in paths:
                d=rng.uniform(-1.8,1.8)+t[depth]
                G=V(d)
                for j,r in enumerate([1,-1]):
                    more.append((u+r*d,w/(2*cosh(d)),G[2*j:2*j+2,:]@M))
            paths=more
        obs=[np.zeros_like(I) for _ in range(3)]
        coeff=np.zeros(3)
        for u,w,M in paths:
            label=rng.uniform(-1,1)
            coeff+=w*np.array([label*sinh(u),label*sin(u),cos(u)])
            for j,(H,F) in enumerate([(I,label),(X,label),(X,1)]):
                obs[j]+=F*(M.conj().T@H@M)
        a,b,v=coeff
        close(sum(M.conj().T@M for u,w,M in paths),I)
        close(np.trace(obs[0]@Z)/2,a)
        close(np.trace(obs[1]@Y)/2,b)
        close(np.trace(obs[2]@X)/2,v)
        for m in np.linspace(-4,4,41):
            assert cosh(m)-a*sinh(m)+K*(v*cos(m)+b*sin(m))>=-1e-11
    print("512 adaptive classical trees and 20992 shifted support checks passed.")


def contacts():
    d=2.365020372431352
    for m in (-pi/2,-1.5855367967961002):
        q=cosh(m)/(sinh(m)-K*(sin(m)+cos(m)))
        w=(q-tanh(m-d))/(tanh(m+d)-tanh(m-d))
        a,b,v=np.zeros(3)
        T=np.zeros_like(I)
        D=np.zeros_like(I)
        for u,r in [(m+d,w),(m-d,1-w)]:
            W=V(u)
            T+=r*pull(W,Z,I)
            D+=r*pull(W,Z,X)
            a+=r*tanh(u)
            b+=r*sin(u)/cosh(u)
            v+=r*cos(u)/cosh(u)
        close(T,q*Z)
        close(D,q*Y)
        if m!=-pi/2:
            close(v,q)
        close(a,b)
    a,b,v=tanh(pi/4),sin(pi/4)/cosh(pi/4),cos(pi/4)/cosh(pi/4)
    assert min(a,b,v)>.533 and a>b
    print("Contact mixtures attain both equalities. An unequal triple exceeds .533 in all coordinates.")


if __name__=="__main__":
    certificate()
    coherent()
    histories()
    contacts()
