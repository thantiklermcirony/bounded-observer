"""Exploratory numerical search. The rigorous bounds use floor.py."""
from patterns import survey,bins,w,np
from scipy.optimize import minimize
def design(s,z,k,count=8):
    r,b=bins(s,z,count)
    return ((np.sinc(r[:,None]*k[None,:]/np.pi)/np.sinc(r[:,None]*np.sqrt(w)/np.pi)).reshape(*b.shape,len(k))*b[:,:,None]).sum(axis=1)
def dual(s,z,y,cov,c,limit):
    L=np.linalg.cholesky(cov)
    x=np.linalg.solve(L,y)
    H=np.linalg.solve(L,np.column_stack([((s-100)/50)**i for i in range(4)]))
    Q=np.linalg.qr(H,mode='complete')[0][:,4:]
    P=Q.T@np.linalg.inv(L)
    r=P@y
    grid=np.arange(.1,limit+.01,.1)
    x0=r/np.linalg.norm(r)
    h=design(s,z,grid)
    T=P@h
    def fun(x):return x@r-c*np.linalg.norm(x)
    def jac(x):return r-c*x/np.linalg.norm(x)
    def solve(x0,T):
        scale=1/np.max(T.T@x0)
        F=np.minimum(100,np.maximum(.01,scale))
        M=T.T*F
        g=1/np.linalg.norm(r)
        s1=minimize(lambda x:-fun(x)*g,x0*scale/F,jac=lambda x:-jac(x)*g,
                     constraints=[dict(type='ineq',fun=lambda x:1-M@x,jac=lambda x:-M)],
                     method='SLSQP',options={'ftol':1e-12,'maxiter':500})
        return F*s1.x
    x=solve(x0,T)
    lam=P.T@x
    k=np.linspace(0,limit,int(limit*200)+1)
    bounds=lam@design(s,z,k)
    return fun(x)/max(bounds),np.linalg.norm(x),lam,k[bounds.argmax()],max(bounds)

if __name__=='__main__':
    for z,a,si,s,y,cov in survey.load():
        u,d,l,k,b=dual(s,z,y,cov,6,60)
        D=np.diff(np.eye(len(s)),4,axis=0)
        t=np.linalg.lstsq(D.T,l,rcond=None)[0]
        print(z,'candidate fourth difference weights')
        print(np.rint(10000*t).astype(int).tolist())
