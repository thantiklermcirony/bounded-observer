"""One return detector. No complex measurements, coherent bypass or size input.
A program has entries (chronological cut, local phase), the unlisted cuts idle.
Python 3.11 and NumPy. Numerical tolerances are for the printed fixtures only.
"""
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='1'
from math import gcd,lcm
from itertools import product
from functools import lru_cache
import numpy as np
if not __debug__: raise RuntimeError("Assertions required.")
ZERO=2e-9
TOL=2e-7
def close(x,y,tol=TOL):
    err=np.max(np.abs(np.asarray(x)-y))
    assert err<tol,err
def phase(x):
    assert abs(x)>1.e-12
    return x/abs(x)
def canonical(p):return tuple(sorted((k,z) for k,z in p.items() if z!=1))
def circuit(U,v):
    # Return only the event probability. A single-particle phase plate
    # on the preparation ray. No angle or matrix enters the learner.
    close(U.conj().T@U,np.eye(len(U)))
    close(np.vdot(v,v),1)
    def ask(t,program):
        x=v.copy()
        p=dict(program)
        assert all(0<k<t and z in (-1,1,1j) for k,z in program)
        for k in range(1,t+1):
            x=U@x
            if k in p:x=x+(p[k]-1)*np.vdot(v,x)*v
        return abs(np.vdot(v,x))**2
    return ask

class Learn:
    def __init__(self,oracle):
        self.ask=oracle
        self.cache={}
        self.u={0:1.}
        self.witness={}
        self.b={}
        self.groups={}
        self.direct=0
    def measure(self,t,p):
        key=t,canonical(p)
        if key not in self.cache:self.cache[key]=self.ask(*key)
        return self.cache[key]
    def signal(self,t,p,i):
        # P(z)=|A+zD|^2. Recover D conjugate(A).
        P,Q,R=(self.measure(t,{**p,i:z}) for z in (1,-1,1j))
        return (P-Q)/4 + 1j*((P+Q)/2-R)/2
    @lru_cache(None)
    def amp(self,t,prog):
        if not prog:return self.u[t]
        i,z=prog[0]
        tail=prog[1:]
        return self.amp(t,tail)+(z-1)*self.b[t].get(i,0)*self.u[i]*self.amp(
                t-i,tuple((k-i,a) for k,a in tail))
    def witness_pair(self,t,i):
        a,b=self.witness[i],self.witness[t-i]
        p={**a,**{k+i:z for k,z in b.items()}}
        g=self.amp(i,canonical(a))*self.amp(t-i,canonical(b))
        assert abs(g)>1.e-10
        return p,g
    def learn_time(self,t):
        assert t==len(self.u)
        u=self.u[t]=np.sqrt(max(0.,self.measure(t,{})))
        if u<ZERO:u=self.u[t]=0.
        self.b[t]={}
        active={i for i in range(1,t) if i in self.witness and t-i in self.witness}
        # Connected cuts share a nonzero further subdivision.
        groups=[]
        while active:
            i=min(active)
            g={i:1.}
            active.remove(i)
            frontier=[i]
            for j in frontier:
                for k in sorted(active):
                    if abs(j-k) not in self.witness:continue
                    a,b=sorted((j,k))
                    # b[t,a] b[t-a,b-a] = b[t,b] b[b,a]
                    ratio=self.b[t-a][b-a]/self.b[b][a]
                    g[k]=g[j]*(ratio if j==a else 1/ratio)
                    frontier.append(k)
                    active.remove(k)
            groups.append(g)
        self.groups[t]=len(groups)
        if u>0:self.witness[t]={}
        for number,g in enumerate(groups):
            i=min(g)
            p,D=self.witness_pair(t,i)
            assert set(p)<=set(g)
            # All extra terms stay within g.
            F=sum((z-1)*g[k]*self.u[k]*self.amp(t-k,canonical(
                 {j-k:b for j,b in p.items() if j>k})) for k,z in p.items())
            if u==0 and number==0:
                beta=1.
                base=p if abs(F)>=abs(F-2*D) else {**p,i:-1}
                ref=F if abs(F)>=abs(F-2*D) else F-2*D
                self.witness[t]=base
                close(abs(ref)**2,self.measure(t,base))
            else:
                refval=u if u else ref
                pattern=p if u else {**base,**p}
                cross=self.signal(t,pattern,i)
                beta=(cross/D-(F-D).conjugate())/refval.conjugate()
                close(abs(beta),1)
                beta=phase(beta)
                if not u:self.direct+=1
            self.b[t].update({k:beta*z for k,z in g.items()})
    def power(self,a,t):
        assert t%a==0
        x=self.u[a]
        for k in range(2*a,t+1,a):x=phase(x*self.b[k][a])
        return phase(x)
    def moments(self,n):
        # Recover a common choice of time phase.
        z={0:1.+0j}
        for k in range(1,n+1):
            if self.u[k]==0 or self.b[k]:continue
            values=[]
            for j,y in z.items():
                if not j or (j>1 and 1 in z):continue
                t=lcm(j,k)
                val=self.power(k,t)/self.power(j,t)
                values.append((t//k,val*y**(t//j)))
            if not values:z[k]=1.
            else:
                h,q=min(values,key=lambda x:x[0])
                roots=np.exp(1j*(np.angle(q)+2*np.pi*np.arange(h))/h)
                x=min(roots,key=lambda a:max(abs(a**b-c) for b,c in values))
                for b,c in values:close(x**b,c)
                z[k]=x
        for t in range(1,n+1):
            if not self.b[t]:continue
            i=min(self.b[t])
            z[t]=phase(z[i]*z[t-i]/self.b[t][i])
            for j,y in self.b[t].items():close(z[t]*y,z[j]*z[t-j])
        return np.array([self.u[k]*z.get(k,0) for k in range(n+1)])
    def solve(self,cap=64):
        for n in range(1,cap+1):
            if n not in self.u:self.learn_time(n)
            A=[k for k in range(1,n+1) if self.u[k] and not self.b[k]]
            H=n if 1 in A else max([n]+[lcm(k,j) for k in A for j in A if k<j])
            if H>cap:raise ValueError("Audit depth exceeded")
            while len(self.u)<=H:self.learn_time(len(self.u))
            r=self.moments(n)
            G=np.array([[r[j-i] if i<=j else r[i-j].conjugate()
                         for j in range(n+1)] for i in range(n+1)])
            vals=np.linalg.eigvalsh(G)
            assert vals[0]>-TOL
            if vals[0]<ZERO:
                assert vals[1]>ZERO
                self.n=n
                self.h=len(self.u)-1
                self.r=r
                self.G=G
                self.coeff=np.linalg.solve(G[:-1,:-1],G[:-1,-1])
                assert len(self.cache)<=self.h+3*self.h*(self.h-1)//2
                return
        raise RuntimeError("No rank certificate within audit budget")
    def extrapolate(self,end):
        seq=list(self.r[:self.n])
        for t in range(self.n,end+1):seq.append(np.dot(self.coeff,seq[-self.n:]))
        return seq
    @staticmethod
    def predict(moments,t,prog):
        # Expand by the LAST nonidle insertion.
        values={0:1.}
        for j in sorted(prog)+[t]:
            values[j]=moments[j]+sum(values[i]*(prog[i]-1)*moments[j-i]
                                      for i in values if 0<i<j)
        return abs(values[t])**2

def clocks(lengths,angles,weights=None):
    d=sum(lengths)
    W=np.zeros((d,d),complex)
    v=np.zeros(d,complex)
    start=0
    if weights is None:weights=np.ones(len(lengths))/len(lengths)
    for p,a,b in zip(lengths,angles,weights):
        S=np.roll(np.eye(p,dtype=complex),1,axis=0)
        S[0,-1]*=np.exp(1j*a)
        W[start:start+p,start:start+p]=S
        v[start]=np.sqrt(b)
        start+=p
    return W,v

def audit(name,U,v,size):
    ask=circuit(U,v)
    model=Learn(ask)
    model.solve(95)
    assert model.n==size,(size,model.n)
    count=len(model.cache)
    m=model.extrapolate(model.h+60)
    for k in (1,3,9,27,60):
        t=model.h+k
        for _ in range(10):
            z=rng.choice([1,1j,-1],size=t-1)
            p={i+1:b for i,b in enumerate(z) if b!=1}
            close(model.predict(m,t,p),ask(t,canonical(p)))
    if model.h<8:
        for t in range(1,model.h+1):
            for z in product((1,-1,1j),repeat=t-1):
                prog=canonical(dict(enumerate(z,1)))
                close(abs(model.amp(t,prog))**2,ask(t,prog))
    assert count==len(model.cache)
    print('%-18s %2d %2d %3d %4d %2d'%(name,len(v),size,model.h,count,model.direct))
    model.amp.cache_clear()
    return model

if __name__=='__main__':
    rng=np.random.default_rng(349006)
    print("One-site probabilities. Seed 349006. Absolute tolerance 2e-7.")
    print("fixture            dim rank  H asks joins")
    models=[]
    for k in range(1,8):
        U=np.linalg.qr(rng.normal(size=(k,k))+1j*rng.normal(size=(k,k)))[0]
        v=np.eye(k,dtype=complex)[0]
        models.append(audit('mixed-'+str(k),U,v,k))
    for p,q in [(2,3),(3,4),(4,5),(5,6),(7,8),(8,9),(4,6),(6,9)]:
        U,v=clocks([p,q],[0.13,-0.38])
        models.append(audit('cycles-%d-%d'%(p,q),U,v,p+q))
    for p,q in [(2,3),(3,4),(4,5),(5,6)]:
        # Two blocks that cancel exactly when both routes first return.
        U,v=clocks([p,q],[0.,np.pi/p])
        m=audit('cancel-%d-%d'%(p,q),U,v,p+q)
        assert m.direct>=1
        models.append(m)
    for lengths,angles,r in [([4,4],[0,0],4),([3,6],[0,0],6),([2,3,5],[.1,.3,-.6],10),
             ([2,4,7],[.1,.3,-.6],13),([2,3,4],[.2,.3,-.55],8),([2,3,4],[.2,.33,-.55],9)]:
        U,v=clocks(lengths,angles)
        models.append(audit('family-'+str(r),U,v,r))
    print(len(models),'fixtures;',50*len(models),'future probabilities checked without new training queries.')
    print('H is maximum duration. Asks counts distinct programs. Joins counts additional components at zero bare return.')
