"""Positive-time graph tests, exact nested commutators and path weights."""
import numpy as np
from itertools import combinations,product
from fractions import Fraction as F
from math import factorial,comb,sin
from system import unit,near,X,Y,Z,I
M={'I':I,'X':X,'Y':Y,'Z':Z}
def P(w):
    p=np.array([[1.]])
    for s in w:p=np.kron(p,M[s])
    return p
def dot(A,B):return np.trace(A@B).real/len(A)
def odd(B,V):return (V-B@V@B)/2
def flow(H,t,A):
    U=unit(H,t)
    return U@A@U.conj().T
def measured(A,B,segments,time):
    D=len(A)
    U=np.eye(D)
    V=np.eye(D)
    for H in segments:
        U=unit(H,time)@U
        V=V@unit(H,time)
    total=0.
    for s in [1,-1]:
        R=U@((np.eye(D)+s*A)/(2*D))@U.conj().T
        S=sum((np.eye(D)+b*B)@R@(np.eye(D)+b*B)/4 for b in [1,-1])
        total+=s*np.trace(A@V@(R-S)@V.conj().T).real
    return total
def harmonic():
    a,b=.41,.57
    H=a*P("ZZI")+b*P("IZZ")
    G=a*P("ZXI")+b*P("IXZ")
    A,B=P("XII"),P("IIX")
    for t in [.04,.2,.6,.73,1.,1.1,1.3,1.5]:
        near(measured(A,B,[H,H],t),0.)
        near(measured(A,B,[H,G],t),(sin(2*a*t)*sin(2*b*t))**2)
        near(measured(A,P('IXI'),[H],t),-sin(2*a*t)**2)
    print("Three-spin chain. 24 explicit branch comparisons")
    for t in [.1,.05,.025]:
        print("t",t,"direct",f"{measured(A,P('IXI'),[H],t):.10f}",
              "two steps",f"{measured(A,B,[H,G],t):.10f}")
    # Two overlapping three-site supports sharing two spectators
    a1=P('ZZZI')
    b1=P('IXXZ')
    b2=P('IXZZ')
    A=P('XIII');B=P('IIIX')
    for b3,k in [(b1,0.),(b2,1.)]:
        F=-1j*(a1@A-A@a1)
        W=odd(B,-1j*(b3@F-F@b3))
        near(dot(W,W),16*k)
    print("Two shared sites. Even and odd mismatches verified")

def support():
    # Forward curvature by squared first derivatives, averaged over end
    # question and independent axes on the masked sites.
    coeff={'ZIII':F(1,3),'XZII':F(2,7),'YIXI':F(-1,4),'IXZI':F(1,2),
           'IZZI':F(1,6),'IYIZ':F(1,7),'XIXZ':F(2,5),'IIIX':F(-2,9)}
    H=sum(float(x)*P(w) for w,x in coeff.items())
    sets=[frozenset(i for i,b in enumerate(w) if b) for w in product([0,1],repeat=4)]
    true={s:sum((h*h for w,h in coeff.items() if frozenset(i for i,c in enumerate(w) if c!='I')==s),F(0)) for s in sets}
    tests=0
    for i in range(4):
        masks=[s for s in sets if i not in s]
        q={}
        for S in masks:
            vals=[]
            for axes in product('XYZ',repeat=len(S)+1):
                def loc(k,a):return P('I'*k+a+'I'*(3-k))
                A=loc(i,axes[0])
                C=-1j*(H@A-A@H)
                for k,u in zip(sorted(S),axes[1:]):
                    B=loc(k,u)
                    C=(C+B@C@B)/2
                vals.append(dot(C,C))
                tests+=1
            q[S]=sum(true[T]*F(1,3)**len(S&T) for T in sets if i in T)
            near(np.mean(vals)*3/8,float(q[S]))
        for T in masks:
            # Invert [[1,1],[1,1/3]] independently at each mask position
            out=F()
            for S in masks:
                b=q[S]
                for j in range(4):
                    if i!=j:b*=((F(-1,2),F(3,2)),(F(3,2),F(-3,2)))[int(j in T)][int(j in S)]
                out+=b
            assert out==true[T|{i}]
    print("Local mask and endpoint axes",tests,"all 15 support energies recovered")

def path_check():
    # Direct polynomial propagation in the Pauli basis. A real generator -i[P,Q]
    # has only one term on anticommuting words and vanishes otherwise.
    def step(P,Q):
        r='';k=0
        for a,b in zip(P,Q):
            if a=='I':r+=b
            elif b=='I':r+=a
            elif a==b:r+='I'
            else:
                k+=1 if a+b in ['XY','YZ','ZX'] else -1
                r+=next(x for x in 'XYZ' if x not in (a,b))
        return (r,0 if k%2==0 else (2 if k%4==1 else -2))
    for d in range(1,5):
        # Sum over independent random axes on a specified path. Exact average
        # of the squared mixed derivative after selecting one edge in each slot.
        s=0
        for labels in product('XYZ',repeat=2*d):
            q='X'+'I'*d;c=1
            for j in range(d):
                p='I'*j+labels[2*j]+labels[2*j+1]+'I'*(d-j-1)
                q,w=step(p,q);c*=w
            if q[-1] in 'YZ':s+=c*c
        value=F(s,3**(2*d))
        assert value==4**d*F(2,3)**(d+1)
        print("d",d,"first echo power",2*d,"mean squared mixed coefficient",value)
    for s in [1,2,3,4]:
        a=sum(1 for x in product("XYZ",repeat=s) if sum(c!='X' for c in x)%2)
        assert F(a,3**s)==(1-F(-1,3)**s)/2
    print("Overlap weights for 1 to 4 common sites verified")

if __name__=='__main__':
    harmonic()
    support()
    path_check()
