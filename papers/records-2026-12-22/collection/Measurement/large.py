"""Double both dimensions at fixed coupling. Exploratory follow-up."""
from simulate import run,simulate,ThreadPoolExecutor,Path,json
import sys
def tasks():
    for k,(q,h) in enumerate([(16,1.975),(60,4.41),(128,7.56)]):
        for j in range(6):
            yield 754,376,2.6,47.07,q,h,22000,48000,j,855301+17*k+j
def main():
    run(2,2,1.,.2,3,500,3,0,128)
    with Path(sys.argv[1]).open("x",encoding="ascii",newline="\n") as f, ThreadPoolExecutor(6) as pool:
        for row in pool.map(simulate,tasks()):
            print(json.dumps(row,separators=(',',':')),file=f,flush=True)
            print(row[0],row[1],flush=True)
if __name__=="__main__":main()
