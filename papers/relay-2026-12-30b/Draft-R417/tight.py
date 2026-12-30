"""R417. Complete a minimal fixed reversible tick, including a blank setup step."""
import numpy as np
from math import comb

def positions(p,both):
    d=len(p)-1
    q=p/2
    q[0]+=.5
    live=np.flatnonzero(q)
    on=sum(1 for t in range(d) if live[-1]>t)
    off=sum(int((live<=t).sum()) for t in range(d))
    records=[(j,b,x) for j in np.flatnonzero(p) for b in (0,1)
             if j or not b for x in range(1+int(both))]
    return q,live,on,off,records

def build(p,a,both):
    d=len(p)-1
    q,live,on,off,records=positions(p,both)
    ready=max(on,off)+1
    L=ready+len(records)
    blank=ready-1+a*L
    I=np.eye(2*L)
    active,stopped=L,0
    slots=[]
    for t in range(d):
        s={}
        for j in live:
            if j<=t:
                s[j]=stopped
                stopped+=1
            else:
                s[None]=active
                active+=1
                break
        slots.append(s)
    assert (active-L,stopped)==(on,off)
    end={}
    for j in live:
        v=np.zeros(2*L)
        for k,(i,b,x) in enumerate(records):
            w=np.sqrt(p[i]/(1+int(both)))/2
            v[k+ready+a*L]=w*(int(j==0)+(-1)**b*int(i==j))
        end[j]=v/np.sqrt(q[j])
    def present(t,j):
        if t==d:
            return end[j]
        return I[slots[t][j]]
    def collect(t,lo):
        v=sum(np.sqrt(q[j])*present(t,j) for j in live if lo<=j<=t)
        tail=q[t+1:].sum()
        if tail:
            v=v+np.sqrt(tail)*present(t,None)
        return v/np.sqrt(q[lo:].sum())
    instructions={blank:collect(0,0)}
    for t,s in enumerate(slots):
        for j,k in s.items():
            instructions[k]=collect(t+1,t+1) if j is None else present(t+1,j)
    X=np.array(list(instructions.values())).T
    assert len(instructions)==1+on+off
    assert abs(X.T@X-np.eye(X.shape[1])).max()<2e-13
    full,_=np.linalg.qr(X,mode='complete')
    U=I.copy()
    U[:,list(instructions)]=X
    rest=sorted(set(range(2*L))-set(instructions))
    U[:,rest]=full[:,X.shape[1]:]
    assert abs(U.T@U-I).max()<3e-13
    def run(z):
        assert len(z)==d
        state=I[:,blank].astype(complex)
        for w in [1]+list(z):
            assert np.linalg.norm(state.reshape(2,L)[:,ready:])<1e-13
            state[L:]*=w
            state=U@state
        Z=np.cumprod(np.r_[1,z])
        ref=sum(np.sqrt(q[j])*Z[j]*end[j] for j in live)
        assert np.linalg.norm(state-ref)<1e-12
        assert np.linalg.norm(state.reshape(2,L)[1-a])<1e-13
        return state.reshape(2,L)[a,ready:]
    return L,run

def test(p,both):
    d=len(p)-1
    q,live,on,off,records=positions(p,both)
    zs=np.vstack([np.ones(d),1-2*np.eye(d),np.exp(1j*np.arange(1,d+1)**2)])
    Z=np.cumprod(np.c_[np.ones(len(zs)),zs],axis=1)
    expected=np.array([np.sqrt(p[j]/(1+int(both)))/2*(1+(-1)**b*Z[:,j])
                       for j,b,x in records]).T
    for a in (0,1):
        L,run=build(p,a,both)
        tape=np.array([run(z) for z in zs])
        assert abs(tape-expected).max()<1e-12
        assert abs(tape.conj()@tape.T-(Z.conj()*q)@Z.T).max()<1e-12
    return L

if __name__=='__main__':
    print(' d parity  active  stopped  minimum-neutral: lag+parity  lag+both')
    for d in (1,3,4,8,32):
        for r in (0,1):
            p=np.array([comb(d,j)/2**(d-1) if j%2==r else 0. for j in range(d+1)])
            _,_,on,off,_=positions(p,False)
            print('%2d   %d      %3d      %3d                     %3d       %3d' %
                  (d,r,on,off,test(p,False),test(p,True)))
    checks=0
    for d in range(1,6):
        for mask in range(1,2**(d+1)):
            p=np.array([(1+j)*((mask>>j)&1) for j in range(d+1)],float)
            for both in (True,False):
                test(p/p.sum(),both)
                checks+=1
    print(checks,'extra complete controllers checked on both launch energies')
