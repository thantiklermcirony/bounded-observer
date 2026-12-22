import subprocess as sp, zipfile,sys,struct,zlib,hashlib
from pathlib import Path
url="https://zenodo.org/api/records/19881972/files/Lokesh_IE_Data_V2.zip/content"
total=1722278760
def fetch(first,last):
    cmd=['curl.exe' if sys.platform=='win32' else 'curl','-fsSL','--max-time','420','--retry','1','--max-filesize',str(last-first+1),'-r',f'{first}-{last}',url]
    data=sp.check_output(cmd)
    assert len(data)==last-first+1
    return data
if not Path('tail0').exists():
    Path('tail0').write_bytes(fetch(total-65536,total-1))
files=zipfile.ZipFile("tail0").infolist()
def start(i):return total-65536+files[i].header_offset
def extract(i,j):
    lo,hi=start(i),start(j+1)-1
    buf=fetch(lo,hi)
    for k in range(i,j+1):
        f=files[k]
        if f.is_dir():continue
        o=start(k)-lo
        assert buf[o:o+4]==b'PK\x03\x04'
        o+=30+sum(struct.unpack_from('<HH',buf,o+26))
        b=buf[o:o+f.compress_size]
        if f.compress_type==8:b=zlib.decompress(b,-15)
        assert len(b)==f.file_size and zlib.crc32(b)==f.CRC
        p=Path(str(k)+'-'+Path(f.filename).name)
        p.write_bytes(b)
        print(k,p,len(b),hashlib.sha256(b).hexdigest())
if __name__=='__main__':
    assert len(files)==187 and all('Raw_Data_Fig_1-3/' in files[j].filename for j in range(79,88))
    extract(79,87)
