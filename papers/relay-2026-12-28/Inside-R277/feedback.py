"""A coherent controller, a wholly classical stop, and a diagnostics budget."""
import numpy as np
from calibrate import dag,unit,norm,certificate,quiet,rotor
rng=np.random.default_rng(279)
def isom(n,m):
    z=rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
    return np.linalg.qr(z)[0]
def stack(K):
    # outside index (setting, outcome) as rows, setting as columns
    p=len(K);q=len(K[0]);d=len(K[0][0])
    z=np.zeros((p*q*d,p*d),complex)
    for i,L in enumerate(K):z[i*q*d:(i+1)*q*d,i*d:(i+1)*d]=np.vstack(L)
    assert norm(dag(z)@z-np.eye(p*d))<1.e-11
    return z
def outside(v,d):
    x=v.reshape(-1,d)
    return x@dag(x)
def dist(v,w,d,m):
    # direct diagonalization after joint compression
    x=v.reshape(-1,d);y=w.reshape(-1,m)
    q=np.linalg.qr(np.hstack((x,y)))[0]
    return abs(np.linalg.eigvalsh(outside(dag(q)@x,d)-outside(dag(q)@y,m))).sum()/2
def feedback():
    counts=0;nontriv=0
    for i in range(40):
        d=2;m=3
        # Each candidate has two settings, two coherent outputs.
        K=[list(isom(2*d,d).reshape(2,d,d)) for _ in range(2)]
        T=[]
        for L in K:
            W=np.array([np.block([[A,np.zeros((2,1))],[np.zeros((1,2)),np.array([[1/np.sqrt(2)]])]]) for A in L])
            M=W.reshape(2*m,m)+10.**(-6+i%6)*isom(2*m,m)
            vals,V=np.linalg.eigh(dag(M)@M)
            T.append(list((M@(V*(1/np.sqrt(vals)))@dag(V)).reshape(2,m,m)))
        p,Z,e,h,g,beta,D,F=certificate(K,T,unit(m),[(),((0,0),)])
        assert h==0
        H=stack(K);J=stack(T)
        a=np.sqrt(max(0,1-D));b=np.sqrt(1+D)
        c=(a+b)/2;r=(b-a)/2
        z=isom(2,1)[:,0]
        x=np.kron(z,unit(d));y=np.kron(z,unit(m))
        for t in range(1,7):
            x=np.kron(np.eye(2**(t-1)),H)@x
            y=np.kron(np.eye(2**(t-1)),J)@y
            U=isom(2**(t+1),2**(t+1))
            # Mix output and control labels before choosing the next coherent action.
            x=U@x.reshape(-1,d);y=U@y.reshape(-1,m)
            assert norm(y-x@F.T)<=t*e+1.e-11
            Dobs=dist(x,y,d,m)
            assert Dobs<=t*e+r+1.e-11
            n=rng.integers(1,len(U))
            p0=norm(x[:n])**2
            Dc=dist(x[:n]/np.sqrt(p0),y[:n]/norm(y[:n]),d,m)
            limit=(t*e/np.sqrt(p0)+r)/c
            nontriv+=int(limit<1)
            assert Dc<=limit+1.e-11
            x=x.ravel();y=y.ravel();counts+=1
    print(f'{counts} coherent readers and {counts} conditional records passed, {nontriv} conditional caps below one.')

def stopped():
    # Rotate for n ticks on a classical random branch of mass w. Then read.
    # After bit 1, the true reader never stops. Ideal bit 1 is impossible.
    for n in (1,8,128,2048):
        for frac in (1.,.1,.001,1.e-7):
            theta=np.pi/(2*n)
            p,Z,e,h,g,beta,D,F=certificate(quiet(),rotor(theta),unit(2),[()])
            tv=frac*np.sin(n*theta)**2
            assert abs(tv-frac)<1.e-12 and tv<=e*(n+1)*frac
    # Geometric number of turns and a coherent read, keep the stopping time.
    for q in (1.,.3,.05,.01):
        for theta in (.0001,.01,.1):
            e=2*np.sin(theta/2)
            n=np.arange(1,10000)
            prob=q*(1-q)**(n-1)
            tv=prob@abs(np.sin(theta*n))
            assert abs(prob.sum()-1)<1.e-11 and tv<=e*(1+1/q)+1.e-12
    print('16 nontermination and 12 geometric stopping comparisons passed.')

def resource():
    alpha=.05
    print('One-sided 95 percent test. Zero clicks. Required margin 10 percent.')
    print('  horizon    no-click N   shallow necessary N (angle 0.101/(L-1))')
    for L in (4,16,64,256):
        N=int(np.ceil(np.log(alpha)/np.log1p(-.1**2/(10*L**2))))
        upper=lambda n: -np.expm1(np.log(alpha)/n)
        assert L*np.sqrt(10*upper(N))<=.1<L*np.sqrt(10*upper(N-1))
        theta=.101/(L-1)
        assert np.sin((L-1)*theta)>.1
        # At most one use per fresh diagnostic, no false rejection on the null.
        lower=int(np.ceil(np.log(alpha)/(2*np.log(np.cos(theta)))))
        print(f'{L:9d} {N:13d} {lower:24d}')
    print('The certificate covers L uses. The lower example uses L-1 turns and one read.')

if __name__=='__main__':
    feedback();stopped();resource()
