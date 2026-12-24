"""Run from the extracted After-R78 directory. Requires the R78 environment."""
from pathlib import Path
import sys
import subprocess as sp
import hashlib
import re

work = Path(__file__).resolve().parent

def match(cmd, target):
    r=sp.run(cmd,cwd=work,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf-8')
    saved=(work/target).read_text(encoding='utf-8')
    if r.returncode or saved.strip()!=r.stdout.strip():
        print(r.stdout)
        raise SystemExit('Inspect '+target)
    print(target,'matched.')
    return saved

for row in (work/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
    sha,name=row.split('  ',1)
    if hashlib.sha256((work/name).read_bytes()).hexdigest()!=sha:
        raise SystemExit('Changed file '+name)
match([sys.executable,'-B','check.py'],'results.txt')
for stem,n in [('Edge',10),('Guess',7)]:
    s=match(['lean','-DwarningAsError=true',stem+'.lean'], stem+'-log.txt')
    a=re.findall(r'depends on axioms: \[([^\]]*)\]',s)
    if len(a)!=n or any(set(row.split(', '))-{'propext','Classical.choice','Quot.sound'} for row in a):
        raise SystemExit('Check axioms '+stem)
print('All 17 Lean reports and both numerical routes passed.')
