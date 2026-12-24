"""Compile, verify and optionally export a fixed nine-qubit angular experiment.
The rotations use units of radians. D uses units of pi. Bit 0 is least significant.
No probe choice affects the interaction list. The detector never addresses bit 8.
"""
import argparse, contextlib, io, json
from collections import Counter
from pathlib import Path
from math import atan2, pi, sqrt, comb, acos
from runpy import run_path
import numpy as np

base=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    gates=run_path(str(base/'Gates/check.py'))
budget=run_path(str(base/'Box/check.py'))['budget']

def clear(vectors,n):
    """Rotate n real columns to upper triangular form with positive diagonal."""
    a=vectors.copy()
    planes=[]
    for i in range(n):
        for j in reversed(range(i+1,len(a))):
            if a[j,i]==0: continue
            theta=atan2(-a[j,i],a[i,i])
            c,s=np.cos(theta),np.sin(theta)
            a[[i,j]]=np.array([[c,-s],[s,c]])@a[[i,j]]
            planes.append((i,j,theta))
    return a,planes

def inv(planes):
    return [(a,b,-t) for a,b,t in reversed(planes)]

def ry(b,angle):
    # D(+pi/2) H D(angle) H D(-pi/2) in matrix order, with scalar phase.
    return [('D',b,-.5),('H',b),('D',b,angle/pi),('H',b),('D',b,.5)]

def ctrl(c,b,t):
    # In sequence order. The scalar phases of the two rotations cancel.
    flip=[('CX',c,b)]
    return ry(b,t)+flip+ry(b,-t)+flip

def edge(u,v,t=None):
    """Exchange or rotate two adjacent binary addresses. Work bits 5..7."""
    assert (u^v).bit_count()==1
    z=(u^v).bit_length()-1
    a,b,c,d=other=[i for i in range(5) if i!=z]
    masks=[('X',i) for i in other if not (u>>i)&1]
    pre=masks+[('CCX',a,b,5),('CCX',5,c,6)]
    if t is None:
        mid=[('CCX',6,d,z)]
    else:
        pre.append(('CCX',6,d,7))
        mid=ctrl(7,z,-t if (u>>z)&1 else t)
    return pre+mid+pre[::-1]

def expand(planes):
    out=[]
    for a,b,t in planes:
        path=[a]
        for k in range(5):
            if ((a^b)>>k)&1: path.append(path[-1]^(1<<k))
        swaps=[edge(u,v) for u,v in zip(path,path[1:-1])]
        for op in swaps: out.extend(op)
        out.extend(edge(path[-2],b,t))
        for op in reversed(swaps): out.extend(op)
    return out

def run(data,ops):
    x=data.copy()
    rows=np.arange(len(x))
    for name,*args in ops:
        if name=='D':
            b,t=args
            x[(rows>>b)&1==1]*=np.exp(1j*pi*t)
        elif name=='H':
            b,=args
            i=rows[(rows>>b)&1==0]
            j=i+(1<<b)
            x[i],x[j]=(x[i]+x[j])/sqrt(2),(x[i]-x[j])/sqrt(2)
        else:
            assert name in ('X','CX','CCX')
            bit=1<<args[-1]
            mask=sum(1<<i for i in args[:-1])
            x=x[rows^(((rows&mask)==mask)*bit)]
    return x

def col(p):
    return np.array([sqrt(comb(16,j)*p**j*(1-p)**(16-j)) for j in range(17)]+[0.]*15)

def main(path):
    x,y=col(0),col(1/65)
    v=col(1/17)
    f=x@y
    q=(1-f)/(1-v[0])
    Y=np.column_stack((sqrt(q)*x,sqrt(q)*v))
    Y[17,:]=sqrt(1-q)
    A,inp=clear(np.column_stack((x,y)),2)
    B,out=clear(Y,2)
    assert np.linalg.norm(A-B)<1e-13 and all(i==1 for i,j,t in inp)
    prep=ctrl(8,0,acos(f))+expand(inv(inp))+[('D',0,-.5),('D',1,-1.)]
    read=[('D',0,.5),('D',1,1.)]+expand(inp)+expand(inv(out))
    assert all(8 not in args for name,*args in read)
    # Inspect the entire detector isometry on all 32 inputs with work bits reset.
    U=run(np.eye(256,32,dtype=complex),read)
    assert np.linalg.norm(U[32:])<2e-11
    assert np.linalg.norm(U.conj().T@U-np.eye(32))<2e-11
    start=np.eye(512,dtype=complex)[:,[0,256]]
    probes=run(start,prep)
    assert np.linalg.norm(probes[:,0]-start[:,0])<2e-11
    assert np.linalg.norm(probes[256:288,1]-y*(-1j)**np.arange(32))<2e-11
    end=run(probes,read)
    expected=np.zeros_like(end)
    expected[:32,0],expected[256:288,1]=Y[:,0],Y[:,1]
    assert np.linalg.norm(end-expected)<2e-11
    raw=abs(U[:17])**2@(y*y)
    drift=abs(raw/raw.sum()-v[:17]**2).sum()/2
    assert drift>.01
    print('32 signal inputs checked, 3 clean helpers restored. Source choice untouched.')
    print(f'Both accept {q:.12f} with zero ideal conditional TV. Dephased TV {drift:.9f}.')
    print(f'Givens rotations: source {len(inp)} plus controlled launch, detector {len(inp)+len(out)}.')
    words=[]
    for label,ops in [('source',prep),('detector',read)]:
        word=[]
        for name,*args in ops:
            word.extend(gates[name](*args))
        assert all(len(set(port))==4 and 0<=min(port)<=max(port)<(36 if label=='source' else 32)
                   for _,port in word)
        print(label,len(word),'encounters',sorted(Counter(op[0] for op in ops).items()))
        words.append(word)
    n=sum(map(len,words))
    b=budget(n,36,angular=310)
    print(n,'encounters 36 spins, duration',b['duration'],'wall',b['wall_radius'],'error < 0.0000042')
    err=4.2e-6
    assert q-err>.30 and err/(q-err)<.000014
    print('Ideal preparations in finite room: acceptance >0.30, conditional TV <0.000014.')
    if path:
        with open(path,'x',encoding='utf-8') as fobj:
            json.dump(dict(convention='ordered [[d,e,f],[port0,port1,port2,port3]], spins indexed 0..35',
                           source=words[0],detector=words[1]),fobj,separators=(',',':'))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--emit',type=Path,help='new JSON file outside the checked directory')
    main(p.parse_args().emit)
