"""Optional discovery step. Stored integer weights are the actual test."""
from certificate import *
from scipy.optimize import linprog
def design(a,b,eps=0):
    d=np.abs(a[:,::2,:]).sum(axis=(1,2))
    a=a.reshape(len(a),-1)/d[:,None]
    col=np.max(abs(a),axis=1)
    assert np.isfinite(col).all() and max(col)<10
    mat=np.vstack([np.hstack([a,-a]),np.ones((1,2*len(b)))])
    opt=linprog(np.r_[-b,b],A_ub=mat,b_ub=np.r_[-eps*np.ones(len(a)),1],method='highs',options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
    h=opt.x[:len(b)]-opt.x[len(b):]
    return h
def train(columns,objective,e=4.e-5):
    norm=np.abs(columns[:,::2,:]).sum(axis=(1,2))
    data=columns.reshape(len(columns),-1)/norm[:,None]
    selected=np.arange(0,len(columns),max(1,len(columns)//1400))
    for i in range(12):
        h=design(columns[selected],objective,e)
        response=data@h
        bad=np.where(response>-.98*e)[0]
        if len(bad)==0:return h
        if len(bad)>800:bad=bad[np.argsort(-response[bad])[:800]]
        selected=np.unique(np.r_[selected,bad])
    raise ValueError("refine the selection")

if __name__=='__main__':
    bs=np.linspace(.4,40.,397)
    src=build(bs,[10600],28,2.e-7,grid0)
    n,p=project(bs,src,grid0,8)
    hh=train(p[:,0]/s,(u/s).ravel())
    print('controls',hh@(y/s).ravel(),hh@(u/s).ravel())
    print(np.rint(hh*1e9).reshape(3,-1).T.astype(int))
