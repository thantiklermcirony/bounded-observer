"""R600. Tilted launch constraints, endpoint response and scalar poles.
Integer outward adjoint transport at 0 and 4. Numerical 3D launch tests.
"""
from pathlib import Path
import os,sys
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[name]='1'
import numpy as np
here=Path(__file__).resolve().parent
out=here.parent if (here.parent/'Draft-R597').is_dir() else here.parents[1]/'outputs'
sys.path[:0]=[str(out/'Draft-R597'),str(out/'Draft-R595')]
from adjoint import I,Q,U,CASES,Z,mag,graph,orbit,start,compact
from waves import Waves
from concurrent.futures import ProcessPoolExecutor

def action_row(beta,l,end):
    # Adapt R597 reverse() to return the unconstrained row even at zero.
    time,V=end
    y=V+[V[3].inv(),V[4].inv(),I(Q(1024,999)),V[8].inv()]+[Z]*25
    F=graph(beta,I(l))
    dt=I(Q(1,64))
    assert dt.a==dt.b
    for _ in range(64):
        last=time.b<=dt.a
        h=time if last else dt
        span=I(0,h.b)
        box=[x+I(-h.b,h.b) for x in y]
        for it in range(24):
            reach=[u+span*g[1] for u,g in zip(y,F(box,1))]
            if all(r.within(z) for r,z in zip(reach,box)):break
            def enlarge(x,r,z):
                if r.within(z):return z
                rad=mag(r-x)*5//4+1
                return x+I(-rad,rad)
            box=[enlarge(x,r,z) for x,r,z in zip(y,reach,box)]
        else:raise ArithmeticError('step too wide')
        left=F(y,9)
        whole=F(box,10)
        def val(a,b):
            r=b[-1]
            for v in reversed(a):r=v+h*r
            return r
        y=[val(a,b) for a,b in zip(left,whole)]
        if last:break
        time=time-dt
        assert time.a>0
    else:raise ArithmeticError('steps')
    for x,v in zip(y,start()+[0,1,1,Q(64,69),1]):assert x.a<=v*U<=x.b
    return y[24:]

def endpoint(beta):
    end=orbit(beta)
    v=action_row(beta,0,end)
    A=(v[5]+v[6])*Q(1,2)-v[9]
    v=action_row(beta,4,end)
    B=-(v[5]-v[6]+v[7]+v[8])*Q(3,4)-v[9]*Q(1,2)
    assert -Q('0.000020')*U<A.a<=A.b<-Q('0.000018')*U
    assert Q('0.004315')*U<B.a<=B.b<Q('0.004318')*U
    data=(out/'Draft-R599'/'transfer.txt').read_text(encoding='utf8').splitlines()
    [(p,q)]=[tuple(map(int,row.split()[2:4])) for row in data if row.startswith('summary '+str(beta)+' ')]
    assert p*(U//10**12)<=A.b and A.a<=q*(U//10**12)
    w=Waves(beta)
    a=w.run(4,check=True)
    s=-2.25*(a[w.n]+1j*a[w.n+1])
    assert abs(s.imag)<1e-12 and B.a/U-1e-12<s.real<B.b/U+1e-12
    a=w.run(.0001)
    assert A.a/U-1e-10 < -.0001*a[1].imag/3 < A.b/U+1e-10
    return str(beta)+' '+compact(A)+' '+compact(B)

def chains(q,p,depth=44):
    # T for a momentum q-magnitude times i p / kappa.
    # Harmonic indices step by four in the constraint.
    e=np.eye(3)
    x=np.arange(-depth,depth+1)
    k=q+np.outer(4*x,e[2])
    n=k/np.linalg.norm(k,axis=1)[:,None]
    L=n[:,:,None]*n[:,None,:]
    h=n[depth]
    d=h@p
    v=d*h-p
    T=np.zeros_like(L,dtype=complex)
    T[depth]=(d*(e-L[depth])/2+np.outer(v,h)+np.outer(h,v)-d*L[depth])
    twist=np.array([[1,-1j,0],[-1j,-1,0],[0,0,0]])/2
    def action(E):
        # Q:E, no circular wrap
        b=np.zeros(len(x),complex)
        b[1:]+=np.einsum('ij,nij->n',twist,E[:-1])
        b[:-1]+=np.einsum('ij,nij->n',twist.conj(),E[1:])
        return b
    V=T.copy()
    for _ in range(depth):
        V=T+L*(action(V)/3)[:,None,None]
    tr=V.trace(axis1=1,axis2=2)
    rhs=np.zeros_like(k,dtype=complex)
    rhs[depth]=np.linalg.norm(q)*p
    momentum=np.einsum('ni,nij->nj',k,V)-k*tr[:,None]+rhs
    assert np.max(abs(momentum))<1e-12
    assert np.max(abs(3*tr-action(V)))<1e-12
    # Recheck the constraints in real space at unrelated points.
    z=np.arange(21)*.047
    g=np.exp(1j*np.outer(z,k[:,2]))
    mat=np.einsum('rs,sij->rij',g,V)
    K=np.zeros_like(mat)
    K[:]=9*e/8
    K[:,0,0]+=.75*np.cos(4*z);K[:,1,1]-=.75*np.cos(4*z)
    K[:,0,1]=K[:,1,0]=.75*np.sin(4*z)
    assert np.max(abs(27/8*mat.trace(axis1=1,axis2=2)-np.einsum('rij,rij->r',mat,K)))<1e-12
    return k,L,V,tr

def check_launch():
    e=np.eye(3)
    count=0
    for z in (0,1/np.sqrt(3),.5,.95,1,-.2):
        u=1-z*z
        for phi in (0,.5,1.27):
            n=np.array([np.sqrt(u)*np.cos(phi),np.sqrt(u)*np.sin(phi),z])
            d=1-1.5*u
            row=d*n+2*z*(e[2]-z*n)
            assert .25-1e-14<=row@row and abs(row@row-(1+u-7*u*u/4))<1e-14
            for r in (1.e-6,.0001,.4):
                for p in (n,*e):
                    k,L,T,tr=chains(n*r,p)
                    m=len(k)//2
                    X=T-L*tr[:,None,None]
                    assert abs(-X[m,2,2]-row@p)<1e-12
                    if p is n:
                        assert np.linalg.norm(tr)**2+abs(X[m,2,2])**2>=1/19-1e-12
                        assert abs(tr[m+1])>=u/4-1e-12
                        if r<.001:
                            # Full zero-radius limit of the normalized tensor per plane wave.
                            expected=np.zeros_like(T)
                            expected[m]=e/2-1.5*L[m]
                            expected[m+1,2,2]=-u*np.exp(-2j*phi)/4
                            expected[m-1]=expected[m+1].conj()
                            assert np.linalg.norm(T-expected)<r
                            # Independent rotation of the transverse expansion.
                            for t in (0,.1,.311,1.321):
                                a,b=np.cos(2*t),np.sin(2*t)
                                Rot=np.array([[a,b],[-b,a]])
                                co=Rot@expected[m,:2,:2]@Rot.T
                                amp=4*t-2*phi
                                J=np.array([[-np.cos(amp),np.sin(amp)],[np.sin(amp),np.cos(amp)]])
                                assert np.max(abs(co-(d*e[:2,:2]/2+.75*u*J)))<1e-12
                    count+=1
    print(count,'oblique and axial launch tests passed. Density-slice scalars and twist signs checked.')

def main():
    print('Long-wave coefficients, integer outward intervals at 10^12')
    print('beta A(0) B(4)')
    with ProcessPoolExecutor(max_workers=3) as pool:
        for line in pool.map(endpoint,CASES):print(line,flush=True)
    print('Six integer interval calculations cross-checked against complex forward propagation.')
    a=Q(18,10**6)**2
    b=Q(4315,10**6)**2/2
    assert a*b/(Q(9,4)*a+b)>Q(179,10**7)**2
    assert Q(3,4)*Q(3,2)/(2*Q(9,8))==Q(1,2)
    assert Q(3*81,64)+2*Q(9,16)+Q(621+444,384)==Q(985,128)
    print('Lower limiting norm > 0.0000179 for unit normalized longitudinal drive.')
    check_launch()

if __name__=='__main__':main()
