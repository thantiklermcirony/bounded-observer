"""Independent dense matrix replay and analytic estimates for the clock."""
from forecast import *
from finite import solve
from sham import energy

def dense(k,fault,repair,L,R,w):
    n=np.arange(-L,L+1)
    width=w/4
    B=tensor(np.array([[1.,1.],[1.,-1.]])/sqrt(2),I,I)
    E=np.diag(np.repeat([sqrt(k+16),sqrt(k+256)],4))
    H=np.kron(np.diag(n+L),np.eye(8)).astype(complex)+np.kron(np.eye(len(n)),E)
    d=n[None,:]-n[:,None]
    for j,gates in enumerate(packets(fault,repair)):
        for i,g in enumerate(gates):
            a=(j+1)*T-w/2+i*width
            b=a+width
            v=np.full(d.shape,width,dtype=complex)
            ind=d!=0
            t=1j*d[ind]
            v[ind]=(np.exp(t*b)-np.exp(t*a))/t
            H+=np.kron(v/(2*pi*width),B@(pi*(np.eye(8)-g)/2)@B.T)
    assert np.max(abs(H-H.conj().T))<1e-12
    chi=np.where(abs(n)<=R,np.cos(pi*n/(2*R+2)),0.)/sqrt(R+1)
    initial=np.kron(chi,B[:,0])
    y=H@initial
    mean=np.vdot(initial,y).real
    var=np.vdot(y,y).real-mean**2
    final=evolve(H,3*T)@initial
    return np.sum(abs(final.reshape(-1,8)@B)**2,axis=0),mean,var,np.vdot(y,H@y).real

def window(i,L,w):
    j=np.arange(-L,L+1)
    d=j[:,None]-j[None,:]
    c=(1+i//4)*T+(i%4-1.5)*w/4
    return w/(8*pi)*np.sinc(d*w/(8*pi))*np.exp(-1j*d*c)

def check():
    assert sum(i*i for i in (1,2,3,7))==63
    assert 1+63==4*16 and 31**2+63==4*256
    for k,a in zip([0,105,33,273],[(0,0,0),(4,5,8),(2,2,5),(2,10,13)]):
        assert k==sum(i*i for i in a)
    L,R,w=9,5,.44
    lam=4*pi/w
    n=np.arange(-L,L+1)
    chi=np.where(abs(n)<=R,np.cos(pi*n/(2*R+2)),0.)/sqrt(R+1)
    m,v,_,_=energy(L,R,w)
    emax=0
    a=[[],[]]
    gates=[window(i,L,w) for i in range(8)]
    t=gates[2]@chi
    fault_gap=lam**3/8*np.vdot(t,(gates[1]+gates[3]+gates[7])@t).real
    for k,x,weight in cases:
        results={}
        for f in (False,None,True):
            for b in (False,True):
                p,u,d,c=dense(k,f,b,L,R,w)
                z,o,s=solve(k,x,f,b,L,R,w)
                emax=max(emax,max(abs(z-p)),abs(u-o),abs(s-d))
                results[f,b]=u,d,c
        nu=(sqrt(k+16)-sqrt(k+256))/2
        repair_gap=lam*nu**2/2*np.vdot(chi,gates[4]@chi).real
        for f in (False,None,True):
            assert abs(results[f,True][2]-results[f,False][2]-repair_gap)<1e-8
        for b in (False,True):
            assert abs(results[True,b][2]-(results[False,b][2]+results[None,b][2])/2-fault_gap)<1e-8
        a[x].append((float(weight),*results[True,True][:2]))
    for group in a:
        assert abs(sum(b*u for b,u,d in group)-m)<1e-9
        assert abs(sum(b*(d+(u-m)**2) for b,u,d in group)-v)<1e-9
    assert emax<1e-9
    print('24 dense checks, 152 dimensions. Maximum absolute difference %.3g.'%emax)
    print('Mean and variance match. Both third-moment differences verified.')
    for w,R,L in [(.001,2000,10**9),(.0001,20000,10**11)]:
        for p in (False,True):
            print('w %.4g R %d L %d plateau %d bound %.10g'%(w,R,L,p,sharper(w,R,L,p)))

def sharper(w,R,L,plateau):
    V=4*pi/w
    sigma=pi**2/(4*(R+1))
    a0=T-w/2
    a=T/2-w/2 if plateau else a0
    tau=4*T if plateau else 3*T
    D=sqrt(sigma**2+w*w/12)
    C=R*(R+12+V)
    d=L+1
    tail=(1+tau*V/2)*C/d**2
    tail+=(12+V*sigma*(1/a0+1/a)+V/2*(tau*(12+V*sigma/a0)+V*sqrt(8*pi*w*D)))/d
    amplitude=(6+12/pi)*w+12*sigma+2*sigma/a+tail
    return min(1,amplitude**2)

if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    check()
