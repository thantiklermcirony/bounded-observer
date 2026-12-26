"""R227. Simulated late phase readout. Independent conformal wave example."""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
import numpy as np

tilt=.15
axis=np.eye(4,dtype=int)
zero=np.zeros(4,dtype=int)
mixed=list(combinations_with_replacement(range(4),2))[1:]
v,w=np.polynomial.legendre.leggauss(36)
w=w*(1+np.cos(np.pi*v))/2
assert abs(sum(w)-1)<1.e-14 and abs(w@v)<1.e-15

def ratios(t,x,y,z):
    eta=-np.log(1-t+tilt*x)
    c=[eta,x,y,z]
    fields=c+[eta**2+j*j for j in c[1:]]+[i*j for i,j in combinations(c,2)]
    return 1.+.34*np.array([f+np.zeros_like(t) for f in fields])

def exact(t):
    z=1-t
    g=np.diag([z**-4,-z**-2,-z**-2,-z**-2])
    g[1,1]+=tilt**2*z**-4
    g[0,1]=g[1,0]=-tilt*z**-4
    M=np.linalg.inv(g)/z**3
    grad=-(1+(tilt/z)**2)/M[0,0] * np.array([1.,-tilt,0.,0.])
    return M/M[0,0],grad,M[0,0],g

def reconstruct(N,err):
    h=1/N
    @lru_cache(None)
    def samples(index):
        t,x,y,z=h*np.array(index)
        powers=ratios(t+h*v,x,y,z)**2
        phi=h*(powers@w)
        # Repeatable bounded angular error per recorded entry.
        i,j,k,l=index
        phi+=err*np.sin(1.8*i+1.6*j-1.9*k+1.4*l+np.arange(13)*.63)
        assert np.min(phi)>0 and np.max(phi)<np.pi/4
        return np.sqrt(np.arcsin(np.sin(phi))/h)
    @lru_cache(None)
    def line(index):
        pos=np.array(index)
        def at(j):return samples(tuple(pos+j))
        def hess(i,j):
            u,b=axis[i],axis[j]
            if i==j:
                return (at(u)+at(-u)-2*at(zero))/h**2
            return (at(u+b)+at(-u-b)-at(u-b)-at(-u+b))/(4*h**2)
        grad=[(at(u)-at(-u))/(2*h) for u in axis]
        A=np.column_stack([(1 if i==j else 2)*hess(i,j) for i,j in mixed]+grad)
        assert np.linalg.cond(A)<200
        result=np.linalg.solve(A,-hess(0,0))
        q=np.eye(4)
        for (i,j),a in zip(mixed,result[:9]):
            q[i,j]=q[j,i]=a
        return q,result[9:]
    def recover(t):
        j=np.array([t,0,0,0])
        q,l=line(tuple(j))
        div=sum((line(tuple(j+u))[0][i]-line(tuple(j-u))[0][i])/(2*h)
                for i,u in enumerate(axis))
        return q,np.linalg.solve(q,l-div)
    start,stop=N//4,N//2
    beta=[]
    qerr=berr=0.
    for j in range(start,stop+1):
        q,dlog=recover(j)
        a,b,_,_=exact(j*h)
        qerr=max(qerr,np.max(abs(q-a)))
        berr=max(berr,np.max(abs(b-dlog)))
        beta.append(dlog[0])
    # Set f=1 at the first event and integrate along this row.
    relative=np.exp(h*(sum(beta)-.5*(beta[0]+beta[-1])))
    D=np.linalg.inv(q*relative)
    g=D[0,0]*D/abs(np.linalg.det(D))
    initialD=np.linalg.inv(recover(start)[0])
    initial=initialD[0,0]**2/abs(np.linalg.det(initialD))
    ratio=np.sqrt(g[0,0]/initial)
    assert abs(np.sqrt(exact(.5)[3][0,0]/exact(.25)[3][0,0])-9/4)<1e-13
    return qerr,berr,ratio,samples.cache_info().currsize

if __name__=="__main__":
    for err in (0.,1.e-10):
        print("Maximum phase perturbation",err)
        for n in (16,32,64,128):
            q,b,r,c=reconstruct(n,err)
            print("h=1/%3d  blocks=%5d  Q error=%.7f  gradient error=%.7f  lapse ratio=%.7f"%
                  (n,c,q,b,r))
        if err==0:
            assert abs(r-9/4)<.001 and b<.005
    print("Target relative lapse 9/4, no metric data used by the inverse.")
