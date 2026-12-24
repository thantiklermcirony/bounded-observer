import numpy as np
from scipy.optimize import minimize, root
def solve(D,fixed=None):
    n=2*D-1
    bridge=np.zeros((n,n))
    straight=np.zeros((n,n))
    for j in range(1,D):
        bridge[j,j+D-1]=.5
        straight[j-1,j]=.25
        if j<D-1: straight[j+D-1,j+D]=.25
    bridge=bridge+bridge.T
    straight=straight+straight.T
    def fun(y,ret=False):
        s=y[-1] if fixed is None else fixed
        z=y[:D//2]
        z=np.r_[z,np.zeros(D%2),-z[::-1]]
        H=s*bridge+(1-s)*straight+np.diag(np.r_[z,-z[:-1]])
        val,V=np.linalg.eigh(H)
        x=abs(V[:,-1])
        if ret:return s,z,x
        deriv=x[:D]**2-np.r_[x[D:]**2,0.]
        grad=(deriv-deriv[::-1])[:D//2]
        if fixed is None:grad=np.r_[grad,x@(bridge-straight)@x]
        return 2*val[-1],grad*2
    y=np.zeros(D//2+int(fixed is None))
    if fixed is None:y[-1]=.45
    opt=minimize(fun,y,jac=True,tol=1e-12,method="BFGS")
    opt2=root(lambda y:fun(y)[1],opt.x)
    return fun(opt2.x,True)

from flint import arb as R, ctx
ctx.prec=192

def certificate(D,fixed=None):
    s0,z0,x0=solve(D,fixed)
    s=R(str(float(s0)))
    z=[R(str(float(v))) for v in z0]
    y=[R(str(float(v))) for v in x0]
    assert 0<s<1 and min(y)>0
    assert all((u+v).contains(0) for u,v in zip(z,z[::-1]))
    # Coefficients stand for exact decimals, with the lower half defined by reflection.
    z=z[:D//2]+[R(0)]*(D%2)+[-u for u in z[:D//2][::-1]]
    row=[b*a for b,a in zip(z+[-u for u in z[:-1]],y)]
    def connect(i,j,w):
        row[i]+=w*y[j]
        row[j]+=w*y[i]
    for j in range(1,D):
        connect(j,j+D-1,s/2)
        connect(j-1,j,(1-s)/4)
        if j<D-1:
            connect(j+D-1,j+D,(1-s)/4)
    # Every positive y gives a certified upper bound. No eigenvalue estimates are trusted.
    upper=2*max((b/a).upper() for a,b in zip(y,row))
    # Feasible lower bound by normalizing reflected trial amplitudes at each site.
    A0=y[:D]
    B0=y[D:]+[R(0)]
    norm=sum(a*a for a in y)
    A1=B0[::-1]
    B1=A0[::-1]
    p=[(x*x+y*y+u*u+w*w)/(2*norm) for x,y,u,w in zip(A0,A1,B0,B1)]
    def unit(B,C):
        return [(u*(q/(u*u+w*w)).sqrt(), w*(q/(u*u+w*w)).sqrt()) for q,u,w in zip(p,B,C)]
    A=unit(A0,A1)
    B=unit(B0,B1)
    def dot(x,y):
        return x[0]*y[0]+x[1]*y[1]
    first=sum(dot(A[i+1],B[i]) for i in range(D-1))
    second=sum(dot(A[i+1],A[i])+dot(B[i+1],B[i]) for i in range(D-1))/2
    low=min(first,second) if fixed is None else s*first+(1-s)*second
    assert upper-low<R('1e-9') and upper-low>R('-1e-13'),(D,upper,low)
    # Match a two-Kraus-per-sign physical implementation with shifts 0 and -1.
    rho=np.sqrt(np.array(list(map(float,p))))
    K=np.zeros((2,2,D,2*D))
    for i,u in enumerate([A,B]):
        for j,vector in enumerate(u):
            for r in [0,1]:
                for shift,amp in enumerate(vector):
                    l=i+j-shift
                    if l in range(D):
                        K[r,shift,l,i*D+j]=(-1)**(r*i)*float(amp)/(np.sqrt(2)*rho[j])
                    else:
                        assert float(amp)==0
    def close(a,b):
        np.testing.assert_allclose(a,b,rtol=5e-12,atol=5e-12)
    E=np.einsum('rski,rskj->rij',K,K)
    close(E.sum(axis=0),np.eye(2*D))
    V=np.kron(np.eye(2),rho[:,None])
    close(V.T@(E[0]-E[1])@V,float(first)*np.array([[0.,1],[1,0]]))
    out=np.einsum('rsai,ij,rsbj->ab',K,V@V.T/2,K)
    close(np.diag(out,1).sum(),float(second))
    return float(s),float(first),float(second),float(low),float(upper)

if __name__=='__main__':
    print('D     first weight    balanced X      balanced q')
    for D in [2,3,4,5,6,7,8,10,12,16,20,32,50]:
        s,u,v,low,high=certificate(D)
        print('%2d    %.7f       %.8f      %.8f'%(D,s,low,low/np.sqrt(2+low*low)))
    print('Independent supports. D, first weight, first X, next X, weighted objective.')
    for D in [2,5,8]:
        for weight in [.02,.2,.5,.8,.95]:
            s,u,v,low,high=certificate(D,weight)
            print('%d    %.2f    %.8f    %.8f    %.8f'%(D,s,u,v,low))
    print('28 primal and dual enclosures passed with gap below 1e-9. All 28 shift instruments passed.')
