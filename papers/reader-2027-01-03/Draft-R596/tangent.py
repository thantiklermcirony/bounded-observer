"""Same Hamiltonian for six gas preparations. Dimension 28 plus one parameter."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp
here=Path(__file__).resolve().parent
prev=here.parent/'Draft-R595'
if not prev.is_dir():prev=here.parents[1]/'outputs'/'Draft-R595'
sys.path.insert(0,str(prev))
from spectrum import phases,witness
from fluid import CASES
dim=14
L=2*dim
k=2.;kap=1/3;b=45/64;m=999/1024
w=1/3;sw=w**.5
a0=1/16;vf=np.log(8/3);Om=320e6
U=np.array([[1.,-1.,0.],[1.,1.,-2.]]).T/np.sqrt([2.,6.])
I=np.eye(dim)
J=np.block([[I*0,I],[-I,0*I]])
def launch(beta):
    n=int(round(6+6*beta))
    return np.r_[np.zeros(dim),U.T@np.array([.75,-.75,0.])/kap,
                 sw*np.where(np.arange(12)<n,1.,-1.)]
def hamilton(v,X,a):
    """H, gradient and Hessian in (shape, positions, shear, momenta, a)."""
    dtype=np.result_type(v,X,a)
    Fgrad=np.zeros(L+1,dtype=dtype);Fh=np.zeros((L+1,L+1),dtype=dtype)
    V=np.exp(v);q=v/3+U@X[:2];pi=X[dim:dim+2]
    ang=2*k*X[2:dim]/sw;P=X[dim+2:]/sw
    e=np.exp(-2*q);s,c=np.sin(ang),np.cos(ang)
    Y=np.array([e[0]*(1+s),e[1]*(1-s),e[2]*P**2])
    E=np.sqrt(1+Y.sum(axis=0))
    r=b*np.exp(-q[2]);f=(1/V-3/8)**2
    D=k*np.array([1,-1,0])*np.exp(2*q)
    t=D.sum()
    R=4*V/(3*kap);C=1/(3*kap**2)
    F=2/3*(pi@pi)+C*t**2+R*(m+a*f+r+w*E.sum())
    Fgrad[-1]=R*f
    Fgrad[dim:dim+2]=4/3*pi;Fh[dim:dim+2,dim:dim+2]=4/3*np.eye(2)
    Fgrad[:2]=4*C*t*U.T@D-R*r*U[2]
    Fh[:2,:2]=8*C*U.T@(np.outer(D,D)+t*np.diag(D))@U+R*r*np.outer(U[2],U[2])
    # Derivatives of squared gas energies followed by a square root per group.
    g=np.zeros((12,L+1),dtype=dtype)
    g[:,:2]=-2*Y.T@U
    Z=np.arange(2,dim);B=Z+dim
    g[Z-2,Z]=2*k/sw*c*(e[0]-e[1]);g[Z-2,B]=2*e[2]*P/sw
    u=R*w/(2*E)
    Fgrad+=u@g
    Fh-=g.T@(g*(u/(2*E**2))[:,None])
    Fh[:2,:2]+=4*U.T@np.diag(Y@u)@U
    Fh[Z,Z]+=u*(2*k/sw)**2*s*(e[1]-e[0]);Fh[B,B]+=2*e[2]*u/w
    Fh[Z,:2]=Fh[Z,:2]-4*k/sw*(u*c)[:,None]*(e[0]*U[0]-e[1]*U[1])
    Fh[B,:2]=Fh[B,:2]-4*e[2]/sw*(u*P)[:,None]*U[2]
    Fh[:2,Z]=Fh[Z,:2].T;Fh[:2,B]=Fh[B,:2].T
    H=F**.5
    grad=Fgrad/(2*H)
    return H,grad,(Fh-2*np.outer(grad,grad))/(2*H)
def evolve(X0,a=a0,step=.10):
    def rhs(v,y):
        X=y[:L]
        M=y[L:L+L**2].reshape(L,L)
        u=y[L+L**2:L+L**2+L]
        H,g,G=hamilton(v,X,a)
        A=J@G[:L,:L];ell=G[-1,:L]
        return np.concatenate((J@g[:L],(A@M).ravel(),A@u+J@ell,ell@M,
                  [g[-1],G[-1,-1]+ell@u,G[-1,-1],4*np.exp(v)/(3*kap*2*H)]))
    init=np.r_[X0,np.eye(L).ravel(),np.zeros(2*L+4)]
    sol=solve_ivp(rhs,(0,vf),init,method='DOP853',atol=1e-15,rtol=3e-14,max_step=step)
    assert sol.success
    y=sol.y[:,-1]
    M=y[L:L+L**2].reshape(L,L)
    u,l=y[L+L**2:-4].reshape(2,L)
    S,K,direct,time=y[-4:]
    assert abs(M.T@J@M-J).max()<5e-13
    assert abs(M@J@l-u).max()<2e-14
    return S,K,direct,l,time,M,u
def levels():
    x,wgt=witness()
    y=np.array(x,float)/320
    p=np.r_[np.array(wgt[:0:-1],float)/2,float(wgt[0]),np.array(wgt[1:],float)/2]
    assert len(p)==31 and abs(p.sum()-1)<1e-14
    return np.r_[-y[:0:-1],y],p/p.sum()
def actions():
    return np.array([float(x.mid()) for x in phases()])
def records():
    return [evolve(launch(t)) for t in CASES]
def check():
    # Independent complex-step derivatives of H and its gradient.
    rng=np.random.default_rng(1729)
    for _ in range(10):
        y=np.r_[launch(0)+rng.normal(size=L)*.18,rng.uniform(.01,.12)]
        v=rng.uniform(0,vf)
        H,g,h=hamilton(v,y[:-1],y[-1])
        for j in range(L+1):
            u=y.astype(complex);u[j]+=1e-27j
            t,d,_=hamilton(v,u[:-1],u[-1])
            assert abs(t.imag*1e27-g[j])<1e-12
            assert abs(d.imag*1e27-h[:,j]).max()<2e-12
    print('Complex-step H and gradient tests',10*(L+1))
    print('bias    action        dS/da        direct term     time         C         Lambda')
    for j,row in enumerate(records()):
        S,K,direct,l,time,M,u=row
        assert abs(S-actions()[j])<1e-15
        pert=np.linspace(-.01,.02,L)
        test=evolve(launch(CASES[j])+1j*1e-20*pert,a0+1j*1e-20,step=.04)[0].imag*1e20
        assert abs(test-K-l@pert)<1e-14
        print('%5s %.14f %.14f %.14f %.11f %.7f %.7f'%(
            CASES[j],S,K,direct,time,Om*l@l/4,-Om*K/2))
    print('All six trajectories agree with R595 actions within 1e-15')
    print('M^T J M, response u=M J l, total phase derivative tests passed')
if __name__=='__main__':check()
