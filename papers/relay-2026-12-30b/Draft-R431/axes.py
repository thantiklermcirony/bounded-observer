"""Construct directional probes and test the cofactor and budget reconstructions."""
from itertools import product
import numpy as np

rng = np.random.default_rng(431)
unit = np.eye(3)


def normed(x):
    return x/np.linalg.norm(x)


def gram(a):
    return a @ a.T


def cofactor(a):
    return np.cross(np.roll(a,-1,axis=0),np.roll(a,-2,axis=0),axis=1)


def common(mats):
    # Search the trace annihilator on Sym(3) for a singular pencil member.
    pairs = [(a,b) for a in range(3) for b in range(a,3)]
    basis = np.array([np.outer(unit[a],unit[b])+np.outer(unit[b],unit[a]) for a,b in pairs])
    system = np.array([[np.vdot(gram(j),b) for b in basis] for j in mats])
    _,sig,v = np.linalg.svd(system,full_matrices=True)
    null = np.einsum('ij,jkl->ikl',v[sum(sig>1e-10):],basis)
    if len(null) == 1:
        if abs(np.linalg.det(null[0]))>1e-8:
            return None
        q = null[0]
    else:
        assert len(null)>=2
        def pencil(t):
            return null[0]*np.cos(t)+null[1]*np.sin(t)
        lo,hi = 0.,np.pi
        start = np.linalg.det(pencil(lo))
        for _ in range(56):
            mid = (lo+hi)/2
            if np.linalg.det(pencil(mid))*start<=0:
                hi=mid
            else:
                lo=mid
        q = pencil(hi)
    vals,u = np.linalg.eigh(q)
    assert vals[0]<-1e-9 and abs(vals[1])<1e-8 and vals[-1]>1e-9
    left,right = np.sqrt(-vals[0])*u[:,0],np.sqrt(vals[2])*u[:,2]
    x,z = normed(left+right),normed(left-right)
    assert all(abs(z @ gram(j) @ x)<1e-8 for j in mats)
    return x,z


def test_identification(j,x,z=None):
    # Recover transverse rows from the cross products by a vector triple product.
    c = cofactor(j)
    m = j.T @ x
    a = np.linalg.norm(m)
    y = m/a
    p = j @ y-a*x
    assert abs(p @ x)<1e-9
    transverse = np.array([-np.cross(m,c.T@np.cross(x,w))/a**2 for w in unit])
    assert np.linalg.norm(transverse-j@(unit-np.outer(y,y)))<1e-8
    if z is not None:
        n = transverse.T@z
        assert np.linalg.norm(n-j.T@z)<1e-8
        # Solve for the missing parallel component in each of three rows.
        w = np.cross(n,y)
        coeff = np.array([w@(c.T@np.cross(z,v)-np.cross(n,r))/(w@w)
                          for r,v in zip(transverse,unit)])
        reconstructed=transverse+np.outer(coeff,y)
        assert np.linalg.norm(reconstructed-j)<1e-7
    else:
        # Stress the implication of both tested scalars on the residual column.
        u = rng.normal(size=3)
        u -= (x@u)*x
        if np.linalg.norm(p)>1e-8:
            u -= (normed(p)@u)*normed(p)
        mtest = j+np.outer(u,y)
        assert abs(x@mtest@y-a)<1e-7
        assert abs(p@mtest@y-p@p)<1e-7
        assert abs(np.vdot(mtest,mtest)-np.vdot(j,j)-u@u)<1e-7
        assert np.linalg.norm(cofactor(mtest).T@np.cross(x,unit).T -
                              c.T@np.cross(x,unit).T)<1e-7


def random_mat(rank):
    left = np.linalg.qr(rng.normal(size=(3,3)))[0]
    right = np.linalg.qr(rng.normal(size=(3,3)))[0]
    return left[:,:rank] @ np.diag(rng.uniform(0.4,2.0,rank)) @ right[:rank,:]


def physical():
    # One site with three outgoing links and an unobserved fifth qubit.
    from functools import reduce
    pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
    def w(spec):
        return reduce(np.kron,[np.einsum("a,aij->ij",spec[i],pauli)
                        if i in spec else np.eye(2) for i in range(5)])
    def slope(h,a,b):
        return (np.vdot(b,1j*(h@a-a@h))/32).real
    links = [random_mat(k) for k in (1,2,3)]
    # In addition to direct interactions, include a hidden five-body term and spectator field.
    h=sum(j[k,l]*w({0:unit[k],idx:unit[l]})
          for idx,j in enumerate(links,1) for k,l in product(range(3),repeat=2))
    h+=w({i:normed(rng.normal(size=3)) for i in range(5)})+w({4:unit[2]})
    x=normed(np.array([1.,2.,4.]))
    for i,j in enumerate(links,1):
        y=normed(j.T@x)
        p=normed(j@y-(x@j@y)*x)
        for v in (x,p):
            a=normed(np.cross(v,unit[0]))
            b=np.cross(v,a)
            assert abs(slope(h,w({0:a}),w({0:b,i:y}))+2*v@j@y)<1e-10
        # Compare the second derivative with all pair slices, including nontrivial hidden terms.
        # The added product gives only a rank-one slice, so its cofactor is zero.
        for k,l in product(range(3),repeat=2):
            u,v=w({0:unit[k]}),w({i:unit[l]})
            val = -np.vdot(h@u-u@h,h@v-v@h).real/32
            assert abs(val-8*cofactor(j)[k,l])<1e-10
    direct = sum(np.linalg.norm(j)**2 for j in links)
    observed = sum(np.linalg.norm(h@w({0:v})-w({0:v})@h)**2/32 for v in unit)/8
    assert abs(observed-direct-1)<1e-10


def main():
    for d in range(1,5):
        for _ in range(100):
            mats=[random_mat(3) for __ in range(d)]
            x,z=common(mats)
            for j in mats:
                test_identification(j,x,z)
    print("400 families with 1 to 4 neighbours. 1000 transverse and final row reconstructions passed.")
    shapes=[np.zeros((3,3)),np.diag([1.,-1.,0.])]
    for i,j in ((0,1),(0,2),(1,2)):
        shapes.append(np.outer(unit[i],unit[j])+np.outer(unit[j],unit[i]))
    assert common([np.linalg.cholesky(unit+b/4) for b in shapes]) is None
    print("Five positive definite constraints can exclude a common direction pair.")
    for d in range(1,11):
        for _ in range(30):
            mats = [random_mat(1+k%3) for k in range(d)]
            ts = [normed(np.array([1.,t,t*t])) for t in range(2*d+1)]
            x = max(ts,key=lambda v:min(np.linalg.norm(j.T@v) for j in mats))
            for j in mats:
                test_identification(j,x)
    print("300 families with 1 to 10 neighbours, 1650 column tests, ranks 1 to 3.")
    physical()
    print("Directional derivatives on five qubits matched. Extra higher term rejected by site budget.")
    print("Generated instances only. No assumption of exact directions on a physical device.")


if __name__=="__main__":
    main()
