"""Exact short shift check plus a numerical test of opposite propagation."""
import math
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from Order import A,D,I,Z,neg,bump,response,factor,c

v=(2,2,2,2)
eps=-F(1,24)

def combine(e):
    mat={}
    for i,j in c.sym:
        out=defaultdict(F,response(D,A,i,j))
        generator=response((1,0,0,0),A,i,j)
        for shift,weight in [(Z,2*e),(v,-e),(neg(v),-e)]:
            for (z,b,d),t in generator.items():
                out[bump(z,shift),b,d]+=weight*t
        mat[i,j]={k:t for k,t in out.items() if t}
    return mat

def check(e):
    W=combine(e)
    cuts=[(6,*g) for g in product((-5,5),repeat=3) if g[0]*g[1]*g[2]>0]
    ranks=[max(c.dot(g,z) for mat in W.values() for z,a,b in mat) for g in cuts]
    assert ranks==[12,12,12,52],ranks
    assert W[2,2][(2,2,2,4),1,1]==e
    for (i,j),row in W.items():
        for (z,b,d),m in row.items():
            assert factor(i,j)*m==factor(b,d)*W[b,d][neg(z),i,j]
    for j in I:
        r=defaultdict(F)
        for i in I:
            for (z,b,d),m in W[min(i,j),max(i,j)].items():
                for sign in (-1,1):
                    r[c.add(z,i,sign),b,d]+=m*A[i]*sign
        assert not any(r.values())
    # Compare all Laurent coefficients for a transverse axial wave.
    for (i,j),row in W.items():
        poly=defaultdict(F)
        for (z,b,d),m in row.items():
            if (b,d)!=(2,3):continue
            # Each output has a fixed parity, so dropping the common
            # half phase leaves the zero test unchanged.
            assert (z[0]%2,z[1]%2)==c.parity(i,j)[:2]
            poly[z[0]//2,z[1]//2]+=m
        if (i,j)!=(2,3):
            assert not any(poly.values())
            continue
        q=defaultdict(F)
        for n,m in [(-1,-1),(0,2),(1,-1)]:
            q[n,0]+=4*m
            for r,f in [(0,-1+2*e),(-1,-e),(1,-e)]:
                q[r,n+r]+=f*m
        assert any(q.values())
        assert any(all(poly[k]==sign*q[k] for k in set(q)|set(poly)) for sign in (-1,1))
    print('epsilon',e,'ranks',*ranks,'tap',e,'transpose, conservation and axial equation checked')

def axial(sign):
    G=F(3,4)+12*eps*(sign-F(1,2))**2
    assert G=={1:F(5,8),-1:-F(3,8)}[sign]
    q=1/100
    left,right=0,math.pi
    def sym(w):
        return 16*math.sin(w/2)**2+4*math.sin(q/2)**2*(-1+4*float(eps)*math.sin((sign*q-w)/2)**2)
    assert sym(left)<0<sym(right)
    for _ in range(75):
        mid=(left+right)/2
        if sym(mid)<0:left=mid
        else:right=mid
    measured=12*(q*q-4*mid**2)/q**4
    assert abs(measured-float(G))<3.e-5
    print('Direction %+d, quartic factor %s, finite wavelength %.5f'%(sign,G,measured))

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    for val in [F(-1,16),eps,F(1,16)]:check(val)
    for s in [1,-1]:axial(s)
