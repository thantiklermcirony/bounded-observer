"""Construct sector measurements, quantify the singular exact-preservation limit."""
from collect import E, D, np, F, product, defaultdict
from message import comps, prefix

def sectors():
    entries=defaultdict(list)
    for a,b in product(E,repeat=2):entries[a+b].append(b)
    for total,S in entries.items():
        V=np.exp(-2j*np.pi/8*np.outer(S,D))/np.sqrt(len(S))
        G=V.conj().T@V
        z=sum(1<<j for j in range(3) if abs(G[0,1<<j])<1e-10)
        for i,j in product(D,repeat=2):
            if i!=j:assert (abs(G[i,j])<1e-10)==bool(z&(abs(i-j)&-abs(i-j)))
        yield len(S)/64,V,z

def instrument(V,z,L):
    groups=comps(z,[i for i in D if L[i]>0])
    used=np.zeros((len(V),len(V)),complex)
    effects=[]
    for group in groups:
        U,v,_=np.linalg.svd(V[:,group],full_matrices=False)
        u=U[:,v>1e-10]
        P=u@u.conj().T
        assert np.linalg.norm(used@P)<1e-9
        used+=P
        effects.append((P,max(group,key=lambda i:L[i])))
    effects.append((np.eye(len(V))-used,0))
    return effects

def quantum(mask,p,relax=False):
    likelihood=np.zeros(8)
    src=[*sectors()]
    for c,V,z in src:
        h=prefix(z)
        Q=instrument(V,z,np.ones(8))
        for d in D:
            post=sum(np.outer(P@V[:,d],(P@V[:,d]).conj()) for P,i in Q)
            assert np.linalg.norm(post-np.outer(V[:,d],V[:,d].conj()))<1e-9
            likelihood[d]+=c*(0 if h==1 else (mask>>(h-2+d%h))&1)
    W=p+(1-2*p)*likelihood
    scores=np.zeros(8)
    loss=np.zeros(8)
    for t in (0,1):
        L=W if t else 1-W
        train=(likelihood if t else 1-likelihood) if relax else L
        for c,V,z in src:
            Q=instrument(V,z,train)
            for d in D:
                if L[d]==0:continue
                rho=np.outer(V[:,d],V[:,d].conj())
                out=sum(P@rho@P for P,i in Q)
                loss[d]+=c*L[d]*np.linalg.norm(out-rho,ord='nuc')/2
                scores[d]+=c*L[d]*sum(np.trace(P@rho).real for P,i in Q if i==d)
    # Triangle bound on trace distance of the full returned product.
    return np.mean(scores),max(loss)

for m,p,relax,expect in [(341,0,False,F(3,8)),(973,.01,False,F(5,16)+F(7,128)*F(98,100)),
                        (973,.2,False,F(5,16)+F(7,128)*F(6,10)),(341,.001,True,None)]:
    s,e=quantum(m,p,relax)
    if expect is not None:
        assert abs(s-float(expect))<1e-10 and e<1e-11
    else:
        assert s>47/128 and e<.00011192
    print('map %d, flip %.4f, relaxed %s, score %.8f, joint distance at most %.8f'%(m,p,relax,s,e))
