"""R80. Exact sector certificates and physical replay of the balanced R79 notebook."""
from itertools import product
from math import cos, sin, pi, sqrt
import numpy as np
import sympy as sy

if not __debug__:
    raise RuntimeError("Enable assertions")
bits=(0,1)
signs=(1,-1)
keys=list(product(signs,repeat=4))
ii=sy.I
a=sy.sqrt(6)
q=a/8
j2=sy.sqrt(2)/2
j3=sy.sqrt(3)/2
z0=sy.Integer(0)
one=sy.Integer(1)
def coarse(angle):
    c,t=angle
    return (((1,0),(c,t)),((t,c),(0,1)))
PA=coarse((j3,one/2))
PB=coarse((j2,j2))

def exact_effect(key):
    """Rows k,l,n are final energies. Columns i,h,j are signal, initial ladder, signal."""
    s,r,t,u=key
    V=sy.zeros(8)
    for i,h,j,k,l in product(bits,repeat=5):
        g=h+i-k
        n=g+j-l
        if g in bits and n in bits:
            V[4*k+2*l+n,4*i+2*h+j]=PA[i][h][k]*PB[j][g][l]*(r*(1-ii*s)*j2)**i*(u*(1-ii*t)*j2)**j
    P=sy.diag(*[(1+(-1)**k*s*a/6)*(1+(-1)**l*t*a/4)/16 for k,l,n in product(bits,repeat=3)])
    return (V.conjugate().T*P*V).applyfunc(sy.expand)

def compressed(F,h):
    # Bra coefficients times ket coefficients. h=0 is ordinary compression.
    return sy.Matrix(4,4,lambda i,j:sy.expand(sum(
        (1+(-1)**b*h)*F[4*(i//2)+2*b+i%2,4*(j//2)+2*c+j%2]/2
        for b,c in product(bits, repeat=2))))

def extract(E,L):
    return sy.expand(sum(x*y for x,y in zip(E,L)))

def exact():
    D=sy.Matrix([
        [3*one/4+a/3,(-4*one/5-7*a/15)*(1+ii),(-1-2*a/3)*(1+ii),0],
        [a*(1-ii)/3,a/6-one/4,2,(one/5+8*a/15)*(1+ii)],
        [(-one/5+8*a/15)*(1-ii),2,-a/6-one/4,a*(1+ii)/3],
        [0,(1-2*a/3)*(1-ii),(4*one/5-7*a/15)*(1-ii),3*one/4-a/3]])
    L=sy.Matrix([
        [(35+7*a)/6,0,(6+2*a/3)*(1+ii),0],
        [0,(-29+a)/6,0,(-6+2*a/3)*(1+ii)],
        [(6+2*a/3)*(1-ii),0,(-29-a)/6,0],
        [0,(-6+2*a/3)*(1-ii),0,(35-7*a)/6]])
    assert sy.expand(sy.trace(D))==1 and sy.expand(sy.trace(L))==2
    Ftotal,dirty=sy.zeros(8),sy.zeros(4)
    poly=None
    overlaps=[z0]*4
    sumE=sy.zeros(4)
    for y in keys:
        s,r,t,u=y
        F=exact_effect(y)
        E=compressed(F,0)
        Ftotal+=F
        sumE+=E
        for i,j in product(bits,repeat=2):
            h=4*i+j
            f0,f1=F[h,h],F[h+2,h+2]
            assert f0>0 and f1>0 and sy.expand(f0-f1)!=0
            overlaps[2*i+j]+=sy.sqrt(f0*f1)
        dirty+=int(r*u*(1+s+t-s*t)//2)*E
        assert extract(compressed(F,a),D)==int(y==(1,1,1,1))
        assert extract(E,L)==int(y[:3]==(1,1,1))
        assert sy.expand(sy.trace(E))==one/4
        R=4*E
        params=[one]
        for i in range(1,5):
            N=(4*E*R).applyfunc(sy.expand) if i<4 else None
            # Newton identities use the four traces of powers.
            if i==1:
                tr=[None]
            tr.append(sy.expand(sy.trace(R)))
            R=N
            params.append(sy.expand(-sum(params[i-k]*tr[k] for k in range(1,i+1))/i))
        if poly is None:
            poly=params
        assert params==poly
    assert Ftotal.applyfunc(sy.expand)==sy.eye(8)
    assert dirty.applyfunc(sy.expand)==sy.zeros(4)
    print('All 16 exact effects passed normalization, both extraction identities and the cancelling sign.')
    print('Common conditional characteristic coefficients:',*poly)
    assert sumE.applyfunc(sy.expand)==sy.eye(4)
    loss=[float((1-b)/2) for b in overlaps]
    print('Optimal reference infidelity given the two input energies (00,01,10,11):',*(f'{x:.12f}' for x in loss))
    print('Uniform mean infidelity with tags, lower bound without:',f'{np.mean(loss):.12f}')
    return np.array(poly,float),loss

def close(x,y):
    np.testing.assert_allclose(x,y,rtol=4e-12,atol=4e-12)

def dag(A):
    return A.conj().T

def entropy(p):
    p=np.array(p).flatten()
    assert p.min()>-1e-12
    close(sum(p),1)
    p=p[p>1e-13]
    return -p@np.log2(p)

def S(A):
    return entropy(np.linalg.eigvalsh(A))

def meter(alpha,s,r):
    A=coarse((cos(alpha),sin(alpha)))
    m=sqrt(3/32)/cos(alpha)**2
    K=np.zeros((4,4),complex)
    for i,h,k in product(bits,repeat=3):
        g=i+h-k
        if g in bits:
            K[2*k+g,2*i+h]=sqrt((1+s*(-1)**k*m)/4)*A[i][h][k]*(r*np.exp(-1j*s*pi/4))**i
    return K.reshape(2,2,2,2)

def complete(A):
    # Preserve the specified orthonormal columns, append an orthogonal complement.
    close(dag(A)@A,np.eye(A.shape[1]))
    return np.column_stack((A,np.linalg.qr(A,mode='complete')[0][:,A.shape[1]:]))

def numeric(poly,loss):
    # Full conserving writer on 16 notebook labels and eight states of three wires.
    P=np.eye(2)
    J=np.kron(np.kron(P,np.ones((2,1))/sqrt(2)),P)
    sectors=np.array([i+h+j for i,h,j in product(bits,repeat=3)])
    V=[]
    W=[]
    dirty=[]
    E=[]
    for y in keys:
        s,r,t,u=y
        A=meter(pi/6,s,r)
        B=meter(pi/4,t,u)
        M=np.einsum('kgih,lnjg->klnihj',A,B).reshape(8,8)
        close(dag(M)@M,np.array(exact_effect(y),complex))
        V.append(M)
        W.append(M@J)
        E.append(dag(W[-1])@W[-1])
        dirty.append(W[-1]*r*u*(1+s+t-s*t)/2)
        close(np.poly(4*E[-1]),poly)
    U=np.zeros((128,128),complex)
    weights=np.tile(sectors,16)
    for m in range(4):
        b=np.where(sectors==m)[0]
        c=np.where(weights==m)[0]
        U[np.ix_(c,c)]=complete(np.vstack(V)[np.ix_(c,b)])
    close(U[:,:8],np.vstack(V))
    close(dag(U)@U,np.eye(128))
    close(weights[:,None]*U,U*weights)
    W0=np.vstack(W)
    W1=np.vstack(dirty)
    # Input states have notebook value 0 or 1. Keep the plus input fixed.
    inputs=np.kron(np.eye(16)[:,:2],J)
    outputs=np.column_stack((W0,W1))
    T=complete(outputs)@dag(complete(inputs))
    close(T@inputs,outputs)
    close(dag(T)@T,np.eye(128))
    assert np.linalg.norm(weights[:,None]*T-T*weights)>1e-5
    print('Both 128-dimensional unitary extensions passed. The second violates energy conservation.')
    rho=W0@dag(W0)/4
    pre=(rho+W1@dag(W1)/4)/2
    deph=np.zeros_like(rho)
    O=np.zeros((8,8),complex)
    for i,M in enumerate(W):
        b=slice(i*8,(i+1)*8)
        block=M@dag(M)/4
        deph[b,b]=block
        O+=block
        close(pre[b,b],block)
        close(np.trace(block),1/16)
    # A uniformly mixed 16-state pad gives dephasing exactly in the reduced state.
    walsh=np.array([[(-1)**((u&v).bit_count()) for u in range(16)] for v in range(16)])
    close(walsh.T@walsh,16*np.eye(16))
    averaged=np.zeros_like(rho)
    for row in walsh:
        p=row.repeat(8)
        averaged+=rho*p[:,None]*p/16
    close(averaged,deph)
    close(S(rho),2)
    close(S(pre),3)
    close(S(deph),4+S(4*E[0]))
    print('S(O|Y), S(O), S(YO), S(Y|O), I(Y;O), I(YO;pad) (clean writer):')
    print(*(f'{z:.12f}' for z in [S(deph)-4,S(O),S(deph),S(deph)-S(O),4+S(O)-S(deph),S(deph)-2]))
    print('Energy input tags, second positive sign probabilities:')
    p=np.real(np.diagonal(np.array(E),axis1=1,axis2=2))
    prob=p.reshape(2,2,2,2,2,2)[:,:,0,:,:,:].sum(axis=(0,1,2,4))/2
    close(prob,(1+sqrt(3/32)*np.array([1,-1])/4)/2)
    print(*(f'{x:.12f}' for x in prob))
    print('H(Y|both Z tags), I(first Z tag; second energy sign):',
          f'{np.mean([entropy(v) for v in p.T]):.12f}',f'{1-entropy(prob):.12f}')
    # Conditional sharpness. Rotate the two normalized components into
    # |i,j> tensor |h> by an independently completed unitary in each sector.
    X=np.kron(np.eye(4),np.array([[0.,1.],[1.,0.]]))
    for i,j in product(bits,repeat=2):
        total=0.
        h=2*i+j
        for M in W:
            x=M[:,h]
            gate=np.eye(8,dtype=complex)
            for t in bits:
                b=np.where(sectors==i+j+t)[0]
                ket=x[b,None]/np.linalg.norm(x[b])
                target=(b==2*h+t).astype(complex)[:,None]
                gate[np.ix_(b,b)]=complete(target)@dag(complete(ket))
            close(dag(gate)@gate,np.eye(8))
            close(sectors[:,None]*gate,gate*sectors)
            z=gate@x
            total+=np.vdot(z,(np.eye(8)-X)@z).real/2
        close(total,loss[h])
    print('All 64 outcome- and input-tag-controlled reference recovery unitaries passed.')

if __name__=='__main__':
    numeric(*exact())
