from pathlib import Path
import sys, numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Departure'))
import evolve as e
Y=10600.
Y0=1.e6
h=(e.A+e.C+e.R)**.5*2997.92458/e.RD
def eta(y):return 2./(y*(np.sqrt(e.R+e.C/y)+np.sqrt(e.R)))
chi=eta(Y)-eta(Y0)
coeff=[np.array(row.split()[1:],dtype=float).reshape(3,-1) for row in Path('../Flow/longer.txt').read_text().splitlines()]
def weights(b,v):
    m=v.shape[1]
    return v@(np.cos(np.arange(1,m+1)*b*chi/m)-1)+np.array([1.,0.,0.])
def prep(b,n,v):
    ad,ep,ec=weights(b,v)
    st=e.seed(Y,b,n)*ad
    st[1]+=3*ec
    st[3]+=3*ep
    st[7]+=ep
    st[8+n]-=((3*e.B+4*e.G*Y)*ep+3*e.C0*ec)/(4*e.N*Y)
    return st
def relative(b,y=3.34,n=40,tol=1.e-9):
    d,p=e.matrix(b,e.W,n)
    args=(b,e.W,d,p,e.opacity,True)
    for i,st in enumerate([e.seed(Y0,b,n),*[prep(b,n,v) for v in coeff]]):
        for start,end,method in [(Y if i else Y0,1500.,'BDF'),(1500.,y,'DOP853')]:
            sol=e.solve_ivp(e.rhs,(-e.log(start),-e.log(end)),st,args=args,method=method,rtol=tol,atol=tol*1.e-3,t_eval=[-e.log(end)])
            assert sol.success
            st=sol.y[:,-1]
        P,D,uc,ub,err,*_=e.check(y,b,n,st)
        H=np.sqrt(e.A/y**2+e.C*y+e.R*y*y)
        Db=st[3]+3*H*st[4]/b
        U=(e.C0*uc+e.B*ub)/e.C
        power=e.AS*(b/(.05*e.RD))**(e.NS-1)*D*D
        yield D,ub,Db
def main():
    stored=np.loadtxt('transfer.txt')
    powers=[]
    for b in [18.,24.,32.]:
        q=stored[stored[:,0]==b,1:].reshape(3,4)[:,:3]
        alt=np.array(list(relative(b)))
        err=abs(alt/q-1).max()
        assert err<5.e-5
        v=e.AS*(b/(.05*e.RD))**(e.NS-1)*alt[:,0]**2
        z=2*np.pi**2*v/(b/e.RD/h)**3
        print('b %d max relative drift %.6g powers'% (b,err),*('%.7f'%k for k in z))
        powers.append(z)
    a,t,c=powers
    print('three-scale ratios',*('%.8f'%k for k in t/np.sqrt(a*c)))
if __name__=='__main__':main()
