"""R584. Algebraic tests of Pair.md. No global work hypothesis on random inputs."""
import numpy as np
from itertools import product

rng=np.random.default_rng(584841)
dag=lambda x:x.conj().T
def close(a,b):
    assert np.max(np.abs(a-b))<2.e-9,(a,b)

def operators(n):
    z=np.zeros((2**n,2**n),complex)
    G=[]
    bits=np.array(list(product((0,1),repeat=n)),int)
    for j in range(n):
        g=z.copy()
        ii=np.flatnonzero(bits[:,j]==0)
        g[ii+2**(n-1-j),ii]=1
        G.append(g)
    return G,bits

def check(n,want_pair=False,small=0.):
    G,bits=operators(n)
    bias=np.array([1,1,2,2,1,2][:n])
    label=bits@bias
    q=1/(1+2.**bias)
    rho=2.**(-label)
    rho/=rho.sum()
    c=np.zeros((n,n),complex)
    H=np.diag(rng.normal(size=n)@bits.T).astype(complex)
    w=2.
    a=.21
    m=2
    beta=w*np.sqrt(a*(1-a))
    u=w*(m-1+a)
    v=w*(m-a)
    if want_pair:
        H=np.diag(u*bits[:,0]+v*bits[:,1]+small*(rng.normal(size=n)@bits.T)).astype(complex)
    for i in range(n):
        for j in range(i+1,n):
            H+=np.diag((small if want_pair else 1)*rng.normal()*bits[:,i]*bits[:,j])
            if bias[i]!=bias[j]:continue
            z=(rng.normal()+1j*rng.normal())*(small if want_pair else 1)
            if want_pair and (i,j)==(0,1):z+=beta
            c[i,j]=z
            c[j,i]=z.conjugate()
            V=z*dag(G[i])@G[j]
            H+=V+dag(V)
    close(rho[:,None]*H,H*rho[None,:])
    C=[]
    groups={}
    for t in set(label):
        ii=np.flatnonzero(label==t)
        vals=np.linalg.eigvalsh(H[np.ix_(ii,ii)])
        groups[t]=(vals[0],vals[-1])
    W=max(hi-lo for lo,hi in groups.values())
    L=W/2
    for j in range(n):
        C.append(np.sum(rho*np.diag(H).real*(bits[:,j]-q[j]))/(q[j]*(1-q[j])))
    count=0
    for i in range(n):
        iz=np.flatnonzero(bits[:,i]==0)
        io=np.flatnonzero(bits[:,i]==1)
        s=1-q[i]
        r=q[i]/s
        sig=rho[iz]/s
        I=np.eye(len(sig))
        J=H[np.ix_(iz,io)]
        Q=H[np.ix_(iz,iz)]
        Q1=H[np.ix_(io,io)]
        B=dag(J)@J
        T=lambda A:np.sum(sig*A.diagonal())
        weight=lambda A:np.linalg.svd(A*sig[None,:],compute_uv=False).sum()
        R2=np.sum(abs(c[i])**2)
        close(T(B),s*R2)
        close(T(B@B),s*R2**2)
        close(T(dag(J@J)@J@J),2*s*s*(R2**2-np.sum(abs(c[i])**4)))
        assert np.sum(abs(c[i]))<=2*np.linalg.norm(J,ord=2)+1.e-10
        assert np.linalg.norm(J,ord=2)<=L+1.e-10
        for j in range(n):
            if i==j or bias[i]!=bias[j]:continue
            V=G[j][np.ix_(iz,iz)]
            X=dag(V)@V
            Y=V@dag(V)
            qj0=np.sum(sig*np.diag(Q).real*(bits[iz,j]-q[j]))/(q[j]*s)
            Z=Q@J-J@Q-v*J
            close(T(dag(V)@Z),s*c[i,j]*(qj0-v)+s*(1-2*q[i])*(c@c)[i,j])
            count+=1
            if abs(c[i,j])<1e-10:continue
            h=np.array([groups[t][1] for t in label[iz]])
            l1=np.array([groups[t][0] for t in label[io]])
            width=np.array([groups[t][1]-groups[t][0] for t in label[io]])
            E=np.diag(h)-Q
            O=Q1-np.diag(l1)
            dJ=weight(J-beta*V)
            dE=weight(E-a*w*Y)
            dO=weight(O-a*w*X)
            dg=np.sum(sig*abs(l1-h-(m-1)*w))
            dw=T(X@np.diag(abs(width-w))).real
            nu=(L+beta)*dJ
            assert weight(B-beta**2*X)<=nu+1e-9
            assert weight(J@dag(J)-beta**2*Y)<=r*nu+1e-9
            assert weight(Q1-Q-u*I)<=dg+dO+dE+1e-9
            assert abs(C[j]-qj0)<=weight(Q1-Q-u*I)+1e-9
            comm=L*dg+2*max(w,W)*dJ+beta*dw+(beta/r+L)*dE+a*w*dJ
            assert weight(Z)<=comm+1e-9
            rem=np.sum([abs(c[i,k])**2 for k in range(n) if k!=j])
            assert abs(C[j]-v)<=dg+dO+dE+comm/(s*abs(c[i,j]))+(
                (1-2*q[i])*np.linalg.norm(c[j])*np.sqrt(rem)/abs(c[i,j]))+1.e-9
            if want_pair and (i,j)==(0,1) and n==2:
                close(C[i],u)
                close(C[j],v)
                close(dg+dw+dE+dO+dJ+comm,0)
    return count,C[0],C[1]

if __name__=='__main__':
    count=sites=0
    for n in range(2,7):
        for _ in range(16):
            count+=check(n)[0]
            sites+=n
    print('Complex two-body fields, moment and row tests at',sites,'sites')
    print('Directed projected commutators with equal endpoint bias',count)
    _,u,v=check(2,True)
    print('Isolated pair, tested loading %.6f, partner %.6f, gap %.6f'%(u,v,v-u))
    print('Perturbed five-site controls (loading errors)')
    for eps in (.1,.01,.001,.0001):
        _,a,b=check(5,True,eps)
        print('%.4f   %.8f   %.8f'%(eps,abs(a-u),abs(b-v)))
    r=.5
    s=1/(1+r)
    for d in (2,3,4,16):
        k=(1-r**(d-1))/(1-r**d)
        print('D=%d moment mismatch / beta^4 %.9f'%(d,k*(k/s-1)))
