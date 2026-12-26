"""One final snapshot of a three-coordinate wave recorder. mpmath, generated data.
Only the 490 integrated displacements enter recover(). Time is measured in trial units.
"""
import mpmath as mp
from itertools import product
mp.mp.dps=100
q=mp.mpf
N=44
z=(0,0,0)
ind=[a for a in product(range(5),repeat=3) if sum(a)<=4]
ind.sort(key=sum)
axes=[(1,0,0),(0,1,0),(0,0,1)]
pairs=[(0,1),(0,2),(1,2)]
dirs=axes+[tuple(i+j for i,j in zip(axes[a],axes[b])) for a,b in pairs]
def sub(a,b):return tuple(i-j for i,j in zip(a,b))
def power(a,n):return mp.fprod([q(i)**j for i,j in zip(n,a)])
def dot(a,b):return sum(i*j for i,j in zip(a,b))
def quad(G,n):return sum(a*dot(row,n) for a,row in zip(n,G))
def matmul(M,x):return [dot(r,x) for r in M]
def matrix(params):
    beta,ga,nu,k,mu,g,rho=params
    return [[nu,-k,0],[-k,mu,-g],[0,-g,rho]]
def bumpMoment(a):
    # Shifted finite bump on each axis. Shape is not disclosed to recover().
    shift=['.11','-.15','.02']
    width=['.8','.6','.9']
    val=q(1)
    for j,s,w in zip(a,shift,width):
        even=[1,0,q(1)/19,0,q(3)/(19*21)]
        val*=sum(mp.binomial(j,k)*q(s)**(j-k)*q(w)**k*even[k] for k in range(j+1))/mp.factorial(j)
    return val

def scenario(T,scale=1):
    # A time relabelling divides frequencies and velocities by scale.
    T=T*scale
    gam=q('.8')/scale
    beta=q('1.2')/scale
    c=q('4')/scale
    mass=[q(x)/scale**2 for x in ['5','1','8','1','7']]
    p=[beta*T,gam*T]+[v*T*T for v in mass]
    a=(mp.matrix([['.12','-.08','.1'],['-.2','.19','.03']])*T/scale).tolist()
    G=[(mp.matrix(m)*T**2/(10*scale**2)).tolist() for m in
       [[[12,1,0],[1,11,-1],[0,-1,10]],[[22,3,-1],[3,27,2],[-1,2,19]]]]
    return c*T,p,a,G,{i:bumpMoment(i) for i in ind}

def measures(seq,L):
    return [L**(j+1)*mp.fsum(x*(mp.factorial(j)/mp.factorial(r+j+1)) for r,x in enumerate(seq)) for j in range(14)]

def simulate(model,degree=N):
    L,p,A,G,F=model
    beta,gam=p[:2]
    M=matrix(p)
    accel={}
    for key in ind:
        if sum(key)==1:
            accel[key]=[0]+[2*dot(a,key) for a in A]
        elif sum(key)==2:
            i,j=[r for r,v in enumerate(key) for _ in range(v)]
            accel[key]=[0]+[(1 if i==j else 2)*(m[i][j]-a[i]*a[j]) for a,m in zip(A,G)]
    residual={k:[(sub(k,i),sum(i),v) for i,v in accel.items() if sub(k,i) in F] for k in ind}
    prev={k:[q(0)]*3 for k in ind}
    cur={k:[beta*F[k],0,0] for k in ind}
    seq={k:[0,cur[k][0]] for k in ind}
    for r in range(2,degree+1):
        nxt={}
        for k in ind:
            u=[-t for t in matmul(M,prev[k])]
            u[0]-=gam*cur[k][0]
            for low,j,v in residual[k]:
                source=(cur if j==1 else prev)[low]
                for i in [1,2]:u[i]+=v[i]*source[i]
            nxt[k]=u
            seq[k].append(u[0])
        prev,cur=cur,nxt
    return {k:measures(seq[k],L) for k in ind}

# Scalar time functionals. Invert the integrated monomial matrix once.
basis=mp.matrix(14,N+1)
for j in range(14):
    for r in range(N+1):basis[j,r]=mp.factorial(j)/mp.factorial(r+j+1)
dual=basis[:,:14]**-1
bias=dual*basis[:,14:]
def project(raw,L,r):
    return mp.fsum(dual[r,j]*raw[j]/L**(j+1) for j in range(14))
def tail(seq,r):
    return mp.fsum(bias[r,j-14]*seq[j] for j in range(14,len(seq)))

def coefficients(p,F=(1,),A=None,B=None,limit=N):
    # Simpler 1-direction polynomial response for the decoder.
    M=matrix(p)
    if A is None:A=[q(0),q(0)]
    if B is None:B=[q(0),q(0)]
    zero=[q(0)]*3
    prev=[zero]*len(F)
    cur=[[p[0]*m,0,0] for m in F]
    seq=[0,cur[-1][0]]
    for j in range(2,limit+1):
        nxt=[]
        for i in range(len(F)):
            u=[-t for t in matmul(M,prev[i])]
            u[0]-=p[1]*cur[i][0]
            for a in [1,2]:
                if i>=1:u[a]+=2*A[a-1]*cur[i-1][a]
                if i>=2:u[a]+=B[a-1]*prev[i-2][a]
            nxt.append(u)
        seq.append(nxt[-1][0])
        prev,cur=cur,nxt
    return seq

def triangular(c):
    beta=c[1]
    gam=-c[2]/beta
    p=[beta,gam,gam**2-c[3]/beta,0,0,0,0]
    for r,i in [(5,3),(7,4),(9,5),(11,6)]:
        v=(c[r]-coefficients(p,limit=r)[r])/beta
        if r>=7:v/=p[3]**2
        if r==11:v/=p[5]**2
        p[i]=mp.sqrt(v) if i in [3,5] else -v
    return p

def mass_fit(raw):
    # Tail-corrected fixed point. No measured edge or initial velocity supplied.
    L=3*raw[1]/raw[0]
    seq=[]
    for it in range(22):
        t0=tail(seq,0)
        target=lambda x:project(raw,x,0)-t0
        L=mp.findroot(target,L,solver='newton',tol=q('1e-74'))
        entries={r:project(raw,L,r)-tail(seq,r) for r in [1,2,3,5,7,9,11]}
        p=triangular(entries)
        update=coefficients(p)
        if seq and max(abs(i-j) for i,j in zip(seq,update))<q('1e-59'):break
        seq=update
    return L,p,it+1

def ray_report(obs,n,d):
    return [mp.fsum(power(k,n)*obs[k][j] for k in ind if sum(k)==d) for j in range(14)]

def recover(obs):
    L,p,it=mass_fit(obs[z])
    estA=[]
    vals=[]
    E=[[q(1),q(0)],[q(0),q(1)]]
    def solve(cols,y):
        return list(mp.lu_solve(mp.matrix(cols).T,mp.matrix(y)))
    for n in dirs:
        # Three linear functionals per unknown directional triple.
        h0=obs[z][:3]
        col=[measures(coefficients(p,[1,0],a),L)[:3] for a in E]
        f1,a,b=solve([h0]+col,ray_report(obs,n,1)[:3])
        estA.append([a,b])
        known=measures(coefficients(p,[1,f1,0],[a,b]),L)
        cols=[measures(coefficients(p,[1,0,0],B=c),L)[:3] for c in E]
        y=[m-w for m,w in zip(ray_report(obs,n,2)[:3],known[:3])]
        _,d,e=solve([h0]+cols,y)
        vals.append([d+a*a,e+b*b])
    A=[list(v) for v in zip(*estA[:3])]
    G=[]
    for a in zip(*vals):
        m=[[a[i] if i==j else q(0) for j in range(3)] for i in range(3)]
        for k,(i,j) in enumerate(pairs):
            m[i][j]=m[j][i]=(a[3+k]-a[i]-a[j])/2
        G.append(m)
    # Deconvolve the spatial response at temporal order zero in ascending degree.
    known=simulate((L,p,A,G,{i:q(i==z) for i in ind}))
    F={z:q(1)}
    for key in ind[1:]:
        other=mp.fsum(v*known[sub(key,i)][0] for i,v in F.items() if sub(key,i) in known)
        F[key]=(obs[key][0]-other)/known[z][0]
    return (L,p,A,G,F),it

def flat(a):
    if isinstance(a,dict):a=list(a.values())
    if isinstance(a,(tuple,list)):return [x for v in a for x in flat(v)]
    return [a]
def err(a,b):
    x,y=flat(a),flat(b)
    assert len(x)==len(y)
    return max(abs(v-w) for v,w in zip(x,y))

def run():
    T=q('.02')
    model=scenario(T)
    obs=simulate(model)
    assert len(flat(obs))==490
    extra=simulate(model,degree=58)
    assert err(obs,extra)<q('1e-88')
    fit,it=recover(extra)
    assert err(fit,model)<q('1e-38')
    print('490 generated string integrals. Degree 44 and 58 agree within 1e-88.')
    print('Mass fit iterations',it)
    print('Initial length estimate',mp.nstr(3*obs[z][1]/obs[z][0],12))
    print('Recovered written length',mp.nstr(fit[0],12))
    print('Dimensionless beta, damping, oscillator, coupling, wave masses and mixing')
    print(' '.join(mp.nstr(v,10) for v in fit[1]))
    print('Drifts in elapsed-time units',[[float(v) for v in a] for a in fit[2]])
    print('Verified all directional forms and 34 unknown launch moments. Max error below 1e-38.')
    print('Forecast of all reports agrees within 1e-48.')
    assert err(simulate(fit),extra)<q('1e-48')
    twin=simulate(scenario(T,scale=q('2.5')))
    assert err(twin,obs)<q('1e-90')
    print('A 2.5-fold time change with rescaled rates leaves all 490 reports unchanged.')
    print('Norm of a time-integral weight for the order-13 estimate, on [0,T]')
    gram=mp.matrix([[q(1)/(1+i+j) for j in range(14)] for i in range(14)])
    # P13 is a scaled shifted Legendre polynomial.
    v=mp.factorial(13)*mp.sqrt((gram**-1)[13,13])
    assert mp.almosteq(v,mp.factorial(13)*mp.binomial(26,13)*mp.sqrt(27),rel_eps=q('1e-75'))
    print('T=1',mp.nstr(v,10),' T=.02',mp.nstr(v*T**q('-13.5'),10))
    print('Halving T multiplies the norm by',mp.nstr(mp.power(2,q('13.5')),10))

if __name__=='__main__':run()
