"""Two finite reversible kinetic laws, no timed switching. Dimensionless units."""
from math import asinh,atanh,ceil,cosh,exp,log,sinh,sqrt,tanh
import numpy as np
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import expm_multiply

def run(kappa,error,ratio):
    s=2*asinh(sqrt(kappa))
    L=log(5/error)
    h=L**(-.25)
    t=min(h/2,asinh(cosh(s)*sinh(h/2))-h/2)
    u=atanh(tanh(s)*tanh(h/2+t))
    M=ceil(L/h)
    cap=4*cosh(s)*cosh(h/2)
    T=(L+h*L/(2*t))/(4*cosh(s)*(cosh(h/2)-1))
    H=ratio*T
    assert exp(s)*cosh(h/2+t-u)+exp(-s)*cosh(h/2+t+u)<=cap/2+1e-12
    def active(x,y):
        return t*(x+y)+u*abs(x-y)<L
    graph=[(0,0)]
    index={(0,0):0}
    def neighbours(x,y):
        for i,j in ((1,0),(-1,0),(0,1),(0,-1)):
            if min(x+i,y+j)>=-M:
                yield x+i,y+j,i,j
    for x,y in graph:
        if active(x,y):
            for a,b,_,_ in neighbours(x,y):
                if (a,b) not in index:
                    index[a,b]=len(graph)
                    graph.append((a,b))
    n=len(graph)
    penalty=np.array([0. if active(x,y) else log(1+cap*(T+H))+max(0.,2*L+t+u-2*t*(x+y))
                      for x,y in graph])
    weight=np.exp([h*(x+y) for x,y in graph]+penalty)
    pi=weight/sum(weight)
    label=np.array([0 if active(x,y) else 1 if x>=y else -1 for x,y in graph])
    def generator(b):
        rows=[];cols=[];rates=[]
        for m,(x,y) in enumerate(graph):
            for a,q,i,j in neighbours(x,y):
                if label[m] and not active(a,q):continue
                if (a,q) not in index:continue
                rate=exp(b*s*(1 if i else -1)+(i+j)*h/2-penalty[m])
                rows.append(m);cols.append(index[a,q]);rates.append(rate)
        off=csr_matrix((rates,(rows,cols)),shape=(n,n))
        total=np.asarray(off.sum(axis=1)).ravel()
        gen=off-diags(total)
        assert max(total)<=cap+1e-11
        flow=diags(pi)@gen
        assert abs(flow-flow.T).max()<1e-11
        return gen,total,off
    plus,minus,mid=(generator(b) for b in (1,-1,0))
    assert max(abs(np.log(plus[2].data/minus[2].data)))<=2*s+1e-12
    assert np.allclose(np.sqrt(plus[2].data*minus[2].data),mid[2].data)
    blank=np.zeros(n);blank[0]=1.
    results=[]
    for b,(Q,total,_) in ((1,plus),(-1,minus)):
        good=(label==b)
        dist=expm_multiply(T*Q.T,blank)
        assert min(dist)>-1e-10 and abs(sum(dist)-1)<1e-9
        success=dist[good]@np.exp(-H*total[good])
        assert success>=1-error-1e-10
        results.append(success)
        # Terminal states have no direct transitions to each other.
        g=np.ones(n)
        y=H*total[good]
        g[good]=1+np.expm1(-y)/y
        assert dist@g<=error+1e-10
        assert -(pi*g)@(Q@g)<=1/H+1e-10
        assert -(pi*g)@(mid[0]@g)<=exp(s)/H+1e-10
        r=.5/kappa
        a=r+4
        assert (a-1)*(r+1)>=a*r*(1+kappa)
        U=expm_multiply(T*mid[0],g)
        V=expm_multiply(T*Q,g)+error
        initial=g**a/(g+error)**r
        final=U**a/V**r
        lin=a*g**(a-1)/(g+error)**r*(U-g)-r*initial/(g+error)*(V-g-error)
        assert pi@final<=pi@initial+1e-9
        assert min(final-initial-lin)>-1e-9
        assert pi@(final-initial-lin)<=-pi@lin+1e-9
    print('kappa %.2f, target error %.3f, R %.1f, %d states, F %.5f, T %.4f, survival %.7f / %.7f'
          %(kappa,error,ratio,n,-log(pi[0]),T,*results))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    run(.4,.08,2)
    run(.4,.08,20)
    run(.5,.02,3)
    run(.8,.04,5)
    print('Both laws, shared equilibrium, path survival and convexity checks passed.')
