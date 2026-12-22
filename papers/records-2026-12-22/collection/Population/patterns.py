"""Finite populations, correlation shapes, and fixed-geometry survey screens."""
from pair import *
import survey
from scipy.stats import chi2
from scipy.special import roots_legendre

labels=['per log','per k','per state','smooth10','edge15','edge14','edge13','edge12','edge10','edge8']
def spectra(n):
    k=np.sqrt(w*n*(n+2.))
    a=priors(n)
    p=np.vstack([a[[0,1,2,4]],*[k*k*(k<=cut) for cut in [15,14,13,12,10,8]]])
    return p/p.sum(axis=1)[:,None]

def fit(s,data,cov,pattern,degree=3):
    # Least squares with a free smooth nuisance background and positive scale.
    BG=np.column_stack([((s-100)/50)**i for i in range(degree+1)])
    L=np.linalg.cholesky(cov)
    Q=np.linalg.qr(np.linalg.solve(L,BG),mode='reduced')[0]
    def subtract(z):
        t=np.linalg.solve(L,z)
        return t-Q@(Q.T@t)
    r=subtract(data)
    z=subtract(pattern)
    scale=max(0.,r@z/(z@z))
    residual=r-z*scale
    return scale,r@r,residual@residual
def bins(s,z,count=4):
    nodes,weights=roots_legendre(count)
    r=s[:,None]+2.5*nodes
    values=weights*r**2
    return (r/survey.projection(z)[2]).ravel(),values/values.sum(axis=1)[:,None]
def features(v,d):
    imax=np.where((np.diff(v)[:-1]>0)&(np.diff(v)[1:]<0))[0]+1
    return [(d[j],v[j]/v[0]) for j in imax if .48<d[j]<1.55]

def evaluate(h=70,step=.003,rtol=2.e-10,bin_count=4,full=True):
    n=modes(h)
    ps=spectra(n)
    sv=list(survey.load())
    d=np.arange(0,1.601,.002)
    stops=(1060.,1.61,1.51,1.38,1.) if full else (1060.,1.51,1.)
    x,df,z,p=reference(n,stops,step,rtol)
    out=[]
    fits=[]
    for y in stops:
        G=gram(x,df,z,p,y)
        if y in (1060.,1.):
            out.append(corr(n,d,[G],ps)[0])
        else:
            red,alpha,sig,s,data,cov=min(sv,key=lambda t:abs(t[0]+1-y))
            assert abs(y-red-1)<1.e-10
            grid,b=bins(s,red,bin_count)
            raw=corr(n,np.r_[0,grid],[G],ps)[0]
            su=[]
            for row in raw:
                f=(row[1:].reshape(b.shape)*b).sum(axis=1)/row[0]
                amp,base,q=fit(s,data,cov,f)
                _,B,_=survey.contrasts(s,f,cov,102.5,3)
                su.append([red,base,q,amp,*B,fit(s,data,cov,f,2)[2],fit(s,data,cov,f,4)[2]])
            fits.append(su)
    return n,d,np.array(out),np.array(fits)

def main():
    n,d,cs,stats=evaluate()
    print('Active degrees %d, range %d..%d, spacing 70'%(len(n),n[0],n[-1]))
    for y,table in zip([1060,1],cs):
        print('y=%d, covariance at zero, then normalized at r=0.85,1,1.15; local maxima in (0.48,1.55)'%y)
        for label,row in zip(labels,table):
            f=features(row,d)
            print('%10s %10.7f %10.6f %10.6f %10.6f   '%(label,row[0],*(row[[425,500,575]]/row[0]))+' '.join('%.3f'%e[0] for e in f))
    for block in stats:
        print('z=%.2f  cubic-only chi2 %.4f  full radial range, all 21 bins'%tuple(block[0,:2]))
        print('label       cubic+shape  amplitude    B         L          R           Q     deg2fit deg4fit')
        for label,r in zip(labels,block):
            print('%10s %10.3f %10.5g %10.6f %10.6f %10.6f %10.6f %7.2f %7.2f'%((label,)+tuple(r[2:])))
    print('Minimum chi2 with shape by redshift',np.round(stats[:,:,2].min(axis=1),4))
    print('Upper tail reference at minimum with 17 df',np.round(chi2.sf(stats[:,:,2].min(axis=1),17),10))
    n2,d2,cs2,t2=evaluate(35,.002,5e-11,7,False)
    print('Double population and smaller knots. Max change in normalized curves by label')
    print(' '.join('%.6g'%t for t in np.max(abs(cs/cs[:,:,[0]]-cs2/cs2[:,:,[0]]),axis=(0,2))))
    print('Change in cubic-plus-shape chi2, middle redshift')
    print(' '.join('%.5f'%t for t in t2[0,:,2]-stats[1,:,2]))
    print('Peak lists today for the three highest hard edges with finer spacing')
    for v in cs2[1,4:7]:
        print(' '.join('%.3f'%e[0] for e in features(v,d)))
if __name__=='__main__':main()
