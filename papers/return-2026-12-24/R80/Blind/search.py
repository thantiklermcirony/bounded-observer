import numpy as np
from math import *
from scipy.optimize import minimize
def data(p,q):
    def objective(J):
        x,y,z,w=np.sqrt(J)
        return -.5*(x*sqrt(z*z+w*w)+w*sqrt(x*x+y*y))
    def con(J):
        x,y,z,w=np.sqrt(J)
        return [sum(J)-1,x*x-w*w-2*p,x*z+y*w-q*sqrt(2)]
    R=minimize(objective,[.40+p,.1,.15,.35-p],method='SLSQP',constraints={'type':'eq','fun':con},bounds=[(1.e-8,.99)]*4,options={'ftol':1e-12})
    x,y,z,w=np.sqrt(R.x)
    a,b=hypot(z,w),hypot(x,y)
    r,s=x/4/a,w/4/b
    # active coeff z: r+k x/(2z), y: s+k w/(2y), x:s+1/(16r)+lambda/2+k z/(2x)
    k=2*(s-r)/(x/z-w/y)
    nu=r+k*x/(2*z)
    lam=2*(nu-s-1/(16*r)-k*z/(2*x))
    return r,s,k,lam,x,y,z,w,-R.fun

def stationary(p,q):
    from scipy.optimize import root
    args=data(p,q)[:-1]
    def fun(a):
        r,s,k,t,x,y,z,w=a
        M=r+k*x/(2*z)
        return [
            16*r*r*(z*z+w*w)-x*x,16*s*s*(x*x+y*y)-w*w,
            x*x+y*y+z*z+w*w-1,x*x-w*w-2*p,x*z+y*w-q*sqrt(2),
            s+k*w/(2*y)-M,
            s+1/(16*r)+t/2+k*z/(2*x)-M,
            r+1/(16*s)-t/2+k*y/(2*w)-M]
    sol=root(fun,args,tol=1.e-12)
    assert max(abs(np.array(fun(sol.x))))<1e-8
    return sol.x

from check import *
def choose(p,q):
    return [int(round(n*10**15)) for n in stationary(float(p),float(q))[:4]]

def create(q,h):
    end=F('.1') if q>=F('.306') else F('.16')
    rows=[]
    def fit(a,b,n):
        assert n<33,(q,h,float(a),float(b))
        m=(a+b)/2
        x=choose(m,q)
        if covers(a,b,x,q,h):
            rows.append([str(b),x])
        else:
            fit(a,m,n+1)
            fit(m,b,n+1)
    fit(F(0),end,0)
    return dict(tail=choose(end,q),segments=rows)

if __name__=='__main__':
    all_rows=[]
    for q,h,_ in cases:
        all_rows.append(create(F(q),F(h)))
        print(q,len(all_rows[-1]['segments']))
    verify(all_rows)
    print(json.dumps(all_rows,indent=1))
