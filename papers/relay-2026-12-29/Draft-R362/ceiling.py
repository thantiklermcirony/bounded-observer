"""R362. Protected question paths. Model checks only, no experimental input."""
from itertools import product
from math import acos, pi, sqrt
import numpy as np

g = 1 / sqrt(2)
I = np.eye(2)
X = I[::-1]
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
F = (X + Z) * g
S = np.kron(X, I) + np.kron(I, X)
S4 = np.kron(S, np.eye(4))
axes = ((X, -Y), ((X + Y) * g, (X - Y) * g))
plus, minus = F
phi = np.eye(4)
bell = [(phi[0] + sg * phi[3]) * g for sg in (1, -1)]
u = np.kron(np.kron(plus, plus), bell[0])
v = -1j * np.kron(np.kron(minus, minus), bell[1])


def close(x, y):
    assert np.max(abs(np.asarray(x) - np.asarray(y))) < 1.e-10


def witness(left, right):
    n = len(left[0]) * len(right[0])
    w = np.zeros((4*n, 4*n), dtype=complex)
    for x, y in product(range(2), repeat=2):
        k = n*(2*x+y)
        w[k:k+n, k:k+n] = (-1)**(x*y)*np.kron(left[x], right[y])
    return w


def angular(k):
    val = sqrt(1 + 2*g*k + k*k)
    d = 1 - (g+k)/val
    return val, d, (1+g*k)/val


def exact_axes():
    # Integer Gaussian phases modulo four. Count active parity sectors.
    powers = (1, 1j, -1, -1j)
    for a,b in product(range(4),repeat=2):
        possible = common = 0
        for sg in (1,-1):
            u,v,w,t = (powers[q%4] for q in (0,sg*b,a,2+a+sg*b))
            assert u*t == -v*w
            l,m,r,s = u+v,u+w,t+v,t+w
            assert sum(z.real**2+z.imag**2 for z in (l,m,r,s)) == 8
            assert (l*s == m*r) == (u == t or v == w)
            possible += l*s == m*r
            common += l == m == r == s
        if possible == 2:
            assert a%2 == b%2 == 0
        if common:
            assert common == 1 and a%2 == b%2 == 1
    print("Exact four-phase identities and parity alternatives checked.")


def path():
    w = witness(*axes)
    basis = np.array([u,v]).T
    for k in [0,1/3,1,2,40/9,10,100]:
        val,d,q = angular(k)
        h = w + k*S4/2
        z = np.sqrt(1-d/2)*u + np.sqrt(d/2)*v
        close(basis.conj().T@h@basis, [[k+g,g],[g,-k-g]])
        close(h@z,val*z)
        close(np.linalg.eigvalsh(h)[-1],val)
        close(np.vdot(z,w@z),q)
        close(1 - np.vdot(z,S4@z)/2,d)
        if k > 0:
            assert np.linalg.eigvalsh(h)[-2] < val - 1.e-6
        # Transpose from (qL,qR,aL,aR) into the laboratory split.
        state = z.reshape(2,2,2,2).transpose(0,2,1,3).reshape(4,4)
        close(np.linalg.svd(state,compute_uv=False)**2,[(2-d)/4]*2+[d/4]*2)
        for x,y in product(range(2),repeat=2):
            carrier = z.reshape(2,2,4)[x,y]
            close(np.vdot(carrier,carrier),.25)
            for a,b in product(range(2),repeat=2):
                proj = np.kron(I+(-1)**a*axes[0][x], I+(-1)**b*axes[1][y])/4
                close(np.vdot(carrier,proj@carrier),(1+(-1)**(x*y+a+b)*q)/16)
        for side,sign in product(range(2),repeat=2):
            # The initial swap brings the prepared registers into blank sides.
            # After the Hadamard an error returns 1 for unread or 0 for signed.
            movement = F @ (Z if sign else I)
            op = np.kron(movement,I) if side==0 else np.kron(I,movement)
            after = (np.kron(op,np.eye(4)) @ z).reshape(2,2,4)
            err = np.take(after,1-sign,axis=side)
            close(np.vdot(err,err),d/2)
        if k == 40/9:
            cost = 9/128*(1-q)+5/16*d
            close(cost,9/128*(1+k-val))
            print(f"Trial defect {d:.10f}, win {(1+q)/2:.10f}, mean {cost:.10f}.")
            print(f"Minimum exact preparation angle {acos(sqrt((2-d)/4)):.10f}.")
    print("Seven weights, 112 play cells, 28 local audit operations checked.")


def endpoints():
    close(np.linalg.svd(u.reshape(2,2,2,2).transpose(0,2,1,3).reshape(4,4),
                        compute_uv=False)**2,[.5,.5,0,0])
    score = np.diag([1,1,1,-1])
    z = np.array([g,.5,.5,0])
    close(score@z,z)
    close(z@S@z/2,g)
    close(acos(np.linalg.svd(z.reshape(2,2),compute_uv=False)[0]),pi/12)
    # Every deterministic choice has one or three accepted cells.
    for a,b,c,d in product([1,-1],repeat=4):
        valid = np.array([a*c,a*d,b*c,-b*d]) == 1
        assert sum(valid) in (1,3)
        largest = np.linalg.eigvalsh(S[np.ix_(valid,valid)])[-1]
        close(largest,sqrt(2) if sum(valid)==3 else 0)
    print("Endpoint angle pi/12 and all 16 deterministic answer pairs checked.")


def random_signs():
    rng = np.random.default_rng(362)
    def sign(n):
        a = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        v = np.linalg.qr(a)[0]
        return (v*rng.choice([-1,1],n))@v.conj().T
    for i in range(120):
        n,m = i%4+1, (i//4)%5+1
        w = witness([sign(n),sign(n)],[sign(m),sign(m)])
        s = np.kron(S,np.eye(n*m))
        t = (w@s+s@w)/2
        k = 5*rng.random()
        val = angular(k)[0]
        close(w@w,np.eye(4*n*m))
        assert np.max(abs(np.linalg.eigvalsh(t))) <= sqrt(2)+1.e-10
        assert np.max(abs(np.linalg.eigvalsh(w+k*s/2))) <= val+1.e-10
    print("120 independent matrix tests with carrier dimensions one through five.")


def perfect(k):
    return .5+k if k<=1/6 else 2*sqrt(k*(1-2*k))


def overlap_bound(lam):
    p = max(.5,min(1,lam))
    return perfect(min(.25,sqrt(p*(1-p))))


def floor_defect(theta,prob):
    if prob<=0:
        return 0.
    eps = acos(sqrt(min(1.,prob)))
    a = min(pi/2,theta+eps)
    projected = 1-overlap_bound(np.cos(a)**2)
    return 2*np.sin(max(0,np.arcsin(sqrt(projected/2))-eps))**2


def edge():
    for k in np.linspace(0,.25,301):
        t=min(.5+k,1-2*k)
        plus,minus=sqrt(1-t+2*k),sqrt(max(0,1-t-2*k))
        state=np.array([[sqrt(t),(plus+minus)/2],[(plus-minus)/2,0.]])
        sig=np.linalg.svd(state,compute_uv=False)
        close(sig@sig,1)
        close(sig[0]*sig[1],k)
        v=state.flatten()
        close(v@S@v/2,perfect(k))
        hi=perfect(k)
        inv=hi-.5 if hi<=2/3 else (1-sqrt(max(0,1-2*hi**2)))/4
        assert abs(inv-k)<2.e-8
        angle=np.arcsin(2*k)/2
        assert abs(floor_defect(angle,1)-(1-hi))<1.e-8
    secants=np.diff([overlap_bound(lam) for lam in np.linspace(0,1,10001)])
    assert max(np.diff(secants))<1.e-12 and max(secants)<1.e-12
    print("301 perfect-play states, inverses and 10,000 concavity secants checked.")


def mixtures():
    rng=np.random.default_rng(36201)
    def change():
        return np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
    for i in range(120):
        # Arbitrary coherent mixtures of 2 by 3 pairs of two-level blocks.
        a=[[change(),change()] for _ in range(2)]
        b=[[change(),change()] for _ in range(3)]
        state=np.zeros((8,12),complex)
        weighted=score=square=0.
        for l,r in product(range(2),range(3)):
            part=np.zeros((4,4),complex)
            mass=np.empty((2,2))
            for x,y in product(range(2),repeat=2):
                amps=rng.normal(size=2)+1j*rng.normal(size=2)
                cell=np.diag(amps)@(X if x*y else I)
                part[2*x:2*x+2,2*y:2*y+2]=a[l][x]@cell@b[r][y].T
                mass[x,y]=sum(abs(amps)**2)
            weight=mass.sum()
            p=mass/weight
            lam=np.linalg.svd(part,compute_uv=False)[0]**2/weight
            p0,p1,p2,p3=p.reshape(-1)
            cost=(np.vdot(part,np.kron(X,I)@part+part@np.kron(X,I)).real/2)
            assert cost/weight<=sqrt(p0*p1+p2*p3)+sqrt(p0*p2+p1*p3)+1.e-10
            if lam>=.5:
                assert lam*(1-lam)+1.e-10>=p0*p3+p1*p2
            assert cost<=weight*overlap_bound(lam)+1.e-10
            state[4*l:4*l+4,4*r:4*r+4]=part
            weighted+=weight*lam
            square+=weight
            score+=cost
        full=np.linalg.svd(state,compute_uv=False)[0]**2
        assert full<=weighted+1.e-10
        assert score/square<=overlap_bound(weighted/square)+1.e-10
        assert score/square<=overlap_bound(full/square)+1.e-10
    print("720 perfect-play blocks and 120 coherent combinations checked.")


def near():
    rng=np.random.default_rng(36202)
    counts=0
    for _ in range(100):
        # Constant local answers, a small amplitude on the forbidden cell.
        # Actual pure branches have different success probabilities.
        weights=rng.dirichlet(np.ones(7))
        total=defect=angle=0.
        for wt in weights:
            state=rng.random((2,2))
            state[1,1]*=.015
            state/=np.linalg.norm(state)
            v=state.flatten()
            angle=max(angle,acos(min(1,np.linalg.svd(state,compute_uv=False)[0])))
            total+=wt*(1-v[3]**2)
            defect+=wt*(1-v@S@v/2)
        lower=floor_defect(angle,total)
        assert defect>=lower-1.e-10
        counts+=int(lower>0)
    assert counts==100
    print("100 nonzero finite-error bounds with unequal classical branch weights.")


def shrink(c,coords,fixed,rows,keep):
    # Arrange the retained side as the first index and condition on the
    # opposite product factor. Transposition swaps the laboratory roles.
    n,m=c.shape[0]//4,c.shape[1]//4
    blocks=c.reshape(n,4,m,4)
    weights=(abs(blocks)**2).sum((1,3))
    p=weights.sum(1)
    values=(coords*weights[:,:,None]).sum(1)/p[:,None]
    constraints=np.vstack([np.ones(n),values.T])[:keep]
    objective=(abs(c@fixed.conj())**2).reshape(n,4).sum(1)/p
    target=constraints@p
    w=p.copy()
    while np.count_nonzero(w)>keep:
        active=np.where(w>0)[0]
        direction=np.linalg.svd(constraints[:,active],full_matrices=True)[2][-1]
        if objective[active]@direction<0:
            direction=-direction
        ids=np.where(direction<0)[0]
        stop=ids[np.argmin(w[active[ids]]/(-direction[ids]))]
        w[active]+=direction*(w[active[stop]]/(-direction[stop]))
        w[active[stop]]=0
        assert min(w)>-1.e-12
        w=np.maximum(w,0)
    close(constraints@w,target)
    assert objective@w>=objective@p-1.e-10
    mask=w>0
    c=(blocks[mask]*np.sqrt(w[mask]/p[mask])[:,None,None,None]).reshape(-1,4*m)
    return c,coords[mask],rows[mask]


def finite():
    rng=np.random.default_rng(36203)
    def axes():
        return [np.cos(a)*X+np.sin(a)*Y for a in rng.uniform(0,2*pi,2)]
    def read(c,coords):
        n,m=coords.shape[:2]
        weights=(abs(c.reshape(n,4,m,4))**2).sum((1,3))
        return (coords*weights[:,:,None]).sum((0,1))
    for i in range(30):
        n,m=5,6
        left,right=[axes() for _ in range(n)],[axes() for _ in range(m)]
        c=rng.normal(size=(4*n,4*m))+1j*rng.normal(size=(4*n,4*m))
        c/=np.linalg.norm(c)
        coords=np.zeros((n,m,2))
        for l,r in product(range(n),range(m)):
            part=c[4*l:4*l+4,4*r:4*r+4]
            v=part.reshape(2,2,2,2).transpose(0,2,1,3).flatten()
            v/=np.linalg.norm(v)
            coords[l,r]=[1-np.vdot(v,S4@v).real/2,np.vdot(v,witness(left[l],right[r])@v).real]
        _,sig,vh=np.linalg.svd(c,full_matrices=False)
        for keep in (3,2):
            # For the support criterion preserve one random linear functional.
            test=coords if keep==3 else coords@rng.normal(size=(2,1))
            a,coa,rows=shrink(c,test,vh[0],np.arange(n),keep)
            factor=a@vh[0].conj()
            b,cob,cols=shrink(a.T,coa.transpose(1,0,2),factor/np.linalg.norm(factor),
                              np.arange(m),keep)
            assert len(rows)<=keep and len(cols)<=keep
            assert np.linalg.svd(b,compute_uv=False)[0]>=sig[0]-1.e-10
            close(read(c,test),read(b,cob))
            close(np.linalg.norm(b),1.)
    print("30 three-block coordinate reductions and 30 two-block support reductions checked.")


if __name__ == '__main__':
    exact_axes()
    path()
    endpoints()
    random_signs()
    edge()
    mixtures()
    near()
    finite()
