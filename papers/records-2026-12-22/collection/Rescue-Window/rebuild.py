from pathlib import Path
import subprocess, re, os, sys, time
dest = Path(sys.argv[1])
done = set()
def build(module):
    if module in done: return
    name = Path(*module.split('.'))
    p = name.with_suffix('.lean')
    for dep in re.findall(r'(?m)^import (\S+)', p.read_text(encoding='utf8')):
        if dep.startswith('BoundedObserver') or dep == 'RescueWindow':
            build(dep)
    olean = (dest/name).with_suffix('.olean')
    olean.parent.mkdir(exist_ok=True, parents=True)
    with (dest/(module+'.log')).open('wb') as log:
        run = subprocess.run(['lean','-j3','-DwarningAsError=true','-o',str(olean),str(p)],stdout=log,stderr=subprocess.STDOUT)
    print(module,run.returncode,flush=True)
    if run.returncode: sys.exit(1)
    done.add(module)
build("RescueWindow")
build("BoundedObserver")