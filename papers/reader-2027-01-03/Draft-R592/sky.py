"""R592. Isotropic response, directional checks and travel-time controls."""
from decimal import Decimal as D, localcontext
from math import exp,log1p
import numpy as np
from orbit import tensor,g,contract,tr,project

def response(U,lam):
    G=contract(U,g)
    eig,F=np.linalg.eig(G@g)
    idx=np.argmax(np.real(np.sum(np.conjugate(F)*(g@F),axis=0)))
    u=np.real(F[:,idx])
    assert u@g@u>0
    u=u/np.sqrt(u@g@u)
    S=project(G)/4
    X=u@g@G@g@u/3
    Y=-2*(u@g@S@g@u)/3
    E=contract(U,np.outer(g@u,g@u))
    N=E-X*(g-np.outer(u,u))
    assert abs(tr(N))<1.e-12
    b=1+2*lam*X
    return b*S+4*lam*Y*N

def derivatives():
    # 20 independent algebraic changes including eigenvector motion.
    ds=[]
    for i in range(6):
        for j in range(i,6):
            if (i,j)==(2,3):continue
            R=np.zeros((6,6),int)
            R[i,j]=R[j,i]=1
            R[2,3]=R[3,2]=R[1,4]-R[0,5]
            ds.append(tensor(R))
    rng=np.random.default_rng(592)
    for _ in range(32):
        ds.append(sum(t*k for t,k in zip(ds[:20],rng.integers(-3,4,20))))
    count=0
    for X,Y,lam in [(4,-1,.125),(2,1,.25),(2,-2,-.0625),(3,1,0.)]:
        U=tensor(np.diag([-X]*3+[X+Y]*3))
        b=1+2*lam*X
        a=b+4*lam*Y
        W=np.diag([a,-b,-b,-b])
        assert a/b>0
        G=contract(U,g)
        assert G[0,0]==3*X and G[0,0]+G[1,1]==-2*Y
        assert np.allclose(response(U,lam),b*project(G)/4)
        p=1.e-5
        for R in ds:
            v=(response(U+p*R,lam)-response(U-p*R,lam))/(2*p)
            assert np.max(abs(v-project(contract(R,W))/4))<2.e-7
            count+=1
        print('X,Y,lambda',X,Y,lam,'beta',b,'alpha',a,'speed squared',a/b)
    print(count,'directional derivatives within 2e-7')

def timing():
    with localcontext() as ctx:
        ctx.prec=50
        travel=D(26)*D("3.0856775814913673e22")/D(299792458)
        for intrinsic in [0,10]:
            print('26 Mpc, assumed intrinsic lag',intrinsic,'s, linear speed fraction',
                  format((D("1.74")-intrinsic)/travel,'.4E'))
        for frac in ['-3e-15','7e-16']:
            print('Constant speed envelope endpoint',frac,'running',format((1+D(frac))**2-1,'.6E'))
    for Z,delta in [(0.01,.2),(.5,.5),(1,.8)]:
        L=log1p(Z)
        u=(np.arange(8192)+.5)/8192
        speed=1+delta*np.sin(2*np.pi*u)
        assert abs((speed-1).mean())<1e-14
        lnratio=L*(1-(speed**2).mean())
        assert abs(lnratio+L*delta**2/2)<1e-14
        print('Equal distance coasting, z',Z,'amplitude',delta,'beta source / now',f'{exp(lnratio):.9f}')
    # Independent midpoint test of the sharp bound in a noncoasting model.
    t=(np.arange(65536)+.5)/65536
    H=np.sqrt(.3*(1+t)**3+.7)
    for c in [np.ones_like(t), (1+t)/H,1+.6*np.sin(4*np.pi*t)]:
        A=(c/H).mean()
        B=((1+t)/H**2).mean()
        gap=(c*c/(1+t)).mean()-A*A/B
        assert gap>=-1.e-14
        print('Cauchy gap',f'{abs(gap):.9f}')
def tensor_check():
    # Direct Gauss and Ricci contractions. Two independent tensor polarizations.
    # Linear and quadratic terms in B enter separately, without differentiating adj(B).
    rng=np.random.default_rng(592)
    def operators(t,I,m,dm,ddm,H,dH,D):
        h=I+t*m
        B=H*I+.5*np.linalg.solve(h,t*dm)
        Bt=dH*I+.5*np.linalg.solve(h,t*ddm)-.5*np.linalg.matrix_power(np.linalg.solve(h,t*dm),2)
        ric3=.5*t*D*m
        R=ric3+Bt+np.trace(B)*B
        E=ric3-(np.linalg.det(B)*np.linalg.inv(B))
        return np.array([A-I*np.trace(A)/3 for A in [R,E]])
    for i in range(80):
        H,dH,D=.5+rng.uniform(),rng.normal(),rng.uniform()*3
        A=np.array([np.diag([1.,-1.,0]),[[0,1.,0],[1.,0,0],[0,0,0]]])
        m,dm,ddm=np.einsum('ij,jab->iab',rng.normal(size=(3,2)),A)
        eps=1e-5
        V=lambda t:operators(t,np.eye(3),m,dm,ddm,H,dH,D)
        ans=(V(eps)-V(-eps))/(2*eps)
        expected=.5*np.array([ddm+3*H*dm+D*m,H*dm+D*m])
        assert np.max(np.abs(expected-ans))<1e-7
    print('80 flat-slice Ricci and Gauss variations within 1e-7')
    # H=1/t, a=t, beta=t^nu, c^2=1+nu. Integrate two solutions by RK4.
    for nu in (-.5,0.,.75):
        q=3.
        def rhs(t,U):
            y,v=U
            return np.array([v,-(3+nu)*v/t-(1+nu)*q*q*y/t**2])
        step=1/1024
        A=np.eye(2)
        for i in range(1024):
            t=1+i*step
            B=step*rhs(t,A)
            C=step*rhs(t+step/2,A+B/2)
            D=step*rhs(t+step/2,A+C/2)
            E=step*rhs(t+step,A+D)
            A=A+(B+2*C+2*D+E)/6
            assert abs((t+step)**(3+nu)*np.linalg.det(A)-1)<1.e-9
    print('Three coasting tensor mode pairs, weighted Wronskian within 1e-9')

if __name__=='__main__':
    derivatives()
    timing()
    tensor_check()
