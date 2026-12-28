"""One answer, then return the signal. Independent rational and full-device checks."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Inside-R349'))
from room import make
from port import np, close
from fractions import Fraction as F
from itertools import product
from math import sqrt

q=F(81,256)
a=1-1/(2*q)
z=complex(float(a),sqrt(float(1-a*a)))

def d(t):return [0,F(1,2),F(3,2),2,F(3,2),F(1,2)][t%6]
def probabilities(A,B,C):
    x=1-F(d(A+B+C),2)-F(d(A)*d(B+C)+d(C)*d(A+B),8)
    y=F(d(A)*d(B)*d(C),16)
    return (x-y)**2,(x+y)**2

def boost(p,u):
    return 1-(1-p)*(1-2*p*(1-u))**2

def full(triangle,plate):
    U=make(triangle)
    # One phase on the signal only. The bit is a separate second index.
    x=np.zeros((10,2),complex)
    x[4,0]=1
    t=0
    def word(forward):
        nonlocal t,x
        # W uses waits 2,2,3. Its adjoint uses waits 3,4,4.
        program=[(2,5),(2,6),(3,None)] if forward else [(3,6),(4,5),(4,None)]
        for wait,bond in program:
            for _ in range(wait):
                x=U@x
                t+=1
            if bond is not None:x[bond]*=-1
    word(True)
    close(abs(x[4,0])**2,float(q)*triangle,2e-13)
    x[4]*=plate
    word(False)
    x[4]*=plate
    word(True)
    p=abs(x[4,0])**2
    close(p,boost(float(q)*triangle,plate.real),2e-12)
    assert t==25
    x[4]=x[4,::-1].copy()
    word(False)
    x[4]*=plate.conjugate()
    word(True)
    x[4]*=plate.conjugate()
    word(False)
    assert t==54
    ready=sum(abs(x[4])**2)
    close(ready,p*p+(1-p)**2,2e-12)
    close(sum(abs(x[:,1])**2),p,2e-12)
    return p,ready

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required.')
    hits=[]
    for seq in product(range(1,7),repeat=3):
        x,y=probabilities(*seq)
        if min(x,y)==0 and max(x,y)>=F(1,4):
            assert (x,y)==(0,q)
            hits.append(seq)
    assert hits==[(2,2,3),(3,2,2),(3,4,4),(4,4,3)]
    print('Exact scan of 216 timing triples. Dark versus at least 1/4:',hits)
    assert a==-F(47,81) and 1-a*a==F(4352,6561)
    assert boost(0,a)==0 and boost(q,a)==1
    print('Matched phase real part',a,'and imaginary part 16 sqrt(17) / 81.')
    for tri in (False,True):
        for delta in (0.,.01,.05):
            p,r=full(tri,z*np.exp(1j*delta))
            err=1-p if tri else p
            assert err<=4*float(q*q)*delta**2+1e-12
            print('%s, phase offset %.2f rad. Triangle bit %.9f, signal ready %.9f.'%(
                'Triangle' if tri else 'Star',delta,abs(p),r))
    print('25 forward ticks to copy, 54 ticks to clock zero. One launch. No counter.')
