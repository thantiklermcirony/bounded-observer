"""R584. Equal-bill counterexample and exact finite-bank checks."""
from fractions import Fraction as F
from math import sin, pi, sqrt, tan, acos, expm1
from itertools import product
import numpy as np

def root(g,lo,hi):
    assert g(lo)<=1e-12 and g(hi)>=-1e-12, (lo,hi,g(lo),g(hi))
    for _ in range(65):
        md=(lo+hi)/2
        if g(md)>=0:hi=md
        else:lo=md
    return .5*(lo+hi)

def near(x,y=0):
    e=np.max(np.abs(np.asarray(x)-y))
    assert e<2e-8,e

f=lambda y:sin(y/2)**2
y0=root(lambda y:1-y/tan(y/2),2,pi)
dag=lambda x:x.conj().T

class Family:
    def __init__(self,r,D,m):
        self.r,self.D,self.m=r,D,m
        self.A=m-1
        self.d=1+r
        self.weights=r**np.arange(D)
        self.weights/=sum(self.weights)
        self.K=sum(self.weights[:-1])
        self.x0=(sqrt(self.A/self.K)+sqrt(self.A/self.K+self.d))**2/4
        self.L0=self.x0*y0/f(y0)
    def best(self,L):
        # Optimize the two-level tilt analytically, then solve stationarity in y.
        assert L>=self.L0
        tilt=lambda y:.5-self.d*y/(8*L*f(y))
        def slope(y):
            a=tilt(y)
            return 2*L*self.K*a*(1-a)*sin(y)-self.A-self.d*self.K*a
        y=root(lambda y:-slope(y),y0,pi)
        a=tilt(y)
        p=4*self.K*a*(1-a)*f(y)
        c=y*(self.A+self.d*self.K*a)
        return y,a,p,c
    def pair(self,L,eps):
        y,a,p,C=self.best(L)
        lo=C/(self.A+self.d*self.K/2)
        hi=min(pi,C/self.A)
        tilt=lambda u:(C/u-self.A)/(self.d*self.K)
        gap=lambda u:p-4*self.K*tilt(u)*(1-tilt(u))*f(u)-eps/L
        yl=root(lambda u:-gap(u),lo,y)
        yr=root(gap,y,hi)
        result=[]
        for z in (yl,yr):
            t=tilt(z)
            assert 0<t<.5
            near(z*(self.A+self.d*self.K*t),C)
            near(4*self.K*t*(1-t)*f(z),p-eps/L)
            result.append((z,t))
        return result
    def generator(self,u,a):
        H=np.zeros((2*self.D,)*2)
        P=np.outer(np.sqrt([a,1-a]),np.sqrt([a,1-a]))
        for j in range(1,self.D):
            ii=[self.D+j-1,j]
            H[np.ix_(ii,ii)]=u*((self.m*j-1)*np.eye(2)+P)
        H[-1,-1]=(self.m*self.D-1)*u
        return H
    def inspect(self,L,eps):
        y,a,p,C=self.best(L)
        pairs=self.pair(L,eps)
        (u,al),(v,ar)=pairs
        gap=v-u
        n=int(u/(4*gap)+.5)
        assert n>0
        t0=2*pi/u
        tau=n*t0
        alpha=tau*gap
        P=np.outer(np.sqrt([ar,1-ar]),np.sqrt([ar,1-ar]))
        S=np.eye(2)+(np.exp(-1j*alpha)-1)*P
        q=abs(S[0,1])**2
        assert .25<q<1
        U=S[1,1]/S[0,0]*np.exp(1j*acos(1/(2*q)-1))
        R=S@np.diag([U,1])@S
        V=-S[0,1]*R[1,0]/(S[0,0]*R[0,0])
        near([abs(U),abs(V)],[1.,1.])
        near(abs(S@np.diag([V,1])@R),[[0,1],[1,0]])
        phase1=np.kron(np.diag([1,U]),np.eye(self.D))
        phase2=np.kron(np.diag([1,V]),np.eye(self.D))
        density=np.diag(self.weights)
        signals=[]
        for w,b in pairs:
            H=self.generator(w,b)
            D=self.D
            eig,Q=np.linalg.eigh(H)
            evolve=lambda x:(Q*np.exp(-1j*eig*x))@dag(Q)
            near(np.trace(density@(H[D:,D:]-H[:D,:D])),C)
            B=evolve(1)[:D,D:]
            state=density.copy()
            for j in range(1,D+1):
                state=B@state@dag(B)
                near(np.trace(state),((p-eps/L)/self.K)**j*sum(self.weights[:D-j]))
            A=evolve(tau)
            Vtot=A@phase2@A@phase1@A
            cooled=Vtot@np.kron(np.diag([1,0]),density)@dag(Vtot)
            updated=cooled[:D,:D]+cooled[D:,D:]
            final=Vtot@np.kron(np.diag([0,1]),updated)@dag(Vtot)
            prob=np.trace(final[:D,:D]).real
            near(prob,0 if w==u else 1)
            W=evolve(t0)
            out=W@np.kron(.5*np.ones((2,2)),density)@dag(W)
            signals.append(np.trace(out[D:,:D]).imag)
        c=abs(signals[1]-signals[0])
        if t0*gap*(self.m+1)<=pi/2:
            assert c+1e-11>=(self.A+self.d*self.K*ar)*t0*gap/pi
        return gap,c,6*tau

def lifetime(M,z):
    # Fixed payment 3, rebate 4, deficit drift z/M. Find E[N] exactly.
    p=F(3,4)-F(z,4*M)
    a=[F(0)]*3+[F(1)]
    b=[F(0)]*4
    for j in range(3,M+1):
        a.append((a[j]-(1-p)*a[j-3])/p)
        b.append((b[j]-(1-p)*b[j-3]-1)/p)
    s=(b[-1]-b[-2])/(a[-2]-a[-1])
    T=[x*s+y for x,y in zip(a,b)]
    assert T[M+1]==T[M]
    for k in range(3,M+1):
        assert T[k]==1+p*T[k+1]+(1-p)*T[k-3]
    return T[M]/M**2

def main():
    total=0
    for r,D,m in product([.3,.5,.81],[2,3,6],[2,4]):
        box=Family(r,D,m)
        for factor in (1.0001,1.3,2.,5.):
            for e in (1e-6,1e-8):
                box.inspect(factor*box.L0,e)
                total+=1
    print('Matched-price pairs, loading, all streaks and deterministic phase test',total)
    box=Family(.5,3,2)
    def value(l):
        y,a,p,c=box.best(l)
        return l*p-c
    e=root(lambda l:value(l)-1,box.L0,2*box.L0)
    y,a,p,c=box.best(e)
    print('r=1/2 D=3 m=2 h=1, lambda %.9f, p %.9f, C %.9f'%(e,p,c))
    print('regret      gap/sqrt     Y contrast/sqrt     exact duration       duration*sqrt')
    for eps in (1e-3,1e-4,1e-5,1e-6,1e-7,1e-8):
        gap,c,length=box.inspect(e,eps)
        print('%.0e     %11.7f     %12.7f      %15.6f       %.6f'%
              (eps,gap/sqrt(eps),c/sqrt(eps),length,length*sqrt(eps)))
    l=root(lambda x:box.best(x)[2]-.75,box.L0,2*box.L0)
    print('Service example rescaled by %.9f, original overhead %.9f'%(l/4,value(l)))
    print('Exact bank E[N]/M^2 in rounded form. c=3, b=4, p=3/4-z/(4M)')
    print('z       M=24      M=48      M=96      M=192     M=384      limit')
    for z in (0,1,2,4):
        row=[float(lifetime(M,z)) for M in (24,48,96,192,384)]
        lim=(1/z+3*expm1(-2*z/3)/(2*z*z) if z else 1/3)
        print('%d     '%z+' '.join('%.7f'%x for x in row+[lim]))
        assert abs(row[-1]-lim)<.005
    # Only claim a physical matched pair where both roots are in range.
    for M in (128,256,512,1024):
        loss=1/M
        gap,c,duration=box.inspect(l,loss*l/4)
        print('z=1 full test at M=%4d: duration/sqrt(M) %.7f'%(M,duration/sqrt(M)))

if __name__=='__main__':main()
