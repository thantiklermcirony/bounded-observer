"""Design a counterexample AFTER examining both halves. No holdout claim."""
from wider import *
import survey as sv
from transport import chi
U,Lc=np.loadtxt('control.txt')[:,1:].T.reshape(2,3,-1)
s=Err
u=U
from scipy.optimize import least_squares
def funcs(b,spec,anchor=chi):
    out=np.zeros((len(b),7,sum(t for j,t in spec)))
    k=0
    for j,width in spec:
        d=anchor*np.arange(1,width+1)/width
        a=b[:,None]*d
        out[:,j,k:k+width]=np.sin(a) if j in (1,2,3) else np.cos(a)-1
        k+=width
    return out
def trial(p,b,spec,target=u,anchor=chi,base=None,ridge=0.,boost=0.):
    f=funcs(b,spec,anchor)
    base=np.broadcast_to(np.eye(7)[0],(len(b),7)) if base is None else base
    fb=np.concatenate([base[:,:,None],f],axis=2)
    samples=(p/s).reshape(len(b),7,7,189)
    ix=np.argmax(abs(fb[-1]),axis=0)
    ix[0]=0
    coeff=fb[:,ix,np.arange(len(ix))]
    M=np.empty((189,len(ix),len(ix)))
    for i in range(len(ix)):
        for j in range(i+1):
            M[:,i,j]=M[:,j,i]=(coeff[:,i]*coeff[:,j])@samples[:,ix[i],ix[j]]
    import survey as sv
    Rg=sv.columns()[:,:,1]
    Vt=np.sqrt(np.loadtxt('../Imprint/plasma.txt',skiprows=12)[:,4]/sv.base)
    v=(Rg*base[0]).sum(axis=1)
    U=np.einsum('nj,njr->nr',Rg,funcs(sv.ks*SV,spec,anchor))
    W=boost/Vt
    def obj(z):
        a=np.r_[1.,z]
        return np.r_[(M@a)@a-(target/s).ravel(),ridge*z,(v+U@z-Vt)*W]
    def grad(z): return np.vstack([2*(M[:,1:]@np.r_[1.,z]),ridge*np.eye(len(z)),U*W[:,None]])
    sol=least_squares(obj,np.zeros(f.shape[2]),jac=grad,max_nfev=600,ftol=1.e-11)
    z=sol.x
    state=base+f@z
    vals=(obj(z)[:189].reshape(3,63)*s+target)
    return z,state,vals

refits=[('rest4',[0,4,5],4),('move4',[0,1,2],4),('joint3',[0,1,2,4,5],3)]
def generate(n,p):
    for name,fields,degree in refits:
        spec=[(j,degree) for j in fields]
        z,state,_=trial(p,frequencies(n),spec,ridge=.01,boost=50)
        print(name,' '.join('%.9f'%d for d in z))
def readfit():
    rows=[]
    for (name,fields,degree),row in zip(refits,(here/'refit.txt').read_text().splitlines()):
        assert name==row.split()[0]
        rows.append(([(j,degree) for j in fields],np.array(row.split()[1:],dtype=float)))
    assert len(rows)==len(refits)
    return rows
def fresh(b):
    fits=readfit()
    return np.stack([np.eye(7)[0]+funcs(b,spec)@val for spec,val in fits],axis=1)
if __name__=='__main__':
    bs=np.linspace(.4,40.,397)
    z=collect(bs)
    generate(*wider(bs,z))
