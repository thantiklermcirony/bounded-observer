"""Hamilton shape relation with unknown inner integral and passive evolution."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Structure'))
import growth
import anisotropy as sky
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import chi2

def ratio(beta):
    return (4*beta/3+4*beta**2/7)/(1+2*beta/3+beta**2/5)
def prepare(raw,limit=50,shift=0,centre=False):
    m,q,S=sky.compress(raw,shift)
    use=np.flatnonzero(sky.CENTRE>limit)
    z=np.r_[use,use+24]
    V=S[np.ix_(z,z)]
    r=sky.CENTRE[use]
    a,b=r-2.5,r+2.5
    vol=b**3-a**3
    k=1/r**3 if centre else 3*np.log(b/a)/vol
    T=k[:,None]*(np.diag(a**3)-np.tril(np.tile(vol,(len(r),1)),-1))
    # T on a constant is a pure core. The inner integral must cancel.
    assert np.allclose(T@np.ones(len(r)),k*a[0]**3)
    return m[use],q[use],V,T,k
def evaluate(sample,R):
    m,q,V,T,k=sample
    H=R*T
    M=np.column_stack((-H,np.eye(len(m))))
    cov=M@V@M.T
    r=q-H@m
    core=-(k@np.linalg.solve(cov,r))/(k@np.linalg.solve(cov,k))
    pred=H@m-k*core
    score=sky.chisquare(q-pred,cov)
    return score,core,pred
def fit(sample,g):
    return minimize_scalar(lambda b:evaluate(sample,ratio(b))[0],
                           method='bounded',bounds=(0,2*g),options={'xatol':1e-10}).x
def report():
    data=list(sky.read_data())
    d,v,_=growth.predictions(np.array([z for z,_ in data]))
    f=v/d
    samples=[prepare(raw) for _,raw in data]
    exact=fit(samples[0],f[0])
    B=v[0]/exact-d[0]
    print('Piecewise constant monopole. Free s^-3 core in every row.')
    print('First sample beta %.6f gives B %.6f. No cross-sample test probability.'%(exact,B))
    print('z       D        Dprime    beta     ratio    frozen*  unbiased  passive  own_min  own_beta   core    p_ref')
    for j,sample in enumerate(samples):
        beta=v[j]/(d[j]+B)
        own=fit(sample,f[j])
        zero=evaluate(sample,0)[0]
        one=evaluate(sample,ratio(f[j]))[0]
        alt=evaluate(sample,ratio(own))[0]
        score,core,pred=evaluate(sample,ratio(beta))
        direct=sample[1]@np.linalg.solve(sample[2][len(pred):,len(pred):],sample[1])
        print('%.2f  %.6f %.6f %.6f %.6f  %7.3f %7.3f %7.3f %7.3f  %.6f %8.1f %.5f'%
            (data[j][0],d[j],v[j],beta,ratio(beta),zero,one,score,alt,own,core,chi2.sf(score,len(pred)-1)))
        print('Strict zero quadrupole %.4f. Predicted quadrupole x 1000:'%direct,
              ' '.join('%.3f'%a for a in pred*1000))
    print('Controls. Fit B in sample 1 in each case, hold it fixed for 2,3.')
    for limit,shift,centre in [(50,-1,False),(50,1,False),(50,0,True),(25,0,False),(75,0,False)]:
        tests=[prepare(raw,limit,shift,centre) for _,raw in data]
        offset=v[0]/fit(tests[0],f[0])-d[0]
        values=[evaluate(t,ratio(v[j]/(d[j]+offset)))[0] for j,t in enumerate(tests)]
        print('%d shift %+d centres=%d  B=%7.4f dim=%d  scores: %.3f %.3f %.3f'%
              ((limit,shift,centre,offset,len(tests[0][0])-1)+tuple(values)))

def anchored(raw,small=1):
    m,q,V=sky.compress(raw)
    # A direct proxy from the first 25 one-unit bins. Its covariance
    # with the other 48 values is not available here.
    i=np.arange(1.,26.)
    core=small*((i**3-(i-1)**3)@raw[0][:25])
    r=sky.CENTRE
    a,b=r-2.5,r+2.5
    vol=b**3-a**3
    k=3*np.log(b/a)/vol
    U=k[:,None]*(np.diag(a**3)-np.tril(np.tile(vol,(24,1)),-1))
    C50=core+vol[:5]@m[:5]
    assert abs(C50-(core+sum(vol[:5]*m[:5])))<1e-9
    return m,q[5:],V,U[5:],k[5:],core,C50
def fixed(sample,beta):
    m,q,V,T,k,core,_=sample
    R=ratio(beta)
    H=np.column_stack((-R*T,np.eye(24)[5:]))
    cov=H@V@H.T
    pred=R*(T@m-k*core)
    return sky.chisquare(q-pred,cov),pred
def unitfit(sample):
    grid=np.linspace(0,2,201)
    obj=lambda b:fixed(sample,b)[0]
    j=np.argmin([obj(b) for b in grid])
    assert 0<j<len(grid)-1
    return minimize_scalar(obj,method='bounded',bounds=(grid[j-1],grid[j+1]),
                             options={'xatol':1e-10}).x
def curves(scale=1):
    data=list(sky.read_data())
    d,v,_=growth.predictions(np.array([z for z,_ in data]))
    sam=[anchored(raw,scale) for _,raw in data]
    B=v[0]/unitfit(sam[0])-d[0]
    out=[]
    for i,sample in enumerate(sam):
        beta=v[i]/(d[i]+B)
        score,pred=fixed(sample,beta)
        z=float(data[i][0])
        row=[z,float(B),float(beta),float(score),float(unitfit(sample)),
             float(fixed(sample,v[i]/d[i])[0]),float(sample[-2]),float(sample[-1]),
             (pred*1000).tolist()]
        out.append(row)
    return out
def anchor_report():
    print('Measured inner monopole, conditional scores using all 48 covariance rows.')
    print('scale   z       B      beta   score    ownBeta   unbiased     core25    core50')
    for scale in (1,.75,1.25,0):
        for row in curves(scale):
            print('%.2f  %.2f  %.5f  %.5f  %7.3f   %.5f    %7.3f    %7.2f   %8.2f'%tuple([scale]+row[:-1]))
            if scale==1:
                print('Conditional quadrupole x 1000:',' '.join('%.4f'%w for w in row[-1]))
if __name__=='__main__':
    report()
    anchor_report()

def forward():
    data=list(sky.read_data())
    d,v,_=growth.predictions(np.array([z for z,_ in data]))
    sample=[anchored(raw) for _,raw in data]
    m,_,V,T,k,core,_=sample[0]
    offset=v[0]/unitfit(sample[0])-d[0]
    bD=d+offset
    a0=bD**2+(2/3)*bD*v+v**2/5
    a2=(4/3)*bD*v+(4/7)*v**2
    out=[]
    for j,(z,raw) in enumerate(data):
        # No monopole or core from sample j>0 enters its predictions.
        ratio0=a0[j]/a0[0]
        ratio2=a2[j]/a0[0]
        L=np.vstack((ratio0*np.eye(24)[5:],ratio2*T))
        pred=L@m-np.r_[np.zeros(19),ratio2*k*core]
        mj,qj,Cj,*_=sample[j]
        ij=np.r_[5:24,29:48]
        obs=np.r_[mj[5:],qj]
        cov=Cj[np.ix_(ij,ij)]
        if j==0:assert np.max(abs(pred[19:]-fixed(sample[0],unitfit(sample[0]))[1]))<1.e-14
        diff=obs-pred
        total=cov+L@V[:24,:24]@L.T
        def stats(s):return float(sky.chisquare(diff[s],total[s,s]))
        scores=[stats(slice(None,19)),stats(slice(19,None)),stats(slice(None))]
        out.append([float(z),float(ratio0),float(ratio2),*scores,(pred[:19]*1000).tolist(),(pred[19:]*1000).tolist()])
    return out
if __name__=='__main__':
    print('First-sample template transfer. No data from targets used in mean curves.')
    print('z    a0/a01    a2/a01   block metric: m, q, joint (cross-sample covariance unknown)')
    for row in forward()[1:]:
        print('%.2f  %.6f  %.6f  %8.4f %8.4f %8.4f'%tuple(row[:6]))
        print('Transferred monopole x 1000:',' '.join('%.4f'%v for v in row[-2]))
        print('Transferred quadrupole x 1000:',' '.join('%.4f'%v for v in row[-1]))
