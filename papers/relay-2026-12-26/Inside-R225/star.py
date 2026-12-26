"""R225. Checks for contact-pair generation. NumPy, no input files."""
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def close(x,y):
    assert np.max(np.abs(x-y)) < 3e-10


def bracket(x,y):
    return x@y-y@x


def trial(m,extra):
    # Regular simplex in the time-one slice, with uneven covector units.
    n=m+extra
    q=np.eye(m)-np.ones((m,m))/m
    basis=np.linalg.qr(q[:,:-1],mode="reduced")[0]
    U=np.zeros((n,m))
    U[0,:]=1.
    U[1:m,:]=basis.T*np.sqrt(m/(m-1))
    G=np.diag([1.]+[-1.]*(m-1)+[0.]*extra)
    L=np.linspace(1.,2.,m)[:,None]*(U.T@G)
    a=L@U
    close(np.diag(a),np.zeros(m))
    assert min(a[i,j] for i in range(m) for j in range(m) if i!=j)>0
    h=np.r_[1.,a[0,1:]/a[1:,0]]
    close(h[:,None]*L,U.T@G)

    def A(v,w):
        return (np.outer(v,w)-np.outer(w,v))@G

    def generator(i,j):
        return (np.outer(U[:,i],L[j])/a[j,i]
                -np.outer(U[:,j],L[i])/a[i,j])

    e=U[:,0]
    f=U[:,1]/(U[:,1]@G@e)
    X=generator(0,1)
    close(X,A(e,f))
    close(X@e,e)
    close(X@f,-f)
    # Every matched pair after the first has ad=bc in this configuration.
    for j in range(2,m,2):
        g=U[:,j]
        v=U[:,j+1]
        Y=(g@G@v)*generator(j,j+1)
        b,d=e@G@g,e@G@v
        aa,c=f@G@g,f@G@v
        z=g-aa*e-b*f
        w=v-c*e-d*f
        close(aa*d-b*c,0.)
        first=bracket(X,Y)
        second=bracket(X,first)
        S=(first+second)/2
        Z=Y-second-(aa*d-b*c)*X
        r=aa*w-c*z
        close(S,A(e,r))
        close(Z,A(z,w))
        assert r@G@r < -1e-6
        rp=Z@r
        close(r@G@rp,0.)
        Sp=bracket(Z,S)
        close(Sp,A(e,rp))
        basis=np.column_stack((r,rp))
        assert np.linalg.matrix_rank(basis)==2
        for k,y in ((j,g),(j+1,v)):
            coeff=np.linalg.lstsq(basis,y-(f@G@y)*e-(e@G@y)*f,rcond=None)[0]
            recovered=(e@G@y)*X+coeff[0]*S+coeff[1]*Sp
            close(recovered/(e@G@y),generator(0,k))

    # Match a timelike point by two elements of the star group.
    rest=(e+f)/np.sqrt(2)
    target=np.zeros(n)
    target[1:m]=np.linspace(.13,1.,m-1)
    target[0]=np.sqrt(1+target@target)
    beta=e@G@target
    scale=np.sqrt(2)*beta
    M=(np.eye(n)+(1/scale-1)*np.outer(e,f@G)
       +(scale-1)*np.outer(f,e@G))
    z=-(target-beta*f-(f@G@target)*e)/beta
    T=A(e,z)
    close(T@T@T,np.zeros((n,n)))
    flow=(np.eye(n)+T+T@T/2)@M
    close(flow@rest,target)
    close(flow.T@G@flow,G)
    R=np.eye(n)-2*(np.outer(e,f@G)+np.outer(f,e@G))
    close(R@R,np.eye(n))
    close(-R@rest,rest)
    if extra:
        cov=G@rest
        cov[-1]=.7
        expected=cov.copy()
        expected[-1]*=-1
        close(-R.T@cov,expected)
        close(flow[:,-1],np.eye(n)[:,-1])
    print("n=%d, %d pairs, %d transverse. Star and transport verified."%
          (n,m//2,extra))


def missing():
    # Two transverse axes. The two boundaries meet at z=(1,1).
    g1=np.diag([1.,.25])
    g2=np.diag([.25,1.])
    z=np.ones(2)
    close(z@g1@z,z@g2@z)
    assert np.linalg.matrix_rank(np.stack((g1@z,g2@z)))==2
    for t in (-2.,1.,3.):
        x=abs(t)+.125
        for y in (z,-z,5*z):
            assert (t+x)*(t-x)<0
            assert all(t*t<x*x+y@g@y for g in (g1,g2))
    print("Two unused directions admit an intersection with a corner.")


if __name__=="__main__":
    for m in (2,4,6,8,12):
        for extra in (0,1):
            trial(m,extra)
    missing()
    print("All contact checks passed.")
