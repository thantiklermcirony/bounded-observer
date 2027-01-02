"""Finite checks of the implicit stress relation lemma. Exact integer and modular arithmetic."""
from itertools import combinations, combinations_with_replacement, product
from math import comb
import numpy as np

P = 1009
edges = list(combinations(range(4), 2))
coords = [ij for ij in combinations_with_replacement(range(6), 2) if ij != (2, 3)]
items = list(combinations_with_replacement(range(4), 2))
I = np.eye(4, dtype=np.int64)
S = np.array([np.outer(I[i], I[j]) + int(i != j)*np.outer(I[j], I[i]) for i,j in items])

def rank(A):
    # Each step reduces modulo P. Every intermediate product fits in int64.
    a = np.asarray(A, dtype=np.int64).copy()%P
    k = 0
    for j in range(a.shape[1]):
        nz = np.flatnonzero(a[k:,j])
        if len(nz)==0:
            continue
        i = k+nz[0]
        a[[k,i]] = a[[i,k]]
        row = (a[k,j:]*pow(int(a[k,j]),-1,P))%P
        piv = k+1+np.flatnonzero(a[k+1:,j])
        if len(piv):
            a[piv,j:] = (a[piv,j:]-a[piv,j,None]*row)%P
        k += 1
    return k

def wedge(x,y):
    return [x[i]*y[j]-x[j]*y[i] for i,j in edges]

def symbol(x):
    u = np.array([wedge(x,r) for r in I]).T
    return np.array([(u@H@u.T)[tuple(zip(*coords))] for H in S])

def annihilator(x,vs):
    b = S@x
    a = [w@x for w in vs]
    if not vs:
        return b.T
    if len(vs)==1:
        return np.array([wedge(a[0],y) for y in b]).T
    return np.array([[sum(wedge(a[0],a[1])[edges.index((u,v))]*y[w]
                          -wedge(a[0],a[1])[edges.index((u,w))]*y[v]
                          +wedge(a[0],a[1])[edges.index((v,w))]*y[u]
                          for u,v,w in [triple])
                      for triple in combinations(range(4),3)] for y in b]).T

def dual_map():
    # Complement each bivector index. The omitted curvature coordinate is
    # R_03,12 = R_02,13 - R_01,23 in the (01,02,03,12,13,23) edge list.
    A = np.array([np.outer(I[i],I[j])-np.outer(I[j],I[i]) for i,j in edges])
    A = A[::-1]*np.array([1,-1,1,1,-1,1])[:,None,None]
    def W(i,j):
        B = A[i]@S@A[j].T
        return B + int(i!=j)*B.transpose(0,2,1)
    tensors = np.array([W(i,j) for i,j in coords])
    tensors[coords.index((1,4))] += W(2,3)
    tensors[coords.index((0,5))] -= W(2,3)
    F = np.array([tensors[:,:,i,j] for i,j in items])
    return F  # output component, curvature slot, symmetric parameter

def jet_gap(n,m,r):
    N = comb(n+4,4)
    H = 10*comb(n+6,4)-4*comb(n+7,4)+10
    b = m*(comb(n+r+3,3)+comb(n+r+2,3))
    return 7*N-1-H-b

def main():
    for j in range(101):
        assert jet_gap(31+8*j,j,1)==1319+1145*j+332*j*j+32*j**3
        assert jet_gap(34+8*j,j,2)==7874+4035*j+652*j*j+32*j**3
    print('Order 30 and 31 margins',jet_gap(30,0,1),jet_gap(31,0,1))
    print('Two companion polynomials checked through 100 components')
    assert jet_gap(30,0,1)<0<jet_gap(31,0,1)

    # Include all nonzero sign covectors up to orientation, plus asymmetric rows.
    rows = [np.array(x) for x in product([0,1,-1],repeat=4)
            if next((z for z in x if z),0)==1]
    rows += [np.array([1,t,u,v]) for t,u,v in product((2,-2,3),repeat=3)]
    F = dual_map()
    Q = F.reshape(200,10)
    assert rank(Q)==10
    a,b = S[0],S[4]
    g = np.diag([1,-1,-1,-1])
    G = np.diag([2,3,5,7])
    x,y = np.array([1,1,0,0]),np.array([0,0,1,1])
    assert rank(np.stack([g@x,G@x,g@y,G@y]))==4
    print('Vertical space, full derivative rank, undetermined dimension, horizontal derivative rank')
    assert len(set(map(tuple,rows)))==len(rows)==67
    for name,vs in [('fixed',[]),('rank-one',[a]),('one-full',[G]),
                    ('two-split',[g,G]),
                    ('two-nonsplit-3D',[a,g-a+S[-1]]),('two-failed-split',[a,b])]:
        A = np.vstack([np.kron(annihilator(u,vs),symbol(u)) for u in rows])
        R = rank(A)
        assert np.max(np.abs(A@Q))==0
        vertical = np.array([[w[i,j] for i,j in items] for w in vs],dtype=np.int64).reshape(-1,10)
        if vs:
            E = np.kron(vertical.T,np.eye(20,dtype=np.int64))
            assert not np.any(A@E) and rank(np.hstack([Q,E]))==10+20*len(vs)
        # Project along diagonal vertical coordinates for the mixed-derivative check.
        project = np.eye(10,dtype=np.int64)
        for j in range(len(vs)):
            vrow = vertical[j]@project.T
            k = np.flatnonzero(vrow)[0]
            project = vrow[k]*project-vrow[:,None]*project[k]
        assert rank(project)==10-len(vs)
        Z = (project@Q.reshape(10,200)).reshape(10,20,10)
        M = []
        for i,j in combinations(range(20),2):
            D = np.zeros((10,20,10),dtype=np.int64)
            D[:,i]=Z[:,j]
            D[:,j]=-Z[:,i]
            M.append(D.reshape(10,200))
        Srank=rank(np.vstack(M))
        print(name,R,200-R,Srank)
        assert Srank==200
        if name=='two-failed-split':
            assert R<150
        else:
            assert 200-R==10+20*len(vs)
    print('All ranks modulo',P)
if __name__=='__main__':main()
