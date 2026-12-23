"""Integer and rational checks for a controlled pair of opposite midpoint winners."""
from itertools import product,combinations,permutations
from math import prod
W=list(product((1,-1),repeat=3))

def det4(rows):
    def term(order):
        sign=(-1)**sum(order[i]>order[j] for i,j in combinations(range(4),2))
        return sign*prod(rows[i][j] for i,j in enumerate(order))
    return sum(term(order) for order in permutations(range(4)))

def signs(k):
    return [1]+[(-1)**((k>>i)&1) for i in range(7)]
def check():
    for a,b in product([20,65],[48,72]):
        l,r=signs(a),signs(b)
        # A double flip has one common matrix element for both spectator signs.
        for u,v in combinations(range(3),2):
            for rel in [-1,1]:
                changed=[]
                for i,w in enumerate(W):
                    if w[u]!=1 or w[v]!=rel:continue
                    j=W.index(tuple(-t if k in [u,v] else t for k,t in enumerate(w)))
                    changed.append(l[i]!=l[j] or r[i]!=r[j])
                assert len(changed)==2 and any(changed)
        # A field-only difference would have product signs across sites.
        ratio=[x*y for x,y in zip(l,r)]
        assert all(ratio!=[prod(t**d for t,d in zip(w,mask)) for w in W] for mask in product([0,1],repeat=3))
        for sign in [1,-1]:
            D=[i for i,z in enumerate(ratio) if sign*z==-1]
            rank4=any(det4([[1,*W[i]] for i in group])!=0 for group in combinations(D,4))
            m=sum(prod(W[i]) for i in D)
            assert rank4 or m%4!=0
            print(a,b,sign,'different words',D,'affine span' if rank4 else 'square obstruction',m)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check()
