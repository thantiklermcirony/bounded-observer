"""Synthesize the two fixed controls on five parts. Only rotations on
one or two parts and diagonal signs on two parts are executed at the lowest level.
The optional --emit DIR writes replayable schedules outside the study folder."""
import sys,json,collections,itertools as it
from pathlib import Path
from reader import np,check,states,I,S,J,charge,generator,addresses,start,basis,a

labels=[(*w,b,t) for w,b,t in states]
ix={x:i for i,x in enumerate(labels)}
orders=range(len(labels))
def differences(i,j):return tuple(k for k in range(5) if labels[i][k]!=labels[j][k])
# A single unit transfers between charged parts or the neutral bit flips.
def adjacent(i,j):
    if charge[i]!=charge[j]:return False
    d=differences(i,j)
    return d==(4,) or (len(d)==2 and 4 not in d and abs(labels[i][d[0]]-labels[j][d[0]])==1)
graph=[[j for j in orders if adjacent(i,j)] for i in orders]
def path(i,j):
    todo=collections.deque([i]); paths={i:[i]}
    while todo:
        x=todo.popleft()
        if x==j:return paths[x]
        for y in graph[x]:
            if y not in paths:
                todo.append(y);paths[y]=paths[x]+[y]
    raise ValueError((i,j))
def routed(i,j,k):
    # k is an integer count of pi/4 turns.
    p=path(i,j)
    pre=[(u,v,2) for u,v in zip(p[:-2],p[1:-1])]
    return pre+[(p[-2],p[-1],k)]+[(u,v,-t) for u,v,t in reversed(pre)]
def rotate(M,i,j,t):
    c,s=np.cos(t),np.sin(t)
    x=M[i].copy();y=M[j].copy()
    M[i]=c*x-s*y;M[j]=s*x+c*y
def synthesize(A):
    # The input columns are either empty or orthonormal balanced pairs.
    # A left pi/4 turn on an occupied row pair puts it on a single row.
    V=A.copy(); reduce=[]
    cols=np.where(np.linalg.norm(A,axis=0)>.5)[0]
    for j in cols:
        rows=np.flatnonzero(abs(V[:,j])>.01)
        if len(rows)==1:continue
        i,k=rows
        t=-1 if V[i,j]*V[k,j]>0 else 1
        rotate(V,i,k,t*np.pi/4)
        reduce.extend(routed(i,k,t))
    W=I.copy(); prepare=[]; fixed=set()
    for j in cols:
        i=np.argmax(abs(V[:,j]))
        k=np.argmax(abs(W[:,j]))
        assert k not in fixed and i not in fixed
        sg=int(round(V[i,j]*W[k,j]))
        if i!=k:
            prepare.extend(routed(k,i,2*sg))
            rotate(W,k,i,sg*np.pi/2)
        elif sg<0:
            r=next(t for t in orders if charge[t]==charge[i] and t not in fixed and t!=i)
            prepare.extend(routed(k,r,4))
            rotate(W,k,r,np.pi)
        fixed.add(i)
    check(W[:,cols],V[:,cols])
    return prepare+[(i,j,-k) for i,j,k in reversed(reduce)]

def compile_edge(i,j,t):
    assert adjacent(i,j)
    a=labels[i];b=labels[j]
    d=differences(i,j)
    rest=[k for k in range(5) if k not in d]
    # All rotation angles exported in units of pi/64.
    def echo(k,u):
        if k==0:
            assert u==int(u)
            return [('R',d,tuple(a[x] for x in d),tuple(b[x] for x in d),int(u))]
        sub=echo(k-1,u/2)
        v=rest[k-1]
        flip=('Z',d[0],a[d[0]],v,a[v])
        return sub+[flip]+sub+[flip]
    return echo(len(rest),16*t)

def execute(ops):
    # Evaluate each elementary operation on EVERY label, without the
    # intended globally selective rows as input to this evaluator.
    U=I.copy()
    for op in ops:
        if op[0]=='Z':
            _,i,x,j,y=op
            assert i!=j
            ind=[k for k,r in enumerate(labels) if r[i]==x and r[j]!=y]
            U[ind]*=-1
        else:
            _,d,u,v,k=op
            assert 1<=len(d)<=2
            rows=[];cols=[]
            for r,x in enumerate(labels):
                if tuple(x[l] for l in d)!=tuple(u):continue
                y=list(x)
                for l,w in zip(d,v):y[l]=w
                p=ix[tuple(y)]
                assert charge[r]==charge[p]
                rows.append(r);cols.append(p)
            rotate(U,rows,cols,np.pi*k/64)
    check(U.T@U,I);check(U*charge[:,None],U*charge[None,:])
    return U

def run():
    assert all(path(u,v) for u in orders for v in orders if charge[u]==charge[v])
    out=[]
    for name,x in [('encoder',S),('decoder',J)]:
        edges=synthesize(x) if name=='encoder' else [(i,j,-k) for i,j,k in reversed(synthesize(x.T))]
        gates=[g for edge in edges for g in compile_edge(*edge)]
        data=json.dumps(gates,separators=(',',':'))
        if '--emit' in sys.argv:
            d=Path(sys.argv[sys.argv.index('--emit')+1]).resolve()
            assert d!=Path(__file__).resolve().parent
            d.mkdir(parents=True,exist_ok=True)
            (d/(name+'.json')).write_text(data,encoding='ascii')
        U=execute(json.loads(data))
        check(U@x.T@x,x)
        print(name,'selective rotations',len(edges),'local operations',len(gates),
             'rotations',sum(g[0]=='R' for g in gates),'signs',sum(g[0]=='Z' for g in gates))
        print('absolute rotation sizes in units of pi/64:',sorted({abs(g[4]) for g in gates if g[0]=='R'}))
        out.append(U)
    for e,neg,rev in it.product(addresses,(0,1),(0,1)):
        H=generator(e,neg,rev)
        move=I-H@H-1j*H
        V=move@out[1]@move@out[0]@move@start
        ans=np.stack([basis(a(b,rev)) for b in range(2)],axis=1)
        check(V,1j*(-1)**(neg+rev)*ans)
    print('Both schedules have fixed coefficients. All 24 pulsed returns passed.')
if __name__=='__main__':run()
