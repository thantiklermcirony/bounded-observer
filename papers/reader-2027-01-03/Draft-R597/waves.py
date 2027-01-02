"""G2 synchronous first variations. Complex amplitudes are for exp(i l z)."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp
here=Path(__file__).resolve().parent
prev=here.parent/'Draft-R595'
if not prev.is_dir():prev=here.parents[1]/'outputs'/'Draft-R595'
sys.path.insert(0,str(prev))
from fluid import CASES
from spectrum import phases
kap=1/3;Omega=320_000_000
a=1/16;m=999/1024;c=3/8;k=2
J=np.array([[0.,k],[-k,0.]])
I=np.eye(2)
e=np.einsum
def left(A,X):return e('ij,jkl->ikl',A,X)
def right(X,A):return e('ijl,jk->ikl',X,A)
def dx(X,f):return f*X+right(X,J)-left(J,X)
def tr(X):return X[0,0]+X[1,1]
def skew(z):return np.array([[0,1],[-1,0]])*z
def sym(n):
    H=np.eye(n)
    return np.block([[H*0,H],[-H,H*0]])

class Waves:
    def __init__(self,beta):
        self.beta=beta
        # Each gas family has two transverse opposites, one retained representative.
        reps=[(1.,s,r,1.,1+float(beta)*r*s) for s in [1,-1] for r in [1,-1]
              if 1+beta*r*s>0]+[(0.,0.,r,0.,45/128) for r in [1,-1]]
        gas=np.array(reps)
        self.mass,self.w=gas[:,3],gas[:,4]
        self.sw=self.w**.5
        self.r=len(reps)
        self.n=self.r+3
        self.initial=np.r_[np.ones(3),1.875,.375,1.125,gas[:,:2].ravel(),gas[:,2],0.]
        def stop(t,y):return self.unpack(y)[-1]-c
        stop.terminal=True
        z=solve_ivp(self.bg,(0,.5),self.initial,method='DOP853',events=stop,rtol=3e-14,atol=1e-15,dense_output=True,max_step=.015)
        self.end=z.t[-1]
        self.orbit=z.sol
        self.S=z.y[-1,-1]
        assert z.success and z.status==1
        assert abs(self.S-float(phases()[CASES.index(beta)].mid()))<1e-15
    def unpack(self,y):
        g=y[:2];l=y[2];B=y[3:6];q=y[6:6+2*self.r].reshape((-1,2))
        p=y[6+2*self.r:-1]
        return g,l,B,q,p,(g.prod()*l)**(-.5)
    def bg(self,t,y):
        g,l,B,q,p,D=self.unpack(y)
        F=np.c_[q,p]**2/np.r_[g,l]
        E=np.sqrt(self.mass+F.sum(axis=1))
        pr=2*a*D**2*(D-c)
        P=D*(self.w/E)@F+pr
        f=(D-c)**2
        rho=D*(m+a*f+self.w@E)
        n1,n2=k*g*D
        R=(n1*n1-n2*n2)/2
        W=p/(l*E)
        return np.r_[2*B*np.r_[g,l],-B.sum()*B-[R,-R,-(n1-n2)**2/2]+kap*(P+(rho-P.sum())/2),
                 ((q@J.T)*W[:,None]).ravel(),k*(1/g[1]-1/g[0])*q.prod(axis=1)/E,f]
    def split(self,y):
        r=self.r;Y=y.reshape(13+2*r,-1)
        return Y[:4].reshape(2,2,-1),Y[4],Y[5:9].reshape(2,2,-1),Y[9],Y[10:10+r],Y[10+r:10+2*r],Y[-3],Y[-2],Y[-1]
    def launch(self,l,small=False):
        # Canonical position and momentum columns, then the internal pressure source.
        n=self.n
        X=np.eye(2*n,2*n+1,dtype=complex)
        A=np.eye(2*n+1,dtype=complex)[-1]
        h=np.array([[X[0],X[1]],[X[1],-X[0]]])
        S=kap*np.array([[X[n],X[n+1]],[X[n+1],-X[n]]])
        B=np.diag(self.initial[3:5])
        T=S+(left(B,h)-right(h,B))/2
        Y=np.vstack((h.reshape(4,-1),A*0,T.reshape(4,-1),A*0,
          X[2:n-1]/self.sw[:,None],X[n+2:2*n-1]/self.sw[:,None],X[n-1],X[2*n-1],A*0))
        if small:
            Y=Y[:,[-1,n-1,2*n-1]];A=A[[-1,n-1,2*n-1]]
        if l==0:
            assert small
            for j in (5,8,9):Y[j,0]=25/1296
            return Y[:,:1],A[:1]
        self.f=1j*l
        H,M=self.rhs(0,Y,A,'constraints')
        Y[5]+=M/(2*self.f)
        Y[8]+=M/(2*self.f)
        H,M=self.rhs(0,Y,A,'constraints')
        Y[9]-=H/(2*B.trace())
        return Y,A
    def rhs(self,t,y,A,what='dot'):
        F=self.f
        g,l,B,q,p,D=self.unpack(self.orbit(t))
        h,u,T,b,r,z,R,P,_=self.split(y)
        G=np.diag(g);gi=np.diag(1/g);K=np.diag(B[:2])
        H=.5*gi@(G@J-J@G)
        gh=left(gi,h)
        L=.5*left(gi,dx(h,F))-right(gh,H)
        dV=u+tr(gh)/2
        theta=B.sum();dth=b+tr(T)
        RR=-(H@J-J@H)/l
        ZZ=-np.trace(H@H)/l
        dRR=-(dx(L,F)+H[:,:,None]*(tr(L)-F*u))/l-2*RR[:,:,None]*u
        dZZ=-(F*tr(L)+2*tr(left(H,L)))/l-2*ZZ*u
        # Eulerian cold streams, including both null streams.
        v=q/g
        E=np.sqrt(self.mass+(q*v).sum(axis=1)+p*p/l)
        W=p/(E*l)
        Dg=G@J-J@G
        force=(v*(v@Dg)).sum(axis=1)/(2*E)
        dq=(q@J.T)[:,:,None]*r[:,None,:]
        dv=(dq-e('ijd,rj->rid',h,v))/g[None,:,None]
        dE=(e('ri,rid->rd',v,dq)-.5*e('ri,ijd,rj->rd',v,h,v)+
            p[:,None]*(z-p[:,None]*u)/l)/E[:,None]
        dW=z/(l*E[:,None])-W[:,None]*(2*u+dE/E[:,None])
        dforce=(2*e('rid,ij,rj->rd',dv,Dg,v)+e('ri,ijd,rj->rd',v,dx(h,F),v)
              +2*p[:,None]**2/l*F*u)/(2*E[:,None])-force[:,None]*dE/E[:,None]
        flow=-F*r-dV
        dweight=flow-dE/E[:,None]
        w=D*self.w/E
        dS=e('r,rid,rj->ijd',w,dv,q)+e('r,ri,rjd->ijd',w,v,dq)+e('r,ri,rj,rd->ijd',w,v,q,dweight)
        dZ=w@(2*p[:,None]*z+p[:,None]**2*(dweight-2*u))/l
        drho=D*(self.w@(dE+E[:,None]*flow))
        dj=D*(self.w@(z+p[:,None]*flow))
        # Comoving coefficient is advected. Pressure accelerates the reader.
        f=(D-c)**2;fp=2*(D-c)
        mu=m+a*(f+D*fp)
        dD=D*(-F*R-dV)
        drho+=mu*dD+D*f*A
        dj+=D*P
        dP=D**2*fp*A+a*(2*D*fp+2*D**2)*dD
        dZ+=dP
        dS+=I[:,:,None]*dP
        if what=='constraints':
            return (tr(dRR)+dZZ+2*theta*dth-2*tr(left(K,T))-2*B[2]*b-2*kap*drho,
                    -F*tr(T)+B[2]*tr(L)-tr(left(K,L))-tr(left(H,T))+kap*dj)
        if what=='momentum':
            pg=(right(T-I[:,:,None]*dth,gi)+left((K-theta*I)@gi,
               I[:,:,None]*dV-right(h,gi)))/(2*kap*D)
            pu=(-tr(T)-K.trace()*dV)/(kap*D)
            return (np.vstack((h.reshape(4,-1),u,r,R)),
                    np.vstack((pg.reshape(4,-1),pu,self.w[:,None]*z,P)))
        if what=='fields':
            return dD,dP,L,dV,T
        trace=(drho-tr(dS)-dZ)/2
        hdot=2*(left(G,T)+right(h,K))
        Tdot=-theta*T-K[:,:,None]*dth-dRR+kap*(dS+I[:,:,None]*trace)
        bdot=-theta*b-B[2]*dth-dZZ+kap*(dZ+trace)
        return np.vstack((hdot.reshape(4,-1),b,Tdot.reshape(4,-1),bdot,
                 dW-F*W[:,None]*r,dforce-F*W[:,None]*z,
                 P/(mu*l),-F*dP/D,fp*dD)).ravel()
    def run(self,l,small=False,step=.024,check=False):
        self.f=1j*l
        Y,A=self.launch(l,small)
        sol=solve_ivp(lambda t,y:self.rhs(t,y,A),(0,self.end),Y.ravel(),
                      method='DOP853',rtol=1e-12,atol=1e-14,max_step=step,dense_output=True)
        assert sol.success
        self.sol=sol.sol;self.A=A
        self.l=l
        if check:self.check()
        return self.split(sol.y[:,-1])[-1]
    def diagnostics(self,t):
        y=self.sol(t)
        H,M=self.rhs(t,y,self.A,'constraints')
        q,p=self.rhs(t,y,self.A,'momentum')
        n=self.n
        R=q.conj().T@p-p.conj().T@q
        z=self.split(y)[-1]
        if len(z)==2*n+1:
            S=sym(n)
        elif len(z)==3:S=sym(1)
        else:S=np.zeros((0,0))
        R-=np.outer(self.A.conj(),z)-np.outer(z.conj(),self.A)
        keep=np.flatnonzero(1-abs(self.A))
        R[np.ix_(keep,keep)]-=S
        u=p[:4].reshape(2,2,-1)
        return [abs(b).max() for b in (H,M,R,u[0,1]-u[1,0])]
    def check(self):
        self.res=np.max([self.diagnostics(t) for t in np.linspace(0,self.end,11)],axis=0)
        assert self.res.max()<2e-8,self.res

def magnetic(w,t):
    # Signature of the two axial light pencils in the transverse shear frame.
    y=w.sol(t)
    g,l,B,q,p,D=w.unpack(w.orbit(t))
    dD,dP,L,dV,T=w.rhs(t,y,w.A,'fields')
    H=.5*np.diag(1/g)@(np.diag(g)@J-J@np.diag(g))
    s=(B[0]-B[1])/2
    shear=np.diag([s,-s])
    return (w.f*(T[0,0]-T[1,1])/2+tr(L)*s/2+
       ((B[0]+B[1])/2-B[2])*(tr(left(H,T))+tr(left(shear,L)))/(2*s))/l**.5
def main():
    print('Spatial canonical evolution, forward first variations')
    print('bias l K C dS/d(imag displacement) dS/d(imag momentum) max residual')
    for beta in CASES:
        w=Waves(beta)
        u=w.run(0,small=True,check=True)
        print('Zero-mode fixed-shear cross-check %s %.13f'%(beta,u[0].real))
        for l in (1,2,4,8):
            v=w.run(l,check=True)
            assert abs(v[-1].imag)<1e-12
            c=Omega/4*np.linalg.norm(v[:-1])**2
            d=-v[w.n-1].imag;p=-v[-2].imag
            print('%s %d %.12f %.4f %.10f %.10f <2e-8'%(
                beta,l,v[-1].real,c,d,p))
            if l==2:
                t=.00001
                m0=magnetic(w,t)
                m1=m0[-1]/(w.f*t)
                m2=(m0[-1]+m0[w.n-1]*(-1j*25/(69*l)))/(w.f*t*t)
                assert abs(m1+25/576)<1e-5 and abs(m2-845/5888)<.0001,(m1,m2)
                assert 5900000<c<6000000
                rev=w.run(-l,step=.009,check=True)
                assert np.linalg.norm(rev-v.conj())<1e-11
    print('Both launch signatures passed, first-order 25/576 and quadratic 845/5888 with stated signs')
    print('All cases satisfy Hamiltonian, momentum, symplectic, source and symmetry tests on 11 slices')
    print('Negative l and refined steps agree within 1e-11')
if __name__=='__main__':main()
