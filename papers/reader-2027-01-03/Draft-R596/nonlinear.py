'''Certificate for a nonlinear Hamiltonian and coherent-state quantization.
Only integer interval or exact rational tests are used. Floats format the output.
'''
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
prev=here.parent/'Draft-R595'
if not prev.is_dir():prev=here.parents[1]/'outputs'/'Draft-R595'
sys.path.insert(0,str(prev))
from fluid import I,Q,U,start,CASES,AVG,CUT,val,bounds
from spectrum import witness,phases
from math import factorial

SQ3=I(3).sqrt()
LAM=Q(7,2)
G=Q(3,2)
def up(z):return Q(z.b,U)
def absup(z):return Q(max(-z.a,z.b),U)
def norm(v):return up(I(sum(absup(x)**2 for x in v)+Q(1,U)).sqrt())
def sqrt_up(x):return up(I(x).sqrt())
def exp_up(x):
    assert 0<=x<20
    return sum(x**i/factorial(i) for i in range(40))+2*x**40/factorial(40)
def sq(z):return z*z

# In the scaled shape coordinates, q_i' = R_i. Nonzero beam group counts.
iv2=I(2).sqrt().inv()
iv6=I(6).sqrt().inv()
R=[[iv2*(1/LAM),iv6*(1/LAM)],[-iv2*(1/LAM),iv6*(1/LAM)],[I(0),-2*iv6*(1/LAM)]]
def matrix(n):return [[I(0) for _ in range(n)] for _ in range(n)]
def row(A):
    return max(sum(map(absup,r)) for r in A)
def growth(h):
    n=len(h)//2
    B=[[h[i][j+n]+h[i+n][j] for j in range(n)] for i in range(n)]
    D=[[h[i+n][j+n]-h[i][j] for j in range(n)] for i in range(n)]
    return row([b+d for b,d in zip(B,D)])/2

def center(y,beta):
    b,L=y[:3],y[3:6]
    d,w=y[8:10]
    V=d.inv()
    f=sq(d-CUT)
    weights=[int(6+6*beta),int(6-6*beta)]
    groups=[j for j in range(2) if weights[j]]
    m=2+len(groups)
    dim=2*m
    pi=[3*V*LAM*sum(b[i]*R[i][j] for i in range(3)) for j in range(2)]
    C0,C1=L[0].inv(),L[1].inv()
    diff=C0-C1
    beam=4*V*w*Q(45,64)
    F=Q(2,3)*sum(sq(t) for t in pi)+beam+12*sq(diff)+4*V*(Q(999,1024)+I(0,U//8)*f)
    grad=[I(0) for _ in range(dim)]
    hes=matrix(dim)
    for i in range(2):
        di=2*(C0*R[0][i]-C1*R[1][i])
        grad[i]=24*diff*di-beam*R[2][i]
        grad[i+m]=pi[i]*Q(4,3)*LAM
        hes[i+m][i+m]=I(Q(4,3)*LAM*LAM)
        for j in range(2):
            dj=2*(C0*R[0][j]-C1*R[1][j])
            d2=4*(C0*R[0][i]*R[0][j]-C1*R[1][i]*R[1][j])
            hes[i][j]=24*(diff*d2+di*dj)+beam*R[2][i]*R[2][j]
    modes=[]
    for c,g in enumerate(groups,2):
        x,u,p,invE=y[11+4*g:15+4*g]
        count=weights[g]
        t=4*V*Q(count,3)
        F=F+t*invE.inv()
        a=4*SQ3*I(count).sqrt().inv()*(1/G)
        b0=SQ3*I(count).sqrt().inv()*G
        sin=(x*x-u*u)*Q(1,2)
        cos=x*u
        ell=[L[0]*x*x,L[1]*u*u,L[2]*p*p]
        first=[I(0) for _ in range(dim)]
        second=matrix(dim)
        first[c]=(L[0]-L[1])*a*cos
        first[c+m]=2*L[2]*p*b0
        second[c][c]=-(L[0]-L[1])*sq(a)*sin
        second[c+m][c+m]=2*L[2]*sq(b0)
        for i in range(2):
            first[i]=-2*sum(R[j][i]*ell[j] for j in range(3))
            second[i][c]=second[c][i]=-2*(L[0]*R[0][i]-L[1]*R[1][i])*a*cos
            second[i][c+m]=second[c+m][i]=-2*R[2][i]*first[c+m]
            for j in range(2):
                second[i][j]=4*sum(R[k][i]*R[k][j]*ell[k] for k in range(3))
        eg=[t0*invE*Q(1,2) for t0 in first]
        block=matrix(dim)
        for i in range(dim):
            grad[i]=grad[i]+t*eg[i]
            for j in range(dim):
                block[i][j]=t*(second[i][j]-2*eg[i]*eg[j])*invE*Q(1,2)
                hes[i][j]=hes[i][j]+block[i][j]
        if count>=2:modes.append([[block[i][j] for j in (c,c+m)] for i in (c,c+m)])
    h=F.sqrt()
    iv=h.inv()
    g=[t*iv*Q(1,2) for t in grad]
    ha=2*V*f*iv
    H=[[(hes[i][j]*Q(1,2)-g[i]*g[j])*iv for j in range(dim)] for i in range(dim)]
    others=[[[t*iv*Q(1,2) for t in r] for r in blk] for blk in modes]
    gmax=norm(g)
    hmax=max(row(blk) for blk in [H]+others)
    A=absup(ha*ha*iv)
    B=gmax*absup(ha*iv)
    # d_a Hess = (2 gg^T/h - Hess) h_a/h .
    C=(2*gmax*gmax*up(iv)+hmax)*absup(ha*iv)
    lam=max(growth(blk) for blk in [H]+others)
    # Adjoint system in reversed v for lambda, integral K, and constant 1.
    bvec=[-z*ha*iv for z in g]
    aug=matrix(dim+2)
    for i in range(dim):
        aug[i][-1]=bvec[i]
        for j in range(m):
            aug[i][j]=H[i][j+m]
            aug[i][j+m]=-H[i][j]
    for j in range(m):
        aug[-2][j]=bvec[j+m]
        aug[-2][j+m]=-bvec[j]
    # Add the direct H_aa term independently in proper time.
    extra=(absup(3*ha*iv)*A,3*gmax*up(iv)*A)
    return aug,extra,lam,A,B,C,up(h),gmax,hmax,up(V),max(absup(t) for t in L),max(absup(C0),absup(C1)),max(absup(y[j]) for j in (13,17)),norm(pi),absup(w)

def round_up(x,scale=10**10):return Q(-((-x*scale)//1),scale)
def enclose(beta):
    y=list(map(I,start()+[0]))
    dt=I(Q(1,128))
    terms=[0]*4
    mx=[0]*9
    aux=[]
    mats=[]
    direct=I(0)
    for _ in range(52):
        assert y[8].a*8>3*U
        cs=bounds(y,beta,dt,10,AVG,CUT,False)
        y=[val(c,dt) for c in cs]
        box=[val(c,I(0,dt.b)) for c in cs]
        # H=2*V*theta, H_aa dv = -D*f^2/(2*theta^2) dt on the central path.
        n=64
        assert dt.b%n==0
        for i in range(n):
            t=I(i*(dt.b//n),(i+1)*(dt.b//n))
            d=val(cs[8],t)
            theta=sum(val(c,t) for c in cs[:3])
            part=d*sq(sq(d-CUT))*sq(theta.inv())*dt*Q(1,2*n)
            if y[8].b*8<3*U:part=I(0,part.b)
            direct=direct-part
        mat,extra,*f=center(box,beta)
        duration=sum(box[:3])*dt
        if y[8].b*8<3*U:
            duration=I(0,duration.b)
        mats.append([[t*duration for t in r] for r in mat])
        dtv=round_up(up(sum(box[:3])*dt))
        terms=[x+round_up(u*dtv) for x,u in zip(terms,f[:4])]
        mx=[max(x,round_up(u)) for x,u in zip(mx,f[4:])]
        gain=round_up(exp_up(terms[0]))
        A,B,C=[round_up(x) for x in f[1:4]]
        aux.append((dtv,gain,terms[2],A,B,C,*extra))
    assert y[8].b*8<3*U
    assert box[8].b*8>3*U
    e,k=adjoint(mats)
    return terms+mx,aux,(e,k+direct)
def adjoint(mats):
    # Volterra time ordering. Entire duration of each slab is included in mat.
    z=[I(0)]*(len(mats[0])-1)+[I(1)]
    for mat in reversed(mats):
        assert row(mat)<1
        a=z[:]
        b=z[:]
        for k in range(1,10):
            a=[sum(x*y for x,y in zip(r,a))*Q(1,k) for r in mat]
            b=[x+y for x,y in zip(a,b)]
        # Each ordered product lies in its interval product, remainder bounded by 2/10!.
        err=2*row(mat)**10*max(map(absup,z))/factorial(10)
        rad=I(err).b
        z=[x+I(-rad,rad) for x in b[:-1]]+[I(1)]
    m=len(z)//2-1
    factors=[LAM,LAM]+[G]*(m-2)
    ell=[x*k for x,k in zip(z[:-2],factors+[1/x for x in factors])]
    return norm(ell),z[-2]

if __name__=='__main__':
    results=[]
    histories=[]
    adj=[]
    print('     lambda A B C h |g| |Hess| V L exp(2q) |p3| |pi| w')
    for beta in CASES:
        c,hist,duals=enclose(beta)
        adj.append(duals)
        histories.append(hist)
        results.append(c)
        print('bias',beta,' '.join('%.8g'%v for v in c),flush=True)

    # Integral bounds, then pointwise central bounds in order H, gradient, Hessian,
    # V, max L_i, max 1/L_i (i=1,2), max |p3|, |pi|, w.
    caps=[Q('1.18'),Q('.000373'),Q('.0064'),Q('.0143'),
          10,Q('2.24'),Q('4.55'),Q('2.69'),1,Q('2.5'),Q('1.104'),Q('3.28'),1]
    assert all(max(col)<=cap for col,cap in zip(zip(*results),caps))
    lam,A,B,C=caps[:4]
    gain=Q('3.26')
    assert exp_up(lam)<gain and all(h[-1][1]<=gain for h in histories)

    # Cubic spatial remainder on the tube |y|<=1/10.
    # Coefficients of the polynomials in the group variation norm t.
    def times(a,b):
        out=[Q(0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                out[i+j]+=x*y
        return out
    rad=Q('0.1')
    rho=Q('.234')
    l=Q('1.025')
    p=Q('1.365')
    z=Q('2.31')
    assert rho**2*LAM**2>=Q(2,3)
    assert exp_up(rho*rad)<=l
    assert p>=caps[10]+G*sqrt_up(3)*rad and z>=2*sqrt_up(3)/G
    # Uniform E >= 13/10 by L1,L2 >= 1/2.5 exp(-2*rho*rad).
    e=Q('1.3')
    assert e*e<=1+2/(caps[9]*l*l)
    # u=(u1,u2,p3) before the factors exp(-q_i).
    u=[sqrt_up(2+p*p),max(sqrt_up(2)*z,sqrt_up(3)*G),sqrt_up(2)*z*z,sqrt_up(2)*z**3]
    x1=[l*rho*u[0],l*u[1]]
    x2=[l*rho**2*u[0],2*l*rho*u[1],l*u[2]]
    x3=[l*rho**3*u[0],3*l*rho**2*u[1],3*l*rho*u[2],l*u[3]]
    factors=[12,sqrt_up(12),1,1]
    ex3=[a+3*b/e+Q('1.16')*c/e**2 for a,b,c in zip(x3,times(x1,x2),times(x1,times(x1,x1)))]
    gas=4*caps[7]/3*sum(x*y for x,y in zip(ex3,factors))
    # d^3 (12*(exp(2q1)-exp(2q2))^2)
    d=2*caps[9]*l*l
    curvature=24*(2*rho)**3*d*d*4
    beam=4*caps[7]*Q(45,64)*l*rho**3
    f3=gas+curvature+beam
    # h,h0>=4.46. Taylor through order 2 for h^2, divide by h+Taylor2(h).
    floor=Q('4.46')
    assert floor**2<4*(4+Q(999,1024))
    den=2*floor-caps[5]*rad-caps[6]*rad**2/2
    cube=(f3/6+caps[5]*caps[6]+caps[6]**2*rad/4)/den
    print('tube F third bound %.8g cubic remainder coefficient %.8g'%(f3,cube))

    # Global tail. H<=100 exp(2r), |h-Taylor2(h)|<=200 exp(2r).
    # Maxima of 1, r, r^2 after multiplying by exp(-r) are <=1.
    globalF=Q(2,3)*(caps[11]+LAM)**2+12*(2*caps[9])**2+4*caps[7]*(
        4*(1+2+caps[10]+sqrt_up(3)*G)+1+2)
    assert globalF<100**2 and caps[4]+caps[5]+caps[6]/2<100

    # Strip out one level into the observed cell.
    omega=320_000_000
    nodes,w=witness()
    support=Q('.055')
    sigma=Q('.0246')
    assert max(nodes)/320<support and all(x>=0 for x in nodes)
    assert sum(t*(x/320)**2 for x,t in zip(nodes,w))<sigma**2
    # Upper bounds for even moments of the mean offset when N>=10000.
    d=Q('.025')
    N=10000
    assert sigma**2<d**2
    assert 3*sigma**4+support**2*sigma**2/N<3*d**4
    assert 15*sigma**6+15*support**2*sigma**4/N+support**4*sigma**2/N**2<15*d**6
    # Husimi covariance trace and largest eigenvalue multiplied by N.
    trace=(2*(LAM**2+1/LAM**2)+12*(G**2+1/G**2))
    W2=trace*(gain**2+1)/(2*omega)
    spec=LAM**2*(gain**2+1)/(2*omega)
    assert gain*B*support<Q('.002')
    assert spec*4*10**6<1
    # 4r - 10^6*N*(r-.002)^2 <= -9000*N when r>=.1
    assert 4*rad-10**6*(rad-Q('.002'))**2<-9000
    # exp(-4500*N)<2^(-4500*N). N^(3/2) <= 2^(2N)
    assert 200*2**7*omega*1000<2**(4500-2)
    print('tube and weighted covariance bounds passed')
    print('bias sqrt(N) error in auxiliary state, |ell|, K range, bare, echoed')
    totals=[]
    echoes=[]
    variance=sigma**2
    fourth=sum(t*(x/320)**4 for x,t in zip(nodes,w))
    assert fourth<4*variance**2
    for beta,history,(ell,K) in zip(CASES,histories,adj):
        err=Q('.001')
        for dv,g,btotal,a,b,c,Haaa,Hxaa in history:
            D2=trace*(g*g+1)/(2*omega)+(g*btotal*d)**2
            # Sixth moments via Holder for both mixed terms.
            err+=omega*dv*sqrt_up(15)*(cube*sqrt_up(D2**3)+c*d*D2/2+
                   Haaa*d**3/6+Hxaa*d**2*sqrt_up(D2)/2)
        def comparison(change):
            lam=absup(K*Q(-omega,2)-change)
            return err+sqrt_up(variance*omega*ell**2/2+4*variance**2*lam**2)
        bare=comparison(0)
        echoed=comparison(51034)
        print(beta,'%.8g %.8g %.8g %.8g %.8g %.8g'%(err,ell,*K.ratio(),bare,echoed))
        lam=-K*Q(omega,2)
        assert err<8 and ell<Q('.00448')
        assert lam.a>50350*U and lam.b<51700*U
        totals.append(bare)
        echoes.append(echoed)
    assert max(totals)<Q('70.6') and max(echoes)<Q('9.6')
    width=max(Q(x.b-x.a,U) for x in phases())
    polar=Q(3,10**12)
    assert width*max(nodes)*10**6/2+5*Q(4,10**13)<polar
    print('N >= 10000. Upper failure amplitudes: 70.6/sqrt(N) + 3e-12, echo 9.6/sqrt(N) + 3e-12')
    # Lower bound for the uncorrected record.
    n=10**5
    lo=Q('.0006027')
    m4=Q('.00000081')
    assert lo<sum(t*(x/320)**2 for x,t in zip(nodes,w)) and fourth<m4
    lead=4*lo**2*50350**2*Q(n-1,n)
    quartic=(2*m4+6*variance**2)*((2*support)**4+
        24*support**2*4*variance*n+16*n*m4+48*variance**2*n**2)
    loss=51700**4*quartic/(24*n**3)+variance*omega*Q('.00448')**2/2
    print('N >= 100000. Quadratic N*bare failure lower bound %.9g'%(lead-loss))
    assert lead-loss>59**2
    assert (51-polar*10**10)>50 and Q('9.6')+polar*10**10<10
    print('100000 <= N <= 10^20. Bare failure > 2500/N. Echo failure < 100/N. Ratio > 25.')
    for count in [100_000,1_000_000,15_431_327]:
        def ppm(c):return -((-(c*sqrt_up(Q(1,count))+polar)**2*10**6)//1)
        print('N',count,'failure in ppm, bare above',2500*10**6//count,'below',ppm(Q('70.6')),'echo below',ppm(Q('9.6')))
