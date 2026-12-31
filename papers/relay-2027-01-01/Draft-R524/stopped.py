"""Stopped flows on finite state spaces. Synthetic tests against the written inequalities."""
import math
import numpy as np


def kl(u,v):
    active=u>0
    assert np.all(v[active]>0)
    return float(u[active]@np.log(u[active]/v[active]))


def psi(x):
    return ((1+x)*math.log1p(x)+(1-x)*math.log1p(-x))/2


def check(Q,pi,t,h,mu,M,beta):
    F=M.sum()
    assert np.allclose(M.sum(1)-M.sum(0),mu-beta)
    assert np.allclose(pi[t],pi) and np.allclose(h[t],h)
    rev=lambda a:a[t,:][:,t].T
    eq=pi[:,None]*Q
    assert np.allclose(eq,rev(eq))
    step=h[None,:]-h[:,None]
    assert np.max(np.abs(step)[Q>0])<=1
    L=abs((beta-mu)@h)
    w=M.sum(1)
    wb=(w+w[t])/2
    K=max(0.,kl(M,w[:,None]*Q))
    J=max(0.,kl(w,wb))
    D=max(0.,kl((mu+mu[t])/2,pi))
    for lam in [1/F,.03,1.,5.]:
        X=M+lam*F*eq
        Y=rev(X)
        Z=(wb+lam*F*pi)[:,None]*Q
        b=D+math.log1p(1/lam)
        A=F*(1+lam)
        d=L/A
        assert kl(X,Z)<=K+J+1e-8
        assert abs(kl(Y,Z)-kl(X,Z)-(mu-beta)@np.log(wb/pi+lam*F))<1.e-8
        assert kl(Y,Z)<=K+J+b+1e-8
        for s in (.0001,.02,.2,.5,.7,.95):
            assert A*(psi(d)-psi((1-2*s)*d))<=K+J+s*b+1e-9
        assert L**2<=.5*A*(math.sqrt(K+J)+math.sqrt(K+J+b))**2+1e-8
        if K+J<1e-10:
            assert 2*L*math.atanh(d)<=b+1e-6
    return F,L,K,J,D


def cycle(B):
    n=2*B
    t=(-np.arange(n))%n
    h=np.minimum(t,np.arange(n))
    Q=np.roll(np.eye(n),1,axis=1)
    M=Q.copy()
    M[B:]=0
    P=np.eye(n)
    F,L,K,J,D=check(Q,np.ones(n)/n,t,h,P[0],M,P[B])
    assert F==L==B and K<1e-10 and abs(J-(B-1)*math.log(2))<1e-10
    return L*L>F*(D+math.log(2))


def reflecting(B):
    n=B+1
    Q=np.zeros((n,n))
    for i in range(n):
        Q[i,max(0,i-1)]+=.5
        Q[i,min(i+1,B)]+=.5
    P=np.eye(n)
    for m in [1,math.ceil(n/4)]:
        mu=P[:m].mean(0)
        h=np.maximum(0,np.arange(n)-m+1)
        v=np.linalg.solve(np.eye(B)-Q[:B,:B].T,mu[:B])
        M=np.r_[v,0][:,None]*Q
        F,L,K,J,D=check(Q,np.ones(n)/n,np.arange(n),h,mu,M,P[B])
        if m==1: assert abs(F-B*(B+1))<1e-7
        else: assert D<=math.log(4)+1e-10 and L==n-m


def random_tests():
    rng=np.random.default_rng(524)
    total=0
    for B in (2,3,5,8,13):
        n=2*(B+1)
        t=np.arange(n)^1
        h=np.arange(n)//2
        for _ in range(40):
            # Pair arbitrary directed weights with the reversed edges
            # and add diagonal-in-position balancing flips.
            P=rng.uniform(.1,1,(n,n))*(np.abs(h[:,None]-h[None,:])<=1)
            V=P+P[t,:][:,t].T
            mass=V.sum(1)
            V[np.arange(n),t]+=np.maximum(0,mass[t]-mass)
            pi=V.sum(1)/V.sum()
            Q=V/V.sum(1)[:,None]
            mu=np.zeros(n)
            mu[:2]=rng.dirichlet([1,2])
            alive=mu.copy()
            M=np.zeros_like(V)
            beta=np.zeros(n)
            for k in range(3*B):
                route=Q*np.exp(rng.uniform(-2,2,(n,n)))
                route/=route.sum(1)[:,None]
                row=alive[:,None]*route
                M+=row
                nextmass=row.sum(0)
                halt=rng.random(n)*.1
                halt[-2:]=1.
                beta+=nextmass*halt
                alive=nextmass*(1-halt)
            beta+=alive
            check(Q,pi,t,h,mu,M,beta)
            total+=1
    print(total,"inhomogeneous stopped flows on parity-paired references")


if __name__=="__main__":
    random_tests()
    Blist=[2,3,8,16,32,64]
    for B in Blist: reflecting(B)
    wrong=[B for B in Blist if cycle(B)]
    assert 64 in wrong
    print("Reflecting paths and directed cycles checked at",Blist)
    print("Dropping the direction charge fails the lambda=1 test at",wrong)
