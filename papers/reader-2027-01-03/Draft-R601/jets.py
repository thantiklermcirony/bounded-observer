"""R601. Normalized transverse response as a jet at zero, not finite differences.
Synchronous covariant metric rate. Lagrangian displacements and momenta of all streams.
"""
from pathlib import Path
import os,sys
for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[k]='1'
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from concurrent.futures import ProcessPoolExecutor
from math import comb,pi,sqrt
here=Path(__file__).resolve().parent
out=here.parent if (here.parent/'Draft-R597').is_dir() else here.parents[1]/'outputs'
sys.path[:0]=[str(out/'Draft-R597'),str(out/'Draft-R595')]
from waves import Waves,CASES
eins=np.einsum
J=np.array([[0.,2,0],[-2,0,0],[0,0,0]])
ez=np.array([0.,0,1])
I=np.eye(3)
xx={sg:np.array([.5,.5j*sg,0]) for sg in (1,-1)}
def grad_spatial(H):
    return ez[:,None,None]*(H@J-J@H)
def gamma(ginv,t):
    # t[...,a,b,c] = partial_a h_bc
    return (t+t.swapaxes(-3,-2)-t.swapaxes(-1,-3)).swapaxes(-1,-3)*ginv[:,None,None]/2

class Jet:
    def __init__(self,beta,degree=2,scale=1.):
        self.w=Waves(beta)
        self.deg=degree
        self.scale=scale
        # Coefficients multiply (r/scale)^a exp(2 i m z).
        self.pairs=[(a,m) for a in range(degree+1) for m in range(-a-2,a+3,2)]
        self.ind={t:i for i,t in enumerate(self.pairs)}
        self.n=len(self.pairs)
        self.im=np.array([2j*m for a,m in self.pairs])
        self.ops=[]
        for sg in (1,-1):
            src=[j for j,(a,m) in enumerate(self.pairs) if a<degree]
            dst=[self.ind[a+1,m+sg] for a,m in self.pairs if a<degree]
            self.ops.append((src,dst,scale*1j*xx[sg]))
        self.mass=np.tile(self.w.mass,2)
        self.wgt=np.tile(self.w.w/2,2)
        self.r=len(self.mass)
    def grad(self,u,rank):
        # Components of the Cartesian gradient expressed in the rotating frame.
        # A stream index, if present, is not a tensor slot.
        shape=(self.n,3)+u.shape[1:]
        t=np.zeros(shape,complex)
        for src,dst,mask in self.ops:
            t[dst]+=mask.reshape((1,3)+(1,)*(u.ndim-1))*u[src,None]
        z=self.im.reshape((self.n,)+(1,)*(u.ndim-1))*u
        for ax in range(1,rank+1):
            # -J in each slot (J antisymmetric).
            a=np.moveaxis(u,-ax,-1)
            z+=np.moveaxis(a@J,-1,-ax)
        t[:,2]=z
        return t
    def unpack(self,y):
        y=y.reshape(self.n,-1)
        a,b=18,18+3*self.r
        return (y[:,:9].reshape(-1,3,3),y[:,9:a].reshape(-1,3,3),
                y[:,a:b].reshape(self.n,-1,3),y[:,b:-7].reshape(self.n,-1,3),y[:,-7:-4],y[:,-4:-1],y[:,-1])
    def launch(self):
        y=np.zeros((self.n,18+6*self.r+7),complex)
        h,G,x,p,R,P,S=self.unpack(y)
        G[self.ind[0,0]]+=I/2
        for a in xx:
            for b in xx:
                G[self.ind[0,a+b]]-=1.5*np.outer(xx[a],xx[b])
            P[self.ind[1,a]]=3j*xx[a]
        # w_j=(r^2/(r^2+16 j^2)) theta_j. Before rotation, L theta
        # has xx=w_j, xz=4j w_j/r, zz=16j^2 w_j/r^2 for j != 0.
        d=self.deg//2+1
        v=np.zeros(d+2)
        for k in range(1,d+1):
            row=v[1:-1]-(v[:-2]+v[2:])/6
            if k==1:row[0]+=1/4
            v[1:-1]=-row/(16*np.arange(1,d+1)**2)
            v[0]=v[1]/3
            for j in range(-k,k+1):
                t=v[abs(j)]
                if 2*k<=self.deg:
                    for a in xx:
                        for b in xx:
                            G[self.ind[2*k,2*j+a+b]]+=t*np.outer(xx[a],xx[b])
                if not j:continue
                if 2*k-1<=self.deg:
                    for a in xx:
                        G[self.ind[2*k-1,2*j+a]]+=t*4*j*(np.outer(xx[a],ez)+np.outer(ez,xx[a]))
                G[self.ind[2*k-2,2*j]]+=t*16*j*j*np.outer(ez,ez)
        for i,(a,_) in enumerate(self.pairs):y[i]*=self.scale**a
        return y.ravel()
    def deriv(self,t,y,check=False):
        h,M,xi,m,R,P,_=self.unpack(y)
        g0,l,B,q0,p0,D=self.w.unpack(self.w.orbit(t))
        g=np.array([*g0,l]);G=np.diag(g);gi=1/g;theta=B.sum()
        p=np.vstack((np.column_stack((q0,p0)),np.column_stack((-q0,p0))))
        V=p*gi
        E=np.sqrt(self.mass+(p*V).sum(axis=1))
        v=V/E[:,None]
        a=1/16;c=3/8;f=(D-c)**2;fp=2*(D-c)
        mu=999/1024+a*(f+D*fp)
        press=a*D**2*fp
        rho=D*(999/1024+a*f+self.wgt@E)
        stress=D*(self.wgt/E)@(p*V)+press
        H=h*gi[:,None];T=M*gi[:,None]-H*B
        vol=H.trace(axis1=1,axis2=2)/2
        th=T.trace(axis1=1,axis2=2)
        gg=grad_spatial(G)
        C=gamma(gi,gg)
        dh=self.grad(h,2)
        dC=gamma(gi,dh)-eins('nkl,lij->nkij',H,C)
        gC=self.grad(dC,3)
        dric=(eins('nkkij->nij',gC)-eins('njkik->nij',gC)
            +eins('kkl,nlij->nij',C,dC)+eins('nkkl,lij->nij',dC,C)
            -eins('kjl,nlik->nij',C,dC)-eins('nkjl,lik->nij',dC,C))
        # Particle label shifts, with inertial momentum differences from the background labels.
        dp=m+xi[:,:,2,None]*(p@J.T)
        dV=dp*gi-eins('nij,sj->nsi',H,V)
        dE=(eins('nsi,si->ns',dp,V)+eins('si,nsi->ns',p,dV))/(2*E)
        dv=(dV-dE[:,:,None]*v)/E[:,None]
        dF=(eins('nsi,aij,sj->nsa',dV,gg,V)
            +.5*eins('si,naij,sj->nsa',V,dh,V)
            -.5*eins('si,aij,sj->sa',V,gg,V)*(dE/E)[:,:,None])/E[:,None]
        dx=self.grad(xi,1)
        xdot=dv-xi[:,:,2,None]*(v@J.T)-eins('sa,nasi->nsi',v,dx)
        mdot=dF-eins('sa,nasi->nsi',v,self.grad(m,1))
        rel=-eins('nasa->ns',dx)-vol[:,None]
        # Reader displacement and momentum
        dD=D*(-eins('nii->n',self.grad(R,1))-vol)
        Rdot=P*gi/mu
        pr=a*(2*D*fp+2*D**2)*dD
        Pdot=-self.grad(pr,0)/D
        drho=D*((dE+rel*E)@self.wgt)+mu*dD
        w=D*self.wgt/E
        mom=eins('nsi,sj,s->nij',dp,p,w)
        dS=mom+mom.swapaxes(1,2)+eins('ns,si,sj,s->nij',rel-dE/E,p,p,w)+G*pr[:,None,None]+press*h
        dtrace=eins('nii,i->n',dS,gi)-eins('nii,i->n',H,stress)
        if check:
            Ric=2*((2*g0[0]*D)**2-(2*g0[1]*D)**2)/4
            ric=np.array([Ric,-Ric,-.5*(2*(g0[0]-g0[1])*D)**2])
            curv=eins('nii,i->n',dric,gi)-eins('nii,i->n',H,ric)
            ham=curv+2*theta*th-2*eins('nii,i->n',T,B)-2*drho/3
            dj=D*(P+eins('s,nsi->ni',self.wgt,dp+rel[:,:,None]*p))
            gc=self.grad(T,2)
            momentum=(eins('njji->ni',gc)-self.grad(th,0)+eins('jjk,nki->ni',C,T)
                +eins('njji,i->ni',dC,B)-eins('kji,njk->ni',C,T)-eins('njji,j->ni',dC,B)+dj/3)
            return max(abs(ham).max(),abs(momentum).max(),abs(h-h.swapaxes(1,2)).max(),
                       abs(M-M.swapaxes(1,2)).max(),abs(dric-dric.swapaxes(1,2)).max())
        Mdot=(2*(M*B+(g*B)[:,None]*T)-theta*M-th[:,None,None]*np.diag(g*B)-dric
              +(dS+.5*h*(rho-stress.sum())+.5*G*(drho-dtrace)[:,None,None])/3)
        dy=np.empty_like(y)
        for dest,src in zip(self.unpack(dy),(2*M,Mdot,xdot,mdot,Rdot,Pdot,fp*dD)):dest[:]=src
        return dy
    def run(self,step=.023,diagnose=True):
        sol=solve_ivp(self.deriv,(0,self.w.end),self.launch(),method='DOP853',dense_output=True,
                      rtol=1.e-12,atol=2.e-15,max_step=step)
        assert sol.success
        self.sol=sol
        if diagnose:
            self.res=max(self.deriv(t,sol.sol(t),True) for t in np.linspace(0,self.w.end,13))
            assert self.res<1e-9,self.res
        S=self.unpack(sol.y[:,-1])[-1]
        return {key:S[i] for key,i in self.ind.items()}

def conformal(raw,order):
    # Assume raw radius scale 4. Store rows in ascending order of zeta.
    matrix=np.zeros((order+1,order+2))
    for p in range(order+1):
        for j in range(p+2):
            if p==0:matrix[p,j]=raw[0,2*j].real
            else:matrix[p,j]=sum(raw.get((2*a,2*j),0.).real*4**a*comb(p+a-1,p-a) for a in range(1,p+1))
    return matrix

def lines_at(C,r):
    d=sqrt(1+r*r/16)
    return np.polynomial.polynomial.polyval((d-1)/(d+1),C)

def root(C):
    return brentq(lambda r:lines_at(C,r)[1],1.19,1.23,xtol=1e-14)

def endpoint(beta):
    order=15 if beta==0 else 8
    main=Jet(beta,2*order,4)
    raw=main.run()
    vals={(a,m):v/4**a for (a,m),v in raw.items()}
    short=Jet(beta,2)
    alt=short.run(step=.009)
    delta=max(abs(v-vals[k]) for k,v in alt.items())
    assert delta<1e-11
    for (a,m),v in vals.items():
        assert abs(v.imag)<1e-12 and abs(v-vals[a,-m])<1e-12
        if m%2:assert abs(v)<1e-12
    limits=(out/'Draft-R600'/'transverse.txt').read_text().splitlines()[2+CASES.index(beta)].split()
    assert limits[0]==str(beta)
    for x,z in zip((-2*vals[0,0].real,2*vals[0,2].real),limits[1:]):
        lo,hi=map(int,z.strip('[]').split(','))
        assert lo<1e12*x<hi
    assert .033<vals[2,0].real<.034 and -.0016<vals[2,2].real<-.0014 and .000020<vals[2,4].real<.000023
    lines=[f'beta {beta}']
    for a in (0,2,4,6):
        lines.append(f'  {a} '+' '.join(f'{vals[a,m].real:+.11e}' for m in range(0,a+3,2)))
    C=conformal(raw,order)
    r=root(C)
    assert abs(r-root(C[:7]))<1e-9
    y=lines_at(C,r)
    assert 0.047<y[0]<0.05 and abs(y[1])<1e-14 and 2.8e-5<y[2]<3.1e-5
    lines.append(f'  estimated node of +/-4 at r={r:.10f} with 0 and +8 coefficients {y[0]:.9e} {y[2]:.9e}')
    if beta==0:
        for radius in (pi,pi*sqrt(2)):
            for P in (8,12,15):
                y=lines_at(C[:P+1],radius)
                lines.append(f'  r={radius:.9f} zeta degree {P:2d} '+' '.join(f'{x:+.10e}' for x in y[:4]))
    return '\n'.join(lines)

if __name__=='__main__':
    print('Normalized longitudinal drive at (r,0,0). Taylor degree in r then coefficients at axial 0,4,8,...')
    with ProcessPoolExecutor(max_workers=3) as pool:
        for line in pool.map(endpoint,CASES):print(line)
    print('6/6 numerical jets through degree 6, R600 endpoint overlaps, real reflection and odd zeros passed.')
    print('Constraint and symmetry residuals < 1e-9 at 13 time samples. Degree 0-2 second runs agree to < 1e-11.')
