from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import urllib.request as ur, hashlib, time
base='https://physionet.org/files/eegmmidb/1.0.0/'
def fetch(dst):
    dst=Path(dst)
    dst.mkdir(parents=True,exist_ok=True)
    sums=ur.urlopen(base+'SHA256SUMS.txt',timeout=30).read()
    (dst/'SHA256SUMS.txt').write_bytes(sums)
    expected={s.split()[1].lstrip('./'):s.split()[0] for s in sums.decode().splitlines()}
    paths=['S%03d/S%03dR%02d.edf'%(i,i,j) for i in range(1,110) for j in [1,2]]
    assert all(p in expected for p in paths)
    def one(p):
        f=dst/p.split('/')[1]
        if f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest()==expected[p]:return
        for delay in [0,3,10]:
            time.sleep(delay)
            try:
                data=ur.urlopen(base+p,timeout=35).read()
                if hashlib.sha256(data).hexdigest()==expected[p]:
                    f.write_bytes(data)
                    return
            except OSError:
                pass
        return p
    with ThreadPoolExecutor(max_workers=3) as pool:
        return [r for r in pool.map(one,paths) if r]
if __name__=='__main__':
    import sys
    bad=fetch(sys.argv[1])
    print('Missing',bad)
    if bad:raise SystemExit(1)
