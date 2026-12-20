"""Adaptive two-component test, in coordinates of a unit reference front.
There is no sampling over quantum hardware. All examples are matrices."""
import csv
import numpy as np
from waves import X, Y, Z, I, B0, gamma
PAULI = np.stack([X,Y,Z])


def pauli(v):
    return np.einsum('i,ijk->jk', v, PAULI)


def minima(B,A,R,n):
    V = np.einsum('i,ijk->jk', n, A)
    return [float(np.min(abs(np.linalg.eigvalsh(B+t*R*V)))) for t in [-1,1]]


def run():
    rng = np.random.default_rng(9627)
    rows = []
    h = np.ones(3)/np.sqrt(3)
    first = np.array([1., -1., 0.])/np.sqrt(2)
    second = np.cross(h,first)
    flat = np.array([x*X+y*Y for x,y in zip(first,second)])
    for i in range(385):
        if i == 0:
            A, B, R = flat, Z, 1.5
        else:
            # ||A(n)|| <= |n| by the triangle inequality for the
            # identity and traceless terms. B has arbitrary eigenbasis.
            T = rng.normal(size=(3,3))
            if i%3==0:
                T[:,2] = T[:,0]
            y = rng.normal(size=3) if i%4 else np.zeros(3)
            den = np.linalg.norm(y)+np.linalg.norm(T,2)
            A = np.array([pauli(v)+u*I for v,u in zip(T.T,y)])/den
            B = rng.normal()*I+pauli(rng.normal(size=3))
            B /= np.linalg.norm(B,2)
            R = (1.2, 1.5, 2., 4.)[i%4]
        b,U = np.linalg.eigh(B)
        k = np.argmax(abs(b))
        M = float(abs(b[k]))
        # Infer the special direction from the measured off-diagonal
        # slope in the rest basis. No search over the final prices.
        f = np.array([np.vdot(U[:,1-k],z@U[:,k]) for z in A])
        n = np.linalg.svd(np.array([f.real, f.imag]),full_matrices=True)[2][-1]
        assert abs(f@n) < 2e-14 and R > M
        axes = min(min(minima(B,A,R,e)) for e in np.eye(3))
        lo,hi = minima(B,A,R,n)
        floor = min(M,R-M)
        observed = R-min(lo,hi)
        assert observed >= floor-1e-12
        if i == 0:
            assert axes > R and abs(abs(n@h)-1)<1e-12
            assert abs(floor-observed)<1.e-12
            print("Rank two example: axes margin %.9f, adaptive shortfall %.9f"%
                  (axes-R, observed))
        # Matched four-component control at exactly the selected direction.
        c = min(minima(M*B0,gamma,R,n))
        assert abs(c-np.hypot(M,R))<1e-12 and c>R
        rows.append([i,R,M,*n,axes-R,lo-R,hi-R,floor,observed,c-R])
    with open('components.csv','w',newline='') as file:
        w=csv.writer(file)
        w.writerow(['index','radius','rest_norm','nx','ny','nz','axes_margin',
                    'negative_margin','positive_margin','floor','observed','four_margin'])
        w.writerows(rows)
    print("PASS  385 two-component cases and 385 matched four-component controls.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
