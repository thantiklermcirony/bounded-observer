"""Check this edition from its own directory. Read Checks.md before running."""
from pathlib import Path
import hashlib,os,sys,subprocess,tempfile,re
if not __debug__:
    raise RuntimeError('Use Python with assertions enabled.')
root=Path(__file__).resolve().parent
prev=root.parent/'Inside-Atlas'
os.chdir(root)
os.environ.update(OMP_NUM_THREADS='2',OPENBLAS_NUM_THREADS='2',PYTHONUTF8='1')
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def check_lean(cache,rebuild):
    env=os.environ.copy()
    paths=[x for x in env.get('LEAN_PATH','').split(os.pathsep) if x]
    if rebuild:
        paths=[x for x in paths if not (Path(x)/'InsideKernel').is_dir()]
        subprocess.run([sys.executable,'-B','-c',
            "import verify,sys; verify.check_lean(verify.Path(sys.argv[1]), True)",str(cache)],
            cwd=prev,check=True,env=env)
    env['LEAN_PATH']=os.pathsep.join([str(cache)]+paths)
    for name in ('QuietOdds','CyclicReads','FiniteBill','ClockFrame','PhaseRead','LapPrice','FastPrice','ReadingTime','WordClock','NodeAverage','PeriodCut','TrigFit','TrigCount','RolleBound','FitNodes','Coefficients','Residual','Envelope','ExactSpend','ReturnPhase','Attainment','OddsLaw'):
        here=root
        src=(here/(name+'.lean')).read_text(encoding='utf8')
        assert not re.search(r'\b(sorry|admit|axiom)\b',src)
        result=subprocess.run(['lean','-j4','-DwarningAsError=true','-o',str(cache/(name+'.olean')),name+'.lean'],
                        cwd=here,capture_output=True,env=env)
        if result.returncode or result.stderr:
            raise RuntimeError((result.stdout+result.stderr).decode('utf8',errors='replace'))
        expected=(here/(name+'-log.txt')).read_text(encoding='ascii').splitlines()
        assert result.stdout.decode('utf8').splitlines()==expected,name
        assert len(expected)==src.count('#print axioms')
        assert all(x.endswith(('depends on axioms: [propext, Classical.choice, Quot.sound]','does not depend on any axioms')) for x in expected)
        assert len(expected)==len(re.findall(r'^theorem ',src,re.M))
        print(name,len(expected),'declarations verified',flush=True)

def check_files():
    lines=Path('SHA256SUMS.txt').read_text(encoding='utf8').splitlines()
    for item in lines:
        h,f=item.split('  ',1)
        assert digest(root.parent/f)==h,f
    print(len(lines),'checksums matched',flush=True)
    for f in [*root.glob('*.md'),root.parent/'00-ODDS.html']:
        src=re.sub(r'<script>.*?</script>', '',f.read_text(encoding='utf8'),flags=re.S)
        for a,b in re.findall(r'\[[^\]\n$]+\]\(([^)]+)\)|href="([^"]+)"',src):
            link=a or b
            if link.startswith(('https://','#')):continue
            dst=f.parent/link.split('#')[0]
            assert dst.is_file(),(f,link)
            if '#L' in link:
                line=dst.read_text(encoding='utf8').splitlines()[int(link.split('#L')[-1])-1]
                assert 'theorem ' in line or 'def ' in line or 'structure ' in line,(f,link,line)
    print('All new local document links resolved',flush=True)
    for file in ('hermite','laps','swaps'):
        actual=subprocess.check_output([sys.executable,'-B',file+'.py'],text=True)
        expected=Path(file+'.txt').read_text(encoding='utf8')
        if actual!=expected:
            import difflib
            print(*list(difflib.unified_diff(expected.splitlines(),actual.splitlines()))[:22],sep='\n')
            raise ValueError(file)
        print(file,'exact transcript matched',flush=True)
if __name__=='__main__':
    check_files()
    if '--lean' in sys.argv or '--rebuild' in sys.argv:
        with tempfile.TemporaryDirectory() as folder:
            check_lean(Path(folder).resolve(),'--rebuild' in sys.argv)
    if '--previous' in sys.argv:
        subprocess.run([sys.executable,'-B','verify.py','--previous'],check=True,cwd=prev)
    print('Inside Odds checks passed.')

