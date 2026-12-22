"""Offset controls chosen after the initial streams. Preserves every replicate."""
from simulate import run,simulate,ThreadPoolExecutor,Path,json
def offsets():
    for i,(Q,h) in enumerate([(16,2.95),(60,7.15),(128,12.45)]):
        for j in range(6):
            yield 377,188,2.6,47.07,Q,round(h+(-.125 if j<3 else .125),3),15000,40000,j,716144+i*107+j
if __name__=='__main__':
    import sys
    run(2,2,1.,.2,3,500,3,0,128)
    with Path(sys.argv[1]).open("x",encoding="ascii",newline="\n") as f, ThreadPoolExecutor(4) as pool:
        for row in pool.map(simulate,offsets()):
            print(json.dumps(row,separators=(',',':')),file=f,flush=True)
            print(row[0],row[1],flush=True)
