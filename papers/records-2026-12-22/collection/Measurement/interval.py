"""Independent check of reconstruction from adjacent sharing odds on a complete interval.
Tilts use prior level estimates and earlier runs for importance sampling only."""
from simulate import run,simulate,ThreadPoolExecutor,Path,json
import sys
def tasks():
    for i,(M,T,tilt) in enumerate([
        (63,32,[0,1.05,1.16,1.28,1.41,1.54,1.67,1.79,1.91,2.02,2.14,2.25,2.36,2.46,2.57,2.67,2.77]),
        (126,64,[0,1.02,1.06,1.10,1.16,1.22,1.29,1.35,1.42,1.49,1.55,1.61,1.68,1.74,1.80,1.86,1.92])]):
        for q,h in enumerate(tilt):
            for j in range(6):
                yield M,T,2.,7.89,q,h,16000,100000 if q else 520000,j,910251+i*1300+q*31+j
def main():
    run(2,2,1.,.2,3,500,3,0,128)
    with Path(sys.argv[1]).open("x",encoding="ascii",newline="\n") as f, ThreadPoolExecutor(4) as pool:
        for row in pool.map(simulate,tasks()):
            print(json.dumps(row,separators=(',',':')),file=f,flush=True)
            print(row[0],row[1],flush=True)
if __name__=="__main__":main()
