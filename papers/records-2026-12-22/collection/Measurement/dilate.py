"""Double both dimensions at fixed coupling. Exploratory follow-up."""
from simulate import run,simulate,ThreadPoolExecutor,Path,json
import sys
def tasks():
    for i,(M,T,F,xi,w,n,b) in enumerate([
       (126,64,2.0,7.89,14000,48000,[1.95,4.02,6.43]),
       (224,112,2.2,13.95,16000,48000,[1.97,4.28,7.04]),
       (412,208,2.4,25.7,18000,48000,[1.98,4.38,7.4])]):
        for k,Q in enumerate([16,60,128]):
            for j in range(6):
                yield M,T,F,xi,Q,b[k],w,n,j,851207+i*103+k*21+j
def main():
    run(2,2,1.,.2,3,500,3,0,128)
    with Path(sys.argv[1]).open("x",encoding="ascii",newline="\n") as f, ThreadPoolExecutor(6) as pool:
        for row in pool.map(simulate,tasks()):
            print(json.dumps(row,separators=(',',':')),file=f,flush=True)
            print(row[0],row[1],flush=True)
if __name__=="__main__":main()
