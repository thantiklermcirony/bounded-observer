"""Forward experiments and independent direct checks. No measured data."""
from itertools import permutations, product
import numpy as np

if not __debug__: raise RuntimeError("Keep assertions enabled")
def close(x,y): np.testing.assert_allclose(x,y,atol=4e-10,rtol=4e-10)
def adj(x):return x.conj().swapaxes(-2,-1)
def square(x):return inner(x,x)

def kit():
    # Two three-way splits, dimension two behind them, in a mixed basis.
    rng=np.random.default_rng(91)
    Q,_=np.linalg.qr(rng.normal(size=(18,18))+1j*rng.normal(size=(18,18)))
    def mix(a):return Q@np.kron(a,np.eye(2))@adj(Q)
    p=[mix(np.diag(r)) for r in np.eye(9)]
    q=mix(np.ones((9,9))/9)
    units={(i,j):9*x@q@y for i,x in enumerate(p) for j,y in enumerate(p)}
    close(sum(p),np.eye(18))
    for i,x in enumerate(p):
        close(9*x@q@x,x);close(9*q@x@q,q)
        close(np.trace(x),2)
        close(units[i,i],x)
    for (i,j),a in units.items():
        close(adj(a),units[j,i])
        for (k,l),b in units.items():
            close(a@b,units[i,l] if j==k else 0)
    # Identical pair overlaps, one coherent marker and one commuting marker.
    x=np.diag([1]*3+[0]*6)
    q1=np.kron(np.ones((3,3))/3,np.eye(3))
    q2=np.kron(np.eye(3),np.diag([1,0,0]))
    out=[]
    for r in (q1,q2):
        out.append([np.trace(x@r)/3,np.trace(x@r@x@r)/3])
    close(out,[[1/3,1/9],[1/3,1/3]])
    print('18 dimensions, 81 matrix units, 6561 multiplication checks.')
    print('Given one label: first and repeated marker returns',np.round(out,6).tolist())

n=3
words=list(product(range(3),repeat=n))
N=len(words)
edges=list(permutations(range(n),2))
M=len(edges)
J=np.diag([w.count(1) for w in words])
K=np.diag([sum(w) for w in words])
L=[]
for i,j in edges:
    a=np.zeros((N,N),complex)
    for k,w in enumerate(words):
        if (w[i],w[j])==(0,2):
            v=list(w)
            v[i]=v[j]=1
            a[words.index(tuple(v)),k]=1
    L.append(a)
L=np.array(L)
peak=words.index((1,1,1))
P=np.diag(np.eye(N)[peak])
sign=np.eye(N)-2*P
diag=np.diag(np.eye(N)[0])*np.sqrt(7)
direct=L+adj(L)
imag=np.array([(L[e]+1j*L[edges.index((j,i))])/np.sqrt(2)
    for e,(i,j) in enumerate(edges) if i<j])
def site_average(x):
    out=np.zeros_like(x,complex)
    for i in range(n):
        ind=[np.array([r for r,w in enumerate(words) if w[i]==a]) for a in range(3)]
        reduced=sum(x[:,a[:,None],a] for a in ind)/3
        for a in ind:out[:,a[:,None],a]+=reduced/n
    return out
def move(X,U):return U@X@adj(U)
def motion(h):
    e,u=np.linalg.eigh(h)
    delta=e[:,:,None]-e[:,None,:]
    def f(x,r,orient=1):
        factor=1 if r==0 else r/(r-1j*orient*delta)
        return u@((adj(u)@x@u)*factor)@adj(u)
    def at(t):
        return (u*np.exp(-1j*t*e)[:,None,:])@adj(u)
    return f,at
def inner(x,y):return np.vdot(x,y).real/(x.shape[0]*x.shape[1])
def wait(h):
    f,at=motion(h)
    def loss(x,r):return inner(f(x,0),f(x,0)-f(x,r))
    close(loss(K,1),0)
    a,c,d=[loss(J,r)+loss(J@J,r) for r in (1,2,3)]
    b=(4*c-a)/(a-c)
    close((b+1)**2*a/24-(b+4)**2*c/15+(b+9)**2*d/40,0)
    close(b,4)
    # Read the same count at the two ends. The first interval
    # transports the post-measurement ensemble forward as a state.
    start={r:f(J,r,-1) for r in (0,1,2)}
    finish={r:f(J,r,1) for r in (0,1,2)}
    def correl(T):
        end={s:T(finish[s]) for s in finish}
        raw={(r,s):inner(start[r],end[s]) for r,s in product(start,finish)}
        def centered(r,s):
            return (b+r*r)*(b+s*s)*(raw[r,s]-raw[0,s]-raw[r,0]+raw[0,0])
        return centered(1,2)+centered(2,1)-centered(1,1)-centered(2,2),raw
    W=correl(lambda x:x)[0]
    close(W,(b+1)*loss(J,1))
    V=1j*(h@J-J@h)
    close(W,square(V))
    retained,raw=correl(site_average)
    close(retained,inner(V,site_average(V)))
    # Independent state picture including full double exponential averaging.
    after=site_average(start[2])
    close(raw[2,2],inner(start[0],f(after,2,-1)))
    return W,retained/W,raw,at,correl

def outputs(at,t):
    u=at(t)
    return np.array([(adj(u)@np.diag(J.diagonal()==k)@u).mean(axis=0) for k in range(n+1)])
def predicted(t):
    j=J.diagonal()
    z=np.array([w.count(0) for w in words])
    l=n-j-z
    up=np.sin(t)**2*z*l/M
    down=np.sin(t)**2*j*(j-1)/M
    return np.array([np.diag((j==k)*(1-up-down)+(j+2==k)*up+(j-2==k)*down)
                     for k in range(n+1)])
def cases():
    cases={'pair':direct, 'phase':sign@direct@sign, 'only111':P@L+adj(L)@P,
        'idle':direct+diag, 'imaginary':imag+adj(imag)}
    answers={}
    for name,h in cases.items():
        # A persistent, unbiased sign kills single-time interference
        # between different initial counts without changing the velocity kernel.
        h=np.concatenate((h,-h))
        W,r,raw,at,correl=wait(h)
        answers[name]=(W,r,raw,at,correl)
        if name in ['pair','phase','idle']:
            for t in (0,.07,.39,np.pi/4,np.pi/2,2.42,6.95):
                close(outputs(at,t),predicted(t))
        u=outputs(at,np.pi/2)
        idx=words.index((0,2,2))
        pr=u[2,idx,idx].real
        print('%-10s W=%.8f   retained=%.8f   raw22=%.8f   022 up=%.8f'%(name,W,r,raw[2,2],max(0,pr)))
        if name!='imaginary':
            defects=[k for k,w in enumerate(words) if sorted(w)==[0,1,2]]
            close(u[3][np.ix_(defects,defects)],np.eye(M)/M)
    close([a[1] for a in answers.values()],[1/3,1/27,1/9,1/3,1/3])
    diff=answers['phase'][2][2,2]-answers['pair'][2][2,2]
    close(diff,4/243)
    print('Raw rate-two difference: full count 4/243, sampled endpoints 4/2187.')
    return answers
def phases(ans,name):
    W,r,raw,at,correl=ans
    masks=np.array(list(product([1,-1],repeat=2*n)))
    signs=np.array([[a[i]*a[j+n] for i,j in edges] for a in masks])
    close(signs.T@signs/len(masks),np.eye(M))
    g=9*W/(8*M)
    seen=np.zeros((M,M))
    gram=np.zeros((M,M),complex)
    sq=[]
    for perm in permutations(range(n)):
        A=[edges.index((perm[i],perm[j])) for i,j in edges]
        dest=[words.index(tuple(w[perm.index(i)] for i in range(n))) for w in words]
        inv=np.argsort(dest)
        vals=[]
        for phase in (1,1j):
            ys=[]
            for a in masks:
                diag=np.array([np.prod([phase*a[i] if w[i]==0 else a[n+i] if w[i]==2 else 1
                                      for i in range(n)]) for w in words]).conj()
                def action(X):
                    t=diag[None,:,None]*X*diag.conj()[None,None,:]
                    return t[:,inv,:][:,:,inv]
                kk=correl(action)[0]
                ys.append(kk*9/8)
            err=np.array(ys)-g*phase.real*(signs@(np.array(A)==np.arange(M)))
            sq.append(np.mean(err**2))
            vals.append(signs.T@np.array(ys)/len(masks))
        gram[A,np.arange(M)]+=vals[0]-1j*vals[1]
        seen[A,np.arange(M)]+=1
    assert seen.min()>0
    gram/=seen
    if name=='imaginary':
        B=np.array([[a[peak,np.where(l[peak])[0][0]] for l in L] for a in imag])
        close(gram,adj(B)@B/len(B))
        close(np.mean(sq),1/72)
    else:
        close(gram,np.eye(M)/M)
        close(np.mean(sq),0)
    close(np.mean(sq),np.linalg.norm(gram-g*np.eye(M))**2/(2*M))
    print('%-10s mask residual %.8f   rank %d   largest imaginary entry %.8f'%(
          name,np.mean(sq),np.linalg.matrix_rank(gram,tol=1e-8),abs(gram.imag).max()))

def interruption():
    exchange=np.eye(3)[[1,0,2]]
    gate=np.kron(exchange,np.eye(9))
    end=np.diag(J.diagonal()==2)
    vec=np.zeros(N);vec[peak]=1
    answer=[]
    for h in (direct,sign@direct@sign):
        h=np.concatenate((h,-h))
        f,at=motion(h)
        u=at(np.pi/4)
        peak_probs=np.linalg.norm(end@u@gate@u@vec,axis=1)**2
        density=f(move(f(P,2,-1),gate),2,-1)
        random_probs=np.trace(end@density,axis1=1,axis2=2).real
        for t,s in product((.47,1.33,np.pi/4),repeat=2):
            prob=np.mean(np.linalg.norm(end@at(s)@gate@at(t)@vec,axis=1)**2)
            ref=(1+np.cos(t)**2+np.cos(t+(-1 if answer else 1)*s)**2)/3
            close(prob,ref)
        answer.append([peak_probs.mean(),random_probs.mean()])
    close(answer,[[1/2,3/4],[5/6,5/6]])
    print('P(J=2) after one 0/1 exchange. Rows pair and spectator, columns fixed and random.')
    print(np.round(answer,8).tolist())
    # Sharp-count condition and the need for persistent signs in this example.
    assert np.max(abs(outputs(motion(direct)[1],.39)-outputs(motion(sign@direct@sign)[1],.39)))>.01
    for r in (2,):
        # Refreshing the sign destroys the cross term even when the address stays put.
        for h in (direct,sign@direct@sign):
            p1=motion(h)[0]; p2=motion(-h)[0]
            def avg(x):return (p1(x,r,-1)+p2(x,r,-1))/2
            dist=avg(move(avg(P),gate))
            close(np.trace(end@dist,axis1=1,axis2=2).mean().real,19/24)
    print('Refreshing the sign at the pulse gives 19/24 for both (random case).')

if __name__=='__main__':
    kit()
    ans=cases()
    interruption()
    for name in ('pair','imaginary'):phases(ans[name],name)
    print('All forward comparisons passed. Values computed from finite matrices.')
