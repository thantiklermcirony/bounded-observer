"""Autonomous recorder. Direct joint Hamiltonian propagation, no scripted updates."""
from math import pi,cos,sin,sqrt,comb
from fractions import Fraction as Q
import numpy as np

def gate(k,i,M):
    # basis bits: sign, source (single h or pair), K initially blank files
    w=2**(k+2)
    full=np.zeros((w,w),complex)
    mask=2**(k-i)
    for x in range(w):
        for b in range(2):
            full[(x&~mask)+b*mask,x]=M[b,(x//mask)%2]
    return full

def bus(k,theta):
    w=2**(k+2)
    H=gate(k,0,np.array([[1,1],[1,-1]])/sqrt(2))
    phase=np.diag([np.exp(1j*theta*(-1)**((x>>k).bit_count())) for x in range(w)])
    U=[]
    for i in range(k):
        bit=1<<(k-i-1)
        swap=np.eye(w)
        for x in range(w):
            if x&(1<<k) and not x&bit:
                y=x^(1<<k)^bit
                swap[[x,y]]=swap[[y,x]]
        read=gate(k,i+1,np.array([[1,-1j],[1,1j]])/sqrt(2))
        U.extend([H,phase,H,swap,read])
    return np.array(U+[np.eye(w)]*len(U))

def experiment(k,theta):
    U=bus(k,theta)
    L,d,_=U.shape
    V=np.array([sqrt((j+1)*(L-j))/L*u for j,u in enumerate(U)])
    def act(x):
        v=np.zeros_like(x)
        v[1:]+=np.einsum('ijk,ik->ij',V,x[:-1])
        v[:-1]+=np.einsum('ijk,ij->ik',V.conj(),x[1:])
        return v
    # start in equally weighted coherent superposition of target signs
    state=np.zeros((L+1,d),complex)
    state[0,0]=state[0,2**(k+1)]=1/sqrt(2)
    def advance(y,t):
        n=round(4*t)
        for _ in range(n):
            s=z=y
            for m in range(1,15):
                z=(-1j*t/(n*m))*act(z)
                s=s+z
            y=s
        return y
    def inspect(x,t):
        u=sin(t/L)**2
        probs=np.sum(abs(x)**2,axis=1)
        assert abs(probs.sum()-1)<2e-11
        assert max(abs(probs[j]-comb(L,j)*u**j*(1-u)**(L-j)) for j in range(L+1))<2e-11
        mask=x[5*k:].reshape(-1,2,2,2**k)
        ready=np.sum(abs(mask)**2)
        assert np.max(abs(mask[:,:,1]))<2e-11
        a,b=mask[:,0,0],mask[:,1,0]
        retain=2*abs(np.vdot(a,b))/ready
        correct=(np.sum(abs(a[:,::2])**2)+np.sum(abs(b[:,1::2])**2))/ready
        assert abs(retain-cos(2*theta)**k)<2e-11
        assert abs(correct-(1+sin(2*theta))/2)<2e-11
        print(k,'%.5f %.6f %.9f %.9f %.9f'%(theta,t/L,ready,correct,retain))
    for fraction in (1/3,1/2,2/3):
        t=fraction*pi*L
        inspect(advance(state,t),t)
    # Delayed return to origin clears the file.
    assert abs(abs(np.vdot(state,advance(state,pi*L)))-1)<2e-11

def missing(k):
    L=10*k
    return Q(sum(comb(L,j)*3**j for j in range(5*k)),4**L)

if __name__=='__main__':
    print('K theta t/L ready one-file success object coherence')
    for k,theta in [(1,pi/4),(2,pi/12),(3,pi/8)]:
        experiment(k,theta)
    print('K   worst incomplete probability in central time window')
    for k in (1,2,3,5,10,20):
        print('%2d  %.8g'%(k,float(missing(k))))
