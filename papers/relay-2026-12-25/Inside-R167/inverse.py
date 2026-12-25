"""Recover a generator modulo the identity from one-bit comparator probabilities.
The estimator gets dissimilarities only. Exact synthetic probabilities, no shots."""
import numpy as np
from rebuild import move,pair,adj,near

def orthogonal(q):
    # Basis of all traceless Hermitian matrices commuting with diagonal Q.
    d=len(q)
    basis=[]
    for i in range(d):
        if i:
            A=np.zeros((d,d))
            A[np.arange(i),np.arange(i)]=1
            A[i,i]=-i
            basis.append(A/np.sqrt(i*(i+1)))
        for j in range(i):
            if q[i]==q[j]:
                for z in [1.,1j]:
                    A=np.zeros((d,d),complex)
                    A[i,j],A[j,i]=z,np.conj(z)
                    basis.append(A/np.sqrt(2))
    return np.array(basis)

def readouts(A,rho,times,prob,a,s):
    # 2 times click frequency minus calibrated offset 1-a.
    # The factor a, time weights and input state are hidden from the estimator.
    Z=np.zeros((len(A),len(A)))
    for t,p in zip(times,prob):
        U=np.array([move(H,s*t) for H in A])
        R=(U@np.diag(np.sqrt(rho))).reshape(len(A),-1)
        Z+=a*p*(1-abs(R@adj(R))**2)
    np.fill_diagonal(Z,0.)
    return (Z+Z.T)/2

def gram(D):
    return (D[0,1:,None]+D[None,0,1:]-D[1:,1:])/2

def infer(D):
    G=gram(D)
    return np.linalg.solve(G[:-1,:-1],G[:-1,-1])

def bound(D,delta,tol):
    # If readout errors are bounded by tol, the true leading table lies
    # within each D +/- R. The simulation does not certify its roundoff.
    assert delta.max()<1
    R=(abs(D)*delta+tol)/(1-delta)
    B=gram(D)
    E=(R[0,1:,None]+R[None,0,1:]+R[1:,1:])/2
    x=infer(D)
    lower=np.linalg.eigvalsh(B[:-1,:-1]).min()-np.linalg.norm(E[:-1,:-1])
    assert lower>0
    a=np.linalg.norm(E[:-1,-1])+np.linalg.norm(E[:-1,:-1])*np.linalg.norm(x)
    z=np.r_[-x,1.]
    v=abs(z)@E@abs(z)
    return x,a/lower,z@B@z-v-a*a/lower,z@B@z+v

def run():
    q=np.array([1,1,2,3])@((np.arange(16)[None,:]>>np.arange(3,-1,-1)[:,None])%2)
    rho=np.exp2(-q.astype(float))
    rho=rho/rho.sum()
    basis=orthogonal(q)
    b=len(basis)
    near(basis.reshape(b,-1)@adj(basis.reshape(b,-1)),np.eye(b))
    assert b==sum(np.bincount(q)**2)-1
    print('Charge multiplicities',*np.bincount(q),'traceless dimension',b)
    for label,H in enumerate(pair()):
        ref=np.array([np.zeros_like(H),*basis,H])
        target=np.einsum('aij,ji->a',basis,H).real
        near(sum(x*M for x,M in zip(target,basis)), H-np.eye(16)*H.trace()/16)
        for table,(times,p,a) in enumerate([([.25,.6,1.],[.2,.3,.5],.74),
                    ([.2,.3,.8,1.],[.26,.38,.25,.11],.42)]):
            u=np.array([A-np.eye(16)*np.trace(np.diag(rho)@A) for A in ref])
            G0=np.einsum('aij,bji,i->ab',u,u,rho).real
            G0*=a*np.dot(p,np.array(times)**2)
            exact=G0.diagonal()[:,None]+G0.diagonal()[None,:]-2*G0
            near(infer(exact),target,1e-10)
            diam=np.array([np.ptp(np.linalg.eigvalsh(A)) for A in ref])
            diam[-1]=9.  # certified common upper bound for the unknown
            results=[]
            for s in [.02,.01,.005,.0025,.00125]:
                D=readouts(ref,rho,times,p,a,s)
                delta=(s*max(times)*(diam[:,None]+diam[None,:]))**2/12
                assert np.all((1-delta)*s*s*exact<=D+1e-13)
                assert np.all(D<=s*s*exact+1e-13)
                x,cert,lo,hi=bound(D,delta,1e-13)
                err=np.linalg.norm(target-x)
                assert err<=cert and lo<=0<=hi
                results.append(err)
            assert results[0]/results[1]>3.9 and results[1]/results[2]>3.9
            assert cert < .45
            print('Law',label,'timing',table,'errors at five scales from 0.02 through 0.00125',
                  *['%.7f'%e for e in results],'last bound %.5f'%cert)
            s=.02
            for omit in (False,True):
                # Rotate the reference basis so removing one direction excludes
                # the full difference between the two laws.
                keep=ref
                if omit:
                    direction=pair()[1]-pair()[0]
                    direction=direction/np.linalg.norm(direction)
                    b0=np.einsum('aij,ji->a',basis,direction).real
                    O=np.linalg.qr(b0[:,None],mode='complete')[0]
                    keep=np.array([ref[0],*np.einsum('ba,bij->aij',O[:,1:],basis),H])
                sizes=np.array([np.ptp(np.linalg.eigvalsh(A)) for A in keep])
                sizes[-1]=9.
                delta=(s*(sizes[:,None]+sizes[None,:]))**4/1440
                z1=readouts(keep,rho,times,p,a,s)
                z2=readouts(keep,rho,times,p,a,s/2)
                D=(16*z2-z1)/3
                est,cert,lo,hi=bound(D,delta,17e-13/3)
                if not omit:
                    assert np.linalg.norm(est-target)<=cert and lo<=0<=hi
                    print('  Two scales. Error %.8f, bound %.6f'%(np.linalg.norm(est-target),cert))
                else:
                    if label==0: assert lo<=0<=hi
                    if label==1: assert lo>0
                    print('  Missing direction. Residual interval in millionths [%.4f, %.4f]'%(lo*1e6,hi*1e6))
    print('PASS. State, polarization and times withheld from linear inversion.')
if __name__=='__main__':run()
