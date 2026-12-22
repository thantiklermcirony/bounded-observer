"""Extra zero-sector sampling after a missing side count. Independent of the initial sample."""
from simulate import run,simulate,ThreadPoolExecutor,Path,json
import sys
def tasks():
    for i,(M,T) in enumerate([(63,32),(126,64)]):
        for j in range(6):
            yield M,T,2.,7.89,0,0,32000,6400000,j,940813+i*107+j
def main():
    run(2,2,1.,.2,3,500,3,0,128)
    with Path(sys.argv[1]).open("x",encoding="ascii",newline="\n") as f, ThreadPoolExecutor(5) as pool:
        for row in pool.map(simulate,tasks()):
            print(json.dumps(row,separators=(',',':')),file=f,flush=True)
            print(row[0],row[1],flush=True)
if __name__=="__main__":main()
