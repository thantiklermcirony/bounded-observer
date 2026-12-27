"""Direct sparse-state unitary evolution vs compressed kernels.
Use exact Gaussian integer real/imaginary numerators at every step.
"""
from math import comb
import numpy as np

def coeff(n,w):
    c=[comb(2*n,n-j)/4**n if j<=n else 0 for j in range(w)]
    return np.array([[c[abs(i-j)] for j in range(w)] for i in range(w)])

# Coordinates in the state are x,y,z,channel. F is on z=0.
# Each tick multiplies the common denominator by 10.
def advance(state,X,Y,Z):
    after={}
    def add(key,r,s):
        x,y,z,k=key
        pos=(x%X,y%Y,z%Z,k)
        a,b=after.get(pos,(0,0))
        after[pos]=(a+r,b+s)
    for (x,y,z,k),(r,s) in state.items():
        if z:
            assert k=='B'
            add((x+1,y,z+1,'B'),10*r,10*s)
            continue
        sign=1 if k=='F' else -1
        a,b=(3*r-4*s)*sign,(4*r+3*s)*sign
        for dx,dz,label,m in [(2,0,'F',1),(1,1,'B',-1)]:
            add((x+dx,y,dz,label),5*r,5*s)
            add((x+dx,y+1,dz,label),m*a,m*b)
    return {k:q for k,q in after.items() if q!=(0,0)}
def size(st):
    return sum(r*r+s*s for r,s in st.values())
rng=np.random.default_rng(248)
cases=0
for X,Y,Z in [(5,3,3),(7,5,4)]:
    labels=[(x,y,z,k) for x in range(X) for y in range(Y) for z in range(Z)
            for k in ('F','B') if k=='B' or z==0]
    for _ in range(4):
        st={j:tuple(map(int,rng.integers(-7,8,2))) for j in labels}
        for _ in range(18):
            new=advance(st,X,Y,Z)
            assert size(new)==100*size(st)
            st=new
            cases+=1
print(cases,"exact norm checks on closed tori, including incident waves and returns.")
total=windows=0
u=(3+4j)/5
for t in range(1,17):
    for w in [1,2,3,6,11]:
        inputs=[]
        for j in range(w):
            st={(0,j,0,'F'):(1,0)}
            for s in range(t):st=advance(st,2*t+1,w+t,t+1)
            assert size(st)==100**t
            inputs.append(st)
        keys=sorted(set().union(*(s.keys() for s in inputs)))
        M=np.array([[complex(*s.get(k,(0,0)))/10**t * u**j
                     for j,s in enumerate(inputs)] for k in keys])
        for a in range(t+1):
            B=M[[k[0]>=2*t-a for k in keys]]
            assert np.max(abs(B.conj().T@B-coeff(t-a,w)))<3e-13
            total+=1
        if t%2==0:
            mid=t//2
            B=np.array([[complex(*s.get((2*t,h+mid,0,'F'),(0,0)))/10**t*u**(j-h-mid)
                         for j,s in enumerate(inputs)] for h in range(w)])
            assert np.max(abs(B-coeff(mid,w)))<3e-13
            windows+=1
print(total,"whole-region Gram matrices and",windows,"centered paired transfers passed.")
print("Fixed single input, whole front. Increasing transverse width, paired front.")
for t in [16,64,256,1024,4096]:
    W=round(4*t**.625)
    one=comb(2*t,t)/4**t
    # A direct calculation for a sine input.
    v=np.sin(np.pi*np.arange(1,W+1)/(W+1))
    v/=np.linalg.norm(v)
    col=np.array([comb(t,t//2-j)/2**t if j<=t//2 else 0. for j in range(W)])
    y=np.convolve(v,np.r_[col[:0:-1],col],mode="valid")
    p=float(y@y)
    est=np.cos(np.pi/(2*(W+1)))**(2*t)
    assert p>=est-1e-11
    print(t,W,round(one,7),round(p,7),round(est,7))
