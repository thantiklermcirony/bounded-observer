"""Compare first signal arrivals with exactly the same collective charges."""
from itertools import product
from collections import Counter
import numpy as np
from rebuild import I,X,Y,Z,cell,marg,tensor,adj,near

def gate(angle):
    S=np.eye(4)[[0,2,1,3]]
    return np.cos(angle)*np.eye(4)+1j*np.sin(angle)*S

def arrivals(sides):
    vertices=list(product(*[range(n) for n in sides]))
    start=vertices[0]
    known={start:0}
    edges=set()
    for x in vertices:
        for i,n in enumerate(sides):
            y=list(x)
            y[i]=(x[i]+1)%n
            edges.add((x,tuple(y)))
    # Forward propagation under all single-edge words, one tick at a time.
    j=0
    while len(known)<len(vertices):
        last=set(known)
        j+=1
        for l,r in edges:
            if l in last: known.setdefault(r,j)
            if r in last: known.setdefault(l,j)
        assert len(known)>len(last)
    for x,d in known.items():
        assert d==sum(min(t,n-t) for t,n in zip(x,sides))
    # Equality constraints on one-site coefficients have one solution per axis.
    M=np.zeros((len(edges),len(vertices)))
    for i,(x,y) in enumerate(sorted(edges)):
        M[i,vertices.index(x)]=1
        M[i,vertices.index(y)]=-1
    assert np.linalg.matrix_rank(M)==len(vertices)-1
    print('Sites',len(vertices),'shape',sides,'conserved dimension 3, first neighbors',
          Counter(known.values())[1],'diameter',j)
def diamond():
    # Two paths joining opposite vertices. One idle plus four partial swaps.
    edges=[(0,1),(1,3),(0,2),(2,3)]
    angles=[.25,.52,.63,.7]
    prob=[.2,.15,.1,.3,.25]
    ops=[np.eye(16)]
    for (i,j),u in zip(edges,angles):
        S=np.eye(16).reshape(2,2,2,2,16).swapaxes(i,j).reshape(16,16)
        ops.append(np.cos(u)*np.eye(16)+1j*np.sin(u)*S)
    x=tensor(X,I/2,I/2,I/2)
    p=np.array(prob[1:])*np.sin(angles)**2
    for scale in [0.,p[0]*p[1]+p[2]*p[3]]:
        x=sum(w*U@x@adj(U) for w,U in zip(prob,ops))
        near(marg(x,4,3),scale*X)
    print('Diamond. Two paths at first arrival, attenuation %.8f.'%scale)

def run():
    for t in (0.,.21,.4,1.,np.pi/2):
        U=gate(t)
        near(U@adj(U),np.eye(4))
        for P in (X,Y,Z):
            Q=tensor(P,I)+tensor(I,P)
            near(Q@U,U@Q)
        for rho in [cell(.2,.14j),cell(0.),cell(1.),cell(.5,.5)]:
            near(marg(U@tensor(rho,I/2)@adj(U),2,1),np.cos(t)**2*I/2+np.sin(t)**2*rho)
    D=8
    rho=cell(.2,.14j)
    for a,b in product([0.,np.pi/4,np.pi/2],repeat=2):
        U=tensor(I,gate(b))@tensor(gate(a),I)
        near(adj(U)@U,np.eye(D))
        x=U@tensor(rho,I/2,I/2)@adj(U)
        p=(np.sin(a)*np.sin(b))**2
        near(marg(x,3,2),I/2+p*(rho-I/2))
    print('20 single-edge and 9 two-edge density-matrix comparisons.')
    diamond()
    for sides in [(64,),(8,8),(4,4,4)]:arrivals(sides)
    print('PASS. Exact reachability by controlled words. No continuum approximation.')
if __name__=='__main__':run()
