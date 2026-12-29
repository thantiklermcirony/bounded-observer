"""Six chronological binary outcomes suffice per moment, ideal finite examples."""
from blocks import I, X, Y, Z, near
from tones import model, evolve, signed
from itertools import product
from math import pi,sqrt
import numpy as np


def norm(a):
    return np.vdot(a,a).real/len(a)


def inner(a,b):
    return np.vdot(a,b).real/len(a)


def bracket(a,b):
    return a@b-b@a


def chain(a,b):
    return 2*signed(a,signed(a,b))-b


def test(a,b,c,letters):
    i,j,k=letters
    if i==j:
        x=signed(a,b)
        left=norm(bracket(x,c))
        right=4*(norm(x)-norm(signed(c,x)))
    elif k!=i and k!=j:
        left=norm(bracket(bracket(a,b),c))
        right=16*norm(signed(a,signed(b,c))-signed(b,signed(a,c)))
    else:
        if k==j:
            a,b=b,a
        assert norm(bracket(signed(a,c),b))<1.e-16
        w=bracket(a,b)
        left=norm(w@c+c@w)
        right=4*(1-inner(chain(a,b),b)+inner(chain(a,b),chain(c,b))
                 -2*norm(signed(a,c))+inner(chain(a,c),chain(b,c)))
    near(left,right)
    return left


def records():
    # All individual anticommutators central. Yet the repeated label test fails.
    kron=np.kron
    h=(kron(Z,I)+kron(X,I)+kron(Y,X))/sqrt(3)
    q=np.array([kron(Z,I),kron(I,Z)])
    near(h@h,np.eye(4))
    t=[0,pi/4,pi/2]
    signs=[evolve(h,q,x) for x in t]
    for i in [0,1]:
        for x,y in product(signs,repeat=2):
            v=signed(x[i],y[i])
            near(v,np.trace(v)*np.eye(4)/4)
    a,b,c=signs[0][0],signs[1][1],signs[2][0]
    target=test(a,b,c,(0,1,0))
    assert target>.1
    print("Repeated-label squared norm from matrices %.9f"%target)
    # Learn the span using correlations only, on two incommensurate steps.
    u,v=pi/3,pi*sqrt(2)/4
    def corr(i,x):
        return inner(q[i],evolve(h,q[i],abs(x)))
    def matrix(i,ss,tt):
        return np.array([[corr(i,b-a) for b in tt] for a in ss])
    for i in [0,1]:
        ranks=[]
        for n in range(3):
            sample=[k*u+l*v for k in range(n+1) for l in range(n+1-k)]
            ranks.append(int(np.linalg.matrix_rank(matrix(i,sample,sample),tol=1.e-9)))
        assert ranks==[1,3,3]
        print("Label",i+1,"measured grid ranks",ranks)

    # Three representatives per slot, slots strictly later than all earlier ones.
    # Each leaf below uses a product of signs from one ordered experiment.
    # Trace of two chains equals one signed-product mean, reversing the first.
    orders={}
    def mean(word):
        if word in orders:
            return orders[word]
        vals=[]
        for j,symbol in enumerate(word):
            i=int(symbol=='b')
            ts=np.array([0,u,v])+j*pi
            coeff=np.linalg.solve(matrix(i,ts,ts),
                                  matrix(i,ts,[t['abc'.index(symbol)]]).ravel())
            vals.append([(w,delay,evolve(h,q[i],delay)) for w,delay in zip(coeff,ts)])
        value=0.
        for leaf in product(*vals):
            assert all(z[1]<y[1] for z,y in zip(leaf,leaf[1:]))
            effect=np.eye(4)
            for w,delay,sign in leaf[::-1]:
                effect=signed(sign,effect)
            value+=np.prod([s[0] for s in leaf])*np.trace(effect).real/4
        orders[word]=value
        return value
    def dot(left,right):
        return sum(k*l*mean(x[::-1]+y) for x,k in left for y,l in right)
    def con(x,y):
        return [(x+x+y,2),(y,-1)]
    abc=con('a','b')
    ac=[('ac',1)]
    val=4*(1-dot(abc,[('b',1)])+dot(abc,con('c','b'))
           -2*dot(ac,ac)+dot(con('a','c'),con('b','c')))
    near(val,target)
    print("Chronological reconstruction %.9f, %d ordered experiments, longest %d"%
          (val,sum(3**len(x) for x in orders),max(map(len,orders))))


def passing():
    h,q,g=model(3,1)
    t=[0.,.43,1.9]
    signs=[evolve(h,q,x) for x in t]
    count=0
    for labels in product(range(3),repeat=3):
        for times in product(range(3),repeat=3):
            a,b,c=[signs[t][k] for k,t in zip(labels,times)]
            assert test(a,b,c,labels)<1.e-16
            count+=1
    print(count,"triples on the skew example passed.")


if __name__=="__main__":
    records()
    passing()
