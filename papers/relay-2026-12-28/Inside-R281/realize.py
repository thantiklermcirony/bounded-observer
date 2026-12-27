"""An explicit eight-mode realization of the restricted channel in Joint.md.
Two fermions, a fixed two-body pulse, additive energy and no invocation of
an external filter to manufacture the target. No hardware implementation.
"""
import numpy as np
from scipy.linalg import expm
from itertools import combinations
from math import pi,sqrt
from witness import t
from steer import adj,close,cn
# Low orbitals P1 P2 P3 A0 A1 and high orbitals H B0 B1.
en=np.array([1,1,1,1,1,3,3,3])
pairs=list(combinations(range(8),2))
basis=np.eye(len(pairs))
def pair(i,j):
    return basis[:,pairs.index((i,j))]
def build():
    start=np.column_stack([pair(i,5) for i in range(3)])
    ab=np.column_stack([pair(i,j) for i in [3,4] for j in [6,7]])
    odd=np.column_stack([pair(3,5),pair(4,5),pair(2,6)])
    end=start@np.diag([.5,.5,0.])+ab@t+odd@np.diag(np.sqrt([.5,.25,.75]))
    close(adj(end)@end,np.eye(3))
    cross=adj(start)@end
    close(cross,np.diag([.5,.5,0.]))
    H=np.zeros((len(pairs),len(pairs)),complex)
    for i,alpha in enumerate([pi/3,pi/3,pi/2]):
        u=start[:,i]
        v=(end[:,i]-np.cos(alpha)*u)/np.sin(alpha)
        H+=1j*alpha*(np.outer(v,u)-np.outer(u,v))
    e=np.array([en[i]+en[j] for i,j in pairs])
    close((e[:,None]-e)*H,0.)
    close(H,adj(H))
    close(np.linalg.norm(H,2),pi/2)
    U=expm(-1j*H)
    close(adj(U)@U,np.eye(len(pairs)))
    close(U@start,end)
    return H,U,start
def step(x,i,create):
    bit=(x>>i)&1
    if bit==create:return x,0
    return x^(1<<i),(-1)**((x%2**i).bit_count())
def lift(H):
    # Independent action of creation_i creation_j annihilation_l annihilation_k
    # in every number sector. Energies of initial and final pairs must agree.
    G=np.zeros((256,256),complex)
    for a,b in zip(*np.nonzero(H)):
        i,j=pairs[a];k,l=pairs[b]
        for x in range(256):
            y=x;coef=H[a,b]
            for m,c in ((k,0),(l,0),(j,1),(i,1)):
                y,f=step(y,m,c);coef*=f
            G[y,x]+=coef
    E=np.array([sum(en[i] for i in range(8) if x>>i&1) for x in range(256)])
    N=np.array([x.bit_count() for x in range(256)])
    close(G,adj(G));close((E[:,None]-E)*G,0.);close((N[:,None]-N)*G,0.)
    idx=[(1<<i)+(1<<j) for i,j in pairs]
    close(G[np.ix_(idx,idx)],H)
    return G,idx
def main():
    H,U,start=build()
    G,idx=lift(H)
    X=np.eye(256)[:,idx]@start
    W=expm(-1j*G)@X
    close(W[idx],U@start)
    # Read the detector only, keeping AB coherence. Input rails and H are unused.
    read=[3,4,6,7]
    tags=[sum(((s>>i)&1)<<j for j,i in enumerate(read)) for s in range(256)]
    M=W[[tags.index(b) for b in [5,9,6,10]]]
    close(M,t)
    grams={}
    for name,tag in [('empty',[0]),('AA',[3]),('BB',[12]),('full',[15]),('odd',[1,2,4,8])]:
        A=W[[i for i,x in enumerate(tags) if x in tag]]
        grams[name]=adj(A)@A
    close(grams['empty'],np.diag([.25,.25,0.]))
    close(grams['odd'],np.diag([.5,.25,.75]))
    for key in ['AA','BB','full']:close(grams[key],0.)
    close(sum(grams.values())+adj(M)@M,np.eye(3))
    rng=np.random.default_rng(28108)
    for _ in range(500):
        x=cn(rng,3);x/=np.linalg.norm(x)
        z=W@x
        readout=np.array([sum(abs(a)**2 for a,q in zip(z,tags) if q==i) for i in range(16)])
        close(readout.sum(),1.)
        close(readout[0],(abs(x[0])**2+abs(x[1])**2)/4)
        close(readout[[5,9,6,10]],abs(t@x)**2)
    print('Eight modes. Hamiltonian checked on 256 Fock states. Two-particle sector norm pi/2.')
    print('Input   empty      AB       odd     AA, BB, full')
    for i in range(3):
        print(i+1,'    %.4f   %.4f   %.4f   0'%(grams['empty'][i,i].real,np.linalg.norm(M[:,i])**2,grams['odd'][i,i].real))
    print('500 superpositions checked by occupation readout. AB transfer verified as a complex matrix.')
if __name__=='__main__':main()
