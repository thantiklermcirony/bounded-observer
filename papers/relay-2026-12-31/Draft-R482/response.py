"""Independent finite examples for the proposed drift theorem."""
import numpy as np
from functools import reduce
from itertools import permutations
from certificate import P,sgn
def adj(x):return x.conj().T
def kron(*a):return reduce(np.kron,a)
def scores(m):
    a,b,c=m
    x,y,z=adj(a)@b,adj(b)@c,adj(c)@a
    return np.array([np.trace(x@z@y).real,(np.trace(x)*np.trace(y)*np.trace(z)).real])
def perm(d,n,i,j):
    order=list(range(n))
    order[i],order[j]=order[j],order[i]
    return np.arange(d**n).reshape((d,)*n).transpose(order).ravel()
def lower(d,sign):
    X=np.array([[0,1],[1,0]])
    Z=np.diag([1,-1])
    A=np.eye(d,dtype=complex)
    B=A*np.exp(1j*np.pi/4)
    C=A*np.exp(3j*np.pi/4)
    B[:2,:2]=(np.eye(2)+1j*np.sqrt(3)*Z)/2
    C[:2,:2]=((np.eye(2)+1j*np.sqrt(3)*(Z+2*np.sqrt(2)*X)/3)/2
              if sign==1 else adj(B[:2,:2]))
    I=np.eye(d**3)
    s,t,u=[I[perm(d,3,i,j)] for i,j in [(0,1),(1,2),(0,2)]]
    E=[I,s,t,u,(s@t+t@s)/2]
    V=kron(A,B,C)
    table=np.array([[np.vdot(x,V@y@adj(V)).real for x in E] for y in E])
    return scores([A,B,C]),table
def response(d,m):
    # weight every Lueders sign. Process second word backwards in the Heisenberg picture.
    l=d**6
    M=np.eye(l)
    k=np.eye(d**3)
    a,b,c=m
    def instrument(w):
        x=M.copy()
        for s in w:
            q=perm(d,6,int(s[0])-1,int(s[1])-1)
            x=(x[q]+x[:,q])/2
        return x
    h=[]
    for left,right in P:
        def alt(w):
            t=np.zeros((l,l))
            for g in permutations(range(3)):
                r=''.join(str(x+1) for x in g)+'456'
                t+=sgn(g)*instrument([''.join(r[int(z)-1] for z in s) for s in w.split()])/6
            return t
        x,y=alt(left),alt(right)
        # tensor product active arms on first three slots, identity on spectators
        v=kron(a,b,c,k)
        h.append(np.vdot(y,v@x@adj(v)).real/l)
    return 32*d**4*(h[0]-2*h[1]+4*d*h[2])
for d in range(2,8):
    (k,t),x=lower(d,1)
    (j,u),y=lower(d,-1)
    print('D',d,'gaps K and T',round(k-j),round(t-u),'max table gap',format(abs(x-y).max(),'.3g'))
    assert abs(k-j+2)<1e-10 and abs(t-u-2)<1e-10 and abs(x-y).max()<1e-10
rng=np.random.default_rng(4811)
for d in [2]*7+[3]:
    m=[np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0] for i in range(3)]
    k,t=scores(m)
    test=response(d,m)
    print('D',d,'target',round(t-k,10),'actual',round(test,10))
    assert abs(test-(t-k))<1e-10
