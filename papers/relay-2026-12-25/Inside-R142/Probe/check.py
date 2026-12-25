"""Root resolvent, variational cost and finite phase scan. Fixed synthetic seed."""
import os
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[name]='1'
import numpy as np
from math import sqrt,pi
rand=np.random.default_rng(142)
def unitary(q):
    x=rand.normal(size=(q,q))+1j*rand.normal(size=(q,q))
    return np.linalg.qr(x)[0]
def network(N,links,V,z,x):
    q=len(x)
    h=np.diag(np.repeat(V,q)).astype(complex)
    a=np.diag(V).astype(float)
    for i,j,w,u in links:
        a[j,i]=a[i,j]=w
        h[j*q:j*q+q,i*q:i*q+q]=w*u
        h[i*q:i*q+q,j*q:j*q+q]=w*u.T.conj()
    b=np.zeros(N*q,dtype=complex)
    b[:q]=x
    r=np.linalg.solve(z*np.eye(N*q)-h,b)
    g=np.linalg.inv(z*np.eye(N)-a)[:,0]
    assert min(g)>0 and z>np.linalg.eigvalsh(a)[-1]
    measure=(b.conj()@r).real
    assert abs(np.linalg.eigvalsh(h+np.outer(b,b.conj())/measure)[-1]-z)<3.e-11
    f=r.reshape(N,q)/g[:,None]
    energy=g[0]*np.linalg.norm(x-f[0])**2
    for i,j,w,u in links:energy+=w*g[i]*g[j]*np.linalg.norm(f[j]-u@f[i])**2
    assert abs(energy-(g[0]-measure))<2.e-11
    return measure,g

def cycle(n,stem,u,x,phi,z,extra=False):
    N=n+stem
    I=np.eye(len(x))
    links=[(k,k+1,1.,I) for k in range(N-1)]
    links.append((N-1,stem,1.,np.exp(1j*phi)*u))
    if extra:links.append((stem,stem+2,.4,unitary(len(x))))
    val,g=network(N,links,[0]*N,z,x)
    C=sum(1/(g[i]*g[j]) for i,j,_,_ in links[stem:N])
    gamma=1/g[0]+sum(1/(g[i]*g[i+1]) for i in range(stem))
    L=I-np.exp(1j*phi)*u
    A=L.T.conj()@L
    exact=np.vdot(x,A@np.linalg.solve(C*I+gamma*A,x)).real
    assert g[0]-val>exact-1e-10
    if not extra:assert abs(g[0]-val-exact)<3.e-12
    d=np.vdot(L@x,L@x).real
    assert d/(C+4*gamma)<=exact+1.e-11<=d/(C+gamma*d)+2.e-11
    return val,g[0],C,gamma

def scan(u,x,m,z):
    fields=2*pi*np.arange(m)/m
    vals=[]
    for a in fields:
        f,g,R,h=cycle(4,0,u,x,a,z)
        vals.append(f)
    scale=sqrt(R*(R+4*h))
    q=2*h/(R+2*h+scale)
    y=(np.array(vals)-g+1/h)*(h*scale/R)
    mu=np.vdot(x,u@x)
    estimate=np.mean(y*np.exp(-1j*fields))/q
    error=abs(estimate-mu)
    bound=(q**(m-2)+q**m)/(1-q**m)
    assert error<=bound+1.e-11
    return q,error,bound,h*scale/(R*q)

if __name__=='__main__':
    for k in range(180):
        n=4+k%4; q=k%5+2
        u=unitary(q); x=unitary(q)[:,0]
        cycle(n,k%3,u,x,.2*k,3.3,False)
        cycle(n,k%3,u,x,.2*k,3.3,True)
    print('180 single cycles and 180 with an additional link passed')
    x=np.array([1.,0.])
    X=np.array([[0.,1.],[1.,0.]])
    print('Unit square, z=5/2. Largest eigenvalue after the reported drive checked independently.')
    for name,u in [('I',np.eye(2)),('X',X),('iX',1j*X),('-I',-np.eye(2))]:
        f,g,R,h=cycle(4,0,u,x,0.,2.5)
        print('%2s  reciprocal threshold %.8f   threshold %.8f  deficit %.8f'%(name,f,1/f,g-f))
    print('Four links, six phases, bound on complex overlap error, magnification per reciprocal threshold error')
    for z in (2.1,2.25,2.5,3.0):
        data=[scan(unitary(5),unitary(5)[:,0],6,z) for _ in range(80)]
        q,e,a,f=data[0]
        print('%4.2f   q %.6f   largest seen %.3g    bound %.5g    noise x %.4f'%(z,q,max(t[1] for t in data),a,f))
    y=np.array([1.,1.])/sqrt(2.)
    f,g,_,_=cycle(4,0,X,y,0.,2.5)
    assert abs(g-f)<1.e-13
    print('X leaves the plus vector unchanged. A test only of that input misses the bit record on zero.')
