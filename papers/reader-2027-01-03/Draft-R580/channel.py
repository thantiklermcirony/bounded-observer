"""Finite qubit exchange checks. Only NumPy and the Python standard library."""
from math import cos, sin, acos, pi, sqrt, comb
import numpy as np
from numpy.linalg import norm

I = np.eye
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])
axes = [X, Y, Z]
kron = np.kron
def check(a, b):
    assert norm(a-b) < 3e-10, norm(a-b)

def add(a, b):
    return kron(a, I(len(b))) + kron(I(len(a)), b)

def diag(a, b):
    c = np.zeros((len(a), len(b)))
    return np.block([[a, c], [c.T, b]])

def bracket(a,b):
    return -0.5j*(a@b-b@a)

def pulse(a,t):
    w,v=np.linalg.eigh(a)
    return (v*np.exp(1j*t*w))@v.conj().T

def defect(t):
    w,v=np.linalg.eigh(I(len(t))-t.conj().T@t)
    assert min(w)>-1e-11
    w[abs(w)<1e-12]=0
    return (v*np.sqrt(w))@v.conj().T

def complete(t):
    u=np.block([[defect(t), t.conj().T], [t, -defect(t.conj().T)]])
    check(u.conj().T@u, I(len(u)))
    return u

def amplitude(t):
    d=len(t)//2
    return (t[:d,:d]+t[d:,d:])/2

def upper(d):
    # Choose the best bound among this finite list of permitted witnesses.
    nmax = 8*int(np.ceil(d**(1/3)))+10
    beta=max(acos(sqrt(d/comb(n+3,3)))/(2*n-1)
             for n in range(1,nmax) if comb(n+3,3)>d)
    return min(cos(pi/(d+1))**2, cos(beta)**2)

# Noisy or exact one-axis contact. The two logical basis signs shift memory
# by one level in opposite directions. Missing boundary amplitudes stay put.
for d in range(1,17):
    a=np.diag(np.ones(d-1),-1)
    t=diag(a,a.T)
    u=complete(t)
    h=add(diag(np.zeros((2,2)), -Z), np.diag(np.arange(d)))
    check(u@h,h@u)
    check(norm(amplitude(t),2), cos(pi/(d+1)))
print("One-axis equality for dimensions 1 through 16")

# A sender with a spectator is a genuine exception to a full physical square.
# On its cyclic span the charge is Pauli plus an independent Pauli times two.
z=np.zeros((1,1))
source=[add(a,2*a) for a in axes]
e=np.kron(I(2),np.array([[1.],[0.]]))
u=I(18)
for j in range(2):
    for k in range(2):
        a,b=3*(2*j+k),3*(4+j)+1+k
        u[[a,b]]=u[[b,a]]
for i in range(3):
    h=add(diag(source[i],axes[i]),diag(z,2*axes[i]))
    check(h@u,u@h)
check(u@np.kron(np.vstack([e,np.zeros((2,2))]),I(3)[:,:1]),
      np.kron(I(6)[:,4:],I(3)[:,1:2]))
assert norm(source[0]@source[0]-I(4))>1
r=np.random.default_rng(580)
rot=[]
for _ in range(24):
    s,q=I(4),I(2)
    for j in range(5):
        i=int(r.integers(3))
        t=float(r.normal())
        s=pulse(source[i],t)@s
        q=pulse(axes[i],t)@q
    rot.append(s@e@q.conj().T)
for f in rot:
    for g in rot:
        w=f.conj().T@g
        check(w,I(2)*np.trace(w)/2)
print("Spectator swap and 576 scalar Gram overlaps checked")

def spin(n):
    # Generators in the symmetric power of n fundamental qubits.
    j=np.arange(1,n+1)
    a=np.diag(np.sqrt(j*(n+1-j)),1)
    return [a+a.T,-1j*(a-a.T),np.diag(n-2*np.arange(n+1))]

def cg(n,i,a,s):
    if s==1:
        return sqrt((n+1-i if a==0 else i+1)/(n+1))
    return (-sqrt(i/(n+1)) if a==0 else sqrt((n-i)/(n+1)))

def rotor(L):
    # Coefficients of sqrt(n+1) D^(n/2)_ij in compressed multiplication by g.
    keys=[(n,i,j) for n in range(L+1) for i in range(n+1) for j in range(n+1)]
    index={k:v for v,k in enumerate(keys)}
    d=len(keys)
    t=np.zeros((2*d,2*d))
    chars=np.zeros((d,L+1))
    for p,(n,i,j) in enumerate(keys):
        if i==j:
            chars[p,n]=1/sqrt(n+1)
        for a in range(2):
            for b in range(2):
                for s in [-1,1]:
                    if not 0<=n+s<=L:
                        continue
                    val=cg(n,i,a,s)*cg(n,j,b,s)*sqrt((n+1)/(n+s+1))
                    if val:
                        q=index[n+s,i+a-(s<0),j+b-(s<0)]
                        t[a*d+q,b*d+p]+=val
    u=complete(t)
    path=np.diag(np.ones(L),1)
    hbell=amplitude(t)
    check(hbell@chars, chars@(path+path.T)/2)
    eta=chars@np.sin(np.arange(1,L+2)*pi/(L+2))*sqrt(2/(L+2))
    check(norm(eta),1)
    f=norm(hbell@eta)**2
    check(f,cos(pi/(L+2))**2)
    assert f<=upper(d)+1e-12
    zero=np.zeros((2,2))
    for i in range(3):
        charges=[]
        for left,right in [(1.,0.),(0.,1.)]:
            m=np.zeros((0,0))
            for n in range(L+1):
                b=spin(n)[i]
                m=diag(m,add(-left*b.T,right*b))
            h=add(diag(right*axes[i],left*axes[i]),m)
            check(u@h,h@u)
            charges.append(h)
        # A chosen source speed of 1 and destination speed of 2.
        h=charges[1]+2*charges[0]
        check(h@u,u@h)
    return d,f

print("Degree | dimension | achieved Bell fidelity | upper bound")
for L in range(6):
    d,f=rotor(L)
    print("%6d   %9d   %22.9f   %.9f"%(L,d,f,upper(d)))
print("Six independent rotation generators conserved in every truncated example")

# The Lie separator also works for nonorthogonal and drifted input axes.
for _ in range(80):
    s,q=r.normal(size=(2,2,3))
    a,b=[diag(sum(x*y for x,y in zip(v,axes))+r.normal()*I(2),
              sum(x*y for x,y in zip(w,axes))+r.normal()*I(2)) for v,w in zip(s,q)]
    c=bracket(a,b)
    sep=bracket(a,bracket(a,c))+np.dot(s[0],s[0])*c
    check(sep[:2,:2],np.zeros((2,2)))
    check(sep[2:,2:],(np.dot(s[0],s[0])-np.dot(q[0],q[0]))*c[2:,2:])
print("80 Lie separators checked")

# Character and dimension identities in the echo witnesses.
for n in range(1,60):
    assert sum((k+1)**2 for k in range(n,-1,-2))==comb(n+3,3)
for L in [8,16,32,64,128,256]:
    d=(L+1)*(L+2)*(2*L+3)//6
    lo=sin(pi/(L+2))**2
    hi=1-upper(d)
    assert 0<hi<=lo
    print("d=%d, scaled lower/upper bounds on minimum error %.7f %.7f"%
          (d,hi*d**(2/3),lo*d**(2/3)))
