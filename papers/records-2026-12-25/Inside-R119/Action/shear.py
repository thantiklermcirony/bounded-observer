"""R119. Four amplitude histories, two shear windows and two held-out windows."""
from decimal import Decimal as D
import check as model
from check import k,ell,step
zero=D(0)
model.q=zero

def histories(h,n,eta,mu,eos,extra,F0):
    # Isotropic fluid initially at mu/V0, plus a free wound b scalar.
    x=model.initial(eta,mu)
    x[6]=F0
    V0=x[0]*x[1]*x[2]
    def dynamics(y):
        a,b,c,A,B,L=y[:6]
        dr=y[12]
        v,rho,alpha=model.flow(y,eta,zero)
        fluid=mu/V0*(V0/(a*b*c))**(1+eos)
        for i in range(3):
            v[3+i]+=model.KAP*((1-eos)*fluid/2+(extra/b**2 if i==1 else 0))/dr
        assert 0<=alpha<1
        return v,rho+fluid+extra/(2*b*b)
    x[3]=(model.KAP*dynamics(x)[1]-x[4]*x[5])/(x[4]+x[5])
    lam=V0*x[12]
    rows={}
    for sign,count in ((-1,2),(1,8*n+12+2)):
        y=x
        for j in range(count+1):
            A,B,L=y[3:6]
            assert abs(A*B+A*L+B*L-model.KAP*dynamics(y)[1])<D('3e-10')
            rows[j*sign]=[y[i] for i in (8,10,14,15)]
            if j<count:
                y=step(y,sign*h,lambda z:dynamics(z)[0])
    return rows,lam

def recover(rows,h,n):
    def d(j,i):
        a,b,c,d,e=(rows[j+l][i] for l in range(-2,3))
        return (a-8*b+8*d-e)/(12*h),(-a+16*b-30*c+16*d-e)/(12*h*h)
    ref=d(0,0)[0]
    def values(j):
        _,u,b,c=rows[j]
        y1,y2=d(j,0)
        p=y2/y1
        u1,u2=d(j,1)
        qb=-d(j,2)[1]/(ell[1]**2*b)
        qc=-d(j,3)[1]/(ell[2]**2*c)
        assert min(qb,qc,u,b,c,y1)>0
        a=1+(u2-p*u1)/(k*k*qb*u)
        f=ref/y1
        w=k*k*qb*u*u
        xi=f*a*qb*qc/p**2
        return (p,xi,k*k*u*u*p/qc,f*(y1*y1+u1*u1-w)/2,(qb/qc).ln(),
                ell[1]**2*qb*b*b-ell[2]**2*qc*c*c,f*(1-a)*w,qb)
    data=[values(j) for j in range(8*n+12+1)]
    xi=data[0][1]
    # An overall h/3, including the Simpson weights below, cancels in each use.
    def window(t):
        acc=[zero]*6
        for j in range(2*n+1):
            p,_,g,z,logq,a,b,c=data[(2*n+4)*t+j]
            s=D(j-n)/n
            v=1-s*s
            weight=D(1 if j in (0,2*n) else 2 if j%2==0 else 4)
            psi=weight*v**6
            first=-12*weight*s*v**5/(n*h)
            second=12*weight*v**4*(11*s*s-1)/(n*h)**2
            acc=[x+y for x,y in zip(acc,(first*p,psi*z-first*xi*g,
                                         -second*logq/2,psi*a,psi*b,psi*c))]
        return acc
    windows=list(map(window,range(4)))
    F=windows[0][0]/windows[0][1]
    avg=[((a+F*b)/c,z/c) for _,_,z,a,b,c in windows]
    (a,x),(b,y)=avg[:2]
    assert abs(a-b)>D('.005')
    kap=(x-y)/(a-b)
    extra=x/kap-a
    held=max(abs(z-kap*(r+extra)) for r,z in avg[2:])
    # Deliberately omit the extra field and train a single coefficient in window 1.
    miss=max(abs(z-x*r/a) for r,z in avg[1:])
    check=max(abs(v[0]/v[1]-F) for v in windows[1:])
    return (F,xi*F,kap,extra),held,miss,check

def test():
    print('Noiseless synthetic trajectories. Only Y, u, w_b, w_c enter the inverse.')
    print(' true kappa  true b   inferred F0     eta/Lambda^2      kappa       b term    residual    omit b')
    for i,(ka,eos,mu,extra,eta,F0) in enumerate([
        ('1.50',zero,'.07','0','6','.40'),('1.05',D(1)/3,'.23','0','2','.52'),
        ('1.30',D(1)/3,'.16','.04','6','.47'),('1.60',D(1),'.04','.06','0','.49')]):
        model.KAP=D(ka)
        model.C=D('.19')+i*D('.01')
        mu,extra,eta,F0=map(D,(mu,extra,eta,F0))
        prev=None
        for n in (20,40,80):
            h=D('.006')/n
            rows,lam=histories(h,n,eta,mu,eos,extra,F0)
            pars,held,miss,check=recover(rows,h,n)
            err=max(held,check,*(abs(x-y) for x,y in zip(pars,(F0,eta/lam**2,model.KAP,extra))))
            if prev is not None:assert 50<prev/err<75
            prev=err
        assert err<D('4e-6') and held<D('1.3e-7')
        assert (miss>D('.10') if extra else miss<D('5e-6'))
        print(f'{ka:>9}  {extra:>6.2f}  {pars[0]:13.8f} {pars[1]:16.8f} {pars[2]:12.8f} {pars[3]:12.8f}  {held:.2E}  {miss:.2E}')
    print('All 12 fits and separate checks passed. Last grid shown. No absolute length supplied.')
if __name__=='__main__':test()
