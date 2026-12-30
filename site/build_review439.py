"""Produce or check the public formula views against the archived review copy."""
from pathlib import Path
import hashlib
import runpy
import sys
import zipfile

root=Path(__file__).resolve().parents[1]
dest=root/'papers/relay-2026-12-30b'
source=dest.parent/'Bounded-Observer-R412-R451-review.zip'
render=runpy.run_path(str(root/'.github/scripts/formulas.py'))['to_github']
def sha(b):
    return hashlib.sha256(b).hexdigest()

def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    assert sha(source.read_bytes())=='b67fd10fb367f8d502d25c871beed2a89b4e2dc076679d389e08c3712db3a867'
    assert Path(str(source)+'.sha256').read_text('ascii').strip()==sha(source.read_bytes())+'  '+source.name
    with zipfile.ZipFile(source) as z:
        files={n[7:]:z.read(n) for n in z.namelist()}
    manifest='EDITION-SHA256SUMS.txt'
    assert len(files)==971
    def entries(name):
        return [l[66:] for l in files[name].decode('utf8').splitlines()]
    def digest(name):
        return ''.join(sha(files[(Path(name).parent/x).as_posix()])+'  '+x+'\n' for x in entries(name)).encode()
    assert digest(manifest)==files[manifest]
    changed=0
    for k in list(files):
        if not k.endswith('.md'):
            continue
        s=files[k].decode('utf8').replace('\r\n','\n')
        if k=='README.md':
            s=s.replace('Local review edition**','Research supplement**\n\n[Original review ZIP](../'+source.name+') · [Archive digest](../'+source.name+'.sha256) · [537 Lean results](../../proofs/relay412.md) · [Computing](../../branches/computing/README.md)\n\nThis reading copy adapts Markdown formulas for GitHub, adds a related-work note to R439 and updates the local file digests. All code, Lean sources and calculation logs are identical to the archived originals. The original archive unpacks under Review. The commands work from either directory.')
        if k=='Draft-R439/Context.md':
            s=s.replace('## What the entropy counts','## Related closed devices\n\n[Seth Douglas](https://arxiv.org/abs/2609.18267) gives a closely related dimension and initial entropy region for a closed device serving arbitrary adaptive users at vanishing error, including a dephasing example. The unrestricted vanishing-error case has direct precedent. R439 asks what changes when a finite laboratory must keep its own records, or when a two-path examiner can demand finer precision.\n\n## What the entropy counts')
        formatted=render(s)
        assert formatted==render(formatted),k
        if formatted!=s or k in ('README.md','Draft-R439/Context.md'):
            changed+=1
            files[k]=formatted.encode('utf8')
    for k in files:
        if k.endswith('/SHA256SUMS.txt'):
            files[k]=digest(k)
    files[manifest]=digest(manifest)
    for k,b in files.items():
        p=dest/k
        if '--write' in sys.argv and (not p.exists() or p.read_bytes()!=b):
            p.parent.mkdir(exist_ok=True,parents=True)
            p.write_bytes(b)
        assert p.read_bytes()==b,k
    print('R412 through R451. Verified',len(files),'members including',changed,'GitHub reading pages.')
import re
import discovery as d

def web_views():
    for num,description in [(418,'Compare four spectra by choosing an interaction, a wait or a comparison on independent copies.'),(419,'Store one connection, then name its other end. Compare one bit and one qubit on even and odd rings.'),(434,'Test a one-spin law at a time when one detector goes blind. Change the rates and see the signal return.'),(436,'Compare repeated visits to one continuing system with fresh trials.'),(437,'Change the clock and see when a difference reaches an observer.'),(439,'Change how much the observer can store and how accurately two devices must agree.'),(442,'Choose when to ask a question before a warning stops the run.'),(444,'Vary the memory, accuracy and survival of a finite apparatus to find its minimum starting entropy.')]:
        rel=f'Draft-R{num}/index.html'
        page='records/'+rel
        src=(dest/rel).read_text('utf8')
        s=src.replace('<title>',f'<meta name="description" content="{description}">\n<title>',1)
        s=re.sub(r'href="([a-zA-Z0-9_-]+\.(?:md|py|txt))"',lambda m:'href="'+d.PAGE_OF+'papers/relay-2026-12-30b/Draft-R'+str(num)+'/'+m[1]+'"',s)
        if num == 434:
            s=s.replace('<html lang=\"en\">','<html lang=\"en\"><head>').replace('</style>','</style></head><body>').replace('</html>','</body></html>')
        text=d.put(s,page)
        assert re.findall('<script>(.*?)</script>',src,re.S)==re.findall('<script>(.*?)</script>',text,re.S)
        path=d.SITE/page
        if '--write' in sys.argv:
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(text,encoding='utf8',newline='\n')
        assert path.read_text('utf8')==text,page

if __name__=='__main__':
    main()
    web_views()
