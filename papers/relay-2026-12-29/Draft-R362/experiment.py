"""Protected three-mode trial, deliberate selector-carrier correlation. NumPy only."""
from fractions import Fraction as F
from itertools import product
from math import sqrt
import numpy as np

I=np.eye(2)
X=I[::-1]
Z=np.diag([1.,-1.])
Y=np.array([[0,-1j],[1j,0.]])
g=1/sqrt(2)
H=(Z+X)*g
axes=((X,-Y),((X+Y)*g,(X-Y)*g))
k=np.kron


def close(a,b):
    assert np.max(abs(a-b))<1.e-10


def reader(side,flip=False):
    # Map supplied question and carrier to public labels plus residual carrier.
    # The original side is 0 and its swapped-out value is 0.
    gates={}
    for mode,amp in enumerate([4/5,3*g/5,3*g/5]):
        for end in [0,1]:
            if mode==0:
                for x,a in product(range(2),repeat=2):
                    proj=(I+(-1)**a*axes[side][x])/2
                    gates[(mode,x,end,a)]=amp*H[end,x]*k(I[x^flip],proj)
            else:
                second=H if mode==1 else H@Z
                gates[(mode,-1,end,-1)]=amp*k(second[end,:],I)
    close(sum(v.conj().T@v for v in gates.values()),np.eye(4))
    return gates


def evaluate(state,flip):
    left,right=reader(0,flip),reader(1)
    P={}
    play=np.zeros((2,2,2,2))
    modes=np.zeros((3,3))
    errors=np.zeros((2,3))
    score=0.
    for i,l in left.items():
        for j,r in right.items():
            p=np.linalg.norm(k(l,r)@state)**2
            P[i,j]=p
            m,x,s,a=i
            n,y,t,b=j
            modes[m,n]+=p
            if m==n==0:
                play[x,y,a,b]+=p
                score+=p*((a^b)!=x*y)
            for lab,(f,q,end,value) in enumerate([i,j]):
                if (f==1 and end==1) or (f==2 and end==0):
                    errors[lab,f]+=p
                    score+=p/2
    assert len(P)==144
    p0=np.array([16/25,9/50,9/50])
    close(modes,np.outer(p0,p0))
    close(errors[:,1:]/p0[1:],np.full((2,2),1/26))
    target=(7 if flip else 17)*g/13
    table=play/(16/25)**2
    for x,y,a,b in product(range(2),repeat=4):
        close(table[x,y,a,b],(1+(-1)**(x*y+a+b)*target)/16)
    close(score,128/625*(1-target)+9/(50*13))
    print(f"Flip={flip}, 144 public cells; win {(1+target)/2:.10f}, charge {score:.10f}.")
    return P


def measure():
    # Basis order Q_L C_L Q_R C_R. The global gate touches neither modes nor outputs.
    b=k(np.eye(2),Y)
    c=k(np.eye(2),X)
    pair=(np.eye(16)-1j*k(b,c))*g
    phase=(5*np.eye(16)-1j*k(k(Z,Z),k(Z,I)))/sqrt(26)
    G=phase@pair
    close(G.conj().T@G,np.eye(16))
    product_in=k(H[0],I[0])
    state=G@k(product_in,product_in)
    target=np.zeros(16,dtype=complex)
    for x,l,y,r in product(range(2),repeat=4):
        if l==r:
            target[8*x+4*l+2*y+r]=g*(5-1j*(-1)**(x+y+l))/(2*sqrt(26))
    close(target,state)
    close(np.linalg.svd(state.reshape(4,4),compute_uv=False)**2,np.array([25,25,1,1])/52)
    a=evaluate(state,False)
    b=evaluate(state,True)
    for lab in [0,1]:
        for entry in set(j[lab] for j in a):
            close(sum(a[j] for j in a if j[lab]==entry),sum(b[j] for j in b if j[lab]==entry))
    print("Both local record laws unchanged. All 4 audit error rates equal 1/26.")


def certify():
    low=F(86602,100000)
    assert low**2 < F(3,4) < F(225,256)**2
    # r(1-r)=r-3/4.
    cl=F(19,20)*F(256,625)*(F(1,16)+(low-F(3,4))/2)
    assert cl>F(4689,100000)
    assert F(7071,10000)**2<F(1,2)<F(71,100)**2
    assert F(19,20)*F(128,625)*(1-F(71,100))>F(4689,100000)
    assert F(128,625)*(1-F(17,13)*F(7071,10000))+F(9,50*13)<F(293,10000)
    assert F(141422,100000)**2>2
    assert 116161+57600*F(141422,100000)<F(44455,100)**2
    assert F(19,20)*(481-F(44455,100))/1250>F(277,10000)
    for z,mu,t,maxppm in [(F(4,5),F(4689,100000),360,41),
                           (F(13,10),F(293,10000),360,31),
                           (F(7,10),F(277,10000),192,9)]:
        p=(1+(z-1)*mu)**9600/z**t
        assert p<F(maxppm,10**6)
        print(f"Factor {z}, threshold {t}: rational bound {float(p)*10**6:.6f} per million.")


if __name__=='__main__':
    measure()
    certify()
