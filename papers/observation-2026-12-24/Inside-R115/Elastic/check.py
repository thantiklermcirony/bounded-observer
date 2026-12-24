"""Freely replay a tabulated anisotropic law. No external inputs or packages."""
from math import exp,sqrt
if not __debug__:raise RuntimeError('Enable assertions')
a0=[2.,sqrt(3),sqrt(3)]
H0=[607/1920,1/12,1/12]
k=10.
v=.1
initial=[1/3,sqrt(217/9000),0.,v]
xi=[0.,0.,0.]+H0+initial
stiff=1e-6

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,b):return [x-y for x,y in zip(a,b)]
def step(fun,s,z,h):
    def add(z,k,t):return [x+y*t for x,y in zip(z,k)]
    a=fun(s,z)
    b=fun(s+h/2,add(z,a,h/2))
    c=fun(s+h/2,add(z,b,h/2))
    d=fun(s+h,add(z,c,h))
    return [q+(i+2*j+2*k+l)*h/6 for q,i,j,k,l in zip(z,a,b,c,d)]

def scalar(s,q,rate,w,eta):
    F,m,x,y=w
    V=6*exp(s)
    th=sum(rate)
    a,b,c=[x*exp(d) for x,d in zip(a0,q)]
    z=1/a**2
    Y2=1/(96*(V*F)**2)
    K=y*y
    W=(k*x/b)**2
    D=eta*W*z
    P=m/(1+D)
    A=(.2+F/96)*z
    rho=((1+D)*P**2+F*(Y2+K+W)+A)/2
    L=((1+D)*P**2+F*(Y2+K-W)-A)/2
    p=[L+A-D*P**2,L+F*W-D*P**2,L]
    rhs=[-F*P,-th*m-F*(Y2+K-W-z/96)/2,y,(P-th)*y-(1-eta*P**2*z/F)*k*k*x/b**2]
    return rho,p,[z/th for z in rhs]

def material(s):
    e=.00075*exp(-s/3)
    return .00025+e,[-e/3]*3

def geometry(s,q,h,w,eta,en):
    th=sum(h)
    V=6*exp(s)
    rho,p,ds=scalar(s,q,h,w,eta)
    U,grad=en
    pt=[x-y/V for x,y in zip(p,grad)]
    rt=rho+U/V
    # Trace-reversed Einstein equations in orthonormal components
    hd=[-x+1.5*(y+(rt-sum(pt))/2)/th for x,y in zip(h,pt)]
    return [x/th for x in h]+hd+ds,(th**2-dot(h,h))/2-1.5*rt

def histories(n,eta):
    h=.067/n
    def ref(s,z):
        q,r=z[:3],z[3:6]
        return geometry(s,q,r,z[6:10],0,material(s))[0]+scalar(s,q,r,z[10:],eta)[2]
    z=xi+initial
    truth=[]; table=[]
    for i in range(n+1):
        s=i*h
        q,r=z[:3],z[3:6]
        a,p,_=scalar(s,q,r,z[6:10],0)
        b,t,_=scalar(s,q,r,z[10:],eta)
        V=6*exp(s)
        table.append(q+[V*(a-b)]+[V*u for u in sub(t,p)])
        truth.append(z[:6])
        z=step(ref,s,z,h)
    def lookup(s,q,on=True):
        # Interpolate U using only local density and strain. Differentiate the
        # same interpolant for pressure, including the dependence of s on q.
        U,grad=material(s)
        j=min(n-3,max(0,int(s/h)-1))
        x=s/h-j
        g=[0.]*7;d=[0.]*7
        for k1,row in enumerate(table[j:j+4]):
            t=1.;dt=0.
            for k2 in range(4):
                if k1==k2:continue
                t,dt=t*(x-k2)/(k1-k2),(dt*(x-k2)+t)/(k1-k2)
            for k2,item in enumerate(row):
                g[k2]+=item*t
                d[k2]+=item*dt/h
        path,vel=g[:3],d[:3]
        B=[exp(-2*e) for e in q]
        B0=[exp(-2*e) for e in path]
        diff=sub(B,B0)
        U+=.5*stiff*dot(diff,diff)
        skew=2*stiff*dot(diff,[r*b for r,b in zip(vel,B0)])
        grad=[r-2*stiff*B[i]*diff[i]+skew for i,r in enumerate(grad)]
        if on:
            dq=sub(q,path)
            U+=g[3]+dot(g[4:],dq)
            extra=d[3]+dot(d[4:],dq)-dot(g[4:],vel)
            grad=[u+v+extra for u,v in zip(grad,g[4:])]
        return U,grad
    out=[]
    for on in [False,True]:
        def calc(s,z):
            return geometry(s,z[:3],z[3:6],z[6:],eta,lookup(s,z[:3],on))
        z=xi[:]
        err=con=0.
        for i in range(n+1):
            err=max(err,max(map(abs,sub(z[:6],truth[i]))))
            con=max(con,abs(calc(i*h,z)[1]))
            if i<n:z=step(lambda x,y:calc(x,y)[0],i*h,z,h)
        out.extend([err,con])
    return out

print('s=0..0.067, reference eta=0, k=10, K0=0.01')
print('eta steps max error in stretches and rates (control / corrected), corrected constraint')
for eta in (.01,1.):
    errs=[]
    for n in (12,24,48,96):
        ctrl,_,err,z=histories(n,eta)
        assert ctrl>err*10
        print('%.2f %d %.2e %.2e %.2e'%(eta,n,ctrl,err,z))
        errs.append(err)
    assert errs[-1]<errs[0]/100 and errs[-1]<1e-8
print('Numerical stress replay only. No acoustic margin claimed for these examples.')
print('PASS')