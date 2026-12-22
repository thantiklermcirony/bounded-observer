"""Select analytic preparations on orders 90 to 989, without the new band powers."""
from basis import *
from scipy.optimize import least_squares
def funcs(b,spec,anchor=3.):
    x=b/H
    c=x**2/(1+(x/anchor)**2)
    wave=np.sqrt(c)
    out=np.zeros((len(x),7,sum(t for j,t in spec)))
    k=0
    for j,width in spec:
        for r in range(width):
            out[:,j,k]=((c/4)**r)*(wave if 1<=j<=3 else c)
            k+=1
    return out
def trial(p,b,spec,target=u,anchor=3.,ridge=.01):
    f=funcs(b,spec,anchor)
    base=np.broadcast_to(np.eye(7)[0],(len(b),7))
    fb=np.concatenate([base[:,:,None],f],axis=2)
    samples=(p/s).reshape(len(b),7,7,90)
    ix=np.argmax(abs(fb[-1]),axis=0)
    ix[0]=0
    coeff=fb[:,ix,np.arange(len(ix))]
    M=np.empty((90,len(ix),len(ix)))
    for i in range(len(ix)):
        for j in range(i+1):
            M[:,i,j]=M[:,j,i]=(coeff[:,i]*coeff[:,j])@samples[:,ix[i],ix[j]]
    def obj(z):
        a=np.r_[1.,z]
        return np.r_[(M@a)@a-(target/s).ravel(),ridge*z]
    def grad(z): return np.vstack([2*(M[:,1:]@np.r_[1.,z]),ridge*np.eye(len(z))])
    sol=least_squares(obj,np.zeros(f.shape[2]),jac=grad,max_nfev=600,ftol=1.e-11)
    z=sol.x
    state=base+f@z
    vals=(obj(z)[:90].reshape(3,30)*s+target)
    return z,state,vals

# label, constituent amplitudes, number of coefficients in each
cases=[
 ('power',[0],3),
 ('relative',[0,1,2],3),
 ('bulk',[0,3],3),
 ('split',[0,4,5],3),
 ('fixed',[1,2,4,5],3),
 ('mixed',[0,1,2,4,5],3)]
def fit(n,p):
    b=frequencies(n)
    for name,fields,depth in cases:
        spec=[(j,depth) for j in fields]
        z,st,band=trial(p,b,spec)
        print(name,' '.join('%.8f'%val for val in z))
def states(b):
    zlist=[np.broadcast_to(np.eye(7)[0],(len(b),7))]
    coef=(here/'parameters.txt').read_text().splitlines()
    assert len(coef)==len(cases)
    for (name,fields,depth),line in zip(cases,coef):
        spec=[(j,depth) for j in fields]
        assert line.split()[0]==name
        a=np.array(line.split()[1:],dtype=float)
        zlist.append(zlist[0]+funcs(b,spec)@a)
    return np.stack(zlist,axis=1)
if __name__=='__main__':
    bs,z,n,p=make()
    fit(n,p)
