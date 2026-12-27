"""Offline R240 flux tests. Python 3.12, NumPy and SymPy only."""
from itertools import product
import numpy as np
import sympy as s


def null(x):
    assert s.simplify(x) == 0, x


def symbol():
    # Rank-one gradient perturbation dX_i -> dX_i - r_i k,
    # dtheta -> g(dt - dz) + V k, k=(om,-z,-m,0). Set b=kappa=1.
    ep, om, z, m, V, g, c, a, x, y = s.symbols("ep om z m V g c a x y")
    u = om**2-z**2
    k2 = u-m**2
    k = s.Matrix([om,-z,-m,0])
    th = s.Matrix([g,-g,0,0]) + ep*V*k
    F = s.Matrix([[0,0],[0,0],[1,0],[0,1]]) - ep*k*s.Matrix([[x,y]])
    eta = s.diag(1,-1,-1,-1)
    M = -F.T*eta*F
    d = s.expand(M.det())
    b1 = d.coeff(ep)/2
    b2 = (d.coeff(ep,2)-b1**2)/2
    J = (F.T*eta*th).diff(ep).subs(ep,0)
    T = (th.T*eta*th)[0].expand()
    # twice ep^2 coefficient. density at b=1 has rho'=1 and rho''=c^2.
    lag = -2*b2-c**2*b1**2+T.coeff(ep,2)+b1*T.coeff(ep)+a*J.dot(J)
    q = 1-a
    pred = ((u+a*g**2*(om-z)**2)*(x*x+y*y)-c*c*m*m*x*x
            +(u-q*m*m)*V*V+2*q*g*m*x*(om-z)*V)
    null(lag-pred)
    p,n=s.symbols("p n")
    H = p**2*(om-z)**2+n**2*(om+z)**2
    P = u+a*H
    B = u-q*m*m
    A = s.Matrix([[P-c*c*m*m,q*m*p*(om-z),q*m*n*(om+z)],
                  [q*m*p*(om-z),B,0],[q*m*n*(om+z),0,B]])
    D = (u-c*c*m*m)*B+(a*u-q*m*m)*H
    null(A.det()-B*D)
    null(D.subs({c:1,a:s.Rational(1,2)}) - (u-m*m)*(u+H/2-m*m/2))
    null(s.discriminant(P,om)-4*z*z*(1-4*a*a*p*p*n*n))
    T,Z,r=s.symbols("T Z r")
    b=1+ep*r-ep**2*r**2/2
    Q=T**2-Z**2+2*ep*V*T
    wave=b*Q/2+ep**2*(r*T-V)**2/4
    null(4*s.expand(wave).coeff(ep,2)-((V+r*T)**2-(T**2-Z**2)*r**2))
    print("Off-null timelike excess gives a negative light-cone direction")
    print("Rank-one variation, full oblique determinant, factorization, axial discriminant passed")


def physical():
    # Physical first-order state: 2 material velocities, 2 angle velocities,
    # 2 axial tilts, 1 area compression, 2 x (axial + transverse derivatives).
    total=0
    for G,ratio in product([0.,.1,.7,1.,1.8,1.999], [0.,.2,.5,.95,1.]):
        gp,gn=np.sqrt(G*ratio),np.sqrt(G*(1-ratio))
        # velocity B and strain C couplings in L=.5 u'Au+u'Bs-.5 s'Cs
        A=np.diag([1+G/2,1+G/2,1.,1.])
        B=np.zeros((4,9))
        B[0,0]=B[1,1]=(gp**2-gn**2)/2
        B[2,2],B[3,2]=-gp/2,-gn/2
        C=np.diag([1-G/2,1-G/2,1.,1.,.5,.5,1.,.5,.5])
        C[2,3]=C[3,2]=gp/2
        C[2,6]=C[6,2]=-gn/2
        M=np.zeros((13,13))
        M[:4,:4],M[4:,4:]=A,C
        R=np.linalg.inv(np.linalg.cholesky(M))
        for angle in np.linspace(0,np.pi,61):
            z,m=np.cos(angle),np.sin(angle)
            L=np.zeros((9,4))
            L[0,0]=L[1,1]=z
            L[2,0]=m
            L[3,2],L[4,2]=z,m
            L[6,3],L[7,3]=z,m
            F=np.zeros_like(M)
            F[:4,:4]=B@L+L.T@B.T
            F[:4,4:],F[4:,:4]=-L.T@C,-C@L
            v=np.linalg.eigvalsh(R@F@R.T)
            roots=[0.]*5+[-1.,1.,-np.sqrt(z*z+.5*m*m),np.sqrt(z*z+.5*m*m)]
            for h in (0.,.5):
                roots.extend(np.roots([1+G/2,-z*(gp*gp-gn*gn),-(1-G/2)*z*z-h*m*m]))
            np.testing.assert_allclose(v,sorted(roots),atol=1.e-9,rtol=0.)
            assert np.max(np.abs(v))<1+1.e-10
            total+=1
    print(total,"symmetric first-order spectra matched, including axis and repeated roots")


def gravity():
    U,V,H,R,P,Q,f,g,a,b,d,j=s.symbols("U V H R P Q f g a b d j")
    # R_u=U, R_v=V, H=R_uv, sigma_u=a, psi_u=f, psi_v=g
    Sv=U*V/(4*R**2)-H/R-f*g/2
    Hu=H*(2*a-U/R)
    fv=-(U*g+V*f)/(2*R)
    null(Hu-2*Sv*U-2*a*H-U*H/R+U**2*V/(2*R**2)+V*f*f+2*R*f*fv)
    # Metric in u,v,x,w with an arbitrary area and one transverse shape
    u,v,x,w=s.symbols("u v x w")
    basis=[u,v,x,w]
    r,h,t=[s.Function(name)(u,v) for name in ("r","h","t")]
    met=s.diag(0,0,-r*s.exp(2*t),-r*s.exp(-2*t))
    met[0,1]=met[1,0]=s.exp(2*h)/2
    inv=met.inv()
    I=range(4)
    G={}
    for i,k,l in product(I,repeat=3):
        G[i,k,l]=s.expand(sum(inv[i,n]*(met[k,n].diff(basis[l])+met[l,n].diff(basis[k])
                                  -met[k,l].diff(basis[n])) for n in I)/2)
    S=s.zeros(4)
    for i,k in product(I,repeat=2):
        S[i,k]=s.expand(sum(G[n,i,k].diff(basis[n])-G[n,i,n].diff(basis[k])+
            sum(G[n,n,l]*G[l,i,k]-G[n,k,l]*G[l,i,n] for l in I) for n in I))
    for i,k in product((0,1),repeat=2):
        y,z=basis[i],basis[k]
        want=-r.diff(y,z)/r+r.diff(y)*r.diff(z)/(2*r**2)-2*t.diff(y)*t.diff(z)
        want+=2*h.diff(y)*r.diff(y)/r if i==k else -2*h.diff(u,v)
        null(S[i,k]-want)
    for i,sign in ((2,1),(3,-1)):
        factor=2*s.exp(2*sign*t-2*h)
        shear=2*r*t.diff(u,v)+r.diff(u)*t.diff(v)+r.diff(v)*t.diff(u)
        null(S[i,i]-factor*(r.diff(u,v)+sign*shear))
    assert all(S[i,k]==0 for i,k in product(I,repeat=2) if i!=k and max(i,k)>=2)
    print("All 16 Ricci components with arbitrary transverse shape and null constraint propagation passed")


def rectangle(n,N,C):
    # U=(R-N, sigma minus constant, sqrt(N)*psi). Unit null square.
    step=1/n
    Y=np.zeros((n+1,n+1,3))
    def rhs(y):
        r,d=y
        return np.array([d,d*d/(2*(N+r))-1-(1+r/N)*.25])
    z=np.array([0.,2.])
    for i in range(1,n+1):
        a=rhs(z)
        b=rhs(z+step*a/2)
        c=rhs(z+step*b/2)
        d=rhs(z+step*c)
        z=z+step*(a+2*b+2*c+d)/6
        Y[0,i]=Y[i,0]=[z[0],0.,.5*i*step]
    def mixed(y,u,v):
        r=N+y[:,0]
        E=C*N*np.exp(2*y[:,1])/r
        ds=u[:,0]*v[:,0]/(4*r*r)-E/r-u[:,2]*v[:,2]/(2*N)
        dp=-(u[:,0]*v[:,2]+v[:,0]*u[:,2])/(2*r)
        return np.column_stack([E,ds,dp])
    for j in range(2*n-1):
        a=np.arange(max(j-n+1,0),min(j+1,n))
        b=j-a
        y=Y[a,b]
        u=(Y[a+1,b]-y)/step
        v=(Y[a,b+1]-y)/step
        h=(u+v)*step/2
        p=step*mixed(y,u,v)/2
        E=mixed(y+h,u+p,v+p)
        Y[a+1,b+1]=y+h*2+step**2*E
    r,s,d=Y.transpose(2,0,1)
    cap=4*C*N*np.exp(2*s)/(N+r)
    area=r[-1,-1]-r[0,-1]-r[-1,0]
    ru=(r[2:]-r[:-2])/(2*step)
    su=(s[2:]-s[:-2])/(2*step)
    du=(d[2:]-d[:-2])/(2*step)
    rr=N+r[1:-1]
    constraint=(r[2:]+r[:-2]-2*r[1:-1])/step**2-2*ru*su-ru*ru/(2*rr)+1+rr*du*du/N
    assert du.min()>0 and ru.min()>0 and np.max(np.abs(Y-Y.transpose(1,0,2)))<1.e-11
    # Along the symmetry geodesic d(tau)=2 sqrt(CN/kappa) exp(s) du with kappa=1.
    duration=2*np.sqrt(C*N)*np.trapezoid(np.exp(np.diag(s)),dx=step)
    chi=1/cap.min()
    assert duration**2>=N/chi
    assert duration<=2*np.sqrt(C*N)*np.exp(np.max(s))+1e-10
    return area,cap.min(),np.max(abs(constraint)),duration**2/N


if __name__=="__main__":
    symbol()
    physical()
    gravity()
    print("Unit square, unit signed lengths, lower bound 0.25")
    print("N    grid   area excess    min 4 R_uv   constraint max    tau^2/N")
    for N in (16,64,256,1024,4096):
        for n in ((64,128,256) if N==16 else (128,)):
            area,capacity,defect,timeprice=rectangle(n,N,.25+2/N)
            assert capacity>1 and area>.25 and defect<1.e-4
            print(f"{N:4d}  {n:4d}   {area:.8f}     {capacity:.7f}     {defect:.2e}          {timeprice:.7f}")
    assert area<.251
