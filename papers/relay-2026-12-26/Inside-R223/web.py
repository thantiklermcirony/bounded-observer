"""Construct 25 exact-target equalities. Numerical totals, exact interpolation bound."""
from fractions import Fraction as F
from math import acos,cos,sin,sqrt,pi
import numpy as np
from pathlib import Path
import io,csv
def build():
    theta=acos(.25)
    states={}
    rows=[]
    def add(name,p):
        states[name]=np.r_[sqrt(1+p@p),p]
    def diff(a,b,c,d):
        rows.append((a,d,b,c))
    for j in range(5):
        xy=.75*np.array([cos(j*theta),sin(j*theta)])
        for s,c in [(1,'+'),(-1,'-')]:add(f'{j}{c}',np.r_[s*xy,0])
        if j:rows.append((f'{j}+',f'{j}-','0+','0-'))
    def vec(j):return (states[f'{j}+']-states[f'{j}-'])[1:3]
    for j in (1,2,3):
        u,v=vec(j-1),vec(j+1)
        a,b,c,d,e,f,g,h,i=labels=[f'{k}{j}' for k in 'ABCDEFGHI']
        for z,(s,t) in enumerate(((u,v),(u+v,u),(2*u+v,v))):
            y=np.linalg.solve([s,t],[-s@s/2,t@t/2])
            for name,xy in zip(labels[3*z:3*z+3],(y+s,y,y-t)):
                add(name,np.r_[xy, .1*(3*j+z)])
        diff(a,b,f'{j-1}+',f'{j-1}-')
        diff(b,c,f'{j+1}+',f'{j+1}-')
        diff(d,e,a,c)
        diff(e,f,f'{j-1}+',f'{j-1}-')
        diff(g,h,d,f)
        diff(h,i,f'{j+1}+',f'{j+1}-')
        diff(g,i,f'{j}+',f'{j}-')
    assert len(rows)==25 and len(states)==37
    assert len(np.unique(np.round(list(states.values()),9),axis=0))==37
    stream=io.StringIO()
    writer=csv.writer(stream,lineterminator='\n')
    writer.writerow(['row','in1','in2','out1','out2']+
        [r+'_'+c for r in ('in1','in2','out1','out2') for c in ('energy','px','py','pz')])
    for n,names in enumerate(rows):
        a,b,c,d=[states[k] for k in names]
        assert len(set(names))==4
        assert np.linalg.norm(a+b-c-d)<1e-12
        writer.writerow([n+1,*names,*['%.12f'%x for x in np.r_[a,b,c,d]]])
    for v in states.values():assert abs(v[0]**2-v[1:]@v[1:]-1)<1e-12
    return stream.getvalue()

def gram():
    # Real centring by -2 theta. cos(k theta) exact for all frequencies.
    c=[F(1),F(1,4)]
    for _ in range(15):c.append(c[-1]/2-c[-2])
    a=[[2*(1+2*c[abs(j-i)]+2*c[2*abs(j-i)]) if (i-j)%2==0 else F(0)
        for i in range(9)] for j in range(9)]
    for i in range(9):a[i][i]-=4
    det=F(1)
    for i in range(9):
        pivot=a[i][i]
        assert pivot>0
        det*=pivot
        for j in range(i+1,9):
            ratio=a[j][i]/pivot
            for k in range(i,9): a[j][k]-=ratio*a[i][k]
    print('All 9 leading minors of Gram minus 4I positive by rational elimination.')
    print('Full determinant',det)
    eps=6*F(1,10**6)
    lhs=(1-F(3,5)**2)**2
    rhs=4**4*F(3,2)*4*(2+3*eps)**3*eps
    assert lhs**2>10*rhs**2
    print('Residual 1e-6, product model requires %.6f <= %.6f. Excluded with stated brackets.'%
          (float(lhs),sqrt(10)*float(rhs)))
if __name__=='__main__':
    assert Path(__file__).with_name('events.csv').read_text(encoding='utf8')==build()
    print('37 distinct synthetic states, 25 pair totals checked within 1e-12 before CSV rounding.')
    gram()
