"""Observable tests for an unknown two-site contact. No laboratory data."""
import itertools as it,math
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm
from scipy.stats import binom

if not __debug__:raise RuntimeError('Keep assertions enabled.')
def close(x,y,e=5.e-10):
    np.testing.assert_allclose(x,y,rtol=e,atol=e)
def adj(A):return A.conj().T
def base(n):
    words=list(it.product(range(3),repeat=n))
    d=len(words)
    index={w:i for i,w in enumerate(words)}
    J=np.array([w.count(1) for w in words])
    Z=np.array([w.count(0) for w in words])
    T=n-J-Z
    K=J+2*T
    L={}
    for i,j in it.permutations(range(n),2):
        A=np.zeros((d,d))
        for k,w in enumerate(words):
            if (w[i],w[j])==(0,2):
                y=list(w)
                y[i]=y[j]=1
                A[index[tuple(y)],k]=1
        L[i,j]=A
    return words,J,Z,T,K,L

def models(n,L):
    # Each list is one block-diagonal Hamiltonian with an unobserved
    # uniformly mixed classical control. The blocks act on ALL words.
    edges=list(it.combinations(range(n),2))
    def pair(e,s):return (L[e]+s*L[e[::-1]])/math.sqrt(2)
    def make(A):return A+adj(A)
    data={'directed':[make(l) for l in L.values()],
          'coherent':[make(pair(e,s)) for e in edges for s in (1,-1)],
          'same sign':[make(pair(e,1)) for e in edges],
          'sparse':[make(l) for (i,j),l in L.items() if (i-j)%n in {1,n-1}]}
    if n==4:
        match=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
        # Half the blocks idle. Other blocks run two simultaneous
        # independent, oriented contacts on disjoint edges.
        active=[make(L[e[::i]]+s*L[f[::j]]) for e,f in match
                for i,j,s in it.product([1,-1],repeat=3)]
        data['two at once']=active+[np.zeros_like(active[0])]*len(active)
        # A spread of contact frequencies, still with the right mean square coupling.
        data['two speeds']=[a*g for a in [math.sqrt(.5),math.sqrt(1.5)] for g in data['directed']]
    return data

def spectra(Hs,J):
    out=[]
    for h in Hs:
        e,v=np.linalg.eigh(h)
        x=(e[:,None]-e)**2
        A=adj(v)@(J[:,None]*v)
        B=adj(v)@((J**2)[:,None]*v)
        out.append((x,abs(A)**2,abs(B)**2))
    return np.array(out)

def fit(values):
    a,b,c=values
    r=(4*b-a)/(a-b)
    return r, (r+1)**2/24*a-(r+4)**2/15*b+(r+9)**2/40*c

def timers(Hs,J):
    x,A,B=spectra(Hs,J).transpose(1,0,2,3)
    norm=len(J)*len(Hs)
    out=[]
    for w in [A,B,A+B]:
        rates=np.array([(w*x/(x+i*i)).sum()/norm for i in (1,2,3)])
        b,loss=fit(rates)
        check=(w*x*(x-b)**2/((x+1)*(x+4)*(x+9))).sum()/norm
        close(loss,check)
        out.append((rates,b,abs(loss)))
    return out

def dynamics(Hs,t):
    return [expm(-1j*h*t) for h in Hs]

def actual(U,diag):
    return sum(adj(u)@(diag[:,None]*u) for u in U)/len(U)
def maxerr(A):return np.max(abs(A))
def shell_error(U,J,K,Z,T,s,probe):
    # Test on every input density operator within a sharp (K,J) block,
    # including complex coherences. Do not project the output sites separately.
    n=int(max(J))
    err=0.
    for ell in range(n+1):
        if ell not in J:continue
        M=actual(U,(J==ell).astype(float))
        p=s*Z*T/(n*(n-1))
        d=s*J*(J-1)/(n*(n-1))
        expected=(J==ell)*(1-p-d)+(J+2==ell)*p+(J-2==ell)*d
        mask=(J[:,None]==J)&(K[:,None]==K)
        err=max(err,maxerr((M-np.diag(expected))*mask))
    response=actual(U,J)
    expected=J+2*s*(Z*T-J*(J-1))/(n*(n-1))
    mean_error=maxerr((response-np.diag(expected))*mask)
    if probe:
        close(err,0.)
        close(mean_error,0.)
    return err,mean_error

def probe_data(Hs,J,K):
    n=max(J)
    target=(J==n-2)&(K==n)
    # Integrate exactly at exponential rate 1. Only first and second
    # moments of changes are used, including when more than one jump is possible.
    def channel(f):
        r=np.zeros((len(J),len(J)),complex)
        for h in Hs:
            e,v=np.linalg.eigh(h)
            G=adj(v)@(f[:,None]*v)
            r+=v@(G/(1-1j*(e[:,None]-e)))@adj(v)
        return (r/len(Hs))[np.ix_(target,target)]
    x=J-(n-2)
    Y=(channel(x*x)+2*channel(x))/8
    m=len(Y)
    diag=np.diag(Y).real
    trials=list(diag)
    for i,j in it.combinations(range(m),2):
        for phase in (1.,1j):
            state=np.eye(m,dtype=complex)[i]+phase*np.eye(m)[j]
            trials.append((state.conj()@Y@state).real/2)
    assert len(trials)==m*m
    avg=diag.mean()
    vib=np.mean((diag[:,None]-diag[None,:])**2)/2
    per=[]
    for i,j in it.permutations(range(m),2):
        def score(t):
            state=np.eye(m,dtype=complex)[i]+t*np.eye(m)[j]
            return (state.conj()@Y@state).real/2
        for phase in (1.,1j):
            per.append((score(phase)-score(-phase))**2/4)
    v=vib+2*(m-1)*np.mean(per)
    close(np.linalg.norm(Y-avg*np.eye(m))**2,m*v)
    a=m*avg**2/(avg**2+vib)
    r=m*avg**2/(avg**2+v)
    eig=np.linalg.eigvalsh(Y)
    assert min(eig)>-1.e-10
    assert max(abs(eig-avg))<=math.sqrt((m-1)*v)+1.e-10
    assert a<=sum(diag>1.e-10)+1.e-10 and r<=np.linalg.matrix_rank(Y,tol=1.e-10)+1.e-10
    print('  minimum directed contacts %.3f, effective rank %.3f'%(a,r))
    return min(diag),max(diag),min(trials),max(trials)

def run():
    for n in [2,3,4]:
        words,J,Z,T,K,L=base(n)
        models_n=models(n,L)
        ref=np.array([25,20,16])/61
        prod=np.prod(ref[np.array(words)],axis=1)
        for label,Hs in models_n.items():
            if n<4 and label not in {'directed','coherent'}:continue
            ideal=label in {'directed','coherent'}
            for h in Hs:
                close(h*prod[:,None],h*prod)
            t=timers(Hs,J)
            rate,b,loss=t[-1]
            if ideal:
                close(b,4.)
                close(loss,0.)
            if n==4:
                print('%-13s inferred b %.8f; J residual %.8f; joint residual %.8f'%(label,b,t[0][2],loss))
                if label=='two at once':
                    close(t[0][2],0.)
                    assert loss>1.e-5
                if label=='two speeds':assert t[0][2]>1.e-5
                if label in {'directed','coherent','sparse','same sign'}:
                    a,c,d,e=probe_data(Hs,J,K)
                    print('  one rate, basis [%.7f,%.7f], including phase probes [%.7f,%.7f]'%(abs(a),c,abs(d),e))
                    if ideal:close([a,c,d,e],[1/30]*4)
                    if label=='sparse':assert c-a>.04
                    if label=='same sign':close([a,c,d,e],[1/30,1/30,1/30,1/15])
            for time in [0.19,math.pi/4,math.pi/2,2.9]:
                U=dynamics(Hs,time)
                err,avg=shell_error(U,J,K,Z,T,math.sin(time)**2,ideal)
                if n==2 and abs(time-math.pi/2)<1.e-9:
                    p=np.mean([abs(u[words.index((2,0)),words.index((0,2))])**2 for u in U])
                    print('two-site %s, exchanged endpoint %.6f'%(label,p))
                    close(p,0 if label=='directed' else .25)
                if n==4 and label=='two at once':
                    close(avg,0.)
                    if abs(time-math.pi/2)<1.e-9:
                        i=words.index((1,)*4)
                        out=np.mean([abs(u[:,i])**2 for u in U],axis=0)
                        prob=[out[J==j].sum() for j in [0,2,4]]
                        close(prob,[.5,0,.5])
                        print('  peak distribution on 0,2,4 from all middle',np.round(prob,6).tolist(),'; mean matches')
        print('n=%d, both accepted mechanisms: full sharp-sector count matrices agree at four delays.'%n)

def transition(Hs,rate):
    # Exponential integral of every basis transition probability,
    # including interference between eigenmodes.
    out=np.zeros_like(Hs[0],dtype=float)
    for h in Hs:
        val,V=np.linalg.eigh(h)
        W=rate/(rate+1j*(val[:,None]-val))
        A=(V[:,:,None]*V[:,None,:].conj()).reshape(len(h),-1)
        out+=np.real((A*W.reshape(-1))@adj(A))/len(Hs)
    close(out.sum(0),1.)
    close(out.sum(1),1.)
    return out

def more():
    words,J,Z,T,K,L=base(2)
    for label,Hs in models(2,L).items():
        if label not in {'directed','coherent'}:continue
        D=transition(Hs,1.)
        for probs in ([25,20,16],[25,21,15]):
            p=np.array(probs)/sum(probs)
            prod=np.prod(p[np.array(words)],axis=1)
            drift=np.log(prod)@(prod-D@prod)
            if probs[1]==20:close(drift,0.)
            else:assert drift>0
            if label=='directed':print('Reference',probs,'surprise gain per group %.10f nats'%abs(drift))
        q=[]
        for rate in [4.,8.]:
            kernel=transition(Hs,rate)
            q.append((kernel*(J[:,None]!=J))[:,K==2].sum()/3)
        close(q,[1/15,1/51])
        print(label,'stationary k=2 change, rates 4 and 8: %.9f %.9f'%tuple(q))
    # Without a neutral memory, equilibrium alone permits a binary population swap.
    swap=np.eye(4)[[0,2,1,3]]
    tau=np.diag([.8,.2])
    close(swap@np.kron(tau,tau)@swap,np.kron(tau,tau))
    close((swap@np.kron(np.diag([1.,0.]),tau)@swap).diagonal().reshape(2,2).sum(1),[.8,.2])

    # Genuine noncommutative contact using an n-dimensional mixed environment.
    n=4
    words,J,Z,T,K,L=base(n)
    # Restrict to k=n to keep the complete matrix small.
    idx=(K==n)
    j=J[idx]
    d=len(j)
    B={e:math.sqrt(n)*np.outer(np.eye(n)[e[0]],np.eye(n)[e[1]]) for e in L}
    C=sum(np.kron(B[e],op[np.ix_(idx,idx)]) for e,op in L.items())
    H=C+adj(C)
    close(C@C,0.)
    close(np.array([[np.trace(adj(b)@c)/n for b in B.values()] for c in B.values()]),np.eye(n*(n-1)))
    rng=np.random.default_rng(2289)
    for i in np.unique(j):
        v=(rng.normal(size=d)+1j*rng.normal(size=d))*(j==i)
        v=v/np.linalg.norm(v)
        rho=np.kron(np.eye(n)/n,np.outer(v,v.conj()))
        close(np.trace(C@rho@adj(C)),((n-i)/2)**2)
        close(np.trace(adj(C)@rho@C),i*(i-1))
    loss=timers([H],np.tile(j,n))[-1][2]
    assert loss>1.e-4
    print('Four-state neutral memory, correct short-time strengths, conditional-sector timing residual %.7f'%loss)

    dark()
    # Classical squared frequency mixture: positive three-wait loss at every
    # choice of scale unless the nonzero support is a singleton.
    for b in range(1,16):
        for v in range(65):
            x=F(v,4)
            calc=F((b+1)**2,24)*x/(x+1)-F((b+4)**2,15)*x/(x+4)+F((b+9)**2,40)*x/(x+9)
            assert calc==x*(x-b)**2/((x+1)*(x+4)*(x+9))
            assert (calc==0)==(x in [0,b])
    print('975 exact rational spectral checks passed.')
    for p,q in [(F(1,15),F(1,51))]:
        assert p/(p+2*q)==F(17,27) and (p+2*q)/3==F(3,85)
    for a,b,tag in [(1.,1.,'ideal'),(.98,1.02,'relative 2 percent')]:
        attempts=18000;count=512;cut=290
        null=b/(a+b)
        alternative=17*a/(17*a+10*b)
        false=binom.sf(cut-1,count,null)
        miss=binom.cdf(cut-1,count,alternative)
        low=binom.cdf(count-1,attempts,3*a/85)
        assert false<.01 and miss+low<.01
        print('%s: conditional false %.10f, miss %.10f, too few under model %.10f'%(tag,false,miss,low))
    # Predicted rates for a single ordered-pair discriminator, not a data fit.
    print('20 event absent over 20 independent inputs under coherent model: %.9f'%(0.75**20))

def dark():
    # Two visible three-level sites with one maximally mixed hidden bit.
    words,J,Z,T,K,L=base(2)
    j=np.tile(J,2)
    idx=lambda x,b:words.index(x)+9*b
    a=(1,1); u=(0,2); v=(2,0)
    def link(i,k):
        h=np.zeros((18,18),complex)
        h[i,k]=h[k,i]=1.
        return h
    H=link(idx(a,0),idx(u,0))+link(idx(a,1),idx(v,1))
    D=link(idx(u,1),idx(v,0))
    close(H@D,0.)
    close(D*j[:,None],j*D)
    controls=[0.,.25,.5,.75,1.,2.4,13.7]
    for g in controls:
        R=H+g*D
        for t in [.04,.5,math.pi/2,2.78]:
            U=expm(-1j*t*R)
            U0=expm(-1j*t*H)
            for count in range(3):
                A=np.diag(j==count)
                close(adj(U)@A@U,adj(U0)@A@U0)
            p=sum(abs(U[idx(v,b),idx(u,c)])**2 for b,c in it.product(range(2),repeat=2))/2
            close(p,.5*math.sin(g*t)**2)
        T=transition([R],1.)
        p=sum(T[idx(v,b),idx(u,c)] for b,c in it.product(range(2),repeat=2))/2
        close(p,g*g/(1+4*g*g))
        close(math.sqrt(max(0.,p)/(1-4*p)),g,2.e-8)
        print('dark %.2f, peak %.8f, rate-one wait %.8f'%(g,.5*math.sin(g*math.pi/2)**2,p))

if __name__=='__main__':
    run()
    more()
