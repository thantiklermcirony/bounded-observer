"""Electric spectroscopy of two moving sources. NumPy only. No sampling."""
from fractions import Fraction as F
from math import comb, sqrt, sin
import numpy as np

def close(x, y, tol=3.e-10):
    np.testing.assert_allclose(x, y, rtol=tol, atol=tol)

def sectors(n, alpha, gamma, q, opposite):
    if opposite:
        return [(F(1,n*n),0),(1-F(1,n*n),n*alpha)]
    return [(F(n+s,2*n), alpha*(n+s-F(2,n))+4*gamma*q*q) for s in (1,-1)]

def generators(n):
    for i in range(n):
        for j in range(i):
            X=np.zeros((n,n),complex)
            X[i,j]=.5
            yield X+X.conj().T
            yield 1j*(X-X.conj().T)
        if i:
            yield np.diag([1]*i+[-i]+[0]*(n-i-1))/sqrt(2*i*(i+1))

def colour(n, opposite):
    # Check the generator sum with explicit fundamental and dual matrices.
    ts=list(generators(n))
    close([[np.trace(a@b) for b in ts] for a in ts],.5*np.eye(n*n-1))
    if n==3:ts=[-x.conj() for x in ts]
    eye=np.eye(n)
    C=np.zeros((n*n,n*n),complex)
    for t in ts:
        v=np.kron(t,eye)+np.kron(eye,-t.conj() if opposite else t)
        C+=v@v
    if opposite:
        P=np.outer(eye.ravel(),eye.ravel())/n
    else:
        swap=np.eye(n*n).reshape(n,n,n,n).transpose(0,1,3,2).reshape(n*n,n*n)
        P=(np.eye(n*n)+swap)/2
    for R,(p,g) in zip([P,np.eye(n*n)-P],sectors(n,1,0,0,opposite)):
        close(C@R,float(g)*R)
        close(np.trace(R)/n**2,float(p))
    return C.real

def links(L,J):
    j=np.arange(1,L+1)
    return J*np.sqrt(j*(L+1-j))

def matrix(L,J,g):
    hop=np.diag(links(L,J),1)
    return np.diag(np.arange(L+1)*g)-hop-hop.T

def c(k):
    return F(comb(2*k,k),4**k)

def positions(L,r):
    return [comb(L,j)*r**j*(1-r)**(L-j) for j in range(L+1)]

def law(L, mix, J, time=None):
    out=[F(0) for _ in range(L+1)]
    for weight,g in mix:
        r=4*J**2/(4*J**2+g**2)
        if time is not None:
            r=float(r)*sin(sqrt(4*J**2+g**2)*time/2)**2
            row=positions(L,r)
        else:
            row=[comb(L,j)*sum((-1)**k*comb(L-j,k)*r**(j+k)*c(j+k)
                               for k in range(L-j+1)) for j in range(L+1)]
        for j,p in enumerate(row):
            out[j]+=weight*p
    return out

def moments(row,correct=True):
    L=len(row)-1
    return [sum(row[j]*F(comb(j,k),comb(L,k)) for j in range(k,L+1))/
            (c(k) if correct else 1) for k in range(L+1)]

def same(m):
    _,x,y,z=m[:4]
    v=y-x*x
    k=z-3*x*y+2*x**3
    if v<=0:raise ValueError('unresolved mixture')
    return k*k/(k*k+4*v**3)

def opposite(m):
    _,x,y=m[:3]
    if x>=1:raise ValueError('unresolved singlet')
    return (y-x*x)/(1-2*x+y)

def check_dense(n,L,alpha,gamma,q,J,opp):
    # Evolve the initial reduced colour I/n^2 in the path-transported basis.
    d=n*n
    C=colour(n,opp)
    K=alpha*C+(0 if opp else 4*gamma*q*q)*np.eye(d)
    B=np.kron(matrix(L,J,0),np.eye(d))+np.kron(np.diag(np.arange(L+1)),K)
    e,U=np.linalg.eigh(B)
    amp=U[:d,:].T
    mix=sectors(n,alpha,gamma,q,opp)
    for time in [.37,1.13,1.73]:
        psi=U@(np.exp(-1j*time*e[:,None])*amp)
        row=(abs(psi)**2).reshape(L+1,d,d).sum(axis=(1,2))/d
        close(row,np.array(law(L,mix,J,time),float))
        energy=np.vdot(psi,B@psi).real/d
        close(energy,0)
        if not opp and time==1.13:close(same(moments(row,False)),1/n**2,1.e-6)
    # Independently sum over clock energies for each single sector.
    row=np.zeros(L+1)
    for w,g in mix:
        _,V=np.linalg.eigh(matrix(L,J,float(g)))
        row+=float(w)*(V**2)@(V[0]**2)
    close(row,np.array(law(L,mix,J),float))
    return row

def examples():
    print('Exact arithmetic and independent generator/clock calculations')
    for n,alpha,gamma,q in [(2,F(1,2),F(1,4),1),(3,F(47,96),F(1,36),2),
                            (4,F(7,6),F(0),0),(5,F(5,4),F(1,63),3)]:
        L=5
        J=F(1,2)
        print('n',n,'alpha',alpha,'gamma',gamma,'q',q,'J',J)
        inferred=[]
        for opp in [False,True]:
            mix=sectors(n,alpha,gamma,q,opp)
            row=law(L,mix,J)
            assert sum(row)==1 and min(row)>=0
            dense=check_dense(n,L,float(alpha),float(gamma),q,float(J),opp)
            close(dense,np.array(row,float))
            m=moments(row)
            result=opposite(m) if opp else same(m)
            assert result==F(1,n*n)
            _,x,y,z=m[:4]
            V=y-x*x
            # Predict every higher moment from the two-atom recurrence.
            s=(z-x*y)/V
            u=s*x-y
            assert all(m[k+2]==s*m[k+1]-u*m[k] for k in range(L-1))
            low,high=(float(s)-sqrt(s*s-4*u))/2,(float(s)+sqrt(s*s-4*u))/2
            def slope(a):return sqrt(max(0,1/a-1))
            if opp:
                inferred.append(slope(low))
            else:
                inferred.extend([slope(low),slope(high)])
            print(' reverse' if opp else ' same   ', 'slopes',str(mix[0][1]),str(mix[1][1]),
                  '1/n^2',str(result),'end %.8f'%row[-1])
        recovered=2*inferred[2]/(inferred[0]-inferred[1])
        close(recovered,n)
        print(' gap ratio %.8f'%recovered)
    print('Two-edge collision at infinite time')
    for n in [2,3]:
        q=n-1
        p=(n+1)/(2*n)
        a=.5-sqrt((1-p)/p)/8
        b=.5+sqrt(p/(1-p))/8
        A,B=sqrt(1/a-1),sqrt(1/b-1)
        alpha=(A-B)/2
        gamma=(B-alpha*(n-1-2/n))/(4*q*q)
        assert min(alpha,gamma)>0
        mix=sectors(n,alpha,gamma,q,False)
        two=law(2,mix,.5)
        close(two,[307/512,154/512,51/512])
        print(' n',n,'alpha %.9f gamma %.9f'%(alpha,gamma),
              'two',' '.join('%.7f'%x for x in two),
              'three-end %.8f'%law(3,mix,.5)[3])
def dist(v, time):
    e,U=np.linalg.eigh(v)
    return abs(U@(np.exp(-1j*e*time)*U[0]))**2

def singles(L,n,J,alpha,gamma,q,opp,time,delta):
    # Solve two mobile positions without imposing a bound pair.
    hop=links(L,J)
    h=np.diag(-np.sqrt(hop/2),1)
    h+=h.T
    N=L+1
    V=np.kron(h,np.eye(N))+np.kron(np.eye(N),h)
    idx=np.arange(N)*(N+1)
    P=np.eye(N*N)[:,idx]
    Q=np.eye(N*N)-P@P.T
    r=np.r_[0,hop]+np.r_[hop,0]
    ef=alpha*(n*n-1)/(2*n)+gamma*q*q
    i,j=np.indices((N,N))
    position=np.zeros(N)
    unbound=0
    for w,g in sectors(n,alpha,gamma,q,opp):
        fv=float(g)
        W=np.diag((fv*np.minimum(i,j)+ef*abs(i-j)).ravel())+P@np.diag(r)@P.T
        Heff=P.T@(W-V@Q@V)@P
        close(Heff,matrix(L,J,fv))
        H=delta*Q+sqrt(delta)*V+W
        v=dist(H,time)
        position+=float(w)*v[idx]
        unbound+=float(w)*(1-v[idx].sum())
    ideal=np.array(law(L,sectors(n,alpha,gamma,q,opp),J,time),float)
    return unbound,(abs(ideal-position).sum()+unbound)/2

def binding():
    print('Single-source hops, L=4 J=alpha=1 gamma=1/20 t=1.43')
    for n in [2,3]:
        for opp in [False,True]:
            for delta in [100,1000,10000]:
                prob,tv=singles(4,n,1,1,.05,n-1,opp,1.43,delta)
                print(' n',n,'reverse',int(opp),'binding',delta,
                      'unbound %.8f TV %.8f'%(prob,tv))
            assert tv<.01

def thresholds():
    L=4
    e=(1-c(L))/400
    p2=(c(L)-e)/4
    p3=(c(L)+e)*(F(1,9)+F(8,9)*F(1,10)**L)
    def lower(p):
        return sum(comb(400,j)*p**j*(1-p)**(400-j) for j in range(19))
    print('Finite-time conservative endpoint probabilities',p2,p3)
    print('400 trials, select n=2 at 19 returns, max errors %.9f %.9f'%(
        lower(p2),1-lower(p3)))
    assert max(lower(p2),1-lower(p3))<F(1,20)
    # Changed preparation. Both models can have the same two opposing slopes.
    for n in [2,3]:
        row=law(4,[(F(1,4),0),(F(3,4),F(4))],F(1))
        assert opposite(moments(row))==F(1,4)
        print(' imposed singlet weight 1/4, n',n,'alpha',F(4,n),
              'estimated 1/n^2',opposite(moments(row)))

if __name__=='__main__':
    examples()
    binding()
    thresholds()
