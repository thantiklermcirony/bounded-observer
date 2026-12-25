"""Compile a static local rule table into its reachable subspace. No global progress register."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
from math import sqrt,pi,comb
import numpy as np
from scipy.linalg import expm

def weights(n,shape):
    if shape=='spin':return np.array([sqrt((i+1)*(n-i))/n for i in range(n)])
    if shape=='flat':return np.full(n,.5)
    raise ValueError(shape)

def build(d,n,s,shape,kind):
    assert d>=1 and n>=4*d+5 and s in [-1,1]
    two=kind!='one'
    delta=.37 if kind=='split' else 0.
    weights0=weights(n,shape)
    # Stored as (sites, before, after, coefficient). Add the adjoint of every hop.
    rules=[]
    def link(j,sites,left,right,c=1.):
        assert len(sites)==len(left)==len(right)
        rules.append((sites,left,right,c*weights0[j]))
    z=0
    R,A=range(1,d+1),range(d+1,2*d+1)
    Lfile,Rfile=2*d+1,2*d+2
    # S states are tuples. In each lane 0=empty, +/-1=outcome travelling out,
    # 2=unlabelled particle coming back. Files are separate local slots.
    for b in (1,-1):
        a=s*b
        start=('p',b) if two else ('p',0)
        link(0,[0],[start],[('emit',b,a)],1. if two else 1/sqrt(2))
        link(1,[0,R[0]],[('emit',b,a),z],[('park',a),b])
        link(2*d+1,[0,R[0]],[('park',a),2],[('both',a),z])
        link(2*d+2,[0],[('both',a)],[('switch',a)])
        link(2*d+3,[0,A[0]],[('switch',a),z],[('lock',),a])
    for arm,slot,offset in [(R,Lfile,1),(A,Rfile,2*d+3)]:
        for j in range(d-1):
            sites=[arm[j],arm[j+1]]
            for b in (1,-1):link(offset+j+1,sites,[b,z],[z,b])
            link(offset+2*d-1-j,sites,[z,2],[2,z])
        for b in (1,-1):
            link(offset+d,[arm[-1],slot],[b,z],[2,b])
    link(4*d+3,[0,A[0]],[('lock',),2],[('back',),z])
    link(4*d+4,[0],[('back',)],[('received',0)])
    for j in range(n-4*d-5):
        link(4*d+5+j,[0],[('received',j)],[('received',j+1)])

    def edges(state):
        for sites,left,right,w in rules:
            old=[state[i] for i in sites]
            if old==left: new=right
            elif old==right:new=left
            else:continue
            x=list(state)
            for i,u in zip(sites,new):x[i]=u
            yield tuple(x),w
        if delta and state[0][0]=='p':
            yield state,delta/2
            yield (('p',-state[0][1]),)+state[1:],-delta/2

    # Explore every basis state coupled to the preparation, in graph distance order.
    states=[(('p',b),)+(z,)*(2*d+2) for b in ([1,-1] if two else [0])]
    ix={k:i for i,k in enumerate(states)}
    depth=[0]*len(ix)
    entries=[]
    for state in states:
        t=ix[state]
        for u,w in edges(state):
            if u not in ix:
                ix[u]=len(ix);states.append(u);depth.append(depth[t]+1)
            entries.append((ix[u],t,w))
    assert len(states)==2*n+1+two
    H=np.zeros((len(ix),len(ix)))
    for i,j,w in entries:H[i,j]+=w
    assert np.allclose(H,H.T)
    initial=np.zeros(len(ix));initial[:1+two]=1/sqrt(1+two)
    left=np.array([t[Lfile] for t in states])
    right=np.array([t[Rfile] for t in states])
    pump=np.array([t[0][0] in ('p','received') for t in states])
    depth=np.array(depth)
    assert np.array_equal(left!=0,depth>=d+2)
    assert np.array_equal(right!=0,depth>=3*d+4)
    assert np.array_equal(pump,(depth==0)|(depth>=4*d+5))
    assert all(left[right!=0]*right[right!=0]==s)
    return H,initial,left,right,pump,depth

def read(H,x,l,r,s,t,u):
    a=expm(-1j*t*H)@x
    U=expm(-1j*u*H)
    pairs=np.zeros((3,3))
    for b in [-1,0,1]:
        y=U@(a*(l==b))
        for c in [-1,0,1]:
            pairs[b,c]=np.linalg.norm(y[r==s*c])**2
    assert abs(pairs.sum()-1)<1e-10
    return pairs[1,1]+pairs[-1,-1],pairs[1,-1]+pairs[-1,1]

if __name__=='__main__':
    count=0
    for shape in ('spin','flat'):
        for d,n in [(1,9),(2,20),(3,24)]:
            w=weights(n,shape)
            bright=np.diag(w,1)+np.diag(w,-1)
            for s in [1,-1]:
                for kind in ['one','twin','split']:
                    H,x,l,r,pump,j=build(d,n,s,shape,kind)
                    for f in [.2,1.,1.36,pi/2,2.2,pi]:
                        t=n*f
                        y=expm(-1j*t*H)@x
                        q=np.bincount(j,weights=abs(y)**2)
                        ref=abs(expm(-1j*t*bright)[:,0])**2
                        assert np.max(abs(q-ref))<2.e-12
                        if shape=='spin':
                            p=np.sin(f)**2
                            exact=np.array([comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)])
                            assert np.max(abs(q-exact))<2.e-12
                            if f==pi/2:assert min(abs(y[pump])@abs(y[pump]),q[-1])>1-1.e-12
                        assert abs(l@abs(y)**2)+abs(r@abs(y)**2)<1.e-11
                        count+=1
    print(count,'snapshot checks of all reachable states, both signs and both profiles')
    print('d=2, n=20, angular frequency scale J=1, first inspection at pi n/2')
    print('ports  delay/(pi n)    right     wrong     blank')
    for kind in ['one','twin','split']:
        H,x,l,r,p,j=build(2,20,-1,'spin',kind)
        for f in [0,.2,.5,.8,1,2,4,10]:
            g,b=read(H,x,l,r,-1,10*pi,f*20*pi)
            if kind=='twin': assert b<1.e-20
            print('%-6s %7.1f       %.6f  %.6f  %.6f'%(kind,f,g,b,max(0,1-g-b)))
