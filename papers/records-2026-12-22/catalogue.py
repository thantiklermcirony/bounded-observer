"""Build the edition index from the complete research tree. Standard library only."""
from collections import Counter
from pathlib import Path
import json,re,sys,hashlib
from urllib.parse import unquote

base=Path(__file__).resolve().parent
c=base/'collection'
continuations='One-Proof Internal-Paths Inside-Matter Inside-Cycles Inside-Comparison Inside-Collisions Inside-Branches Inside-Returns Inside-Reuse Inside-Local Inside-Atlas Inside-Odds Inside-Relay'.split()
extras='Observer-Viability Rescue-Window Flat-Limit Referee-Audit Precursor The-Ninth-Tick'.split()
web='https://thantiklermcirony.github.io/bounded-observer/records/'
repo='https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/records-2026-12-22/collection/'
def txt(p):return p.read_text(encoding='utf8')
def files(d):return sorted((p for p in d.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.name!='.gitattributes'),key=lambda f:f.relative_to(d).as_posix())
def emit(name,body):
    p=base/name
    if '--check' in sys.argv:
        if p.read_bytes()!=body.encode('utf8'): raise RuntimeError('Rebuild '+name)
    else:
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_bytes(body.encode('utf8'))
def title(p):
    return next((t[2:].strip().replace('|',' / ') for t in txt(p).splitlines() if t.startswith('# ')),p.stem)
def ordinals():
    rows=json.JSONDecoder().raw_decode(txt(c/'00-EXPLORE.html').split('const items=',1)[1])[0]
    chapters=[x[2] for x in sorted(rows,key=lambda x:int(x[0]))]
    assert len(chapters)==52 and set(chapters+continuations+extras)=={s.name for s in c.iterdir() if s.is_dir()}
    return [('C%02d'%(i+1),k) for i,k in enumerate(chapters)]+[('R%02d'%(i+1),k) for i,k in enumerate(continuations)]+[('S%02d'%(i+1),k) for i,k in enumerate(extras)]
def views():
    """Every dated text gets a GitHub rendering. Only math presentation and links change."""
    import importlib.util,posixpath
    root=base.parents[1]
    spec=importlib.util.spec_from_file_location('formula_render',root/'.github/scripts/formulas.py')
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for p in sorted(c.rglob('*.md')):
        part=p.relative_to(c).as_posix()
        folder=posixpath.dirname('read/'+part)
        def link(m):
            target=m[1]
            if target.startswith(('#','https:','http:','mailto:')) or '\\' in target:return m[0]
            path,sep,hashpart=target.partition('#')
            entry=posixpath.normpath(posixpath.join('collection',posixpath.dirname(part),path))
            if entry.startswith('collection/') and entry.endswith('.md'):entry='read/'+entry[11:]
            return ']('+posixpath.relpath(entry,folder or '.')+sep+hashpart+')'
        original=posixpath.relpath('collection/'+part,folder)
        guide=posixpath.relpath('ORDER.md',folder)
        s=re.sub(r'\]\(([^)\s]+)\)',link,txt(p))
        note=f'[All studies]({guide}) · [Original source]({original}) · [Interactive collection]({web}../records.html)'.replace('/records/../records.html','/records.html')
        s=note+'\n\n'+s
        for _ in range(3):
            change=mod.to_github(s)
            if change==s:break
            s=change
        if mod.to_github(s)!=s:raise ValueError(part)
        emit('read/'+part,s)
    print('GitHub formula views checked for each Markdown source.')
def index():
    sections=[]
    for code,k in ordinals():
        d=c/k
        home=txt(d/'README.md')
        links=re.findall(r'\]\(([^)]+)\)',home)
        live=next((l[3:] for l in links if l.startswith('../00-') and l.endswith('.html')),None) if k in continuations or code=='C52' else None
        if not live and (d/'index.html').is_file():live=k+'/index.html'
        if k=='The-Ninth-Tick':live=k+'/Return.html'
        if live:assert (c/live).exists()
        check=next((f for f in ['Checks.md','CHECKS.md','REPLAY.md','Replay.md','verify.py'] if f in {p.name for p in d.iterdir()}),'')
        source=next((l for l in links if '.lean' in l and '/' not in l and (d/l.split('#')[0]).exists()),'')
        sections.append(dict(code=code,path=k,title=title(d/'README.md'),live=live,check=check,entry=source))
    data=[]
    for p in files(c):
        f=p.relative_to(c).as_posix()
        label={'.lean':'Lean','.md':'Writing','.html':'Interactive','.py':'Code','.pdf':'PDF'}.get(p.suffix,'Evidence and files')
        row=[f,label,title(p) if p.suffix=='.md' else p.name]
        if p.suffix=='.lean':
            declarations=[]
            for line,s in enumerate(txt(p).splitlines(),1):
                m=re.match(r'^\s*(?:@\[[^]]+\]\s*)?(?:(?:private|protected|noncomputable)\s+)*(theorem|lemma|structure|inductive|def|abbrev)\s+([^\s({:]+)',s)
                if m:declarations.append([line,m[2]])
            row.append(declarations)
        data.append(row)
    emit('catalog.json',json.dumps(dict(sections=sections,items=data),ensure_ascii=False,separators=(',',':'))+'\n')
    guide=['# A reading order for 22 December 2026','','[Overview](README.md) · [Interactive library](https://thantiklermcirony.github.io/bounded-observer/records.html) · [Formal sources](PROOFS.md) · [Reproduction](CHECKS.md) · [Earlier studies](../../docs/reading-order.md)','',
    'Start with **R13** for the copy test or **R01** for the reconstruction theorem. **C01–C52** preserve the chapter numbers of the preceding series. **S** locates companion studies. The earlier public numbering remains intact. Some chapters have several papers. Each guide links to its derivations, sources and calculations.','']
    proofs=['# Formal sources for 22 December 2026','','[Read in order](ORDER.md) · [Search files and declarations](https://thantiklermcirony.github.io/bounded-observer/records.html#find) · [Reproduction](CHECKS.md) · [Earlier proof directory](../../proofs/README.md)','',
    'These are source files, with some reused prerequisites. The search is a source locator and can include definitions, helper results and private declarations. File counts are separate from the earlier workflow audits and from counts of mathematical results. A file can contain many conditional theorems. Chapter checks specify the imports and extent of verification.','',
    'Start with [the law](collection/One-Proof/InsideKernel/Law.lean#L107), [the comparison](collection/One-Proof/WholeLaw.lean#L667), [the current single-system result](collection/Inside-Relay/RelayLaw.lean#L100), [the two-system result](collection/Inside-Relay/RelayLaw.lean#L112) and [its dependency transcripts](collection/Inside-Relay/Checks.md).','']
    for code,group in [('R','Thirteen steps from reconstruction to the writer'),('C','Fifty-two chapters on observers, matter, gravity and the sky'),('S','Companion papers and calculations')]:
        guide.extend(['## '+group,'','| ID | Start with the paper | Explore and check |','|---|---|---|'])
        for r in sections:
            if not r['code'].startswith(code):continue
            k=r['path']
            src='collection/'+k+'/'
            links=[]
            if r['live']:links.append('[Try it]('+web+r['live']+')')
            if r['entry']:links.append('[Lean]('+src+r['entry']+')')
            if r['check']:links.append('[Checks]('+src+r['check']+')')
            links.append('[Files]('+repo+k+')')
            guide.append('| '+r['code']+' | ['+r['title']+']('+src+'README.md) | '+' · '.join(links)+' |')
            items=[row[0] for row in data if row[1]=='Lean' and row[0].startswith(k+'/')]
            if items:
                proofs.extend(['## '+r['code']+' · '+r['title'],'','[Guide]('+src+'README.md) · '+str(len(items))+' source files',''])
                for name in items:
                    p=Path(name)
                    log=p.with_name(p.stem+'-log.txt').as_posix()
                    proofs.append('- ['+name[len(k)+1:]+'](collection/'+name+')'+(' · [Axiom log](collection/'+log+')' if (c/log).is_file() else ''))
                proofs.append('')
        guide.append('')
    def rendered(lines):
        return re.sub(r'\]\(collection/([^()\s]+\.md(?:#[^)]*)?)\)',r'](read/\1)','\n'.join(lines)+'\n')
    emit('ORDER.md',rendered(guide))
    emit('PROOFS.md',rendered(proofs))
    print(len(sections),'reading entries.',Counter(row[1] for row in data))
def check():
    known={p.relative_to(base).as_posix() for p in files(base)}
    count=0
    for p in files(base):
        if p.suffix not in {'.html','.md'}:continue
        body=re.sub(r'<script\b[^>]*>.*?</script>','',txt(p),flags=re.I|re.S)
        for a,b in re.findall(r'\[[^\]\n$]+\]\(([^)\s]+)\)|(?:href|src)=["\x27]([^"\x27]+)',body):
            h=a or b
            if h.startswith(('https:','http:','mailto:','#','data:','javascript:')) or '\\' in h:continue
            h=unquote(h.split('#')[0].split('?')[0])
            target=(p.parent/h).resolve()
            if target.is_relative_to(base) and target.relative_to(base).as_posix() not in known and not target.is_dir():
                raise ValueError((p,h))
            if not target.exists():raise ValueError((p,h))
            count+=1
    print(count,'local document references resolved. Paths inside the collection checked with exact case.')
if __name__=='__main__':
    views()
    index()
    items=[p for p in files(base) if p.name!='MANIFEST.sha256' or p.parent!=base]
    emit('MANIFEST.sha256',''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(base).as_posix()+'\n' for p in items))
    if '--check' in sys.argv:check()
