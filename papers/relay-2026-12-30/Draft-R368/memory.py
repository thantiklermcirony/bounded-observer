"""R368. A source test allowing an unknown reusable quantum detector.
The regenerated data are synthetic. No fresh detector state is assumed by the null test.
"""
from fractions import Fraction as F
from itertools import product
from math import log,sqrt
import numpy as np
from run import trajectory,wait,ptm,N,I,X,Y,Z

def bound():
    A=ptm(wait(False),250)
    C=[A[12+j][12] for j in range(4)]
    c=F(337,625)
    assert C==[c,0,0,0]
    assert any(ptm(wait(True),250)[12+j][12] for j in (1,2,3))
    print("Rival C =",c,"times identity. Generating C has a nonscalar term.")
    x,y=trajectory()
    a=F(x,N)/F(1,5); b=F(y,N)/F(3,10)
    diff=b-c*a
    print("Empty and wait %.6f %.6f. Difference %s = %.8f"%(a,b,diff,diff))
    r=float(max(1/F(3,10),abs(c)/F(1,5)))*sqrt(2*log(200)/N)
    print("Fixed null, two-sided 1 percent. Radius %.8f, excess %.8f"%(r,float(abs(diff))-r))
    assert abs(diff)>r+.298
    # Simultaneous statement about a null family, by separating the two means.
    e=sqrt(2*log(400)/N)
    a,b=float(a),float(b)
    vals=[(b+i*e/.3)/(a+j*e/.2) for i,j in product([-1,1],repeat=2)]
    assert a>e/.2 and max(vals)<0
    print("If C is scalar, 99 percent set [%.8f, %.8f]"%(min(vals),max(vals)))

def kron(*args):
    a=np.ones((1,1))
    for b in args:a=np.kron(a,b)
    return a
def dag(a):return a.conj().T
def ptr(a,d):return np.trace(a.reshape(2,d,2,d),axis1=0,axis2=2)
def lift(K):
    # K on root and memory. Total order root, hidden, memory.
    return kron(K,I).reshape([2]*6).transpose(0,2,1,3,5,4).reshape(8,8)
def numerical():
    g=np.random.default_rng(36891)
    def random(m,n):return g.normal(size=(m,n))+1j*g.normal(size=(m,n))
    P=[np.array(x,complex) for x in (I,X,Y,Z)]
    chi=[1,-1,-1,1]
    words=[np.eye(4),np.array(wait(True))/250,np.array(wait(False))/250,
           np.linalg.qr(random(4,4))[0]]
    for _ in range(3):
        # Arbitrary local instrument on the root + an entangled memory.
        plus,minus=np.split(np.linalg.qr(random(8,4))[0],2)
        assert np.linalg.norm(plus@dag(plus)+minus@dag(minus)-np.eye(4))>.05
        units=[kron(p,I,I) for p in P]
        slots=[]
        for s,K in [(1,plus),(-1,minus)]:
            for i,j in product(range(4),repeat=2):
                slots.append((s*chi[i],s*chi[j],units[j]@lift(K)@units[i]))
        def effect(w,drift=I):
            # Enumerate the complete physical two-read score, including all settings.
            F0=np.zeros((8,8),complex)
            for (p,a,B),(b,q,D) in product(slots,repeat=2):
                L=D@kron(w,drift)@B
                F0+=a*b*dag(L)@L/256
            return F0
        D=ptr(ptr(effect(words[0]),4),2)/4
        assert np.linalg.norm(D)>.001
        for w in words:
            z=kron(Z,I)
            C=ptr(z@dag(w)@z@w,2)/2
            assert np.linalg.norm(effect(w)-kron(I,C,D))<1e-11
        assert np.linalg.norm(effect(words[0],X)-kron(I,I,D))>.0001
    print("12 complete score-operator checks, 1024 branches each. All matched to 1e-11.")
    print("All three instruments failed cancellation under an intervening memory flip.")
    # A parity meter sees only the product of two Z values.
    Z2=kron(Z,Z)
    for angle in [0,np.pi/3,np.pi]:
        R=np.cos(angle/2)*np.eye(2)-1j*np.sin(angle/2)*np.array(X)
        a=np.trace(Z2@kron(I,R)@Z2@kron(I,dag(R))).real/4
        assert abs(a-np.cos(angle))<1e-12
        print("Idle source, memory rotation %.4f. Pair signal %.6f"%(angle,a))

if __name__=="__main__":bound(); numerical()
