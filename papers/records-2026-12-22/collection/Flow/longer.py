"""Counterexample after enlarging the band. The preparation uses zero velocities."""
from refit import *
ids=[0,4,5]
def data(n,p,nt,pt):
    return np.r_[frequencies(n),frequencies(nt)],np.concatenate([p[:,ids][:,:,ids],pt])
def formulas(b,degree,a=chi):
    d=np.arange(1,degree+1)*a/degree
    return np.cos(b[:,None]*d)-1.
def expand(b,z,a=chi):
    f=formulas(b,len(z)//3,a)
    return f@z.reshape(3,-1).T+np.array([1.,0.,0.])
def model(b,p,degree,a=chi,ridge=.01,boost=50.):
    fields=np.r_[0,np.repeat(np.arange(3),degree)]
    f=np.column_stack([np.ones(len(b)),np.tile(formulas(b,degree,a),3)])
    mat=np.empty((189,len(fields),len(fields)))
    for i in range(len(fields)):
        for j in range(i+1):
            mat[:,i,j]=mat[:,j,i]=(((f[:,i]*f[:,j])@p[:,fields[i],fields[j]].reshape(len(b),-1))/Err.ravel())
    Vt=np.sqrt(np.loadtxt(here.parent/'Imprint/plasma.txt',skiprows=12)[:,4]/sv.base)
    ft=np.column_stack([np.ones(8),np.tile(formulas(sv.ks*SV,degree,a),3)])
    G=ft*sv.columns()[:,ids,1][:,fields]/Vt[:,None]
    def obj(z):
        c=np.r_[1.,z]
        return np.r_[(mat@c)@c-(U/Err).ravel(),ridge*z,boost*(G@c-1)]
    def grad(z):return np.vstack([2*(mat[:,1:]@np.r_[1.,z]),ridge*np.eye(len(z)),boost*G[:,1:]])
    sol=least_squares(obj,np.zeros(3*degree),jac=grad,max_nfev=500,ftol=1.e-11)
    z=sol.x
    return z,obj(z)[:189].reshape(3,63),G@np.r_[1.,z]

def output(n,p,nt,pt):
    b,q=data(n,p,nt,pt)
    for d in [4,6]:
        z,r,v=model(b,q,d,ridge=.2)
        print('cos'+str(d),' '.join('%.9f'%t for t in z))
def values(b):
    return np.stack([expand(b,np.array(row.split()[1:],dtype=float)) for row in
                (here/'longer.txt').read_text().splitlines()],axis=1)
def tail():
    from audit import grid2
    b=np.linspace(40.,80.,401)
    src=collect(b,ids,n=32,tol=1.e-7,grid=grid2)
    return wider(b,src,grid2)
if __name__=='__main__':
    bs=np.linspace(.4,40.,397)
    output(*wider(bs,collect(bs)),*tail())
