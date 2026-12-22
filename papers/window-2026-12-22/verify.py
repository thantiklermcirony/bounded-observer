"""Check this edition from its own directory. Read Checks.md before running."""
from pathlib import Path
import hashlib,os,sys,subprocess,tempfile,re
if not __debug__:
    raise RuntimeError('Use Python with assertions enabled.')
root=Path(__file__).resolve().parent
prev=root.parent/'witness-2026-12-22'
if not prev.is_dir(): prev=root.parent/'Inside-Witness'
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
    for name in ('TwoSlopes', 'VisibleGap', 'LocalEcho', 'FiniteLag', 'WindowRead', 'OutsideWrite', 'ExchangeCut', 'LocalSwap', 'SwapTest', 'TwoWaits', 'ArcLine', 'NoDirect', 'PortLimit', 'ThirdTick', 'WindowLaw'):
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


def check_files(portable):
    hashes=(root/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines()
    files={p.name for p in root.iterdir() if p.is_file() and p.name not in {'.gitattributes','SHA256SUMS.txt'}}
    listed={item.split('  ',1)[1] for item in hashes}
    assert files==listed and len(listed)==len(hashes),files^listed
    for item in hashes:
        h,name=item.split('  ',1)
        assert digest(root/name)==h,name
    count=0
    sources=sorted(root.glob('*.lean'))
    assert len(sources)==len(list(root.glob('*-log.txt')))==15
    for p in sources:
        src=p.read_text(encoding='utf8')
        assert not re.search(r'\b(sorry|admit|axiom)\b',src),p
        decl=re.findall(r'^#print axioms (.*)$',src,re.M)
        thms=re.findall(r'^theorem (\S+)',src,re.M)
        assert decl==[p.stem+'.'+n for n in thms],p
        log=(root/(p.stem+'-log.txt')).read_text(encoding='ascii').splitlines()
        for line,n in zip(log,decl,strict=True):
            assert line in (f"'{n}' depends on axioms: [propext, Classical.choice, Quot.sound]",
                            f"'{n}' does not depend on any axioms"),line
        count+=len(thms)
    assert count==72
    links=0
    for p in [*root.glob('*.md'),root/'index.html']:
        src=p.read_text(encoding='utf8')
        pattern=r'\]\(([^)]+)\)' if p.suffix=='.md' else r'href="([^"]+)"'
        for link in re.findall(pattern,src):
            if link.startswith(('https://','#')):continue
            f,_,anchor=link.partition('#')
            assert (root/f).is_file(),(p,link)
            if anchor.startswith('L'):
                line=(root/f).read_text(encoding='utf8').splitlines()[int(anchor[1:])-1]
                assert line.startswith(('theorem ','def ','structure ')),(p,link,line)
            links+=1
    print(len(files),'file digests,',links,'local links and',count,'theorem reports checked.',flush=True)
    if not portable:
        for name in ['trial','echo']:
            now=subprocess.check_output([sys.executable,'-B',name+'.py'],text=True)
            assert now==(root/(name+'.txt')).read_text(encoding='ascii'),name
            print(name,'transcript reproduced.',flush=True)
if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--portable',action='store_true',help='skip the two NumPy scripts')
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--lean',action='store_true',help='recompile the new files with R14 available')
    group.add_argument('--rebuild',action='store_true',help='also recompile the adjacent precursor chain')
    flags=parser.parse_args()
    check_files(flags.portable)
    if flags.lean or flags.rebuild:
        if flags.rebuild and not (prev/'verify.py').is_file():
            parser.error('Place Inside-Window under papers/ in the pinned checkout first. See Checks.md.')
        with tempfile.TemporaryDirectory() as folder:
            check_lean(Path(folder).resolve(),flags.rebuild)
    else:
        print('Report audit only. Pass --lean or --rebuild to run the compiler.')
