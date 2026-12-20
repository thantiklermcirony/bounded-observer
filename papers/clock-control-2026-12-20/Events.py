"""Fetch only the 83 quartic events from LVK Zenodo record 21403342, CC BY 4.0.
Reads ZIP member bytes, never extracts archive paths. About 2.1 GB to download.
"""
import hashlib,zlib,re,struct,sys,time
from urllib.request import urlopen,Request
from urllib.error import HTTPError
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import zipfile,io
here=Path.cwd()
url='https://zenodo.org/api/records/21403342/files/MDR.zip/content'
size=23989026245
def part(a,b):
    with urlopen(Request(url,headers={'Range':f'bytes={a}-{b}','Accept-Encoding':'identity'}),timeout=100) as t:
        if t.status!=206 or t.getheader('Content-Range')!=f'bytes {a}-{b}/{size}':
            raise ValueError('Expected exact range from public archive')
        return t.read(b-a+1)
def index():
    raw=part(size-1048576,size-1)
    class Tail(io.BytesIO):
        def seek(self,offset,whence=0):
            if whence==0:offset-=size-len(raw)
            return super().seek(offset,whence)+size-len(raw)
        def tell(self):return super().tell()+size-len(raw)
    with zipfile.ZipFile(Tail(raw)) as z:
        ls=z.infolist()
    files={Path(r.filename).name:r for r in ls if re.fullmatch(r'\.\./MDR/samples/GWTC-[34]/mdr_GW[0-9_]+_alpha_4p0\.h5',r.filename) and 'GW231123_135430' not in r.filename}
    assert len(files)==83
    return files
def read_data(r):
    a=r.header_offset
    b=a+r.compress_size+4095
    block=part(a,b)
    assert block[:4]==b'PK\x03\x04'
    n,m=struct.unpack('<HH',block[26:30])
    assert block[30:30+n].decode()==r.filename
    start=30+n+m
    assert r.file_size<200_000_000 and r.compress_type==8
    data=zlib.decompressobj(-15).decompress(block[start:start+r.compress_size],r.file_size+1)
    assert len(data)==r.file_size and zlib.crc32(data)==r.CRC
    return data
def fetch(pair):
    name,r=pair
    p=here/name
    if not p.exists():
        for trial in range(3):
            try:
                data=read_data(r)
                with p.open('xb') as f:f.write(data)
                break
            except (OSError,HTTPError) as e:
                print(name,'try',trial+1,str(e),flush=True)
                if isinstance(e,HTTPError) and e.code in [401,403,404]:return False
                if trial==2:return False
                time.sleep(75 if isinstance(e,HTTPError) and e.code==429 else 6*(trial+1))
    data=p.read_bytes()
    assert len(data)==r.file_size and zlib.crc32(data)==r.CRC
    print(hashlib.sha256(data).hexdigest(),name,flush=True)
    return True
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    files=index()
    with ThreadPoolExecutor(max_workers=4) as pool:
        successes=list(pool.map(fetch,sorted(files.items())))
    print('Verified',sum(successes),'of 83')
    assert all(successes)
