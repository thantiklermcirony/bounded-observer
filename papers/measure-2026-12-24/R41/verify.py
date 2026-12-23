"""Offline replay. Extract within a research workspace to use the optional cross-links."""
from pathlib import Path
import hashlib,sys,os,subprocess,re,tempfile
def main():
    if not __debug__:raise RuntimeError("Enable assertions")
    root=Path(__file__).resolve().parent
    os.chdir(root)
    expected=Path('SHA256SUMS.txt').read_text().splitlines()
    assert sorted(expected)==sorted(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name for p in root.iterdir() if p.is_file() and p.name!='SHA256SUMS.txt')
    def check(study,count):
        src=Path(study+'.lean').read_text(encoding='utf-8-sig')
        assert not re.search(r'\b(sorry|admit|axiom|native_decide)\b',src)
        names=re.findall('^#print axioms (.+)$',src,re.M)
        report=Path(study+'-log.txt').read_text().splitlines()
        assert names==[study+'.'+n for n in re.findall('^theorem (\\w+)',src,re.M)]
        assert len(names)==len(report)==count
        for name,r in zip(names,report):
            assert r in ["'"+name+"' does not depend on any axioms","'"+name+"' depends on axioms: [propext, Classical.choice, Quot.sound]"]
        return report
    studies={'ClockMessage':4,'HiddenWidth':3}
    reports={k:check(k,v) for k,v in studies.items()}
    for job in ('message','selector','strict','width'):
        assert subprocess.check_output([sys.executable,'-B',job+'.py'],text=True).splitlines()==Path(job+'.txt').read_text().splitlines()
        print(job,'matched.')
    if '--lean' in sys.argv:
        for study,report in reports.items():
          with tempfile.TemporaryDirectory() as tmp:
            line=subprocess.check_output(['lean','-DwarningAsError=true','-o',str(Path(tmp)/(study+'.olean')),study+'.lean'],text=True)
            assert line.splitlines()==report
            print(study,'recompiled.')
if __name__=='__main__':main()
