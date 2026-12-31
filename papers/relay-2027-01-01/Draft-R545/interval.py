"""Exact-input example solver. See Interval.md. No network or external data."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
from scipy.optimize import minimize
from paths import family, basis, real_gram, realise, sample
norm=np.linalg.norm

def component(a):
    span,_=basis(a[:,1:])
    x=np.linalg.lstsq(a[:,:-1],a[:,-1],rcond=1e-8)[0]
    center=a[:,1:]@x
    radius=norm(a[:,-1]-a[:,:-1]@x)
    return span,center,radius

def maximum(a,b,sign):
    E,u,r=component(a)
    F,v,s=component(b)
    n=len(a)
    m=E.shape[1]
    l=F.shape[1]
    # Concave support representation. Each slack variable lies in a ball.
    rows=np.r_[u-sign*v,r,s]
    mat=np.zeros((3,n+2,n+2))
    mat[0,:n,:n]=np.eye(n)
    mat[1,:n,:n]=E@E.T;mat[1,n,n]=1
    mat[2,:n,:n]=F@F.T;mat[2,n+1,n+1]=1
    cons={'type':'ineq','fun':lambda x:1-(mat@x)@x,'jac':lambda x:-2*(mat@x)}
    opts={'ftol':1.e-13,'maxiter':800}
    t=minimize(lambda x:-rows@x,np.zeros(n+2),jac=lambda x:-rows,method='SLSQP',
               constraints=cons,options=opts)
    h=t.x[:n]
    h=h/max(1,norm(h))
    w=np.r_[h,np.sqrt(max(0,1-h@h))]
    def residual(L,center,rad,z):
        d=w-np.r_[L@(L.T@h),0.]
        if norm(d)<2e-7:
            d=np.r_[np.zeros(n),1.]
        return np.r_[center,0.]+z*rad*d/norm(d)
    left=residual(E,u,r,1)
    right=residual(F,v,s,-sign)
    lower=norm(left-sign*right)
    # Independently minimize the sum of three lengths using epigraph variables.
    mat=np.zeros((3,n+1,m+l+3))
    base=np.zeros((3,n+1))
    base[0]=np.r_[u,r]
    base[2]=np.r_[v,s]
    mat[0,:n,:m]=-E
    mat[1,:n,:m]=E
    mat[1,:n,m:m+l]=-sign*F
    mat[2,:n,m:m+l]=-F
    def terms(x):return base+mat@x
    def cones(x):return x[-3:]-norm(terms(x),axis=1)
    def jac(x):
        z=terms(x)
        j=-np.einsum('ijk,ij->ik',mat,z/np.maximum(norm(z,axis=1,keepdims=True),1e-13))
        j[:,-3:]+=np.eye(3)
        return j
    objective=np.r_[np.zeros(m+l),1.,1.,1.]
    initial=np.r_[np.zeros(m+l),1.,0.,1.]
    if lower>=2-2e-8:
        xx=initial
    else:
        opt=minimize(lambda x:objective@x,initial,jac=lambda x:objective,method='SLSQP',
                     constraints={'type':'ineq','fun':cones,'jac':jac},options=opts)
        xx=opt.x
    # The raw coefficients are checked without using the optimizer's objective.
    c=np.linalg.lstsq(a[:,1:],E@xx[:m],rcond=1e-8)[0]
    d=np.linalg.lstsq(b[:,1:],F@xx[m:m+l],rcond=1e-8)[0]
    def cost(c,d):
        return norm(a[:,-1]-a[:,:-1]@c)+norm(b[:,-1]-b[:,:-1]@d)+norm(a[:,1:]@c-sign*b[:,1:]@d)
    if cost(c,d)>2:
        c=np.zeros_like(c);d=np.zeros_like(d)
    upper=cost(c,d)
    a1=np.column_stack((np.vstack((a,np.zeros(a.shape[1]))),left))
    b1=np.column_stack((np.vstack((b,np.zeros(b.shape[1]))),right))
    if upper-lower>2e-5 or lower-upper>1e-7:
        raise ArithmeticError('unresolved gap: %.8g to %.8g'%(lower,upper))
    return lower,upper,a1,b1,c,d

def interval(G):
    a,b=family(G)
    minus,plus=[maximum(a,b,j) for j in [-1,1]]
    lo=max(0,1-minus[1]**2/4)
    hi=min(1,plus[1]**2/4)
    return (lo,hi),(minus,plus)

def check(G):
    (lo,hi),(minus,plus)=interval(G)
    for aim,ret in [(lo,minus),(hi,plus)]:
        _,_,a,b,_,_=ret
        assert np.max(abs(G-real_gram(a[:,:-1],b[:,:-1])))<1e-7
        got=realise(a,b)[-1]
        assert abs(got-aim)<3e-5
    return lo,hi

if __name__=='__main__':
    for m in (1,3,6):
        for t in (0.,.1,.5,1.):
            a=np.sqrt(t)*np.eye(m+2)[:,1:];a[0]=np.sqrt(1-t)
            lo,hi=check(real_gram(a,a))
            assert lo<1e-6 and abs(hi-t*(1+m*(1-t))/(1+(m-1)*(1-t)))<1e-6
    print("12 quiet tables match the exact closed formula")
    e=np.eye(3)
    a=e[:,:3];b=e[:,[0,1,0]]
    lo,hi=check(real_gram(a,b))
    assert abs(lo-.5)+abs(hi-.5)<1.e-6
    print("One growing family, one closed, next probability fixed at 1/2")
    rng=np.random.default_rng(454522)
    for D in (2,3,4):
        for m in (1,2,3,4,5):
            a,b=sample(D,m+1,rng)
            G=real_gram(a[:,:-1],b[:,:-1])
            lo,hi=check(G)
            observed=norm(a[:,-1]-b[:,-1])**2/4
            assert lo-1e-6<=observed<=hi+1e-6
            print("D=%d M=%d interval [%.5f, %.5f] held-out %.5f"%(D,m,lo,hi,observed))
    print('28 tables, 56 endpoint devices, 15 held-out comparisons')
