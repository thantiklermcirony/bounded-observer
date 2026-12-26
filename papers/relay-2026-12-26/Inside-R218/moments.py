"""Finite-aperture polynomial observations. Synthetic trials, no physical data.
Requires mpmath. The forward map uses the ODE for spatial moments.
"""
import mpmath as mp
from itertools import combinations
mp.mp.dps=70
q=mp.mpf
T=q('0.25')
cuts=[T*i/4 for i in range(5)]
axes=[(1,0,0),(0,1,0),(0,0,1)]
pairs=list(combinations(range(3),2))
directions=axes+[tuple(a+b for a,b in zip(axes[i],axes[j])) for i,j in pairs]

def apply(M,x):
    return [sum(m*z for m,z in zip(row,x)) for row in M]

def dot(x,y): return sum(a*b for a,b in zip(x,y))

def forward(M,A,B,top=4,degree=44):
    """Integrate the time series for (D^2+M)Y=source+2s A Y'+s^2 B Y.
    A,B are diagonals after projection to one spatial direction.
    Series indices are monomials without factorials.
    """
    n=len(A)
    zero=[q(0)]*n
    fst=[q(1)]+zero[1:]
    prev=[zero]*(top+1)
    cur=[zero]*(top+1)
    terms=[[] for j in cur]
    for k in range(degree-1):
        nxt=[]
        for j in range(top+1):
            force=fst if k==0 and j==0 else zero
            mass=apply(M,prev[j])
            deriv=cur[j-1] if j else zero
            lower=prev[j-2] if j>=2 else zero
            val=[(force[i]-mass[i]+2*(k+1)*A[i]*deriv[i]+B[i]*lower[i])/((k+2)*(k+1)) for i in range(n)]
            nxt.append(val)
            terms[j].append(val[0]/(k+3))
        prev,cur=cur,nxt
    def integrate(row):
        a=[t**3*mp.polyval(row[::-1],t) for t in cuts]
        return [r-l for l,r in zip(a,a[1:])]
    return [integrate(row) for row in terms]

def observe(M,drifts,shapes,degree=44):
    bydir=[]
    for v in directions:
        A=[dot(a,v) for a in drifts]
        B=[dot(v,apply(G,v))-a*a for G,a in zip(shapes,A)]
        bydir.append(forward(M,A,B,degree=degree))
    # Published order, 3 + 6 + 12, followed by 1 + 3 + 6.
    return (bydir[0][0][:3]+sum([u[1][:2] for u in bydir[:3]],[])
            +sum([u[2][:2] for u in bydir],[])+[bydir[0][0][3]]
            +[u[2][2] for u in bydir[:3]]+[u[4][0] for u in bydir])

def response(lam,i):
    a,b=cuts[i:i+2]
    w=mp.sqrt(lam)
    return (b-a-(mp.sin(b*w)-mp.sin(a*w))/w)/lam

def solve2(A,B,c):
    det=A[0]*B[1]-A[1]*B[0]
    assert det>0
    return [(c[0]*B[1]-c[1]*B[0])/det,(c[1]*A[0]-c[0]*A[1])/det]

def recover(obs):
    assert len(obs)==21
    # Precondition by the first three nonconstant Taylor coefficients in lambda.
    pre=mp.matrix([[(-1)**j*(cuts[i+1]**(2*j+3)-cuts[i]**(2*j+3))/mp.factorial(2*j+3)
                   for j in (1,2,3)] for i in range(3)])**-1
    def residual(x,y,w):
        return pre*mp.matrix([w*response(x,i)+(1-w)*response(y,i)-obs[i] for i in range(3)])
    # Initial guess appropriate for this example. No convergence claim for arbitrary seeds.
    x,y,w=mp.findroot(residual,(1,3,q('.5')),tol=q('1e-56'),maxsteps=50)
    assert 0<x<y<=4 and 0<w<1
    mu=w*x+(1-w)*y
    g=mp.sqrt(w*(1-w))*(y-x)
    M=[[mu,-g],[-g,x+y-mu]]
    zero=[q(0),q(0)]
    hits=[[q(1),q(0)],[q(0),q(1)]]
    driftcols=[forward(M,a,zero,1)[1] for a in hits]
    shapecols=[forward(M,zero,b,2)[2] for b in hits]
    drifts=[list(v) for v in zip(*(solve2(*driftcols,obs[i:i+2]) for i in (3,5,7)))]
    values=[]
    for j,n in enumerate(directions):
        a=[dot(n,d) for d in drifts]
        shift=forward(M,a,zero,2)[2]
        b=solve2(*shapecols,[obs[9+2*j+i]-shift[i] for i in range(2)])
        values.append([bb+aa**2 for aa,bb in zip(a,b)])
    shapes=[]
    for u in zip(*values):
        G=[[u[i] if i==j else q(0) for j in range(3)] for i in range(3)]
        for k,(i,j) in enumerate(pairs):
            G[i][j]=G[j][i]=(u[3+k]-u[i]-u[j])/2
        shapes.append(G)
    return M,drifts,shapes

def flat(x):
    if isinstance(x,(tuple,list)):
        return sum((flat(v) for v in x),[])
    return [x]

def gap(x,y):
    a,b=flat(x),flat(y)
    assert len(a)==len(b)
    return max(abs(i-j) for i,j in zip(a,b))

def extend(model,kind):
    M,A,G=model
    # Hidden directions w and w_perp carry weights 9/25 and 16/25.
    R=mp.matrix([[1,0,0],[0,q('.6'),q('-.8')],[0,q('.8'),q('.6')]])
    full=R*mp.matrix([[*M[0],0],[*M[1],0],[0,0,q('2.6')]])*R.T
    v=full.tolist()
    d=[A[0][:],A[1][:],A[1][:]]
    shapes=[mp.matrix(g).tolist() for g in [G[0],G[1],G[1]]]
    if kind=='mass':
        v[1][1]+=q('.2')
    if kind=='drift':
        d[1][0]+=q('.16')
        d[2][0]-=q('.09')
    if kind=='shape':
        # Off-diagonal split. Even the three axial fourth moments miss this.
        for i,t in [(1,q('.16')),(2,q('-.09'))]:
            shapes[i][0][1]+=t
            shapes[i][1][0]+=t
    return v,d,shapes

def physical(model):
    M,A,G=model
    eig=mp.eigsy(mp.matrix(M),eigvals_only=True)
    assert min(eig)>0 and max(eig)<4
    for H in G:assert min(mp.eigsy(mp.matrix(H),eigvals_only=True))>0

def main():
    M=mp.matrix([['2','-.8'],['-.8','2.3']]).tolist()
    A=mp.matrix([['.1','.07','-.02'],['-.15','.1','.09']]).tolist()
    G=[mp.matrix([[10,1,0],[1,12,1],[0,1,9]])/10,
       mp.matrix([[25,2,1],[2,18,-1],[1,-1,22]])/10]
    model=M,A,[g.tolist() for g in G]
    physical(model)
    obs=observe(*model)
    assert gap(obs,observe(*model,degree=58))<q('1e-57')
    decoded=recover(obs[:21])
    error=gap(model,decoded)
    assert error<q('1e-37'),error
    print('21 reports recovered all parameters to absolute error below 1e-37.')
    print('Additional 10 agreed with the recovered law within 1e-37.')
    assert gap(obs[21:],observe(*decoded)[21:])<q('1e-37')
    for name in ('invisible','mass','drift','shape'):
        system=extend(model,name)
        physical(system)
        y=observe(*system)
        assert gap(y,observe(*system,degree=58))<q('1e-57')
        v=[abs(a-b) for a,b in zip(y,obs)]
        print('%-10s max gaps in U0, U1, U2, U4'%name,
              *[mp.nstr(s,6) if s>q('1e-55') else '<1e-55' for s in
                (max(v[:3]+[v[21]]),max(v[3:9]),max(v[9:21]+v[22:25]),max(v[25:]))])
        if name=='invisible': assert max(v)<q('1e-55')
        if name=='mass': assert max(v[:3])>q('1e-25')
        if name=='drift':
            assert max(v[:9])<q('1e-55')
            assert max(v[9:21])>q('1e-25')
        if name=='shape':
            assert max(v[:28]+v[29:])<q('1e-55')
            assert y[28]-obs[28]>q('1e-32')
            print('Only report 29 differs, fourth moment in direction e1+e2.')
            print('Signed excess',mp.nstr(y[28]-obs[28],10))
    print('Checked degrees 44 and 58. Generated responses, 70-digit arithmetic.')

if __name__=='__main__':main()
