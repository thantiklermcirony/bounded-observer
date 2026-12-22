"""Re-acquire only the public numerical inputs, with digest checks.
Python 3.12 and curl. Existing files are verified and never overwritten.
"""
from pathlib import Path
import hashlib,sys,subprocess
src="https://raw.githubusercontent.com/facebookresearch/PoincareMaps/7ffa518cabe6e6424a875d480c4298bda3bd9678/"
lhc="https://opendata.cern.ch/eos/opendata/lhcb/AntimatterMatters2017/data/B2HHH_MagnetUp.root"
windows={'start':(0,2097151),'end':(444198946,444723233),'meta':(421219332,444718639)}
def load(name):
    args=['curl.exe' if sys.platform=='win32' else 'curl','-fsSL','--max-time','300','--retry','2']
    if name in windows:
        a,b=windows[name]
        args+=['-r',f'{a}-{b}','--max-filesize',str(b-a+1),lhc]
    else:
        args+=[src+('results/' if '_MFI' in name else 'datasets/')+name]
    return subprocess.check_output(args)
if __name__=='__main__':
    dest=Path(sys.argv[1])
    dest.mkdir(parents=True,exist_ok=True)
    for s in Path(__file__).with_name('inputs.txt').read_text().splitlines():
        h,name=s.split('  ')
        assert Path(name).name==name
        p=dest/name
        data=p.read_bytes() if p.exists() else load(name)
        if hashlib.sha256(data).hexdigest()!=h:raise ValueError(name)
        if not p.exists():p.write_bytes(data)
        print(name,'OK')
