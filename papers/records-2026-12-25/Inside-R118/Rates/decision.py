"""Sharp two-copy decision error with an unrestricted clock on an interval.
Newton proposes a clock. Separate integer inequalities certify both endpoints.
"""
from math import isqrt,pi,cos,sin
from fractions import Fraction as F
import numpy as np
def proposal(M):
    A=(np.eye(M+1,k=1)+np.eye(M+1,k=-1))/2
    x=4*np.log(np.sin(pi*(np.arange(M+1)+1.35)/(M+2.7)))
    def fields(l):
        r=np.exp(l-np.max(l));u=A@r
        y=np.sqrt(r/u)
        g=(1/y+A@y)/2
        J=(A-np.diag(1/y**2))@(y[:,None]*(np.eye(len(y))-A*r[None,:]/u[:,None]))/4
        return g[:-1]-g[-1],J[:-1,:-1]-J[-1,:-1],r
    for _ in range(50):
        d,J,r=fields(x)
        if max(abs(d))<2e-15:break
        step=np.r_[np.linalg.solve(J,d),0.]
        for j in range(22):
            z=x-step*2.**(-j)
            z=(z+z[::-1])/2
            if max(abs(fields(z)[0]))<max(abs(d)):
                x=z;break
        else:break
    return [round(10**26*float(t)) for t in fields(x)[2]]

def cert(a):
    # Input a is an unnormalized vector of positive integers. No floating decisions.
    scale=10**24
    assert len(a)>1 and all(type(x) is int and x>0 for x in a)
    b=[0]+a+[0]
    y=[isqrt((2*x*scale**2)//(b[j]+b[j+2])) for j,x in enumerate(a)]
    assert min(y)>0
    yl=[F(0)]+[F(x,scale) for x in y]+[F(0)]
    yh=[F(0)]+[F(x+1,scale) for x in y]+[F(0)]
    lower=[(2/yh[i+1]+yl[i]+yl[i+2])/4 for i in range(len(a))]
    upper=[(2/yl[i+1]+yh[i]+yh[i+2])/4 for i in range(len(a))]
    L=(1-max(upper))/2
    U=(1-sum(x*y for x,y in zip(a,lower))/sum(a))/2
    assert 0<L<=U and U-L<F(1,10**13)
    return L,U

def mean_error(a):
    r=np.array(a,float)/sum(a)
    w=np.convolve(r,[.25,.5,.25])
    z=np.convolve(r,[.25,-.5,.25])
    theta=np.arcsin(np.clip(z/w,-1,1))/2
    return w@(np.sin(theta)**2),1-(w@np.cos(theta))**2

def main():
    print('W    decision floor      joint target upper     one-copy decision floor')
    for M in (1,2,3,4,6,8,12,16,24,32,48,64,96,128):
        a=proposal(M)
        if M==8:a=[4175536299983626420879360, 20044306797640934026641408, 50247662365394307895001088, 84378891867737019851472896, 100000000000000004764729344, 84378891867737019851472896, 50247662365394307895001088, 20044306797640934026641408, 4175536299983626420879360]
        l,u=cert(a)
        val,j=mean_error(a)
        assert abs(float(l)-val)<1e-13 and val<=j+1e-14
        if M==2:assert abs(val-(2-np.sqrt(2))/8)<1e-14
        print('%3d     %.11f          %.11f         %.11f'%(M,val,j,sin(pi/(2*(M+2)))**2))
        if M==8:
            print('  W=8 integer weights',a)
            print('  certified W=8 interval in units of 1e-15',int(l*10**15),int(u*10**15)+1)
    print('14 finite optima bracketed by rational bounds less than 1e-13 apart.')
if __name__=='__main__':main()
