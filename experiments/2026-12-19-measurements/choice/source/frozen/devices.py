"""Deterministic generation. No reading of the trial responses."""
import random,csv
from pathlib import Path
from itertools import product

SEED=2571243539
BITS=tuple(product((0,1),repeat=3))
CHARS='MWPX'
SETS={k:tuple(i for i,(m,w,p) in enumerate(BITS) if bit(m,w,p)) for k,bit in
      zip(CHARS,[lambda m,w,p:m,lambda m,w,p:w,lambda m,w,p:p,lambda m,w,p:w^p])}
TYPES=('memory','wait','probe','joint','unoffered','identical','reversal','switch','weak','mixed')
def draw():
    rng=random.Random(SEED)
    def centre():
        z=[1,1,2,2,2,2,3,3];rng.shuffle(z)
        return z
    def pair(index,sgn):
        z=centre()
        shift=[sgn*(2*((index & i).bit_count()%2)-1) for i in range(8)]
        return [[u+t for u,t in zip(z,shift)],[u-t for u,t in zip(z,shift)]]
    def encode(a):
        assert sum(a)==16 and all(0<=z<10 for z in a)
        return ''.join(map(str,a))
    items=[]
    for family_id,family in enumerate(TYPES):
        for j in range(4):
            k=rng.choice([4,2,1,3])
            sign=rng.choice([-1,1])
            if family_id<4:k=[4,2,1,3][family_id]
            if family=='unoffered': k=rng.choice([5,6,7])
            if family=='identical': k=0;sign=0
            other=rng.choice([idx for idx in [4,2,1,3] if idx!=k]) if family=='switch' else k
            rows=pair(k,sign)+pair(other,-sign if family=='reversal' else sign)
            if family=='weak':
                z=centre();v=z.copy()
                x,y=rng.sample(range(8),2);v[x]+=1;v[y]-=1
                zz=centre()
                rows=[z,v,zz,zz.copy()]
            if family=='mixed':
                rows=[centre() for _ in range(4)]
            code=f'{rng.getrandbits(32):08x}'
            items.append((code,family,j,[encode(z) for z in rows]))
    rng.shuffle(items)
    assert len({x[0] for x in items})==len(items)
    assert len({tuple(x[3]) for x in items})==len(items)
    return items
def generate(folder):
    folder.mkdir(parents=True,exist_ok=False)
    all_items=draw()
    def line(t):return ' '.join([t[0]]+t[3])
    for name,subset in [('full',all_items),('short',[t for t in all_items if t[2]==0])]:
        (folder/(name+'.txt')).write_text('\n'.join(map(line,subset))+'\n',encoding='ascii',newline='\n')
if __name__=='__main__':
    import sys
    generate(Path(sys.argv[1]))
