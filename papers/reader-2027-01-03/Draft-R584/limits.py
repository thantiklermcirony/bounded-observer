"""R584. Finite matrix checks for a horizon ambiguity. No hardware or random sampling."""
from fractions import Fraction as F
from itertools import product
from math import asin, pi, sin, sqrt
import numpy as np

dag=lambda M:M.conj().T

def near(x,y=0,tol=3e-10):
    err=np.max(np.abs(np.asarray(x)-y))
    assert err<tol,err

def build(D,m,r,n,mode):
    # Units T=pi, w=1. Flag weights, multiplicity, hidden shift sets, and drift.
    lam=r**np.arange(D)
    lam=lam/lam.sum()
    K=lam[:-1].sum()
    if mode=='single':
        assert D==5
        near(r+r*r,1)
        flags=[1.]
        jumps=[[{1}],[{2,3}]]
        b=2*m
        mass=lam[1]
    else:
        flags=[1-r**(D-1),r**(D-1)]
        jumps=[[set(),{0}],[{D-1},{D-1}]]
        b=(0 if mode=='pooled' else m)
        mass=lam[-1]
    delta=1/(2*n)
    assert m*delta<=1
    k=(b+mass)/((1+r)*K)
    tilt=.5-k*delta
    eta=4*tilt*(1-tilt)
    assert eta>=.5
    v=np.sqrt([tilt,1-tilt])
    proj=np.outer(v,v)
    N=len(flags)*D
    sigma=np.diag(np.kron(flags,lam))
    rho=np.kron(np.diag([1,r])/(1+r),sigma)
    models=[]
    for marks in jumps:
        H=np.zeros((2*N,2*N))
        for c,sites in enumerate(marks):
            start=c*D
            bias=0.
            for j in range(1,D+1):
                bias+=(b+(j-1 in sites))*delta
                ii=[N+start+j-1,start+j]
                l=m*j-1+bias
                if j==D:
                    H[ii[0],ii[0]]=l
                else:
                    H[np.ix_(ii,ii)]=l*np.eye(2)+proj
        near(H@rho,rho@H)
        near(np.trace(sigma@(H[N:,N:]-H[:N,:N])),m-1+(1+r)*K/2)
        e,U=np.linalg.eigh(H)
        models.append((H,e,U))
    for c in range(len(flags)):
        ii=[p*N+c*D+j for p in range(2) for j in range(D)]
        eig=np.linalg.eigvalsh((models[0][0]-models[1][0])[np.ix_(ii,ii)])
        near(eig[-1]-eig[0],delta*(2 if mode=='single' else 1))
    return models,sigma,K,eta,k,tilt

def wait(model,t):
    _,e,V=model
    return (V*np.exp(-1j*e*t))@dag(V)

def output(U,sig,op):
    d=len(sig)
    return np.einsum('iaja->ij',(U@np.kron(op,sig)@dag(U)).reshape(2,d,2,d))

def memory(U,sig,bit):
    d=len(sig)
    op=np.diag([1-bit,bit])
    return np.einsum('iaib->ab',(U@np.kron(op,sig)@dag(U)).reshape(2,d,2,d))

def tv(p,q):
    return sum(abs(np.linalg.eigvalsh(p-q)))/2

def swap(model,T,tilt,eta):
    t=2*asin(1/sqrt(2*eta))
    z=np.exp(-1j*t)
    alpha=1+(z-1)*tilt
    beta=(z-1)*sqrt(tilt*(1-tilt))
    phase=-(beta/alpha)**2
    near(abs(phase),1)
    N=len(model[1])//2
    U=wait(model,t)
    return U@np.kron(np.diag([1,phase]),np.eye(N))@U,2*t/T

def exact_order(D,m,n,mode):
    # All m-tuples conditional on inaccessible flags. A global bound is
    # checked additionally when equiprobable flags and b=m are used.
    d=F(1,2*n)
    if mode=='single':
        sets=[[{1}],[{2,3}]]
        b=2*m
    else:
        sets=[[set(),{0}],[{D-1},{D-1}]]
        b=0 if mode=='pooled' else m
    checks=0
    for marks in sets:
        global_min={}
        global_max={}
        for flags in product(range(len(marks)),repeat=m):
            lo={}
            hi={}
            for levels in product(range(D+1),repeat=m):
                t=sum(levels)
                bias=sum(b*j+sum(a<j for a in marks[c]) for c,j in zip(flags,levels))
                base=m*t+d*bias
                low=base-sum(j>0 for j in levels)
                high=base-sum(j==D for j in levels)
                lo[t]=min(low,lo.get(t,low))
                hi[t]=max(high,hi.get(t,high))
                global_min[t]=min(low,global_min.get(t,low))
                global_max[t]=max(high,global_max.get(t,high))
            assert all(hi[t]<=lo[t+1] for t in range(m*D))
            checks+=1
        if mode!='pooled':
            assert all(global_max[t]<=global_min[t+1] for t in range(m*D))
    return checks

def main():
    T=pi
    examples=[(D,m,r,n,'pooled') for D in (2,3,5,8,12)
              for m in (2,3) for r in (.37,.5,.83) for n in (m,13)]
    examples.extend((D,m,.5,17,'global') for m in (2,3) for D in (2,3,5))
    examples.extend((5,m,(sqrt(5)-1)/2,23,'single') for m in (2,3))
    basis=np.eye(4).reshape(4,2,2)
    plus=np.ones((2,2))/2
    rows=channels=orders=records=contrasts=0
    for D,m,r,n,mode in examples:
        models,sigma,K,eta,k,tilt=build(D,m,r,n,mode)
        orders+=exact_order(D,m,n,mode)
        for t in np.linspace(-2.4*T,2.1*n*T,13):
            A,B=[wait(h,t) for h in models]
            for x in basis:
                near(output(A,sigma,x),output(B,sigma,x))
                channels+=1
            near(output(A,sigma,basis[3])[0,0],K*eta*sin(t/2)**2)
        observed=[]
        for model in models:
            N=len(sigma)
            V=wait(model,T)[:N,N:]
            s=sigma.copy()
            for j in range(1,D+1):
                s=V@s@dag(V)
                near(np.trace(s),eta**j*sum(r**a for a in range(D-j))/sum(r**a for a in range(D)))
                records+=1
            U,ts=swap(model,T,tilt,eta)
            s=sigma.copy()
            prep=[0]*(D-1)+[1] if mode=='single' else [1]*(D-1)
            for b in prep:s=memory(U,s,b)
            target=1 if mode=='single' else D-1
            near(np.diag(s)[target::D].sum(),1)
            observed.append([output(wait(model,2*j*T),s,plus) for j in range(n+1)])
        for j,(u,v) in enumerate(zip(*observed)):
            near(tv(u,v),sin(pi*j/(2*n)))
            contrasts+=1
        rows+=1
    print('Model pairs',rows,'exact rational conditional m-copy energy sorts',orders)
    print('Fresh channel matrix-unit comparisons',channels,'loaded tail readings',records)
    print('After preparation, phase comparisons matching sine including zero and perfect',contrasts)
    print('r=1/2 m=2 D=3 with one binary flag')
    print('n     K-p             prep/T      perfect total/T     TV at preparation + 2T')
    for n in (2,4,16,64,256):
        models,sig,K,eta,k,a=build(3,2,.5,n,'pooled')
        _,ts=swap(models[0],T,a,eta)
        print('%3d   %.10e   %.6f    %10.6f          %.9f'%(n,K*k*k/n**2,2*ts,2*ts+2*n,sin(pi/(2*n))))
    print('r=1/2 m=2 n=2 with one binary flag')
    print('D     K-p             exact protocol duration/T')
    for D in (2,3,5,8,12,20,32):
        r=.5
        K=(1-r**(D-1))/(1-r**D)
        mass=(1-r)*r**(D-1)/(1-r**D)
        k=mass/((1+r)*K)
        eta=1-k*k/4
        duration=4+(D-1)*4*asin(1/sqrt(2*eta))/pi
        # Compute the extremely small deficit directly, avoiding subtraction.
        print('%2d    %.10e   %.8f'%(D,K*k*k/4,duration))
    print('Simple excited resets, D=12 m=n=2 r=1/2 and bounded timing offsets')
    models,sig,K,eta,k,a=build(12,2,.5,2,'pooled')
    for x in (0.,.001,.005,.01):
        h=x*T
        err=1-eta+(h/2)**2
        bound=1-11*err-(1-K)*err**11-(3.25*h)**2/2
        gaps=[]
        for u in (-1.,.5):
            for v in (-1.,1.):
                readings=[]
                for model in models:
                    M=wait(model,T+u*h)
                    s=sig.copy()
                    for i in range(11):
                        s=memory(M,s,1)
                    readings.append(output(wait(model,4*T+v*h),s,plus)[1,0].real)
                gaps.append(readings[0]-readings[1])
        assert min(gaps)>=bound-1e-10
        print('h/T %.3f  guaranteed contrast %.9f  smallest sampled %.9f'%(x,bound,min(gaps)))
    print('D=5 single ladder, no flag, m=2 n=23')
    models,sig,K,eta,k,a=build(5,2,(sqrt(5)-1)/2,23,'single')
    _,ts=swap(models[0],T,a,eta)
    print('K-p %.10e  perfect duration/T %.7f'%(K*k*k/23**2,46+5*ts))

def product_limit():
    print('Correlated flag. Rational root brackets, sector ordering and exact contrast')
    print('m  L    4^L t           p deficit upper   product distance upper   TV at 2T')
    for m,L in ((2,64),(2,128),(3,144),(4,256),(5,400)):
        eps=F(1,L)
        N=L*2**L
        M=F(L,2)-m
        def poly(t):
            return (F(2,3)-eps*t)**4-(1-eps)**2*4**L*t*(1-t)
        lt=F(1,16*4**L)
        rt=F(1,4**L)
        assert poly(lt)>0>poly(rt)
        for _ in range(70):
            mid=(lt+rt)/2
            if poly(mid)>0:lt=mid
            else:rt=mid
        assert poly(lt)>0>poly(rt)
        for t in (lt,rt):
            q=(F(1,3)-eps*(1-t))/(1-eps)
            assert F(1,4)<q<F(1,3)
            assert (1-eps)*(1-q)==F(2,3)-eps*t
            assert 2*eps*(1-t-F(1,3))<F(4,3)*eps
            assert (1-eps)*m-eps*M==F(2*m-1,2)
            c=(1-eps)*(1-q)**2/N
            assert (c*c>eps*eps*t*(1-t))==(poly(t)>0)
        assert (1-rt)/rt > 3**(4*m)
        # The exact polynomial root makes the weights a common factor times
        # a power of the rare ratio and a power of regular odds. Test all
        # tuples of distinct spectral kinds, including swaps of hidden flags.
        s=F(2*m+1,2)
        kinds=((0,0,F(0)),(0,1,s-1),(0,1,s),(0,2,2*s-1),
               (-1,0,-M/2),(1,0,M/2))
        spans={}
        for word in product(kinds,repeat=m):
            d,j,e=map(sum,zip(*word))
            lo,hi=spans.get((d,j),(e,e))
            spans[(d,j)]=min(lo,e),max(hi,e)
        keys=sorted(spans)
        assert all(spans[k][1]<spans[z][0] for k,z in zip(keys,keys[1:]))
        assert M.denominator==1 and L%2==0
        print('%d  %3d  %.12f   %.6e      %.9f              %.9f'%(
            m,L,float(4**L*rt),float(eps*rt),
            float(F(4,3)*eps),float(1-eps)))

if __name__=='__main__':
    main()
    product_limit()
