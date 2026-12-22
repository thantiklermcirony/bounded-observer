"""Move the ruler into the calculation. Double the spatial size at fixed coupling."""
from clusters import plan as base,measure,clusters,np,sys,ThreadPoolExecutor,Path,json
def plan():
    for M,T,F,xi,seed,w,b,n,start in base():
        yield 2*M,T,F,xi,seed+3409,w*2,b,n,start
def main():
    clusters(3,6,1.,8,10,2,5,np.array([0,1,2]),0)
    with Path(sys.argv[1]).open("x",encoding="ascii",newline="\n") as f,ThreadPoolExecutor(6) as pool:
        for row in pool.map(measure,plan()):
            print(json.dumps(row,separators=(',',':')),file=f,flush=True)
            print(row[0],flush=True)
if __name__=='__main__':main()
