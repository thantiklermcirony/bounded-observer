"""Numerical stress checks of the comparison proof and finite-deviation constants.
Matrices use time in units of the service delay and hbar = 1.
"""
import numpy as np
from math import pi,sqrt
from pressure import Model
rng=np.random.default_rng(584111)
dag=lambda x:x.conj().T
tr=lambda x:float(x.trace().real)
trace_norm=lambda x:np.linalg.svd(x,compute_uv=False).sum()
opnorm=lambda x:np.linalg.norm(x,ord=2)
def zero(x):
    assert np.max(abs(x))<1.e-8, np.max(abs(x))
def random_unit(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def prop(h,t=1):
    v,u=np.linalg.eigh(h)
    return (u*np.exp(-1j*t*v))@dag(u)
def coef(r,d,m,p,e,u):
    A=sum(r**(-i) for i in range(d))
    K=1-1/A
    gross=A*(1-p)-1+e
    assert gross>-1.e-10 and e>=-1.e-10
    gap=abs(u-pi*(m-1+(1+r)*K/2))
    a=sqrt(2*r**(d-1)*(max(e,0)+max(gross,0)))
    delta=abs(p-K)+a*a
    if K<=delta:return None
    b=pi*a/sqrt(K-delta)
    B=gap+(1+r)*(pi/2*delta+(1+pi/2)*a)
    v=B/(m-1)
    if v>pi/2:return None
    G=B+2*(m-1)*b
    V=v+pi*a
    i0=(B+(m-1)*b)/r
    N=i0+pi*(a+v)
    R=i0+6*(9*N+4*a+2*V)
    Q=R+2*d*(G+V+pi*a)+2*pi*a
    return G,V,N,R,Q,(e+abs(gross-e)+A*r**(d-1)*gross)/2,sqrt(2)*d*A*Q

def produce(r,d,m,offsets,y,a,noise):
    model=Model(r,d,m)
    k=len(offsets)
    x=np.array([j+z for j in range(d) for z in offsets])
    n=len(x)
    sigma=np.diag(r**x/sum(r**x))
    H=np.kron(model.matrix(y,a),np.eye(k))+np.kron(np.eye(2*d),np.diag(np.array(offsets)*m*y))
    # Mix different ladders at a common charge, and shrink some energy intervals.
    # All eigenvalues at t still lie in [(mt-1)y,mty], proving global m-passivity.
    z=np.r_[x,x+1]
    H=H.astype(complex)
    for t in sorted(set(z)):
        ii=np.ix_(z==t,z==t)
        n0=sum(z==t)
        U=random_unit(n0)
        V=prop(U+dag(U),noise)
        K=V@H[ii]@dag(V)
        H[ii]=(1-noise**2)*K+noise**2*((m*t-rng.random())*y)*np.eye(n0)
    zero(H-H.conj().T)
    return H,sigma,x

def lab(H,sigma,word):
    n=len(sigma)
    b=np.array([1,0,0,1])/sqrt(2)
    rho=np.kron(np.outer(b,b),sigma)
    for gate,t in word:
        V=np.kron(gate,np.eye(n))@np.kron(np.eye(2),prop(H,t))
        rho=V@rho@dag(V)
    return np.einsum('aibi->ab',rho.reshape(4,n,4,n))

def compare(r,d,m,offsets,y,a,noise,tilted=False):
    H,sigma,x=produce(r,d,m,offsets,y,a,noise)
    z=np.r_[x,x+1]
    n=len(x)
    E=np.eye(n)
    U=prop(H)
    B=U[:n,n:]
    Z=dag(B)@B
    p=tr(sigma@Z)
    e=tr(np.linalg.matrix_power(B,d)@sigma@dag(np.linalg.matrix_power(B,d)))
    u=tr(sigma@(H[n:,n:]-H[:n,:n]))
    zero(sigma@B-r*B@sigma)
    Hlabel={}
    theta=np.kron(np.diag([1/r,1]),sigma)
    zero(theta@H-H@theta)
    N=0.
    for t in set(z):
        ii=np.flatnonzero(z==t)
        v=np.linalg.eigvalsh(H[np.ix_(ii,ii)])
        Hlabel[t]=v[0],v[-1]
        N+=theta[ii[0],ii[0]]*sum(np.minimum(v-v[0],v[-1]-v))
    l=np.diag([Hlabel[t+1][0] for t in x])
    h=np.diag([Hlabel[t][1] for t in x])
    widths=np.diag([Hlabel[t+1][1]-Hlabel[t+1][0] for t in x])
    model=Model(r,d,m)
    if tilted:
        lam,p0,u0,yt,at=model.efficient(1.)
        loss=1-lam*p+u+4*e
        assert loss>=-2.e-10
    else:
        yt,at=pi,.5
    Hstar=model.matrix(yt,at)
    target=np.diag(r**np.arange(d)/sum(r**np.arange(d)))
    beta=yt*sqrt(at*(1-at))
    phase=yt/(1-np.exp(-1j*yt))
    phase/=abs(phase)
    C=-phase*B@np.diag(np.exp(1j*l.diagonal()))
    left,s,right=np.linalg.svd(C)
    ix=(s*s>=(.45 if tilted else .5))
    X=dag(right[ix])@right[ix]
    Y=left[:,ix]@dag(left[:,ix])
    if tilted:
        C=left[:,ix]@right[ix]
    H0=np.block([[h-yt*at*Y,beta*C],[beta*dag(C),l+yt*at*X]])
    F=l-(m*d-1)*yt*E
    M=sigma@(E-dag(C)@C)
    blocks=[np.linalg.matrix_power(dag(C),d-1-j) for j in range(d)]
    J=np.hstack(blocks)
    inject=np.kron(np.eye(2),J)
    compare_H=np.kron(Hstar,E)+np.kron(np.eye(2*d),F)
    err=H@inject-inject@compare_H
    A=sum(r**(-i) for i in range(d))
    Q=max(trace_norm(err[:,j*n:(j+1)*n]@M) for j in range(2*d))
    residual=sigma-J@np.kron(A*target,M)@dag(J)
    tail=np.linalg.matrix_power(C,d)
    zero(residual-sigma@dag(tail)@tail)
    zero(F@M-M@F)
    assert opnorm(J)<=sqrt(d)+1.e-8
    for j in range(d):
        for i in range(j):
            assert abs(np.trace(blocks[j]@M@dag(blocks[i])))<1.e-8
    R=trace_norm((H-H0)@theta)
    G=tr(sigma@np.diag(abs((l-h).diagonal()-(m-1)*yt)))
    V=tr(sigma@np.diag(abs(widths.diagonal()-yt))@X)
    word=[(random_unit(4),rng.uniform(.1,.37)) for _ in range(5)]
    tv=trace_norm(lab(H,sigma,word)-lab(Hstar,target,word))/2
    if not tilted:
        bounds=coef(r,d,m,p,e,u)
        assert bounds is not None
        for key,x0,b0 in zip('GVNRQ',[G,V,N,R,Q],bounds):
            assert x0<=b0+5.e-8,(key,x0,b0)
        assert tv<=bounds[-2]+bounds[-1]*sum(t for _,t in word)+5.e-8
        return tv,e,bounds[-1]
    return tv,e,loss,Q

def main():
    base=[]
    tilted=[]
    for d in (2,3,4):
        for m in (2,4):
            for r in (.43,.5,.8):
                for offsets in [[0],[0,1],[0,1,d]]:
                    for eps in (0,1.e-6,.0003,.002):
                        base.append(compare(r,d,m,offsets,pi,.5-eps,eps))
                        model=Model(r,d,m)
                        lam,p0,u0,y,a=model.efficient(1.)
                        tilted.append(compare(r,d,m,offsets,y+eps,a-eps,eps,True))
    for name,arr in [('Saturated',base),('Finite-price',tilted)]:
        print(name,'matrix checks, including coherent 5-wait readout:',len(arr))
        assert max(x[0] for x in arr[::4])<1.e-8
        assert max(x[1] for x in arr)>1.e-9
        print('Largest observed readout distance %.6f, largest tail %.8f'%
              (max(x[0] for x in arr),max(x[1] for x in arr)))
    print('Perturbation, max finite-price loss, max distance, max weighted column error')
    for j,v in enumerate([0,1.e-6,.0003,.002]):
        a=np.array(tilted[j::4])
        print('%.1e %.9f %.9f %.9f'%(v,max(a[:,2]),max(a[:,0]),max(a[:,3])))
    # Display the explicit and sometimes vacuous uniform bounds with exact u, e.
    print('D=3, m=2, r=.5. Gap K-p, explicit slope, bound at t=1')
    for v in [1.e-4,1.e-8,1.e-12,1.e-14]:
        b=coef(.5,3,2,6/7-v,0,23*pi/14)
        print('%.0e %.6f %.6f'%(v,b[-1],min(1,b[-1]+b[-2])))
if __name__=='__main__':main()
