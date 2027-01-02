"""R584. Local controls for the finite maintenance model. No network or hardware."""
from math import tan
from math import log, pi, sin, sqrt, expm1, log1p
from fractions import Fraction
from itertools import product
import numpy as np

def bisect(g,a,b):
    assert g(a)<=1.e-12 and g(b)>=-1.e-12,(a,b,g(a),g(b))
    for _ in range(65):
        c=(a+b)/2
        if g(c)>0:b=c
        else:a=c
    return (a+b)/2

def f(y):return sin(y/2)**2
y0=bisect(lambda y:1-y/tan(y/2),1,pi)
class Model:
    def __init__(self,r,D,m):
        self.r,self.D,self.m=r,D,m
        self.K=K=(1-r**(D-1))/(1-r**D)
        self.d=d=1+r
        self.A=A=m-1
        self.k=d*d/16
        self.l=A/K+d/2
        self.x0=(sqrt(A/K)+sqrt(A/K+d))**2/4
        self.start=y0*self.x0/f(y0)
    def table(self,y,a):
        return 4*self.K*a*(1-a)*f(y), y*(self.A+self.d*self.K*a)
    def best(self,v):
        # At the threshold return the active maximizer.
        if v<self.start:return (0.,)*5
        def x(y):return v*f(y)/y
        def eq(y):
            z=x(y)
            return (self.l*z-2*self.k)/(z*z-self.k)-y/tan(y/2)
        hi=pi if x(pi)>=self.x0 else bisect(lambda y:self.x0-x(y),y0,pi)
        y=bisect(eq,y0,hi)
        a=(1-self.d/(4*x(y)))/2
        p,c=self.table(y,a)
        return (v*p-c,p,c,y,a)
    def efficient(self,h):
        v=bisect(lambda v:self.best(v)[0]-h,0,2*(self.table(pi,.5)[1]+h)/self.K)
        return (v,*self.best(v)[1:])
    def matrix(self,y,a):
        D,m=self.D,self.m
        H=np.zeros((2*D,2*D))
        for j in range(1,D):
            s=[D+j-1,j]
            v=np.sqrt([a,1-a])
            H[np.ix_(s,s)]=y*((m*j-1)*np.eye(2)+np.outer(v,v))
        H[-1,-1]=(m*D-1)*y
        return H

def rank_count():
    # All ordered compositions of d<=10 into Jordan chains of length <=D.
    total=0
    for D in range(2,7):
        r=Fraction(2,3)
        K=(1-r**(D-1))/(1-r**D)
        for n in range(1,11):
            for mask in range(1<<(n-1)):
                ix=[0]+[j for j in range(1,n) if mask>>(j-1)&1]+[n]
                lens=[j-i for i,j in zip(ix,ix[1:])]
                if max(lens)>D:continue
                u=[sum((i+1)*r**(l-1-j) for i,l in enumerate(lens) if l>j)
                   for j in range(D)]
                assert all(r*b<=a for a,b in zip(u,u[1:]))
                assert (1-u[0]/sum(u)==K)==(min(lens)==D)
                for j in range(D):
                    assert sum(u[j:])/sum(u)<=(1-r**(D-j))/(1-r**D)
                total+=1
    print('Exact layer bounds on ordered chain lists',total)

def matrices():
    rng=np.random.default_rng(58431)
    count=0
    def dagger(X):return X.conj().T
    for r,D,m in product((.4,.5,.84),(2,3,5),(2,4)):
        M=Model(r,D,m)
        for scale in (.9,1,1.001,1.5,3,11):
            v=M.start*scale
            G,p,c,y,a=M.best(v)
            agrid=np.linspace(0,.5,321)
            yg=np.linspace(0,pi,721)[:,None]
            test=v*(4*M.K*np.sin(yg/2)**2*agrid*(1-agrid))-yg*(M.A+M.d*M.K*agrid)
            assert G>=np.max(test)-1.e-10 and G-np.max(test)<.001
            # Hide the basis. Include a separate clock with population collisions.
            k=3
            n=k*D
            s=np.kron(r**np.arange(D),np.array([1,r,r**D]))
            s=s/s.sum()
            H=np.kron(M.matrix(y,a),np.eye(k))+np.kron(np.eye(2*D),np.diag([1.,-6.,9.]))
            V=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
            E=np.kron(np.eye(2),V)
            s=V@np.diag(s)@dagger(V)
            H=E@H@dagger(E)
            l,F=np.linalg.eigh(H)
            B=((F*np.exp(-1j*l))@dagger(F))[:n,n:]
            assert abs(np.trace(s@(H[n:,n:]-H[:n,:n]))-c)<1e-10
            for j in range(1,D+1):
                s=B@s@dagger(B)
                assert abs(np.trace(s)-(p/M.K)**j*(1-r**(D-j))/(1-r**D))<1e-10
            count+=1
    print('Analytic support vs 721 x 321 grid, dense generators and streaks',count)

def exponents(M,h,b):
    # Numerical illustration only. Scan the exposed curve in inverse price.
    grid=[M.best(M.start*2400/i) for i in range(1,2401)]
    def root(p,c):
        if b*p<=c+h:return 0.
        z=lambda th:th*(h+c)+log1p(p*expm1(-th*b))
        return bisect(z,0,-log(1-M.K)/h)
    rows=[(root(p,c),p,c,y,a) for _,p,c,y,a in grid]
    top=max(rows)
    assert top[1]>M.efficient(h)[1] and top[1]<M.K
    return top

def lamp():
    M=Model(.5,3,2)
    print('r=1/2, D=3, m=2. K=%.9f, onset=%.9f, y0=%.9f'%(M.K,M.start,y0))
    print('overhead   price per hit       p           loading     width*T    tilt')
    for h in (.01,1,10,100,10000):
        v,p,c,y,a=M.efficient(h)
        assert abs((c+h)/p-v)<1e-8
        print('%8g  %14.8f   %.8f  %.8f  %.8f  %.8f'%(h,v,p,c,y,a))
    print('Full transfer ceiling p=%.8f loading=%.8f'%M.table(pi,.5))
    h=1
    b,p,c,y,a=M.efficient(h)
    print('Rebate   best sampled exponent    p       loading   (2400 fixed designs)')
    for rebate in (1.01*b,1.25*b,2*b,10*b):
        theta,p1,c1,_,_=exponents(M,h,rebate)
        print('%10.6f   %.8f   %.8f   %.8f'%(rebate,theta,p1,c1))
    print('Finite regret control at overhead one')
    for er in (.01,.001,.0001,.00001):
        xi=sqrt(er)
        rem=max(M.best(b+k*xi)[0]-h-k*xi*p for k in (-1,1))
        delta=(er+rem)/xi
        print('regret<=%.0e   trace error<=%.7f   two-step error<=%.7f'%
              (er,delta,3*M.K*er+4*delta))

def finite_bank():
    # Select p_e=3/4 so that the optimum cost is exactly 3 after changing units.
    M=Model(.5,3,2)
    v=bisect(lambda v:M.best(v)[1]-.75,M.start,M.start*2)
    h,p,c,*_=M.best(v)
    assert h>0 and abs(M.efficient(h)[1]-.75)<2e-12
    print('Bank units = %.8f, overhead %.8f original units, c=3, p=3/4'%(v/4,h))
    def lifetime(cap,b):
        # Exact hitting-time equations from full charge. Stop at j<3.
        if b==2:
            t=[Fraction(0)]*3
            for _ in range(3,cap+1):
                t.append(1+(3*t[-1]+t[-3])/4)
        else:
            # t[j]=A[j]*unknown+C[j]. b=6 uses the reachable multiples of 3.
            l=3 if b==4 else 1
            n=cap if b==4 else cap//3
            A=[Fraction(0)]*l+[Fraction(1)]
            C=[Fraction(0)]*l+[Fraction(0)]
            for i in range(l,n+1):
                A.append((4*A[i]-A[i-l])/3)
                C.append((4*C[i]-C[i-l]-4)/3)
            unknown=(C[-1]-C[-2])/(A[-2]-A[-1])
            t=[a*unknown+c for a,c in zip(A,C)]
            assert t[-2]==t[-1]
            for i in range(l,n+1):
                assert t[i]==1+(3*t[i+1]+t[i-l])/4
        return t[-1]
    print('M, lifetime/M at b=2, lifetime/M^2 at b=4, log(lifetime)/M at b=6')
    for i in (12,48,192,768):
        x,y,z=[lifetime(i,b) for b in (2,4,6)]
        print(i,'%.7f  %.7f  %.7f'%(x/i,y/i**2,log(z)/i))
    assert abs(x/i-2/3)<.003 and abs(y/i**2-1/3)<.004
    assert abs(log(z)/i-log(3)/3)<.005
    print('Limits for this particular ladder %.7f  %.7f  %.7f'%(2/3,1/3,log(3)/3))

def adaptive():
    # Same credit units as finite_bank. At full reserve, deliberately use a
    # less reliable action with p=1/2 and the same charge. Else use p=3/4.
    M=Model(.5,3,2)
    v=bisect(lambda v:M.best(v)[1]-.75,M.start,M.start*2)
    h,_,_,y,a=M.best(v)
    weak=(1-sqrt(1-.5/(M.K*f(y))))/2
    assert 0<weak<a
    prob,base=M.table(y,weak)
    extra=3*v/4-h-base  # add extra times total count to H*T
    assert extra>0 and abs(prob-.5)<1e-12
    def reward(n,visits=False):
        A=[Fraction(0)]*3+[Fraction(1)]
        C=[Fraction(0)]*4
        for j in range(3,n+1):
            prob=Fraction(1,2) if j==n else Fraction(3,4)
            pay=int(not visits or j==n)
            A.append((A[j]-(1-prob)*A[j-3])/prob)
            C.append((C[j]-(1-prob)*C[j-3]-pay)/prob)
        t=(C[-1]-C[-2])/(A[-2]-A[-1])
        z=[a*t+c for a,c in zip(A,C)]
        assert z[n+1]==z[n]
        for j in range(3,n+1):
            prob=Fraction(1,2) if j==n else Fraction(3,4)
            assert z[j]==int(not visits or j==n)+prob*z[j+1]+(1-prob)*z[j-3]
        return z[n]
    print('Adaptive critical policy, M, rounds/M^2, weak fraction, M/rounds, mean s2')
    for cap in (12,48,192,768):
        rounds=reward(cap)
        visits=reward(cap,True)
        frac=visits/rounds
        assert 0<frac<=cap/rounds
        s2=Fraction(7,16)*(1-frac)+Fraction(7,36)*frac
        print(cap,'%.7f  %.7f  %.7f  %.7f'%(rounds/cap**2,frac,cap/rounds,s2))
    assert abs(s2-7/16)<.002 and abs(rounds/cap**2-1/3)<.01

def streak():
    # Mix level populations within highly degenerate sectors.
    # The random field obeys m-passivity by construction of count intervals.
    rng=np.random.default_rng(58437)
    count=0
    dag=lambda A:A.conj().T
    for D in (2,3,4,5):
        M=Model(.5,D,2)
        v,p,c,y,a=M.efficient(1.)
        G=v*p-c
        t=p/M.K
        for ii in range(64):
            n0=rng.integers(1,4,size=D)
            z=np.repeat(np.arange(D),n0)
            s=M.r**z
            s=s/s.sum()
            n=len(z)
            H=np.zeros((2*n,2*n),complex)
            for k in range(1,D+1):
                src=np.flatnonzero(z==k-1)+n
                rec=np.flatnonzero(z==k)
                ids=np.r_[src,rec]
                u=len(ids)
                R=np.linalg.qr(rng.normal(size=(u,u))+1j*rng.normal(size=(u,u)))[0]
                H[np.ix_(ids,ids)]=(R*(M.m*k-rng.uniform(size=u)))@dag(R)*y
            l,V=np.linalg.eigh(H)
            B=((V*np.exp(-1j*l))@dag(V))[:n,n:]
            assert np.linalg.norm(np.linalg.matrix_power(B,D))<1e-11
            assert np.linalg.norm(s[:,None]*B-M.r*B*s[None,:])<1e-11
            w,U=np.linalg.eigh(dag(B)@B)
            q=np.sum(s[:,None]*abs(U)**2,axis=0)
            support=w>1.e-12
            mass=np.sum(q[support])
            delta=np.sum(q[support]*abs(w[support]-t))
            cost=s@(np.diag(H)[n:]-np.diag(H)[:n]).real
            er=G-v*(w@q)+cost
            xi=1.2
            rem=max(M.best(v+k*xi)[0]-G-k*xi*p for k in (-1,1))
            assert er>=-1.e-10 and mass<=M.K+1.e-10
            assert M.K-mass<=M.K*er/G+1.e-10
            assert delta<=(er+rem)/xi+1.e-10
            P=np.eye(n)
            A=0
            total=0
            for j in range(1,D+1):
                A+=M.r**(1-j)
                total+=A
                P=B@P
                obs=np.sum(s*np.sum(abs(P)**2,axis=0))
                ideal=t**j*(1-M.r**(D-j))/(1-M.r**D)
                assert obs-ideal<=A*delta+1.e-10
                assert ideal-obs<=t**j*A*(M.K-mass)+total*delta+1.e-10
            count+=1
    print('Regret and streak inequalities on random degenerate models',count)

if __name__=='__main__':
    rank_count()
    matrices()
    lamp()
    finite_bank()
    adaptive()
    streak()
