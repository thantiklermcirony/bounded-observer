"""Independent linearization of star_motion.py at a discrete equilibrium.
Surface proper time. Lowest eigenvalue by Sturm counts for a tridiagonal
matrix, without fitting a continuum solution.
"""
import numpy as np
from star_motion import equilibrium
import csv


def data(R,G,M,b):
    V=4*np.pi/3*np.diff(R**3,prepend=0.)
    A=4*np.pi*R**2
    n=b*(G+np.r_[1.,G[:-1]])/(2*V)
    a=b*(1+2*n)/2
    ar=np.r_[a[1:],0.]
    p=n*n
    pr=np.r_[p[1:],0.]
    theta=A*(p-pr)/(a+ar)
    face=(ar*p+a*pr)/(a+ar)
    F=G*theta-M/R**2-A*face/R
    return F,theta,-A*face,1/(1+2*np.sqrt(face))


def lowest(diag,prod):
    # Offdiagonals are not equal. If products are positive a diagonal similarity
    # gives a real symmetric tridiagonal with offdiagonals sqrt(prod).
    assert min(prod)>0
    a=np.sqrt(prod)
    extent=np.r_[a,0]+np.r_[0,a]
    lo,hi=min(diag-extent)-1,max(diag+extent)+1
    for _ in range(78):
        mid=(lo+hi)/2
        d=diag[0]-mid
        for i,u in enumerate(prod):
            if d<=0:break
            d=diag[i+1]-mid-u/d
        if d>0:lo=mid
        else:hi=mid
    if len(diag)<130:
        full=np.diag(diag)+np.diag(a,1)+np.diag(a,-1)
        assert abs(np.linalg.eigvalsh(full)[0]-(lo+hi)/2)<1.e-8
    return (lo+hi)/2


def test(J,nc):
    (R,U,G,M),b=equilibrium(J,nc)
    F,th,gM,N=data(R,G,M,b)
    assert max(abs(F)) < 5e-8, max(abs(F))
    # The gradient is tridiagonal. Three independent colors isolate columns.
    def column(v):
        x=v*1.e-23j
        y=data(R+x,G+x*th,M+x*gM,b)[0]
        return -N*N*y.imag/1.e-23
    i=np.arange(J)
    cols=np.array([column(i%3==color) for color in range(3)])
    diag=cols[i%3,i]
    upper=cols[(i[:-1]+1)%3,i[:-1]]
    lower=cols[(i[1:]-1)%3,i[1:]]
    trial=np.cos(i/7.)
    check=column(trial)
    alt=diag*trial
    alt[1:]+=lower*trial[:-1]
    alt[:-1]+=upper*trial[1:]
    np.testing.assert_allclose(alt,check,atol=5e-8,rtol=1e-8)
    return dict(nc=nc,J=J,R=R[-1],M=M[-1],omega2_surface=lowest(diag,upper*lower),
                static_force=max(abs(F)))


def main():
    rows=[]
    for nc in (.08,.2,.4):
        for J in (32,64,128,256,512,1024):
            q=test(J,nc)
            rows.append(q)
            print(nc,J,*(f"{q[k]:.10g}" for k in ("R","M","omega2_surface","static_force")),flush=True)
    with open("shell_modes.csv","w",newline="") as f:
        wr=csv.DictWriter(f,list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
    print("PASS  Positive symmetrizer and static force checks. No stability values used as input.")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    main()
