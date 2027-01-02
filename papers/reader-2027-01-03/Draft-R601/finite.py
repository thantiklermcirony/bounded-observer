"""R601. Finite transverse modes in synchronous time, all Eulerian streams.
Uses R597 for the time-dependent background only. No fitting to ratio data.
"""
from pathlib import Path
import sys,os
for tag in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[tag]='1'
import numpy as np
from scipy.integrate import solve_ivp
here=Path(__file__).resolve().parent
out=here.parent if (here.parent/'Draft-R597').is_dir() else here.parents[1]/'outputs'
sys.path.insert(0,str(out/'Draft-R597'))
from waves import Waves,CASES,kap,m,a,c
J=np.array([[0.,2.,0.],[-2.,0.,0.],[0.,0.,0.]])
I=np.eye(3)
e=np.einsum
tr=lambda A:np.trace(A,axis1=-2,axis2=-1)
def shift(u,d):
    if d==0:return u
    v=np.zeros_like(u)
    if d>0:v[d:]=u[:-d]
    else:v[:d]=u[-d:]
    return v

def initial(modes,r,depth=15,phi=0.):
    """Constraint solve, then rotate each index. r=0 denotes the fixed-direction limit."""
    assert modes>=3
    ix=np.arange(-depth,depth+1)
    t=np.zeros(2*depth+1,dtype=np.result_type(r,1.))
    g=4.*ix
    w=np.ones_like(t)
    w[ix!=0]=r**2/(r**2+g[ix!=0]**2)
    for _ in range(45):
        t=(shift(w*t,1)+shift(w*t,-1))/6-.25*(abs(ix)==1)
    L=np.zeros((len(ix),3,3),dtype=t.dtype)
    L[:,0,0]=w
    L[:,2,2]=1-w
    L[ix!=0,0,2]=L[ix!=0,2,0]=r*g[ix!=0]/(r*r+g[ix!=0]**2)
    u=t[:,None,None]*L
    u[depth]+=np.diag([-1.,.5,.5])
    co,si=np.cos(phi),np.sin(phi)
    O=np.array([[co,-si,0.],[si,co,0.],[0.,0.,1.]])
    # Rotate the Cartesian tensor, translating its scalar harmonics by phi/2.
    u=(O@u@O.T)*np.exp(-2j*ix*phi)[:,None,None]
    R={0:np.diag([0,0,1]),1:(np.diag([1.,1.,0.])-1j*J/2)/2}
    R[-1]=R[1].conj()
    X=np.zeros((2*modes+1,3,3),complex)
    for i,b in R.items():
        for j,d in R.items():
            h=2*ix+i+j
            keep=abs(h)<=modes
            X[h[keep]+modes]+=b@u[keep]@d.T
    P=np.zeros((len(X),3),complex)
    for i,b in R.items():P[modes+i]=1j*r*(b@O[:,0])/kap
    return X,P

class Plane:
    def __init__(self,bg,N,r,phi=0.):
        self.bg,self.N,self.r=bg,N,r
        self.k=2j*np.arange(-N,N+1)
        self.nr=2*(bg.r-2)+2
        self.nf=2*N+1
        self.width=18+5+4*self.nr
        self.sgn=np.tile([1.,-1.],bg.r-2)[:,None]
        self.w=np.r_[np.repeat(bg.w[:-2]/2,2),bg.w[-2:]]
        self.mass=np.r_[np.repeat(bg.mass[:-2],2),bg.mass[-2:]]
        self.a=np.zeros((self.nf,self.width),complex)
        self.rot=np.exp(-1j*phi)
        T,P=initial(N,r,phi=phi)
        self.a[:,9:18]=T.reshape(self.nf,9)
        self.a[:,19:22]=P
    def fields(self,Y):
        y=Y.reshape(self.nf,self.width)
        return (y[:,:9].reshape(-1,3,3),y[:,9:18].reshape(-1,3,3),
                y[:,18],y[:,19:22],y[:,22],y[:,23:23+self.nr],y[:,23+self.nr:].reshape(self.nf,self.nr,3))
    def Dz(self,x,rank):
        z=self.k.reshape((-1,)+(1,)*(x.ndim-1))*x
        if rank==0:return z
        if rank==1:return z+x@J
        if rank==2:return z+x@J-J@x
        assert rank==3
        return z+x@J-J@x-e('ia,najk->nijk',J,x)
    def grad(self,x,rank):
        u=self.rot*shift(x,1);v=self.rot.conjugate()*shift(x,-1)
        return np.stack((.5j*self.r*(u+v),.5*self.r*(v-u),self.Dz(x,rank)),axis=1)
    def div(self,x):
        return e('ni...i->n...',self.grad(x,1))
    def rhs(self,t,Y,check=False):
        h,T,b,P,A,s,z=self.fields(Y)
        g2,l,B,q,p,D=self.bg.unpack(self.bg.orbit(t))
        g=np.r_[g2,l]
        gi=1/g
        Q=np.vstack((np.repeat(q[:-2],2,axis=0)*self.sgn,q[-2:]))
        p=np.column_stack((Q,np.r_[np.repeat(p[:-2],2),p[-2:]]))
        V=p*gi
        E=np.sqrt(self.mass+(V*p).sum(axis=1))
        v=V/E[:,None]
        theta=B.sum()
        dth=tr(T)
        dV=tr(h*gi)/2
        # Ordinary Cartesian derivatives expressed in the z-dependent frame.
        h1=self.grad(h,2)
        gz=g[:,None]*J-J*g
        dg=np.zeros((3,3,3));dg[2]=gz
        C=.5*gi[:,None,None]*(dg.transpose(2,0,1)+dg.transpose(2,1,0)-dg)
        dC=gi[:,None,None]*(.5*(h1.transpose(0,3,1,2)+h1.transpose(0,3,2,1)-h1)-e('nka,aij->nkij',h,C))
        nc=self.grad(dC,3)
        Ric=(e('nkkij->nij',nc)-e('njkik->nij',nc)
             +e('nkkl,lij->nij',dC,C)-e('nkjl,lik->nij',dC,C)-e('kjl,nlik->nij',C,dC))
        f1,f2=2*g2*D
        diag=np.array([f1*f1-f2*f2,f2*f2-f1*f1,-(f1-f2)**2])/2
        dR=gi[:,None]*(Ric-h*diag)
        # Eulerian momentum, spatial velocity and number per coordinate volume.
        hv=e('nij,sj->nsi',h,v)
        de=e('si,nsi->ns',v,z-.5*hv*E[:,None])
        dv=(gi*(z-hv*E[:,None])-v*de[:,:,None])/E[:,None]
        dF=.5*e('naij,si,sj->nsa',h1,v,V)
        dF[:,:,2]+=e('nsi,ij,sj->ns',dv,gz,V)+.5*e('si,ij,sj->s',v,gz,v)*de
        dz=dF-e('sa,nasi->nsi',v,self.grad(z,1))+dv[:,:,2,None]*(p@J.T)
        ds=-self.div(v*s[:,:,None]+dv)
        fp=2*(D-c)
        mu=m+a*((D-c)**2+D*fp)
        dD=D*(b-dV)
        dpr=a*(2*D*fp+2*D**2)*dD
        db=-self.div(P*gi)/mu
        dP=-self.grad(dpr,0)/D
        dA=fp*dD
        rho=D*((de+(s-dV[:,None])*E)@self.w)+mu*dD
        dS=D*(e('s,nsi,sj->nij',self.w,dv+v*(s-dV[:,None])[:,:,None],p)
             +e('s,si,nsj->nij',self.w,v,z))+dpr[:,None,None]*I
        dh=2*(g[:,None]*T+h*B)
        dT=-theta*T-np.diag(B)*dth[:,None,None]-dR+kap*(dS+.5*(rho-tr(dS))[:,None,None]*I)
        if check:
            dj=D*(P+e('s,nsi->ni',self.w,z+p*(s-dV[:,None])[:,:,None]))
            ham=tr(dR)+2*theta*dth-2*tr(T*B)-2*kap*rho
            mom=e('njji->ni',self.grad(T,2))-self.grad(dth,0)+e('njji->ni',dC)*B-e('njij,j->ni',dC,B)-e('kji,njk->ni',C,T)+kap*dj
            return np.array([np.max(abs(x)) for x in
                (ham,mom,dh-dh.swapaxes(-1,-2),Ric-Ric.swapaxes(-1,-2))])
        return np.column_stack((dh.reshape(self.nf,9),dT.reshape(self.nf,9),db,dP,dA,ds,dz.reshape(self.nf,-1))).ravel()
    def solve(self,step=.026):
        sol=solve_ivp(self.rhs,(0,self.bg.end),self.a.ravel(),method='DOP853',max_step=step,
                      atol=2e-16,rtol=2e-13,dense_output=True)
        assert sol.success
        self.checks=np.max([self.rhs(t,sol.sol(t),True) for t in np.linspace(0,self.bg.end,9)],axis=0)
        return self.fields(sol.y[:,-1])[4]

# Fixed finite schedule. Columns in transcript are scaled Fourier coefficients.
PROBES=[(268,*p) for p in [(1,0),(48,18),(51,6),(41,31),(46,23),(51,7)]]
EXTRA=[(512,i,0) for i in (1,3,5)]
def samples(b,points=None):
    bg=Waves(b)
    rows=[]
    def run(N,r,phi,dt):
        f=Plane(bg,N,r,phi)
        v=f.solve(dt)
        w=v*np.exp(1j*phi*np.arange(-N,N+1))
        assert max(f.checks)<3e-11,(b,N,r,phi,f.checks)
        assert max(abs(w[1-N%2::2]))<3e-14
        assert max(abs(w.imag))<3e-14 and max(abs(w-w[::-1]))<3e-14
        return w.real[N:N+5:2]
    p=run(10,0.,0.,.022)
    import re
    row=next(x for x in (out/'Draft-R600/transverse.txt').read_text(encoding='utf8').splitlines() if x.startswith(str(b)+' ['))
    u,v,w,x=map(int,re.findall(r'-?\d+',row[row.index('['):]))
    assert u<-2e12*p[0]<v and w<2e12*p[1]<x
    for L,i,j in (PROBES+EXTRA if points is None else points):
        r=2*np.pi*np.hypot(i,j)/L
        phi=np.arctan2(j,i)
        # Independent directions, time steps and harmonic widths.
        a0=run(12,r,0.,.025)
        b0=run(17,r,phi,.012)
        assert max(abs(a0-b0))<1e-13,(b,L,i,j,a0,b0)
        rows.append(' '.join(map(str,[b,L,i,j,*[round(t*1e14) for t in b0]])))
    return rows
def main():
    from concurrent.futures import ProcessPoolExecutor
    print('Eulerian, 1e14 times normalized action, phase removed. Rounded numerical estimates.')
    print('bias L i j central side4 side8')
    with ProcessPoolExecutor(max_workers=3) as pool:
        for group in pool.map(samples,CASES):
            for row in group:print(row,flush=True)
    print('6 limiting launches inside R600 enclosures, 54 finite cases in two resolutions.')
    print('Constraints and metric symmetries <3e-11 on 9 slices. Final changes <1e-13.')
    print('Reflection, azimuth, reality and odd-harmonic checks <3e-14.')
if __name__=='__main__':main()
