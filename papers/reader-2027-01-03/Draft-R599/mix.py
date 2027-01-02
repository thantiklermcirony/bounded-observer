"""Dense optical response. Exact interval coefficients and rational pointer bounds."""
from fractions import Fraction as Q
from pathlib import Path
from math import comb,prod,factorial,isqrt
import sys
here=Path(__file__).resolve().parent
root=here.parent if (here.parent/'Draft-R598').is_dir() else here.parents[1]/'outputs'
sys.path[:0]=[str(root/'Draft-R598'),str(root/'Draft-R595')]
from nine import I,U,start,CUT,evolution,optical_series,CASES
from spectrum import NODES,witness,HIGH
M=250000
sigma=Q('1e-7')
def up(x):
    assert x>=0
    return Q(isqrt(int(x*10**70))+1,10**35)
def bound(x,digits=20):
    s=10**digits
    return x.a*s//U,-((-x.b*s)//U)
h=HIGH/3200000
t=Q(1,512)
def E(A,beta,n=14,dt=t):
    y=list(map(I,start()+[0]))
    y[2]=y[2]+A*Q(25,432)
    box=[z+I(-10*U,10*U)*dt for z in y]
    reach=[z+w*I(0,I(dt).b) for z,w in zip(y,evolution(box,beta,A))]
    assert all(r.within(b) for r,b in zip(reach,box))
    assert box[0].a>box[1].b>0 and box[8].a>U*CUT
    assert min(z.a for z in box[2:6]+box[8:10]+[box[14],box[18]])>0
    q=optical_series(y,beta,A,n-1)
    r=optical_series(box,beta,A,n)
    ans=r[-1]
    for c in q[::-1]:ans=c+dt*ans
    return ans
# Coordinate control adapted from R598 nine.py at a different terminal time.
def alternate(beta,x):
    """Independent coordinate diagnostic. Eight streams, diagonal metric, normal curvature."""
    import numpy as np
    from itertools import product
    from scipy.integrate import solve_ivp
    beta,x=float(beta),float(x)
    p=np.array(list(product([-1.,1.],repeat=3)))
    weight=(1+beta*p.prod(axis=1))/2
    k=2
    J=np.array([[0.,k],[-k,0.]])
    start=np.r_[np.ones(3),15/8,3/8,9/8+25*x/432,np.zeros(8),p[:,2]]
    def calc(y,accepted=False):
        g,K,z,P=y[:3],y[3:6],y[6:14],y[14:22]
        H=K/g
        D=1/np.sqrt(g.prod())
        u=np.diag(g[:2])
        uz=u@J-J@u
        uzz=uz@J-J@uz
        v=uz/g[:2,None]
        Ric=np.r_[np.diag((uz@v-uzz)/(2*g[2])),-np.trace(v@v)/4]
        c,s=np.cos(k*z),np.sin(k*z)
        X=c*p[:,0]+s*p[:,1]
        Y=c*p[:,1]-s*p[:,0]
        U=np.stack([X,Y,P],axis=1)
        en=np.sqrt(1+(U**2/g).sum(axis=1))
        W=45/64/np.sqrt(g[2])
        a=1/16+x
        rho=D*(weight@en+W+999/1024+a*(D-3/8)**2)
        pressure=D*((weight/en)@(U**2/g)+np.array([0,0,W]))+2*a*D**2*(D-3/8)
        if accepted:assert abs(H.sum()**2-H@H+(Ric/g).sum()-2*rho/3)<1e-10
        dK=(2*H-H.sum())*K-Ric+g*(pressure+(rho-pressure.sum())/2)/3
        electric=dK/g-H**2-pressure/6
        return np.r_[2*K,dK,P/(en*g[2]),k*X*Y*(1/g[1]-1/g[0])/en],(electric[0]-electric[1])/2
    t=1/512
    sol=solve_ivp(lambda t,y:calc(y)[0],(0,t),start,method='DOP853',atol=1e-14,rtol=1e-12)
    assert sol.success
    E=[calc(y,True)[1] for y in sol.y.T]
    return E[-1]

def signals(beta):
    x={i:E(I(i*h),beta) for i in (1220,-1220,1229,-1229,6622,-6622,6626,-6626)}
    for i,a in x.items():
        assert abs(alternate(beta,i*h)-float(a.mid()))<1e-12
    z=[]
    for b in (I(2).sqrt(), -I(2).sqrt()):
        a=x[1220]+b*x[6626]
        v=x[1229]+b*x[6622]
        g=x[-1220]+b*x[-6626]
        w=x[-1229]+b*x[-6622]
        z.append([(a+v-g-w)*Q(1,4),(v-a-w+g)*Q(1,2),(v-a+w-g)*Q(1,2)])
    return list(zip(*z))
def norm(x):return (x[0]*x[0]+x[1]*x[1]).sqrt()
def det(x,y):return x[0]*y[1]-x[1]*y[0]
def minus(x,y):return [a-b for a,b in zip(x,y)]
def absolute(x):return I(0,max(abs(x.a),abs(x.b))) if x.a<=0<=x.b else x if x.a>0 else -x

def dot(x,y):
    return x[0]*y[0]+x[1]*y[1]
def optical():
    # Outer and middle level squares. Cosine pair is equivalent to these two columns.
    assert 6622**2-6626**2==-52992 and 1229**2-1220**2==22041
    assert (-4)*22041+9*52992==388764
    assert t<Q(3,8)*Q('6.28')/1000
    values=[signals(beta) for beta in CASES]
    print('48 interval integrations checked against the eight-stream coordinate system within 1e-12. Rows c, u, v per 10^20 then transverse gain per 10^20.')
    for beta,(c,u,v) in zip(CASES,values):
        perp=absolute(det(u,v))*norm(u).inv()
        print(beta,*map(bound,(*c,*u,*v,perp)))
        assert max(x.b-x.a for x in (*c,*u,*v))<U*Q('1e-26')
        assert norm(u).b<U*Q('3.51e-6') and norm(v).b<U*Q('3.15e-11')
        assert perp.a>U*Q('2.08e-11') and perp.b<U*Q('2.082e-11')
        assert v[1].a>U*Q('2.75e-11') and u[1].b<-U*Q('3.4e-6')
    assert 2*Q("1.9e-11")<Q("2.08e-11")*2
    gap=I(1).a
    for i,(c,u,v) in enumerate(values):
        for j,(a,b,d) in enumerate(values):
            if i==j:continue
            w=(absolute(det(u,minus(c,a)))-absolute(det(u,b))*Q(1,2))*norm(u).inv()-(norm(v)+norm(d))*Q(1,25)
            gap=min(gap,w.a)
    print('30 ordered cross-label comparisons. Projected minimum gap at least',gap//(U//10**15),'times 10^-15')
    assert gap>U*Q('4e-9')
    # Canting the mean of the alternating population compensates the parallel component.
    assert CASES[-1]==1
    c,u,v=values[-1]
    opt=absolute(det(u,v))*norm(u).inv()
    rho=-dot(u,v)*dot(u,u).inv()
    assert rho.a>0 and rho.b<U*Q('1e-5')
    print('Slope choice at +1 per 10^18',bound(rho,18))
    for c,b,d in values[:-1]:
        adjusted=[x+rho*y for x,y in zip(d,b)]
        assert norm(adjusted).b<opt.a
    return values,opt,rho

def polynomials(sites):
    # Desired raw moments from a centered variance-six Gaussian plus m.
    q=len(sites)
    moments=[prod(range(1,k,2))*6**(k//2) if k%2==0 else 0 for k in range(q)]
    p={}
    for r in sites:
        co=[1]
        for a in sites:
            if a!=r:
                co=[(co[i-1] if i else 0)-(a*co[i] if i<len(co) else 0) for i in range(len(co)+1)]
        den=prod(r-a for a in sites if a!=r)
        p[r]=[sum(Q(co[k]*comb(k,j)*moments[k-j],den) for k in range(j,q)) for j in range(q)]
    for k in range(q):
        for j in range(q):
            x=sum(p[r][j]*r**k for r in sites)
            assert x==(comb(k,j)*moments[k-j] if j<=k else 0)
    return p

def priors():
    x,p=witness()
    assert all(a==h*n*320 for a,n in zip(x,NODES))
    assert all(n in NODES for n in (1220,1229,6626,6622))
    assert max(NODES)==10000
    var=sum(w*n*n for n,w in zip(NODES,p))
    assert 20008448<var<20008449
    odd=sum(w for n,w in zip(NODES,p) if n%2)
    assert Q('.506')<odd<Q('.507')
    levels=NODES+[-x for x in NODES[1:]]
    assert len(set(k%1600 for k in levels))==31
    assert min(abs(a-b) for a in levels for b in levels if a!=b)==2
    # At sigma_F=.1, exp(-2*pi^2*sigma_F^2)using the cubic Taylor lower bound.
    k=2*Q(22,7)**2/100
    vis2=1-k+k*k/2-k**3/6
    loss=2*odd*(1-odd)*(1-up(1-vis2))
    assert loss>Q('.287')
    print('Odd population in (.506,.507). All 31 residues distinct modulo 1600.')
    print('Four-quadrature parity loss at sigma_F=0.1 exceeds',int(10**6*loss),'ppm')
    return var,p

def precision(var,opt,rho):
    bound18=Q(0)
    for s in (16,17):
        sites=range(-s,s+1,2)
        p=polynomials(sites)
        wmax=Q(0)
        minima=Q(1)
        for r in sites:
            assert (s-r)%2==0 and 2*(10000+abs(r))<=M
            w=p[r]
            rad=sum(abs(x)*Q(1,10)**j for j,x in enumerate(w[1:],1))
            minima=min(minima,w[0]-rad)
            assert w[0]>rad
            wmax+=(w[0]+rad)*(abs(r)+Q(1,10))**18
        bound18=max(bound18,wmax)
        print('Support',len(sites),'min probability above',int(minima*10**12),'times 10^-12, moment 18 below',int(wmax)+1)
    assert (M%4)==0 and M//2>=10000
    assert rho.b*10000<U//10
    w=2*sigma*500
    rem=up(bound18*prod(range(1,18,2)))*(Q('3.51e-6')/w)**9/factorial(9)
    assert rem<Q('3e-8')
    print('Residual norm below',int(rem*10**12)+1,'times 10^-12')
    low=Q(opt.a,U)
    high=Q(opt.b,U)
    for name,variance,cap in [('nominal',var,Q('.867e-6')),('extremes',Q(10**8),Q('4.34e-6'))]:
        t=low**2*variance/(4*sigma**2)
        u=high**2*variance/(4*sigma**2)
        penalty=high**2*20000**2/(8*sigma**2)
        lower=t/(M+penalty)
        upper=(high*up(variance)/w+rem)**2
        assert lower<upper<cap and (upper-lower)<Q('.0001')*lower
        print(name,'M times minimax asymptotic loss at 10^12:',int(t*10**12),int(u*10**12)+1)
        print(name,'at M=250000 loss times 10^12 in',int(lower*10**12),int(upper*10**12)+1)
    assert Q('2e-9')**2*M/(2*sigma**2)==50
    print('Worst-case gas decoding error below exp(-50)')
    # Independent simultaneous monitoring by any channel in Carrier.md.
    rank=Q('3.51e-6')**2/(8*sigma**2)
    sd=Q('3.51e-6')/(2*sigma)
    add=Q('3.15e-11')/(2*sigma)
    assert rank<Q('154.01') and sd==Q('17.55') and add==Q('.0001575')
    assert 1-Q('.5021')**2/2>Q('.87') and M/(8*sd**2)>101
    print('Joint-channel bounds. Added rank-one norm <154.01, residual coefficient <0.0001575, half-radian tail <2 exp(-101)')

def direct(values,p,rho):
    """Independent finite matrices. Tracing the pointer and the decoded arrangement."""
    import numpy as np
    y=np.array(NODES+[-i for i in NODES[1:]])
    w=np.array([float(p[0])]+[float(x/2) for x in p[1:]]*2)
    signsets={s:polynomials(range(-s,s+1,2)) for s in (16,17)}
    label=[];alt=[];rows=[]
    for x,prob in zip(y,w):
        m=float(rho.mid())*x
        coeff=signsets[16+x%2]
        R=np.array(list(coeff))
        a=np.array([sum(float(c)*m**i for i,c in enumerate(z)) for z in coeff.values()])
        root=np.sqrt(a)
        T=root[:,None]*((R[:,None]-m)/17)**np.arange(len(R))
        U0,V=np.linalg.qr(T)
        U0=U0*np.sign(np.diag(V))
        assert np.max(abs(U0@U0.T-np.eye(len(R))))<1e-12
        # Check coefficient vectors of the common low polynomial basis.
        moments=(U0.T@T[:,:9])
        moments=np.pad(moments,((0,18-len(R)),(0,0)))
        if x==0:ref=moments
        assert abs(moments-ref).max()<1e-12
        U0=np.pad(U0,((0,0),(0,18-len(R))))
        rows.extend(prob*root[:,None]*U0)
        label.extend([x]*len(R));alt.extend(R)
    dr=np.subtract.outer(alt,alt);dn=np.subtract.outer(label,label)
    cross=np.array(rows)@np.array(rows).T
    assert abs(cross.sum()-1)<1e-12
    for c,u,v in values:
        d2=sum((float(z.mid())*dr+float(t.mid())*dn)**2 for z,t in zip(u,v))
        loss=-np.sum(np.expm1(-d2/(8*float(sigma)**2*M))*cross)
        assert 0.86668e-6<loss<0.86679e-6
    print('Direct Gaussian tracing in all six cases, nominal loss inside (0.86668,0.86679) ppm')
    A=np.array([6626,1220,6626,0])
    B=np.array([6622,1229,6622,0])
    e=np.array([1,-1]*4)
    for x in range(256):
        bits=np.array([(x>>j)&1 for j in range(8)])
        n=bits.sum()-4
        y=e[:,None]*(A+B)/2+(bits[:,None]-.5)*(B-A)
        assert y.sum()==n
        for s in [1,3]:
            z=np.exp(1j*np.pi*s/4)
            sq=sum(b*b*z**(j-1) for j,b in enumerate(y.ravel()))
            expct=(22041-52992*(z+1/z))*n
            assert abs(sq-expct)<.0001
    print('Explicit arrays at both harmonics, 512 square-response comparisons passed')

if __name__=='__main__':
    values,opt,rho=optical()
    var,p=priors()
    precision(var,opt,rho)
    direct(values,p,rho)
