"""A uniform, graph-local clock for interventions with one moving head.
No programming into the kernel of the free clock happens during evolution."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Collective'))
from register import run

def gate(i,input,state,inv=False):
    # y,z,q,m travel with the carrier. s remains in its own cell.
    h,c,e1,e2,f,w,d=input
    y,z,q,m,s=state
    if i==1:y^=h
    if i==2:y^=(e1==0)
    if i==3:s^=y
    if i==4:m=(m+(-y if inv else y))%6
    if i==5:
        m=((0,1,2,3,4,5),(2,5,0,3,4,1),(4,3,2,1,0,5),(3,4,2,0,1,5))[w][m]
    if i==6:q^=(m in (1,4))
    if i==7:q^=(m in (0,1) and f==0)
    if i==8:q^=(m in (2,5) and c==1)
    if i==9:z^=h
    if i==10 and d:z,q=q,z
    if i==11:z^=(e2==0)
    if i==12:s^=(1-z)
    return y,z,q,m,s

states=list(product(range(2),range(2),range(2),range(6),range(2)))
zero=states[0]

def enumerate_all():
    masks=set()
    for w in range(4):
        row=[]
        for d in range(2):
            total=0
            for h,c,e1,e2,f in product(range(2),range(2),range(5),range(5),range(5)):
                args=h,c,e1,e2,f,w,d
                controls=h,c,e1==0,e2==0,f==0,w,d
                x=zero
                for i in range(1,13):
                    x=gate(i,args,x)
                    if i==3: first=x[-1]
                    if 3<=i<12:assert x[-1]==first
                y,z,q,m,s=x
                assert s==int(y==z) and first==y
                if w<3:
                    previous=run(args[:5],w,d)
                    assert (y,z,m,s)==previous[-4:]
                if not d:assert z==h^(e2==0)
                for i in range(12,0,-1):x=gate(i,args,x,inv=True)
                assert x==zero
                total+=s
                if controls not in masks:
                    masks.add(controls)
                    for j in range(1,13):
                        for pre in states:
                            assert gate(j,args,gate(j,args,pre),inv=True)==pre
            row.append(F(total,500))
        print('instruction',w,'persistent, feedback',*row)
        assert row==[F(17,25),[F(17,25),F(1,2),F(1,5),F(4,5)][w]]
    print('local controls',len(masks),'inverse checks',len(masks)*12*len(states),'histories',4000)

def scalar(L,times):
    # Site labels 0 through L. Discrete sine basis of the path.
    k=np.arange(1,L+2)*np.pi/(L+2)
    v=np.sqrt(2/(L+2))*np.sin(np.outer(np.arange(1,L+2),k))
    assert max(abs(v.T@v-np.eye(L+1)).ravel())<1.e-12
    return (np.exp(2j*np.outer(times,np.cos(k)))*v[0])@v.T

def full_clock(L,args,t):
    index={s:i for i,s in enumerate(states)}
    d=len(states)
    rows=[];cols=[]
    # No reduction to the history path for this check.
    for i in range(1,L+1):
        for pre in states:
            j=(i-1)*d+index[pre]
            k=i*d+index[gate(i,args,pre)]
            rows.extend([j,k]);cols.extend([k,j])
    A=coo_matrix((np.ones(len(rows)),(rows,cols)),shape=(d*(L+1),)*2).tocsr()
    psi=np.zeros(A.shape[0],complex);psi[0]=1
    exact=expm_multiply(1j*t*A,psi).reshape(L+1,d)
    field=scalar(L,[t])[0]
    v=zero
    desired=np.zeros_like(exact)
    for i in range(L+1):
        if i:v=gate(i,args,v)
        desired[i,index[v]]=field[i]
    assert np.max(abs(desired-exact))<1e-11

if __name__=='__main__':
    enumerate_all()
    for d in (0,1):
        for w in (0,1,2,3):
            full_clock(24,(1,0,0,2,0,w,d),9.)
    print('eight sparse 2400-dimensional Hamiltonian checks passed')
    L=96
    R=9+2
    eta=quad(lambda x:1/np.sqrt(1.e-5+.01*R*x**4),0,1,epsabs=1.e-11,epsrel=1.e-12)[0]
    print('flat conformal time %.8f'%eta)
    print('time, finished, unfinished with partially written score, opposite accuracy')
    for t in [1,5,10,15,20,25,30,35,40,45,50,eta,93,97]:
        probs=abs(scalar(L,[t])[0])**2
        f=probs[12:].sum()
        print('%.4f %.8f %.8f %.8f'%(t,f,sum(probs[3:12]),.5+.24*f))
    ts=np.linspace(20,40,10001)
    f=np.concatenate([np.sum(abs(scalar(L,v)[:,12:])**2,axis=1) for v in np.array_split(ts,41)])
    k=np.argmin(f)
    # Interpolate with the general |dP/dt| <= 1 bound, plus numerical margin.
    low=f[k]-.001-1e-8
    print('grid minimum %.9f at %.5f, window lower estimate %.9f accuracy %.9f'%(f[k],ts[k],low,.5+.24*low))
    assert eta>40 and low>.97
