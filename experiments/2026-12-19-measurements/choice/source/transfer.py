"""Locked transfer test and a secondary threshold rule. Standard library only."""
from landsat import binned,trained,save,rows
import gzip,zipfile,hashlib,sys
from pathlib import Path
from collections import Counter

def threshold(m):
    solutions=[]
    for j in range(1,8):
        left=m['counts'][:j];right=m['counts'][j:]
        for a in (1,2,3):
            for b in (1,2,3):
                grade=sum(r[a] for r in left)+sum(r[b] for r in right)
                solutions.append((-grade,j,a,b))
    return min(solutions)[1:]

def analyse(raw,held,name):
    cols=[sorted(r[i] for r in raw) for i in range(4)]
    edges=[[c[j*len(raw)//8] for j in range(1,8)] for c in cols]
    m=trained(binned(raw,edges),0)
    j,a,b=threshold(m)
    counts=Counter()
    for r in binned(held,edges):
        chosen,adaptive=m['reveal'](r)
        bit=a if r[0]<j else b
        options=[m['pred'](r[0],v,r[v])==r[-1] for v in (1,2,3)]
        fixed=options[m['fixed']-1]
        correct=adaptive==r[-1]
        assert options[chosen-1]==correct
        counts.update(dict(fixed=fixed,adaptive=correct,threshold=options[bit-1],
                   wins=correct and not fixed,losses=fixed and not correct,
                   base=m['pred'](r[0])==r[-1],plus2=options[0],plus3=options[1],plus4=options[2]))
        counts['picked'+str(chosen+1)]+=1
    n=len(held)
    assert counts['adaptive']-counts['fixed']==counts['wins']-counts['losses']
    keys='base fixed adaptive threshold wins losses plus2 plus3 plus4 picked2 picked3 picked4'.split()
    result=dict(held=name,n=n,fixed_add=m['fixed']+1,choices=''.join(str(band+1) for band in m['bybin']),
                edges=' '.join(str(x) for x in edges[0]),threshold_edge=edges[0][j-1],
                below=a+1,above_or_equal=b+1,**{k:counts[k] for k in keys},
                delta_pp=100*(counts['adaptive']-counts['fixed'])/n,
                bit_pp=100*(counts['threshold']-counts['fixed'])/n)
    print(name,n,'fixed',result['fixed_add'],'correct',counts['fixed'],counts['adaptive'],counts['threshold'],
          'delta pp',round(result['delta_pp'],4),'threshold delta',round(result['bit_pp'],4),flush=True)
    return result

def run(path,out):
    out.mkdir(exist_ok=False,parents=True)
    data=[]
    archive=path/'covertype.zip'
    assert hashlib.sha256(archive.read_bytes()).hexdigest()=='89a975c2457cd48e824238ae43c5a3cb762e42c4b4078d9b44a4514055105f6d'
    with zipfile.ZipFile(archive) as z,z.open('covtype.data.gz') as member,gzip.GzipFile(fileobj=member) as f:
        for line in f:
            v=line.strip().split(b',')
            assert len(v)==55 and v[10:14].count(b'1')==1
            data.append((v[10:14].index(b'1'),tuple(map(int,v[:4]+v[-1:]))))
    assert len(data)==581012
    result=[]
    for a,name in enumerate(['Rawah','Neota','Comanche Peak','Cache la Poudre']):
        result.append(analyse([r for i,r in data if i!=a],[r for i,r in data if i==a],name))
        save(out/'areas.csv',result)
    for key in ['delta_pp','bit_pp']:
        mean=sum(r[key] for r in result)/4
        weighted=sum(r[key]*r['n'] for r in result)/len(data)
        wins=sum(r[key]>0 for r in result)
        print(key,'mean',mean,'pooled',weighted,'positive areas',wins)
        if key=='delta_pp':print('Portability target met:',mean>=1 and wins>=3)
    with zipfile.ZipFile(path/'landsat.zip') as z:
        res=analyse(rows(z.read('sat.trn')),rows(z.read('sat.tst')),'Landsat exploratory')
        save(out/'landsat-bit.csv',[res])
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
