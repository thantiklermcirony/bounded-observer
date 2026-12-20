"""One fixed coherent port. No matrix, wave speeds or other channels are
passed into reconstruct(). The local dimension cap and range are supplied.
The constructed worlds are synthetic. Signed amplitudes, not intensities.
"""
import numpy as np
import math,csv
from delay import delay


def hidden(l,r,phase=-1):
    a=np.sqrt([r,0,1-r])
    b=np.sqrt([0,l,1-l])
    A=np.outer(a,a)
    B=np.outer(b,b)
    D=np.diag([1,1,phase])
    eye=np.eye(3)
    return {-1:D@(eye-A)@B,0:D@((eye-A)@(eye-B)+A@B),1:D@A@(eye-B)}


def delayed(d,nu,balanced=False):
    W={x:np.zeros((d,d)) for x in [-1,0,1]}
    for i,j,x,v in delay(d,nu,balanced): W[x][j,i]+=float(v)
    return W


def record(W,v,T):
    states={0:v}
    out=[]
    for t in range(T+1):
        assert abs(sum(np.vdot(z,z) for z in states.values())-1)<1.e-11
        out.append({x:np.vdot(v,z) for x,z in states.items()})
        step={}
        for x,z in states.items():
            for u,m in W.items(): step[x+u]=step.get(x+u,0)+m@z
        states=step
    return out


def wave(records,z):
    return np.array([sum(z**x*a for x,a in layer.items()) for layer in records])


def gram(m,t):
    i=np.arange(t+1)
    a=i[None,:]-i[:,None]
    return np.where(a>=0,m[abs(a)],np.conj(m[abs(a)]))


def rebuild(m,tol=1.e-10):
    # Seek first dependence of [v, Wv, ..., W^m v].
    for j in range(1,len(m)):
        G=gram(m,j)
        if np.linalg.eigvalsh(G)[0]<tol:
            R=G[:-1,:-1]
            cond=np.linalg.cond(R)
            a=np.linalg.solve(R,G[:-1,-1])
            return np.r_[-a,1.],cond
    raise ValueError("No plateau at the recorded depth")


def reconstruct(records,reach=1):
    d=len(records)-1
    # All phases here are evaluations of the SAME spatial Laurent records.
    # Prefer well-conditioned phases of maximum reachable dimension.
    data=[]
    for k in 2*np.pi*(np.arange(64)+.317)/64:
        z=np.exp(1j*k)
        c,cond=rebuild(wave(records,z))
        data.append((z,c,cond))
    m=max(len(c)-1 for z,c,k in data)
    good=[(z,c,k) for z,c,k in data if len(c)==m+1 and k<1.e6]
    assert len(good)>2*m*reach
    z,coeff,condition=zip(*good)
    powers=np.arange(-m*reach,m*reach+1)
    M=np.array(z)[:,None]**powers
    co,_,rank,_=np.linalg.lstsq(M,coeff,rcond=None)
    # Rows in increasing Laurent exponents, columns in increasing powers y.
    assert rank==len(powers)
    err=np.max(abs(M@co-coeff))
    y=np.arange(m+1)
    def deriv(xp,yp):
        fx=np.prod([powers-i for i in range(xp)],axis=0) if xp else np.ones(len(powers))
        fy=np.prod([y-i for i in range(yp)],axis=0) if yp else np.ones(len(y))
        val=fx@co@fy
        assert abs(val.imag)<1.e-7
        return val.real
    assert max(abs(deriv(i,j)) for i,j in [(0,0),(0,1),(1,0)])<1.e-7
    YY=deriv(0,2)
    assert abs(YY)>1.e-4
    tau=-2*deriv(1,1)/YY
    prod=deriv(2,0)/YY
    roots=np.sort(np.roots([1.,-tau,prod]))
    assert np.isrealobj(roots) and roots[0]<0<roots[1]
    return dict(rank=m,left=roots[0],right=roots[1],drift=tau,
                fit_error=err,phases=len(good),cond=max(condition))


def test_delay():
    for d in (3,4,5,6,8,12,16):
        v=np.eye(d)[0]
        for balanced in [False,True]:
            if d==3 and balanced: continue
            for nu in (0,1):
                dat=record(delayed(d,nu,balanced),v,d)
                r=reconstruct(dat)
                expected=nu*(-7/25 if balanced else 1)/(d-1-balanced)
                assert r['rank']==d and abs(expected-r['drift'])<2.e-8
                print(d,balanced,nu,round(r['drift'],10),f"error {abs(expected-r['drift']):.3g}")


def source(t,eta):
    n0=.2
    u=-.08*t
    g=math.sqrt(.9**2-.08**2+u*u)
    n=n0*g/.9
    z=n/(1+2*n)
    tr=-eta*u*(2*z*(1-z)*u*u/g+3*z*g)
    det=2*z*(eta*(1+2*z)*u*u-1)
    left,right=np.sort(np.roots([1.,-tr,det]))
    return hidden(-left,right),left,right


def star():
    rows=[]
    readings=[]
    estimates=[]
    X,W=np.polynomial.legendre.leggauss(4)
    # Both signs of the structural control have a third channel.
    # Use the same unequal port weights for both endpoints and every state.
    v=np.array([.8,.6,0])
    for eta in (0.,8.):
        for t,w in zip((1+X)/2,W/2):
            model,l,r=source(t,eta)
            raw=record(model,v,3)
            for j,entry in enumerate(raw):
                for x,m in entry.items():
                    readings.append(dict(eta=eta,s=t,tick=j,site=x,amplitude=m))
            res=reconstruct(raw)
            assert res['rank']==3
            error=max(abs(res['left']-l),abs(res['right']-r))
            assert error<1.e-8
            rows.append(dict(eta=eta,s=t,weight=w,**res,truth_left=l,truth_right=r,speed_err=error))
        f=-.28*.08**2/.9*sum(vv['s']*vv['weight']*vv['drift'] for vv in rows if vv['eta']==eta)
        gap=f/(-.04*-.08)
        print('eta',eta,'work defect from port',f,'fraction',gap,'target',-eta*.08**2)
        assert abs(gap+eta*.08**2)<1.e-9
        estimates.append(gap)
    print('largest speed error',max(x['speed_err'] for x in rows))
    for name,data in [('source',readings),('recovered',rows)]:
        with open(name+'.csv','w',newline='') as f:
            w=csv.DictWriter(f,list(data[0]))
            w.writeheader()
            w.writerows(data)


if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    test_delay()
    star()
    print('PASS  Coherent data through tick d. Models have no measurement noise.')
