"""Check this edition from its own directory. Read Checks.md before running."""
from pathlib import Path
import hashlib,os,sys,subprocess,tempfile,re
if not __debug__:
    raise RuntimeError('Use Python with assertions enabled.')
root=Path(__file__).resolve().parent
prev=root.parent/'records-2026-12-22/collection/Inside-Relay'
if not prev.is_dir(): prev=root.parent/'Inside-Relay'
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
    for name in ('WeightTest','EchoMean','PhaseBudget','ClockRisk','SquareRead','NoiseFloor','WitnessLaw'):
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
    hashes=(root/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines()
    for item in hashes:
        h,f=item.split('  ',1)
        assert digest(root/f)==h,f
    expected={item.split('  ',1)[1] for item in hashes}
    assert {p.name for p in root.iterdir() if p.is_file() and p.name!='.gitattributes'}==expected|{'SHA256SUMS.txt'}
    for p in root.glob('*-log.txt'):
        name=p.stem[:-4]
        src=(root/(name+'.lean')).read_text(encoding='utf8')
        decl=re.findall(r'^#print axioms (.*)$',src,re.M)
        log=p.read_text(encoding='ascii').splitlines()
        assert len(decl)==len(re.findall(r'^theorem ',src,re.M))
        assert log==[f"'{n}' depends on axioms: [propext, Classical.choice, Quot.sound]" for n in decl]
    print(len(hashes),'files verified. Reports matched. Compiler replay requires --lean or --rebuild.')
    if '--portable' not in sys.argv:
        now=subprocess.check_output([sys.executable,'-B','compare.py'],text=True)
        assert now==(root/'results.txt').read_text(encoding='ascii')
        print('Simulation transcript matched.')
if __name__=='__main__':
    check_files()
    if '--lean' in sys.argv or '--rebuild' in sys.argv:
        with tempfile.TemporaryDirectory() as folder:
            check_lean(Path(folder).resolve(),'--rebuild' in sys.argv)
