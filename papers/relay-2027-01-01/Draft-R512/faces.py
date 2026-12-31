"""Independent real, complex, quaternionic and octonionic three-level checks."""
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions.")


def conj(a):
    z=-a.copy()
    z[0]=a[0]
    return z


def cd(x,y):
    if len(x)==1:return x*y
    a,b=np.split(x,2)
    c,d=np.split(y,2)
    return np.r_[cd(a,c)-cd(conj(d),b),cd(d,a)+cd(b,conj(c))]


def algebra(d):
    e=np.eye(d)
    t=np.array([[cd(x,y) for y in e] for x in e])
    def prod(X,Y):
        return np.einsum('ijk,rsi,stj->rtk',t,X,Y)
    def j(X,Y):return (prod(X,Y)+prod(Y,X))/2
    def point(a,b):
        # The real first slot and two other slots generate an associative chart.
        v=[e[0],a,b]
        P=np.array([[cd(x,conj(y)) for y in v] for x in v])
        return P/(1+a@a+b@b)
    def tr(X):return np.trace(X[:,:,0])
    return j,point,tr


rng=np.random.default_rng(615)
for d,label in [(1,'real'),(2,'complex'),(4,'quaternionic'),(8,'octonionic')]:
    j,point,tr=algebra(d)
    eye=np.zeros((3,3,d))
    eye[:,:,0]=np.eye(3)
    for turn in range(16):
        def unit():
            a=rng.normal(size=d)
            return a/np.linalg.norm(a)
        goal=point(unit(),unit())
        p=point(.1*unit(),.1*unit())
        q=point(.2*unit(),.04*unit())
        def line(P,R):
            gamma=tr(j(P,R))
            h=j(P-R,P-R)/(1-gamma)
            assert abs(tr(h)-2)<1e-10
            assert np.allclose(j(h,h),h) and np.allclose(j(h,P),P)
            assert np.allclose(j(h,R),R)
            X=P+R
            assert np.allclose([tr(X),tr(j(X,X)),tr(j(X,j(X,X)))],[2,2+2*gamma,2+6*gamma])
            return h
        rows=[]
        for P in [p,q]:
            h=line(P,goal)
            # A small movement inside this two-dimensional corner.
            D=lambda x:j(goal,j(P,x))-j(P,j(goal,x))
            term=P
            near=P.copy()
            for k in range(1,13):
                term=.04*D(term)/k
                near+=term
            assert np.linalg.norm(P-near)<.02 and np.linalg.norm(P-near)>1e-5
            assert np.linalg.norm(j(near,near)-near)<1e-11
            assert np.linalg.norm(line(P,near)-h)<1e-7
            rows.append(h)
        # Use exact model support (avoid magnifying roundoff from near-coincidence).
        if turn==0:
            # Deliberately reuse the same line twice. Its top state is not unique.
            flat=rows[0]/2
            assert np.linalg.norm(j(flat,flat)/tr(j(flat,flat))-flat)<1e-9
            assert abs(np.linalg.norm(flat-goal)-1/np.sqrt(2))<1e-9
        assert np.linalg.norm(rows[0]-rows[1])>1e-6
        X=sum(rows)
        assert np.linalg.norm(j(X,goal)-2*goal)<1e-10
        for k in range(29):
            X=j(X,X)
            X/=tr(X)
        assert np.linalg.norm(goal-X)<1e-7,(label,turn,np.linalg.norm(goal-X),np.linalg.norm(rows[0]-rows[1]))
        assert np.linalg.norm(j(p,j(j(p,p),goal))-j(j(p,p),j(p,goal)))<1e-8
    print(label,'16 support, corner and top projection checks passed')
print('Coincident-line control stays at distance 1/sqrt(2), as required.')
# In two levels an octant is closed under domination of the square.
# With p=(1,r)/2 use X^2=((1+|r|^2),2r)/4 in Pauli coordinates.
# Both 2X+X^2 and 2X-X^2 are positive with nonnegative Bloch components.
for k in range(250):
    v=rng.random(3)
    v*=rng.random()/np.linalg.norm(v)
    for s in [-1,1]:
        assert 4+s*(1+v@v)>=np.linalg.norm((4+2*s)*v)-1e-12
        assert min((4+2*s)*v)>=0
print('250 octant checks. A negative axis is absent.')
