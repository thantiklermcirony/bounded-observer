"""Count failed attempts to predict the signed score. Synthetic multinomial data."""
from math import sqrt, log
import numpy as np
from scipy.linalg import expm
from pairs import pair
from screen import adj, tr, op, effect, le, close

def counts(l,sign,n,rng,delta=.05):
    A=pair(l,sign)
    d=len(A)
    I=np.eye(d)
    Q=effect(d)
    W=op(Q)
    K=expm(A/8)
    Y=I-K@adj(K)
    u,V=np.linalg.eigh(Y)
    le(0,min(u))
    a=(V*np.sqrt(np.maximum(0,u)))@adj(V)
    b=K@a
    c=K@b
    # 4 bounds on totals, 4 on score means, 3 on polynomial success rates
    z=sqrt(11/(n*delta))
    H=[]
    upper=[]
    errs=[]
    exact=[]
    for x in [a,b,c,K@c]:
        dist=np.diag(x@adj(x))/d
        hits=rng.multinomial(n,[*dist,1-sum(dist)])[:-1]
        H.append(hits@np.diag(Q)/n)
        upper.append(sqrt(sum(hits)/n)+z)
        errs.append(W*z*upper[-1])
        exact.append(dist@np.diag(Q))
    def success(x,m):
        p=tr(x@adj(x))/(m*m)
        return m*(sqrt(rng.binomial(n,p)/n)+z)
    r=success(a-b,2)
    s=success(c-b,2)
    v=success(a-2*b+c,4)
    measured=r*r+s*s+2*upper[1]*v
    weights=np.array([2,2,-6,-6])
    radius=32*W*measured+abs(weights)@errs
    pred=weights@H
    M=[]
    for j in range(9):
        B=np.linalg.matrix_power(K,j)
        M.append(tr(Q@B@adj(B)))
        if j<=4:close(M[-1],-sum(exact[:j]))
    close(weights@exact,6*M[4]-8*M[2])
    q=2*log(2)*l**4/9
    return pred/q,radius/q,M[8]/q

def main():
    rng=np.random.default_rng(2751)
    print("Seven settings at n trials EACH. Simulated counts. Conservative 95% intervals.")
    print("l    sign       n         forecast/q  radius/q   actual raw/q    excludes 1")
    total=covered=separated=0
    for l,n in [(.3,10**10),(.15,64*10**10),(.075,4096*10**10)]:
        for sign in (True,False):
            for j in range(40):
                f,r,v=counts(l,sign,n,rng)
                total+=1
                covered+=int(abs(f-v)<=r)
                separated+=int(abs(f-1)>r)
                if j==0:
                    print("%.3f  %s  %14d     %8.4f   %8.4f     %8.4f   %s"%(l,
                        "+" if sign else "-",n,f,r,v,abs(f-1)>r))
    print("Covered",covered,"of",total,"and excluded initial extrapolation",separated,"times")
    print("Coverage follows from assumptions in Counts.md. The count replay is illustrative.")

if __name__=="__main__":main()
