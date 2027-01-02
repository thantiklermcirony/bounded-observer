"""Independent Fock-number partial trace for the three-excitation sign."""
from itertools import product
from math import comb,sqrt,ceil
from collections import defaultdict
import numpy as np

def states():
    basis=[(i,1-i,j,2-j) for i in (0,1) for j in range(3)]
    out={}
    for s in [-1,1]:
        amp={(0,1):.5,(1,0):.5j*s,(0,2):-.5j,(1,1):.5*s}
        x=np.array([amp.get((u[0],u[2]),0) for u in basis])
        h=np.array([u[0]+u[2] for u in basis])
        out[s]=np.outer(x,x.conj())*(h[:,None]==h)
    return basis,out

def trace(basis,rho,u,v):
    # Trace the lost-particle ports of four independent two-port splitters.
    byport=defaultdict(list)
    for i,n in enumerate(basis):
        for lost in product(*(range(k+1) for k in n)):
            kept=tuple(a-b for a,b in zip(n,lost))
            p=1.
            for a,b,t,c in zip(n,lost,[u,u,v,v],kept):
                p*=comb(a,b)*(1-t)**b*t**c
            if p:byport[lost].append((i,kept,sqrt(p)))
    blocks={}
    for items in byport.values():
        for i,x,a in items:
            for j,y,b in items:
                key=sum(x[:2]),sum(x[2:])
                if key not in blocks:
                    d=(key[0]+1)*(key[1]+1)
                    blocks[key]=np.zeros((d,d),complex)
                blocks[key][x[0]*(key[1]+1)+x[2],y[0]*(key[1]+1)+y[2]]+=a*b*rho[i,j]
    return blocks

def distance(u,v):return u*(v*v+sqrt(2)*v*(1-v))
def main():
    basis,rhos=states()
    count=0
    for u,v in product(np.linspace(0,1,21),repeat=2):
        a,b=[trace(basis,rhos[s],u,v) for s in (1,-1)]
        for tables in [a,b]:
            assert abs(sum(m.trace() for m in tables.values())-1)<2e-12
        d=0
        for (i,j),m in a.items():
            delta=m-b[i,j]
            norm=np.sum(abs(np.linalg.eigvalsh(delta)))/2
            p=(u if i else 1-u)*comb(2,j)*v**j*(1-v)**(2-j)
            assert abs(norm-p*i*[0,1/sqrt(2),1][j])<2.e-12
            d+=norm
        assert abs(d-distance(u,v))<2.e-12
        count+=1
    print(count,'exact-model channel settings verified by Fock port traces')
    for f in [0,.01,.1,.25,.5,.75,.9,.99,1]:
        print('fraction %.2f  best sign success %.9f'%(f,.5+.5*distance(f,f)))
    for target in [.75,.9,.99,.999]:
        a,b=0.,1.
        for _ in range(60):
            c=(a+b)/2
            if distance(c,c)>=2*target-1:b=c
            else:a=c
        print('success %.3f  minimum uniform capture %.9f'%(target,b))
    # Conservative blind limit in a cube of one period at the smallest compatible M.
    m=45045
    print('one cell at M=45045, captured fraction %.6g, advantage %.6g'%(m**-3,.5*distance(m**-3,m**-3)))
if __name__=='__main__':main()
