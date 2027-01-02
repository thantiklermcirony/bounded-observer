"""R598. Exact optical coefficients, finite grid enumeration and causal radius."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import sys
import re
base=Path(__file__).resolve().parent
prior=base.parent/'Draft-R595'
if not prior.is_dir():
    prior=base.parent.parent/'outputs'/'Draft-R595'
sys.path.insert(0,str(prior))
from spectrum import witness, HIGH
from fluid import I,U,T,rhs,start,CASES,CUT,AVG

P=(300,500,700,900,1100)
M=(0,150,1250,1400)
PI=Q('3.142')
pi=Q('3.141')

def remainder(poly):
    # z^250=-1 and 1-y+y^2-y^3+y^4=0, y=z^50.
    a=[0]*250
    for i,v in poly.items():
        a[i%250]+=v*(-1)**((i//250)%2)
    for r in range(50):
        for j in range(4):
            a[r+50*j]-=a[r+200]*(-1)**j
    return a[:200]

def kills(plus,minus=()):
    assert len(set(plus+minus))==len(plus)+len(minus)
    return not any(remainder(dict.fromkeys(plus,1)|dict.fromkeys(minus,-1)))

def optical():
    h,s=Q(9,8),Q(3,4)
    q=Q(25,432)
    c=Q(625,124416)
    biases=[-1,Q(-1,2),Q(-1,3),0,Q(1,2),1]
    def rate(x,beta):
        a=Q(1,16)+x
        rho=Q(999,1024)+a*Q(25,64)
        p=2*a*Q(5,8)
        axial=((8+Q(45,64)+rho)/3-(h*h-s*s))/(2*h)
        assert axial==h+q*x
        return s*(2*(2*h+axial)*axial-16-(5+Q(45,64)+(rho-p)/2)/3)+Q(2,3)*beta
    a=HIGH/320
    for i in range(-15,16):
        x=a*i/15
        for beta in biases:
            assert rate(x,beta)-rate(0,beta)==Q(255,512)*x+c*x*x
    assert 1-(PI/500)**2/2>Q('.999')
    assert (Q('3.23')-1)**2<5
    assert c*a*a*Q('3.23')*Q('.999')/2>Q('.000024')
    print('186 rational launch checks. Optical coefficients 255/512 and 625/124416')
    print('Five sites, maximal offset and half plateau: scaled tidal-rate amplitude > 0.000024')

def layouts():
    assert kills((0,100,200),(50,150))
    assert not kills((0,50,100,150,200))
    for plus,minus in [((0,100,200,300,400),(25,125,275,375)), (P,M)]:
        assert len(plus)-len(minus)==1
        assert kills(plus) and kills(minus)
    ans=[]
    choices=0
    # Nine sorted pitch-50 positions with successive gaps >=3 units.
    # Shift the first to zero, subtract 2*j from each to leave gaps >=1.
    for compressed in combinations(range(1,28-16+1),8):
        x=(0,)+tuple(50*(v+2*j) for j,v in enumerate(compressed,1))
        for plus in combinations(x,5):
            minus=tuple(u for u in x if u not in plus)
            choices+=1
            if kills(plus) and kills(minus):ans.append((plus,minus))
    assert len(ans)==4 and (P,M) in ans
    assert all(sorted(u+v)==sorted(P+M) for u,v in ans)
    print('Pitch 50, span <= 1400, minimum gap 150:',choices,'layouts, one support and four sign assignments')
    print('Positive',P,'negative',M)
    signed=dict.fromkeys(P,1)|dict.fromkeys(M,-1)
    for k in range(1,151):
        # Diagonal pair interactions with endpoint separation k.
        pairs={j:s*signed[j+k] for j,s in signed.items() if j+k in signed}
        if k<150:
            assert not pairs
        else:
            assert pairs=={0:1,150:-1,1100:-1,1250:1}
            assert remainder(pairs)==remainder({100:-1,150:-1})
            assert any(remainder(pairs))
    assert sum(s*(-1)**(j//50) for j,s in signed.items())==5
    print('Two-point window first sees the code at separation 150. Signed response at l=10 is 5')

def horizon():
    text=(prior/'fluid.txt').read_text(encoding='utf8')
    vals=[re.findall(r'\[(\d+),(\d+)\]',line) for line in text.splitlines() if line.startswith('Fluid ')]
    assert len(vals)==6 and all(len(v)==3 for v in vals)
    r=max(Q(int(v[1][1]),U) for v in vals)
    t=max(Q(int(v[0][1]),U) for v in vals)
    assert r<Q('0.33754') and t<Q('.404')
    assert 2*r<108*2*pi/1000
    assert 2*r>107*2*PI/1000
    print('Six background recording endpoints: t < 0.404 and axial light radius < 0.33754')
    print('With one step of initial width, separation 109 suffices. Chosen spacing >= 150')

def band():
    # Uniform l in [2,2.001], standard lever-arm bound and geometric sum.
    delta=2*PI/10**6
    assert 2-(PI/10)**2-200*delta>Q('1.90')
    x=3*pi/10
    assert 2-x*x+x**4/12+150*delta<Q('1.18')
    eps=Q('.0127')
    assert (1000/Q('1.90')+Q('1.18')*1250)*delta<eps
    nodes,p=witness()
    nu=sum(w*(x/320)**2 for w,x in zip(p,nodes))
    var=sum(w*(x/320)**4 for w,x in zip(p,nodes))-nu**2
    assert nu<Q('.000625') and 0<var<Q('.000002')
    def root(x):return Q(I(x).sqrt().b,U)
    for n,e,lim in [(10**6,0,25),(2*10**6,eps,22)]:
        D=Q(504,n)+12*e**2
        B=Q(51041,n)+Q('.944')*e**2
        bound=(root(Q('.00125')*D+Q('.000002')*B**2)+Q('4.2')*root(Q(1,n))+Q('3e-12'))**2
        assert bound<Q(lim,10**6)
        print('N',n,'amplitude bound',e,'quadratic spatial comparison <',lim,'per million')

def evolution(y,beta,A):
    f=rhs(y,beta,mean=A+AVG,cut=CUT)
    # R595 rhs with variable mean would implicitly change m. Fix m=999/1024.
    for i in range(3):f[i]=f[i]+y[8]*A*Q(25,384)
    return f

def optical_E(y,beta):
    a,b,c,l,m,_,n1,n2,d=y[:9]
    r=(n1*n1-n2*n2)*Q(1,2)
    diff=0
    for i in (0,1):
        v,w,p,h=y[11+4*i:15+4*i]
        diff=diff+d*h*(v*v*l-w*w*m)*(2+(2 if i==0 else -2)*beta)
    return -c*(a-b)*Q(1,2)-r+diff*Q(1,12)

def optical_series(y,beta,A,n):
    state=[T([v]) for v in y]
    for k in range(n):
        f=evolution(state,beta,A)
        state=[T(x.v+[u.v[k]*Q(1,k+1)]) for x,u in zip(state,f)]
    return optical_E(state,beta).v

def block(A,beta,dt=Q(1,128),n=4):
    y=list(map(I,start()+[0]))
    y[2]=y[2]+A*Q(25,432)
    box=[z+I(-10*U,10*U)*dt for z in y]
    reach=[z+w*I(0,I(dt).b) for z,w in zip(y,evolution(box,beta,A))]
    assert all(r.within(b) for r,b in zip(reach,box))
    assert box[0].a>box[1].b>0 and box[8].a>U*CUT
    assert min(z.a for z in box[2:6]+box[8:10]+[box[14],box[18]])>0
    q=optical_series(y,beta,A,n-1)
    r=optical_series(box,beta,A,n)
    at0=A.mid()
    expected=Q(-4017,512)+Q(2,3)*beta+Q(255,512)*at0+Q(625,124416)*at0**2
    assert q[1].a<=U*expected<=q[1].b
    return sum(v*dt**k for k,v in enumerate(q[1:]+[r[-1]]))

def coordinates(beta,x):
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
    t=1/128
    sol=solve_ivp(lambda t,y:calc(y)[0],(0,t),start,method='DOP853',atol=1e-14,rtol=1e-12)
    assert sol.success
    E=[calc(y,True)[1] for y in sol.y.T]
    return (E[-1]-E[0])/t

def finite():
    N=16
    endpoints=[(2*j-N)*HIGH/(320*N) for j in range(N+1)]
    signals=[]
    def bounds(values):
        return min(x.a for x in values),max(x.b for x in values)
    print('Optical difference quotients at t=1/128. Bounds per 1000000, rounded outward')
    for beta in CASES:
        f=[block(I(I(x).a,I(y).b),beta) for x,y in zip(endpoints,endpoints[1:])]
        for j in (0,7,8,15):
            for x in endpoints[j:j+2]:
                q=coordinates(beta,x)
                assert f[j].a/U<q<f[j].b/U
        g=[(5*x+4*y)*Q(1,9) for x,y in zip(f,reversed(f))]
        row=bounds(f)+bounds(g)
        L=U//10**6
        rounded=tuple((v//L if j%2==0 else -((-v)//L)) for j,v in enumerate(row))
        signals.append(rounded)
        print(beta,'one',rounded[:2],'nine',rounded[2:])
    print('Coordinate diagnostic: 48 endpoint comparisons passed')
    for i,noise in [(0,80),(2,160)]:
        gap=min(b[i]-a[i+1] for a,b in zip(signals,signals[1:]))
        assert gap>4*128*noise
        print('Minimum gap in millionths',gap,'allowed absolute tidal error in millionths',noise)
    # Causal plateau center through its own homogeneous cutoff.
    m=Q(999,1024)
    assert Q('1.634')**2>1/CUT and Q('2.23')**2<4+m
    assert 2*(Q('1.634')-1)/Q('2.23')<Q('.57')<92*2*pi/1000
    positions=(0,200,400,600,800,1000,1250,1500,1750)
    assert kills(positions[:5]) and kills(positions[5:])
    assert all(v-u>2*92 for u,v in zip(positions,positions[1:]))
    print('Homogeneous core: cutoff time below 0.57, covered by 92 grid steps per side')

if __name__=='__main__':
    optical()
    layouts()
    horizon()
    band()
    finite()
