"""One prescribed conserved test population across three effective redshifts."""
from ceiling import survey
import floor
import numpy as np
def templates(j,n,m=16):
    z,_,_,s,y,V=list(survey.load())[j]
    d=survey.projection(z)[2]
    k=(np.array(n)+1)*np.sqrt(1.e-7)
    nodes,wt=np.polynomial.legendre.leggauss(m)
    bins=s[:,None]+2.5*nodes
    measure=wt*bins**2
    dist=bins/d
    T=np.sinc(dist[:,:,None]*k/np.pi)/np.sinc(dist[:,:,None]*np.sqrt(1.e-7)/np.pi)
    K=np.sum(T*measure[:,:,None],axis=1)/measure.sum(axis=1)[:,None]
    H=np.column_stack([((s-100)/50)**i for i in range(4)])
    U=np.linalg.cholesky(V)
    X=np.linalg.solve(U,H)
    P=np.linalg.qr(X,mode='complete')[0][:,4:].T@np.linalg.inv(U)
    return P@y, P@K, P

from fractions import Fraction as F
from ceiling import A,C,W,hi,Y,CAP,X
def certificate():
    # b >= 3. Gronwall bound on a*R. Large-frequency standing data only.
    assert hi*Y<F('1.903')**2 and A<F('.029')**2
    assert (2*F('1.903')+F('.029'))/3<F('1.28')
    assert 1+((F('1.903')+F('.029'))/3)**2<F('1.2')**2
    p=F(1)
    series=F(1)
    for j in range(1,15):
        p=p*F('1.28')/j
        series+=p
    assert series+p/8<F('3.6') # successive ratios after p below 1/10
    assert 9/W>9486**2
    m=F('1.2')*F('3.6')*F('1.75')/Y
    e=m*(1+F(108,9486))
    assert e<F('.00074')
    g=F('8e-8')
    assert F(4,5)*e**2/(9486**2-3)<g**2
    q=F('.001')
    assert 108*g<q and F(4,3)*e**2<(q-108*g)**2
    B=(X*g/2+q*X**2/6)/(1-X**2/6)
    eps=F('4e-8')
    assert 2*B+3*g/92+2*X*g<eps
    # b < 3. Small variation in physical radius across bin.
    t=F('3.34')
    assert (9+W)*F(100,90)**2<t*t
    a=F(1,40)
    L=sum(floor.WEIGHTS[0])/F(10000)
    assert min(floor.WEIGHTS[0])>0
    uniform=L*(t/20)**4/5
    reweight=110*t/2*(4*a*a/3+4*a**3)
    curve=110*(1/(1-F('0.0006')**2/6)-1)
    low=uniform+reweight+curve+110*(2*CAP+CAP**2)
    assert low<F('.4')
    _,lhs,top=floor.certificate(0,details=True)
    high=top+110*(2*eps+eps**2)
    lower=lhs/max(low,high)
    assert lower>F('0.0239266')
    print('Low and high frequency ceilings with propagation: %.8f, %.8f'%(float(low),float(high)))
    print('Common variance > 0.0239266')
    return eps,lower

def table():
    n=floor.DEGREES[0]
    v=np.array(floor.POWER[0])/1.e6
    rows=[]
    for j in range(3):
        y,K,P=templates(j,n)
        r=y-K@v
        # max norm of arbitrary whitened optical correction in this population
        error=np.linalg.norm(P,'fro')*np.sqrt(21)*(8e-8+16e-16)*sum(v)
        z,_,_,s,d,V=list(survey.load())[j]
        h=survey.projection(z)[2]
        bins=s[:,None]+2.5*np.polynomial.legendre.leggauss(16)[0]
        wt=np.polynomial.legendre.leggauss(16)[1]*bins**2
        theta=bins/h*np.sqrt(1e-7)
        curve=(np.sinc(np.outer(theta,np.array(n)+1)/np.pi).reshape(21,16,3)@v)/np.sinc(theta/np.pi)
        model=np.sum(curve*wt,axis=1)/wt.sum(axis=1)
        pred=d-V@P.T@r
        assert np.linalg.norm(P@(pred-model))<1e-10
        assert abs(np.linalg.norm(np.linalg.solve(np.linalg.cholesky(V),d-pred))-np.linalg.norm(r))<1e-10
        scores=[np.linalg.norm(y-K@(v*keep)) for keep in 1-np.eye(3)]
        rows.append([float(z),float(np.linalg.norm(r)),float(error),s.tolist(),(d*1000).tolist(),
                     (np.sqrt(V.diagonal())*1000).tolist(),(pred*1000).tolist(),scores])
    return rows
if __name__=='__main__':
    eps,lower=certificate()
    v=np.array(floor.POWER[0])/1.e6
    print('One frozen variance %.6f, rms %.8f, ratio to lower bound %.7f'%(sum(v),np.sqrt(sum(v)),sum(v)/float(lower)))
    assert sum(v)<1.007*float(lower)
    print('z       residual    max extra    omit n1    omit n2    omit n3')
    for j,line in enumerate(table()):
        z,r,dr=line[:3]
        y,K,_=templates(j,floor.DEGREES[0],32)
        assert abs(np.linalg.norm(y-K@v)-r)<1e-10
        assert r+dr<6
        print('%.2f    %.7f   %.7f    %.5f    %.5f    %.5f'%((z,r,dr)+tuple(line[-1])))
    print('All three use the same powers, with a separate cubic per survey sample.')
