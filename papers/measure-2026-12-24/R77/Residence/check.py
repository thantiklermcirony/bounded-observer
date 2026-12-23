"""Certified weak and finite tag readouts for the 36-slope clock, plus direct checks."""
from math import factorial, sqrt, pi, comb
import numpy as np
from scipy.linalg import eigh_tridiagonal
from flint import ctx, arb, acb
ctx.prec=1120
m=18
N=m*m
tau=9*arb.pi()
h=10000
target=arb('0.000005')
# The Taylor bound uses ||B|| <= 19 and unitary evolution. The bare rank
# chain without its last edge has norm at most 18. The final modification
# from the full free chain has norm < 1 for the cases tested.
order=1600
tail=(19*tau)**(order+1)/factorial(order+1)
assert tail<arb('1e-50')
beta=tau*(2+arb(4)/100)/(arb(h)**2*(arb(9)/10)**3)
tilt=4*tau/100000
assert 2*beta+beta**2+2*tilt**2<arb('0.0000043')
print("Gap ratio",h,"lift error",beta.str(10),"observable allowance",(2*beta+beta**2+2*tilt**2).str(10))
w=[(arb((j+1)*(N-j))).sqrt()/m for j in range(N)]
def apply(mat,v):
    a,b,d=mat
    x,y=v
    return [a*x+b*y,b*x+d*y]
def table(s2,mode,q):
    # mode +1 is the occupation sum, -1 is b minus a
    r=(1+arb(s2)).sqrt()
    d=r*r-mode*q*q
    J=[q/d,r/d,mode*q/d]
    a,b,e=J
    assert abs(b-1)+abs(a)<1
    pos=1+(a*a+b*b+b*(a+e))/h
    neg=1+(a*a+b*b-b*(a+e))/h
    gp,gn=1/pos.sqrt(),1/neg.sqrt()
    G=[(gp+gn)/2,(gp-gn)/2,(gp+gn)/2]
    U,V=G[:2]
    A,B=U*U+V*V,2*U*V
    # G J G = J G^2, since G is a spectral function of J.
    f=a*A+b*B
    l=a*B+b*A
    t=b*B+e*A
    cl,cr=w[-2]*U,w[-2]*V
    def hop(x):
        y=[w[0]*x[1]]+[w[j-1]*x[j-1]+w[j]*x[j+1] for j in range(1,N-2)]
        y.extend([w[-3]*x[-4]+cl*x[-2]+cr*x[-1],
                  cl*x[-3]+f*x[-2]+l*x[-1],cr*x[-3]+l*x[-2]+t*x[-1]])
        return y
    v=[arb(1)]+[arb(0)]*N
    re=v.copy()
    im=[arb(0)]*(N+1)
    for j in range(1,order+1):
        coeff=tau/j
        v=[z*coeff for z in hop(v)]
        out=im if j%2 else re
        if j%4 in (1,2):
            for i in range(N+1):out[i]-=v[i]
        else:
            for i in range(N+1):out[i]+=v[i]
    aerr=arb(0,tail)
    x=[acb(a+aerr,b+aerr) for a,b in zip(re,im)]
    low=x[:-2]+apply(G,x[-2:])
    z=hop(x)
    k1=apply(G,z[-2:])
    k2=apply(G,hop(z)[-2:])
    v1=apply(J,low[-2:])
    v2=apply(J,apply(J,k1))
    v3=apply(J,apply(J,apply(J,k2)))
    aux=[(-1)**j*(v1[j]-v2[j]/h+v3[j]/h**2)/100 for j in (0,1)]
    # Order b then a in this parity sum. Rank N+1 for b, N+2 for a.
    u=low+aux[::-1]
    R=abs(low[-1])**2
    YR=-(low[-1]**2).imag
    Y=-sum((-1)**j*(v*v).imag for j,v in enumerate(u))
    for value in (R,YR,Y):
        assert value.rad()<arb('1e-27')
    return R,YR,Y


def direct(s2,mode,q):
    links=np.sqrt(np.arange(1,N+1)*np.arange(N,0,-1))/m
    # In order 0,...,L,a,b,R. The sole phase has been removed on b,R.
    edge=np.r_[links[:-1],sqrt(h),h*sqrt(1+s2),-sqrt(h)]
    diag=np.r_[np.zeros(N),mode*h*q,h*q,0.]
    val,V=eigh_tridiagonal(diag,edge)
    return V@(np.exp(-1j*val*9*pi)*V[0])
def scores(u,v):
    r=(abs(u[-1])**2+abs(v[-1])**2)/2
    return np.array([r,(u[-1].conj()*v[-1]).imag,np.vdot(u,v).imag])
print("s^2 mode q | readiness ; ready spin ; all spin. Each within 0.000005.")
cases={}
err=2*beta+beta**2+2*tilt**2
for s2 in (0.,.25,1.):
    for mode,nom in ((1,0),(1,1),(-1,1)):
        q=arb(nom)/10
        a=table(s2,mode,q)
        delta=[float(v) for v in a]
        ref=scores(direct(s2,mode,nom/10),direct(s2,mode,-nom/10))
        assert max(abs(ref-np.array(delta)))<1.7e-6
        for i in range(3):
            rounded=arb(format(delta[i],'.8f'))
            assert abs(a[i]-rounded)+err<target
        cases[s2,mode*nom]=[z+arb(0,err) for z in a]
        print("s^2=%4.2f mode=%+d q=%.1f"%(s2,mode,float(q)),*[f"{v:.8f}" for v in delta])
def pair(mode):return [(x+y)/2 for x,y in zip(cases[0,mode],cases[1,mode])]
for mode in (0,1,-1):
    ready,yr,ys=pair(mode)
    print("Pair mode %+d means"%mode,*(v.str(7) for v in (ready,yr,ys)))
assert cases[0,1][0]>arb('.9965') and cases[0,1][1]>arb('.2631')
assert pair(1)[2]>arb('.19876')
assert abs(pair(1)[0]-pair(0)[0])<arb('.00011')
assert abs(pair(-1)[0]-pair(0)[0])<arb('.00773')
assert cases[1,-1][2]>arb('.0100') and cases[1,-1][1]<arb('-.0350')
assert cases[1,-1][2]-cases[1,-1][1]>arb('.045')
# Exact free-clock integrals and signed-to-total slope ratio in the limit.
right=tau*arb(comb(2*N,N))/4**N
left=N*right/(2*N-1)
assert abs((left-right)/(left+right)+arb(323)/971)<arb('1e-200')
print("Ideal asymptotic slopes at zero strength",(2*(left+right)).str(10),(2*(left-right)).str(10))

# Full legal graph on a smaller web, including a complex terminal bond.
from itertools import combinations
from scipy.linalg import expm
def small():
    m=4
    words=sorted(combinations(range(8),m),key=sum,reverse=True)
    lookup={w:j for j,w in enumerate(words)}
    NN=len(words)+2
    aa,bb,LL,RR=NN-2,NN-1,NN-4,NN-3
    labels=words+words[-2:]
    heights=np.array([np.maximum(np.arange(9)%2,
        np.r_[0,np.cumsum([1 if i in w else -1 for i in range(8)])]) for w in labels])
    z=np.diff(heights,axis=1)
    n=np.array([-1.,1.,1.,-1.,-1.,1.,1.,-1.])
    assert np.sum(n)==0
    A=np.zeros((8,NN,NN),complex)
    for j,w in enumerate(words):
        for t in w:
            if not t or t-1 in w:continue
            nxt=lookup[tuple(k if k!=t else k-1 for k in w)]
            A[t,nxt,j]=A[t,j,nxt]=sqrt(t*(8-t))/m
    assert A[m,LL,RR]==1
    A[m,LL,RR]=A[m,RR,LL]=0
    gap=60.
    A[m,LL,aa]=A[m,aa,LL]=sqrt(gap)
    A[m,bb,RR]=A[m,RR,bb]=-sqrt(gap)
    def response(e,Y):
        return ((1-1j)*z[:,e,None]+(1+1j)*z[None,:,e])*Y/2
    def run(n,s,mode,q):
        eta=.02
        C=120.
        B0=2*C+2.5*eta
        H=A.copy()
        H[m,aa,bb]=gap*(1+1j*s)
        H[m,bb,aa]=gap*(1-1j*s)
        H[m,aa,aa]=q*mode*gap
        H[m,bb,bb]=q*gap
        costs=[]
        chi=np.cumsum(np.r_[0.,eta*n[:-1]])
        potentials=[np.diag(B0*heights[:,j]+chi[j])+response(j-1,H[j]/2) for j in range(8)]
        for j in range(8):
            k=(j+1)%8
            share=np.diag(C+eta*(n[j]+z[:,j]/2)**2)+(H[j]+H[k])/2
            costs.append(share)
            assert np.linalg.eigvalsh(share)[0]>0
            price=share+(B0/2)*np.eye(NN)
            assert np.max(abs(potentials[k]-potentials[j]-response(j,price)))<1e-12
        total=sum(H)+np.diag(eta*(z@n))
        assert np.max(abs(sum(costs)-total-4*B0*np.eye(NN)))<1e-12
        return expm(-1j*total*2*pi)[:,0]
    for mode in (1,-1):
        for s in (0.,.5,1.):
            store={}
            for sign in (-1,1):
                for q in (-.1,.1):
                    f=run(sign*n,s,mode,q)
                    b=run(sign*n,-s,mode,q)
                    assert abs(f[RR]*(1+1j*s)-b[RR]*(1-1j*s))<1e-11
                    store[sign,q]=f
            def read(sign):
                plus,minus=store[sign,.1],store[sign,-.1]
                p=abs(plus[RR])**2/2+abs(minus[RR])**2/2
                return np.array([p,(plus[RR].conj()*minus[RR]).imag,np.vdot(plus,minus).imag])
            assert np.max(abs(read(1)-read(-1)))<2e-11
    print("48 direct 72-state generators. All signed edges, positive prices, terminal phases and tilt reversals passed.")
small()

# Prospective discrimination with an extra generator of norm at most g/1000.
leak=2*tau/1000
assert leak<arb('.05655')
assert pair(1)[2]-leak>arb('.142')
assert (arb('.142')-leak)/arb('.2')>arb('.427')
tail_prob=(-arb(10000)*arb('.042')**2/2).exp()
assert tail_prob<arb('.00015')
print("Tag cutoff 0.099, 10000 launches. Ideal one-sided error below",tail_prob.str(8))
