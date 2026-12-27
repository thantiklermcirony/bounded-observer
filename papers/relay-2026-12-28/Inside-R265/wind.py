"""R265. Periodic missed phases, arbitrary frames and the first sensitive tag."""
import numpy as np
from ports import sample_links,unitary,walk,pair,links_to_gate,average

def ring_frames(N,H,rng):
    # G(x+N,t) = G(x,t) H on the integer cover.
    F=sample_links(rng,len(H))
    def G(t,x):
        w,z=divmod(x,N)
        return F(t,z,0)@np.linalg.matrix_power(H,w)
    def link(t,x,r):
        return G(t+1,x+1-2*r)@G(t,x).conj().T
    return link

def seam(H,N):
    def link(t,x,r):
        if x==N-1 and r==0:return H
        if x==0 and r==1:return H.conj().T
        return np.eye(len(H))
    return link

def identity(d):
    return lambda *args:np.eye(d)

def compare(A,B,a,b,da,db,N,T,match_all=False):
    RA=links_to_gate(a,da,identity(da))
    RB=links_to_gate(b,db,identity(db))
    count=0
    for l in range(1,N//2):
        actual=walk(A,B,da,db,0,2*l,T,N)
        ref=walk(RA,RB,da,db,0,2*l,T,N)
        assert set(actual)==set(ref)
        for (t,x,r),H in actual.items():
            G=ref[t,x,r]
            if match_all or t<N//2+(l if r==0 else N//2-l):
                assert np.max(abs(H.conj().T@H-G.conj().T@G))<1.e-11
                count+=1
    return count

def gain(N,x):
    return (1-x)*x**(N-1)/4

def launched(a,b,da,db):
    a1=a*np.sqrt(1-b*b)
    b1=b*np.sqrt(1-a*a)
    w=np.sqrt(b1/(a1+b1))
    z=np.sqrt(a1/(a1+b1))
    return pair(a,b,da,db,np.array([w,z]),np.array([w,z])),a1*b1/(a1+b1)

if __name__=="__main__":
    rng=np.random.default_rng(265)
    counts=0
    for M in range(3,10):
        N=2*M
        da,db=2,2
        a,b=rng.uniform(.4,.95,2)
        U,V=unitary(rng,da),unitary(rng,db)
        A=links_to_gate(a,da,ring_frames(N,U,rng))
        B=links_to_gate(b,db,ring_frames(N,V,rng))
        counts+=compare(A,B,a,b,da,db,N,M+2)
        z,w=launched(a,b,da,db)
        h=walk(A,B,da,db,0,2,M+1,N,z)
        p=average(h[M+1,M+1,0])
        expected=(a*b)**(2*(M-1))*w*w*average(np.kron(U,V)-np.eye(da*db))
        assert abs(p-expected)<1e-12
    print("Earlier effects matched:",counts,"across seven ring sizes and every initial even distance.")
    print("Seven first winding tags matched the unequal-coin formula.")
    I=np.eye(2)
    for phi in (.72,np.pi):
        N=10
        a,b=.73,.59
        A=links_to_gate(a,2,ring_frames(N,np.exp(1j*phi)*I,rng))
        B=links_to_gate(b,2,ring_frames(N,np.exp(-1j*phi)*I,rng))
        print("Opposite central phases %.5f:"%phi,compare(A,B,a,b,2,2,N,18,True),"effects matched through tick 18.")
    print("One negative sign, equal coins. N, earliest tick, optimum c squared, dark-tag probability.")
    for N in (6,8,10,12,20,32,64,128,1024):
        x=1-1/N
        p=4*gain(N,x)
        assert abs(p-4*max(gain(N,x-1e-6),gain(N,x),gain(N,x+1e-6)))<1e-14
        if N<=20:
            c=np.sqrt(x)
            A=links_to_gate(c,1,seam(-np.eye(1),N))
            B=links_to_gate(c,1,identity(1))
            z,_=launched(c,c,1,1)
            t=N//2+1
            h=walk(A,B,1,1,0,2,t,N,z)
            assert abs(p-average(h[t,t,0]))<1e-12
        print("%4d   %4d    %.9f  %.10f"%(N,N//2+1,x,p))
