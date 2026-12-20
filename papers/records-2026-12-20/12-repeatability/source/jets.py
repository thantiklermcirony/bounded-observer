"""Exact integer rank certificate for the local response test, no field solver."""
import csv
from random import Random
from itertools import combinations
from pathlib import Path
import numpy as np

# Entries of symmetric covariant tensors in this order. Remove tt modulo g.
pairs = [(i,i) for i in range(4)] + list(combinations(range(4),2))
g = (-1,1,1,1)
names = [''.join('txyz'[i] for i in p) for p in pairs]
def basis(k):
    a,b = pairs[k]
    return [[int((i,j)==(a,b) or (j,i)==(a,b)) for j in range(4)] for i in range(4)]

def quotient(A):
    return [A[i][j]+(A[0][0] if i==j else 0) for i,j in pairs[1:]]

def matrix_action(N):
    return [N[j][i] for i in range(9) for j in range(10)]

def measurements(ell,X):
    # X is xi raised. Use every 2 by 2 minor of xi and F(H)(X,-).
    assert sum(ell[i]*X[i] for i in range(4))==0
    assert sum(g[i]*ell[i]**2 for i in range(4))<0
    assert sum(g[i]*X[i]**2 for i in range(4))>0
    xi = [X[i]*g[i] for i in range(4)]
    H = [ell[a]*ell[b] for a,b in pairs]
    def comp(a,k):
        i,j = pairs[k]
        if a==i: return X[j]
        if a==j: return X[i]
        return 0
    return [[(xi[a]*comp(b,k)-xi[b]*comp(a,k))*h
              for k in range(1,10) for h in H] for a,b in pairs[4:]]

def design(seed,n=30):
    r = Random(seed)
    for _ in range(n):
        ell = [-9]+[r.randint(-5,5) for _ in range(3)]
        y = [r.randint(-7,7) for _ in range(3)]
        if y==[0,0,0]: y[1]=1
        X = [sum(a*b for a,b in zip(ell[1:],y))]+[9*b for b in y]
        yield ell,X

def bareiss(A):
    # A rectangular integer matrix. For these pivots, the last entry
    # is the determinant in the ORIGINAL row and column orders listed.
    B = [list(row) for row in A]
    labels = list(range(len(B)))
    k = 0
    cols = []
    d = 1
    for j in range(len(B[0])):
        i0 = next((i for i in range(k,len(B)) if B[i][j]), None)
        if i0 is None: continue
        cols.append(j)
        labels[k],labels[i0] = labels[i0],labels[k]
        B[k],B[i0] = B[i0],B[k]
        pivot = B[k][j]
        for i in range(k+1,len(B)):
            a = B[i][j]
            for h in range(j+1,len(B[0])):
                B[i][h], rem = divmod(pivot*B[i][h]-a*B[k][h],d)
                assert rem==0
            B[i][j] = 0
        d = pivot
        k += 1
        if k==len(B): break
    return labels[:k],cols,d

def direct_det_mod(B,p):
    # Different check: eliminate modulo a prime without fraction-free updates.
    B = [[x%p for x in row] for row in B]
    d = 1
    for j in range(len(B)):
        i0 = next((i for i in range(j,len(B)) if B[i][j]), None)
        if i0 is None: return 0
        if i0!=j:
            B[i0],B[j] = B[j],B[i0]
            d = -d
        d = d*B[j][j]%p
        inv = pow(B[j][j],-1,p)
        for i in range(j+1,len(B)):
            f = (B[i][j]*inv)%p
            B[i] = [(x-f*y)%p for x,y in zip(B[i],B[j])]
    return d

def normalized(A):
    M = np.array(A,dtype=float)
    return M/np.linalg.norm(M,axis=1,keepdims=True).clip(min=1e-20)

def main():
    probes = list(design(534))
    A = [row for ell,X in probes for row in measurements(ell,X)]
    ident = matrix_action([quotient(basis(j)) for j in range(10)])
    assert any(ident) and all(sum(a*b for a,b in zip(row,ident))==0 for row in A)
    rows,cols,det = bareiss(A)
    assert len(rows)==89 and len(cols)==89 and det!=0
    minor = [[A[i][j] for j in cols] for i in rows]
    prime=1000003
    residue = direct_det_mod(minor,prime)
    assert residue==det%prime!=0
    # A nonlinear covariant rival [T g^-1 T] differentiated at T=diag(8,1,2,3).
    r = (-8,1,2,3)
    rival = matrix_action([quotient([[(r[i]+r[k])*basis(j)[i][k] for k in range(4)]
                             for i in range(4)]) for j in range(10)])
    failures = [any(sum(a*b for a,b in zip(row,rival)) for row in A[6*i:6*i+6])
                for i in range(len(probes))]
    assert any(failures)
    by29 = len(bareiss(A[:-6])[0])
    assert by29==87
    with open('probes.csv','w',newline='') as o:
        w=csv.writer(o)
        w.writerow(['probe','lt','lx','ly','lz','Xt','Xx','Xy','Xz','rival_detected'])
        for i,(ell,X) in enumerate(probes):
            w.writerow([i+1]+ell+X+[int(failures[i])])
    with open('minor.csv','w',newline='') as o:
        w=csv.writer(o)
        w.writerow(['row_index','column_index']+['out'+names[j//10+1]+'_in'+names[j%10] for j in cols])
        for i,j,row in zip(rows,cols,minor): w.writerow([i,j]+row)
    Path('determinant.txt').write_text(str(det)+'\n')
    sv = np.linalg.svd(normalized(A),compute_uv=False)
    assert sv[-2]>.00001 and sv[-1]<1e-11
    print('PASS exact ranks, 29 and 30 probes:',by29,len(rows))
    print('minor determinant digits',len(str(abs(det))),'mod',prime,'=',residue)
    print('row-normalized singular values',*[round(float(x),9) for x in (sv[0],sv[-2],sv[-1])])
    print('nonlinear control rejected by',sum(failures),'of',len(failures))
if __name__=='__main__': main()

