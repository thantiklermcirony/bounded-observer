"""Selective byte-range download of public CAPPIMU insole.csv entries. No other streams."""
import zipfile,subprocess,urllib.parse,tempfile,re,struct,csv,binascii,hashlib,time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
file_id='1bt76udVakuRReMspNOyaZbHljo78ania'
base='https://drive.usercontent.google.com/download'
initial=base+'?id='+file_id+'&export=download'
def curl(url,bounds):
    return subprocess.check_output(['curl','--fail','-sSL','--max-time','100','--retry','2','--max-filesize','14000000','--range',bounds,url])
def tail():
    a=curl(initial,'-1000000')
    if b'PK\x05\x06' in a[-600:]:return initial,a
    text=a.decode()
    assert 'download-form' in text and file_id in text
    params=dict(re.findall('name="([^"]+)" value="([^"]+)"',text))
    assert params['id']==file_id
    url=base+'?'+urllib.parse.urlencode(params)
    return url,curl(url,'-1000000')
def main(raw):
    raw=Path(raw);raw.mkdir(exist_ok=True)
    with Path(__file__).with_name('sources.csv').open() as f:
        checked={r['source']:r['sha256'] for r in csv.DictReader(f)}
    assert len(checked)==30
    url,data=tail()
    (raw/'tail').write_bytes(data)
    archive=zipfile.ZipFile(raw/'tail')
    entries=[v for v in archive.infolist() if re.fullmatch(r'data/subject_\d+/insole.csv',v.filename)]
    assert len(entries)==30
    zoff=-archive.infolist()[0].header_offset
    def fetch(v):
        path=raw/(v.filename.split('/')[1]+'.csv')
        a=zoff+v.header_offset
        for k in range(3):
            if path.is_file() and binascii.crc32(path.read_bytes())==v.CRC:break
            try:
                stream=curl(url,f'{a}-{a+v.compress_size+512}')
                assert stream[:4]==b'PK\x03\x04'
                n,m=struct.unpack_from('<HH',stream,26)
                assert stream[30:30+n].decode()==v.filename and v.compress_type==9
                offset=30+n+m
                # The archive uses Deflate64. Wrap this local entry in an
                # ordinary one-member archive for an Info-ZIP decoder.
                end=offset+v.compress_size
                index=b'PK\x01\x02'+struct.pack('<H',45)+stream[4:30]+bytes(14)+stream[30:offset]
                eof=b'PK\x05\x06'+struct.pack('<HHHHIIH',0,0,1,1,len(index),end,0)
                with tempfile.NamedTemporaryFile(suffix='.zip') as file:
                    file.write(stream[:end]+index+eof);file.flush()
                    q=subprocess.check_output(['unzip','-p',file.name])
                assert len(q)==v.file_size and binascii.crc32(q)==v.CRC
                path.write_bytes(q);break
            except Exception as e:
                print('retry',v.filename,repr(e),flush=True);time.sleep(2)
        assert path.exists() and hashlib.sha256(path.read_bytes()).hexdigest()==checked[path.name],v.filename
        print('ok',v.filename,flush=True)
    with ThreadPoolExecutor(max_workers=5) as e:list(e.map(fetch,entries))
if __name__=='__main__':main('raw')
