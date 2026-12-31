"""R460. Independent finite matrix simulations of the algebra of the paper."""
from itertools import permutations, product
from math import factorial
import numpy as np

rng = np.random.default_rng(460)
I = np.eye
dag = lambda a: a.conj().T


def close(x, y):
    np.testing.assert_allclose(x, y, atol=1e-11, rtol=0)


def kron(arr):
    a = np.ones((1, 1))
    for b in arr:
        a = np.kron(a,b)
    return a


def random(d):
    return rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))


def pure(d):
    x = random(d)[:,0]
    return np.outer(x,x.conj())/np.vdot(x,x)


def perm(d, s):
    # Pullback on basis vectors. Each column indexes one input string.
    return I(d**len(s)).reshape((-1,)+(d,)*len(s)).transpose(
        (0,)+tuple(x+1 for x in s)).reshape(d**len(s),-1).T


def swap(d,n,i,j):
    p = list(range(n))
    p[i],p[j] = p[j],p[i]
    return perm(d,p)


def alt(d,n):
    return sum((-1)**sum(s[i]>s[j] for j in range(n) for i in range(j))
               *perm(d,s) for s in permutations(range(n)))/factorial(n)


def first(a,d):
    return np.einsum('abcb->ac',a.reshape(d,-1,d,len(a)//d))


def cycles(labels,s):
    seen = set()
    acc = 1
    for i in reversed(range(len(s))):
        if i not in seen:
            A = I(len(labels[i]))
            j = i
            while j not in seen:
                seen.add(j)
                A = A@labels[j]
                j = s[j]
            acc *= np.trace(A)
    return acc


def detectors():
    for d in (1,2,3):
        rho = pure(d)
        P = alt(d,d)
        close(P@P,P)
        close(alt(d,d+1),0)
        # Without the transformed histories, the bare rank is only one.
        close(np.trace(kron([rho,rho])@alt(d,2)),0)
        vec = np.linalg.eigh(rho)[1][:,-1]
        B = [np.outer(e,vec.conj()) for e in I(d)]
        prepared = kron([b@rho@dag(b) for b in B])
        post = P@prepared@P
        close(np.trace(post),1/factorial(d))
        close(first(post,d)*factorial(d),I(d)/d)
        big = kron([P,I(d)])
        for i in range(d):
            S = swap(d,d+1,i,d)
            close(big@S@big,big/d)
        A = random(d)
        m = [b@rho@dag(b) for b in B]
        response = sum(np.trace(P@kron(m[:i]+[m[i]@A]+m[i+1:])) for i in range(d))
        close(response/np.trace(post),np.trace(A))
        print("Pure launch, reachable dimension",d,"success 1/%d; compression verified"%factorial(d))


def raw():
    d = 2
    R = np.array([[.65,.13+.07j],[.13-.07j,.35]])
    assert np.linalg.eigvalsh(R)[0] > 0
    P = alt(d,d)
    saturated = P@kron([R,R])@P/np.linalg.det(R)
    port = first(saturated,d)
    count = 0
    for k in range(1,5):
        A = [random(d)/(3*d) for i in range(k)]
        ordinary, ref = kron([R]*k),kron([port]*k)
        D = kron(A)
        S = perm(d,tuple(range(k,2*k))+tuple(range(k)))
        for s in permutations(range(k)):
            T = D@perm(d,s)
            direct = np.trace(T@ordinary)
            via = d**k*np.trace(kron([T,I(d**k)])@S@kron([ref,ordinary]))
            close(direct,via)
            close(direct,cycles([a@R for a in A],s))
            close(d**k*np.trace(T@ref),cycles(A,s))
            count += 1
    print(count,"permutations through four ports. Complex right insertions and cycles agree.")
    # Distinguish orientation using the possibility of a complex answer.
    Z = np.diag([1.,-1.])
    X = np.array([[0.,1.],[1.,0.]])
    Y = np.array([[0.,-1j],[1j,0.]])
    close(np.trace(kron([X,Y,Z])@perm(2,(1,2,0))),2j)
    close(np.trace(kron([X,Y,Z])@perm(2,(2,0,1))),-2j)
    print("XYZ, two cycle orientations: +2i and -2i.")


def collision():
    # r * r: two identical auxiliary indices contribute I, distinct
    # indices insert R squared. Check the full finite average operator.
    R = np.diag([.7,.3])
    for n in range(1,7):
        M = sum(swap(2,n+1,0,i) for i in range(1,n+1))/n
        B = first(M@M@kron([I(2)]+[R]*n),2)
        close(B,(I(2)+(n-1)*(R@R))/n)
        print("Auxiliaries",n,"operator error %.8f"%np.linalg.norm(B-R@R,ord=2))
    assert np.trace(R@R) < 1


if __name__ == "__main__":
    detectors()
    raw()
    collision()
