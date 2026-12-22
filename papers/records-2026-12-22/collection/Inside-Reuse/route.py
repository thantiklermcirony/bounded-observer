"""Two consecutive nearest-neighbour circuits. Sparse computational basis states.
Indices run from site 0 through D inclusive. Nothing is reset between periods.
"""
from math import sqrt
from collections import defaultdict
from fractions import Fraction
import numpy as np
if not __debug__:
    raise RuntimeError('Enable assertions.')

def gates(r,independent):
    # Rotor on each end and its corresponding middle tag, routed in parallel.
    D=4*r+3
    L=2*r+1
    layers=[]
    for k in range(r):
        edges=[(k,k+1),(L-k,L-k-1)]
        edges+= [(D-i,D-j) for i,j in edges]
        layers.append([('swap',i,j) for i,j in edges])
    gate=[('left',r,r+1),('right',D-r,D-r-1)]
    final=[('local' if independent else 'joint',L,L+1)]
    layers=layers+[gate]+layers[::-1]+[final]
    assert len(layers)==(D+1)//2
    for layer in layers:
        touched=set()
        for tag,i,j in layer:
            assert 0<=min(i,j) and max(i,j)<=D and abs(i-j)==1
            assert not touched.intersection([i,j])
            touched.update([i,j])
    return D,layers

def tables(a,b):
    # Basis |00>,|01>,|10>,|11>. Only the one-excitation block mixes.
    def rotor(t):
        s=sqrt(1-t*t)
        return np.array([[1,0,0,0],[0,-t,s,0],[0,s,t,0],[0,0,0,-1]])
    mats=dict(swap=np.eye(4)[[0,2,1,3]],left=rotor(a),right=rotor(b),
              joint=np.diag([1,-1,-1,-1]),local=np.diag([1,-1,-1,1]))
    for M in mats.values():
        assert np.max(abs(M.T@M-np.eye(4)))<1e-14
        assert all(i.bit_count()==j.bit_count() or M[i,j]==0
                   for i in range(4) for j in range(4))
    return mats

def evolve(state,layers,T):
    for layer in layers:
        for tag,i,j in layer:
            out=defaultdict(float)
            for w,x in state.items():
                bits=2*((w>>i)&1)+((w>>j)&1)
                base=w&~((1<<i)|(1<<j))
                for k,t in enumerate(T[tag][:,bits]):
                    if t!=0: out[base|((k//2)<<i)|((k%2)<<j)]+=x*t
            state={w:x for w,x in out.items() if x}
    return state

def forecast(x,y,c,k):
    def weights(t):
        u,v=0,-1
        for _ in range(k):
            u,v=2*t*u-v,u
        return u,v
    u,v=weights(x)
    r,s=weights(y)
    return u*r*c-u*s*x-v*r*y+v*s

def run(a,b,r,independent,count=6,series=None):
    d,layers=gates(r,independent)
    T=tables(a,b)
    mid=d//2
    ports=[(i|(j<<d)) for i in range(2) for j in range(2)]
    live=(1<<mid)|(1<<(mid+1))|1|(1<<d)
    hist=[{x:1.} for x in ports]
    A=np.diag([1.,a])
    B=np.diag([1.,b])
    D=np.kron(A,B)
    prev,current=np.eye(4),D
    probs=None
    for n in range(1,count+1):
        hist=[evolve(v,layers,T) for v in hist]
        assert all(not(w&~live) for v in hist for w in v)
        assert all(abs(sum(x*x for x in v.values())-1)<2e-12 for v in hist)
        F=np.array([[v.get(w,0) for v in hist] for w in ports])
        if independent:
            expected=np.kron(np.diag([1,np.cos(n*np.arccos(a))]),
                             np.diag([1,np.cos(n*np.arccos(b))]))
        else:
            expected=current
        assert np.max(abs(F-expected))<3e-12
        prev,current=current,2*D@current-prev
        probs=[]
        opposite=[]
        for x in range(2):
            u=defaultdict(float)
            minus=defaultdict(float)
            for k in range(2):
                for w,y in hist[2*x+k].items():
                    u[w]+=y/sqrt(2)
                    minus[w]+=(-1)**k*y/sqrt(2)
            # Bob measures only site d in the +/- basis. His middle tag is
            # traced out, exactly like Alice and every other wire.
            origins=[i|(j<<mid)|(h<<(mid+1)) for i in range(2)
                     for j in range(2) for h in range(2)]
            px=sum((u.get(i,0)+u.get(i|(1<<d),0))**2/2 for i in origins)
            probs.append(px)
            opposite.append(sum((minus.get(i,0)+minus.get(i|(1<<d),0))**2/2 for i in origins))
        score=(2+probs[1]-probs[0]-opposite[1]+opposite[0])/4
        target=.5 if independent else .5+(forecast(a,a*b,b,n)-forecast(1,b,b,n))/4
        assert abs(score-target)<3e-12
        if series is not None:series.append(score)
        if n==2:
            second=probs
            target=[b*b,b*b if independent else 1-a*a*(1-b*b)]
            assert np.max(abs(np.array(probs)-target))<2e-12
    return second

def check():
    v=Fraction(24,25)
    t=1-(1+v*v)*(1+3*v*v)/8
    print('All gates preserve occupation. Both signs and score checked on all six periods, no resets.')
    print('Uniform bit. Bob reads only the last site. t=%s.'%t)
    print('D    depth  periods  separate P(+|0),P(+|1)    joint P(+|0),P(+|1)       success')
    for r in (0,1,2,3,7,15,31):
        d,g=gates(r,False)
        s=run(float(t),float(t),r,True)
        j=run(float(t),float(t),r,False)
        print('%3d   %3d       2       %.8f  %.8f     %.8f  %.8f     %.8f'%
              (d,len(g),*s,*j,(1-j[0]+j[1])/2))
    n=0
    for r in (0,1,2,4):
        for a in (0.,.25,.5,.8,.975,1.):
            for b in (0.,.12,.6,.875,1.):
                for local in (True,False):
                    run(a,b,r,local)
                    n+=1
    print(n,'additional parameter and routing checks passed. Tolerance 3e-12.')
    print('D=7. Two independent calculations agree at each of 48 pulses.')
    for local in (True,False):
        scores=[]
        run(float(t),float(t),1,local,count=48,series=scores)
        for k in (1,2,3,4,5,6,34,48):
            print('%11s pulse=%2d score=%.10f'%('independent' if local else 'joint',k,scores[k-1]))
    print('At D=7 the interacting period has layers:')
    for layer in gates(1,False)[1]:
        print(' '.join('%s(%d,%d)'%(op,i,j) for op,i,j in layer))
if __name__=='__main__':
    check()

