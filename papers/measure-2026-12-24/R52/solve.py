"""Solve the coupled transfer and expansion in a rotating basis. Standard Python.
Use --fine for an extra convergence level. Analytic certificates are in bounds.py.
"""
import sys
from math import sqrt,exp,log,sin,cos,comb,pi
from cmath import exp as phase
K=128
eps=1/50
rho=1/2
omega=1_000_000
target=rho/(1-eps*eps-2*eps/sqrt(3))
def basis(x):
    d=x*(1-eps*eps)-rho
    gap=sqrt(d*d+4*(eps*x)**2)
    if d>=0:
        c=sqrt(0.5*(1+d/gap))
        s=eps*x/(c*gap)
    else:
        s=sqrt(0.5*(1-d/gap))
        c=eps*x/(s*gap)
    return c,s,gap

def obs(state,rot,load):
    y,t,a,b,work=state
    x=exp(-y)
    c,s,gap=basis(x)
    L=c*a-s*rot*b
    S=s*a+c*rot*b
    p=abs(S)**2
    r=abs(L+eps*S)**2
    e=x*r+rho*p
    h=sqrt((1+x**3)**2+load*x**3*e)
    return x,p,r,e,h,gap

def rate(state,rot,load):
    y,t,a,b,work=state
    x,p,r,e,h,gap=obs(state,rot,load)
    dt=1/(omega*gap)
    dy=h*dt
    da=eps*rho*x*dy/(gap*gap)
    return dy,dt,da*rot*b,-da*rot.conjugate()*a,x*r*dy

def add(w,k,l):
    return (w[0]+l*k[0],w[1]+l*k[1],w[2]+l*k[2],w[3]+l*k[3],w[4]+l*k[4])
def step(v,u,d,load):
    z=phase(1j*u)
    mid=phase(1j*(u+d/2))
    end=phase(1j*(u+d))
    k=rate(v,z,load)
    l=rate(add(v,k,d/2),mid,load)
    m=rate(add(v,l,d/2),mid,load)
    n=rate(add(v,m,d),end,load)
    return tuple(a+(b+2*(c+f)+g)*(d/6) for a,b,c,f,g in zip(v,k,l,m,n))

def run(load,delta,samples=None):
    c,s,_=basis(1.0)
    v=(0.,0.,c,-s,0.)
    u=0.0
    rows=[]
    for xt in (.75,.55,target,.5,.47,.40,.25,.125):
        goal=-log(xt)
        while True:
            w=step(v,u,delta,load)
            if w[0]>=goal:break
            v,u=w,u+delta
        lo,hi=0.,delta
        for _ in range(50):
            d=(lo+hi)/2
            if step(v,u,d,load)[0]<goal: lo=d
            else:hi=d
        # Read the fractional step without feeding it back into the main grid.
        d=(lo+hi)/2
        w=step(v,u,d,load)
        x,p,r,e,h,gap=obs(w,phase(1j*(u+d)),load)
        _,t,a,b,work=w
        norm=abs(a)**2+abs(b)**2
        assert abs(x-xt)<1e-12 and abs(norm-1)<1e-5 and abs(e+work-1)<1e-5
        if samples is not None:
            coh=(a.conjugate()*phase(1j*(u+d))*b).imag/norm
            q=rho*p/norm
            qdot=-2*omega*rho*eps*x*coh
            samples.append((xt,t,e/norm,q,qdot))
        rows.append((x,t,p,e,h,abs(b),e+work-1,norm-1))
    return rows

def tail(p,j):
    return sum(comb(K,i)*p**i*(1-p)**(K-i) for i in range(j,K+1))
def emit():
    print("load,x,t,e,q,qdot")
    for load in (.25,1.):
        samples=[]
        run(load,.25,samples)
        for row in samples:
            print(",".join(map(str,(load,*row))))

def main():
    if not __debug__:raise RuntimeError("Enable assertions")
    if "--emit" in sys.argv: return emit()
    for load in (.25,1.):
        print("load",load,"phase steps in radians",flush=True)
        old=None
        for delta in ([1.,.5,.25] if '--fine' in sys.argv else [1.,.5]):
            rows=run(load,delta)
            print(f"step {delta}    max work error {max(abs(row[-2]) for row in rows):.3e}    norm error {max(abs(row[-1]) for row in rows):.3e}")
            if old:
                err=[max(abs(r[i]-q[i]) for r,q in zip(rows,old)) for i in range(1,6)]
                print("step differences t,p,e,h,|lower|:",*[f"{a:.4g}" for a in err],flush=True)
            old=rows
        print("x          tau         p           e           h          |lower|")
        for row in rows:
            x,t,p,e,h,z=row[:6]
            print(' '.join(f"{a:.8f}" for a in row[:6]))
            assert z<.0521
            if x<.251:assert 1-p<.0053
        p=rows[2][2]
        assert .2<p<.3
        print(f"Early sign not there {tail(1-p,119):.5e}, late sign there {tail(p,60):.5e}")
        p=rows[-2][2]
        print(f"At scale 4, first return absent {tail(1-p,11):.5e}, second absent {tail(1-p,61):.5e}")
    print("Numerical checks only. See bounds.py for rigorous bounds.")
if __name__=='__main__':main()
