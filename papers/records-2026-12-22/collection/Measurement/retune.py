"""Double both dimensions at fixed coupling. Exploratory follow-up."""
from simulate import run,simulate,ThreadPoolExecutor,Path,json
import sys
def tasks():
    for i,(M,T,F,xi,h) in enumerate([(126,64,2.,7.89,6.30),(224,112,2.2,13.95,6.91)]):
        for j in range(6):
            yield M,T,F,xi,128,h,18000,60000,j,864212+17*i+j
def main():
    run(2,2,1.,.2,3,500,3,0,128)
    with Path(sys.argv[1]).open("x",encoding="ascii",newline="\n") as f, ThreadPoolExecutor(4) as pool:
        for row in pool.map(simulate,tasks()):
            print(json.dumps(row,separators=(',',':')),file=f,flush=True)
            print(row[0],row[1],flush=True)
if __name__=="__main__":main()
