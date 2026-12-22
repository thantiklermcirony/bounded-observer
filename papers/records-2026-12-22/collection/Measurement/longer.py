"""Independent follow-up for the two-volume comparison with longer runs."""
from clusters import plan as base,measure,clusters,np,sys,ThreadPoolExecutor,Path,json
def plan():
    for M,T,F,xi,seed,w,b,n,start in base():
        if M==32:continue
        for k in (1,2):
            yield k*M,T,F,xi,seed+17000*k,w*k*2,b*2,n,start
def main():
    clusters(3,6,1.,8,10,2,5,np.array([0,1,2]),0)
    with Path(sys.argv[1]).open("x",encoding="ascii",newline="\n") as f,ThreadPoolExecutor(6) as pool:
        for row in pool.map(measure,plan()):
            print(json.dumps(row,separators=(',',':')),file=f,flush=True)
            print(row[0],flush=True)
if __name__=='__main__':main()
