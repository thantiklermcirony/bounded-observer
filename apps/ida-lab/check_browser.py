"""Synthetic accelerated UI integration check. Optional Python Playwright and Chromium."""
from playwright.sync_api import sync_playwright
from tempfile import TemporaryDirectory
from simulate import save
import engine as eng
import json, sys
from pathlib import Path
site=Path(__file__).resolve().parents[2]/"site"
edge=sys.argv[1] if len(sys.argv)>1 else None
def check_next_action(page):
    # Same 25 people, two sessions and two within-session comparisons.
    for mode,index,n,diff,up,down in [('fat',0,22,'11.88',15,6),('fat',1,19,'8.04',12,3),
                                     ('rest',0,14,'2.00',9,5),('rest',1,9,'1.88',9,0)]:
        page.click('#nc-'+mode)
        page.select_option('#nc-vs',index=index)
        work=page.locator('#nc-work').inner_text()
        both=page.locator('#nc-both').inner_text()
        assert work.startswith(f'{n} of 25') and diff in work
        assert f'higher for {up},' in both and both.endswith(f'lower for {down}.')
        widths=page.locator('#nc-bar i').evaluate_all('a=>a.map(x=>parseInt(x.style.width))')
        assert widths==[4*up,4*(n-up-down),4*down,4*(25-n)]
        if index==0:
            assert ('0.28' if mode=='fat' else '2.96') in page.locator('#nc-max').inner_text()
    page.select_option('#nc-vs',index=0)
    page.click('#nc-fat')

def check_both(page):
    def out(k):return page.locator('#tw-'+k).text_content()
    for k,val in [('b','-20'),('c','-5 to +10'),('a','+20')]:
        page.click('#tw-'+k)
        assert out('delta')==val+' percentage points'
    for m,x,y in [(0,0,100),(0,80,60),(0,61,100),(16,84,51),(20,40,40),(20,80,80),(1,59,92)]:
        for key,n in [('missing',m),('leave',x),('stay',y)]:
            page.locator('#tw-'+key).fill(str(n))
        assert out('l')==f'{x} / 100' and out('s')==f'{y} / 100'
        lo=min(x,y)-60
        def sign(a):return '+'+str(a) if a>0 else str(a)
        assert out('delta').split(' percentage')[0]==sign(lo)+(f' to {sign(lo+m)}' if m else '')
        assert out('answer').startswith('Both' if lo>0 else 'At least' if lo+m<0 else 'These' if lo+m==0 else 'Missing')
    page.click('#tw-a')

def check_match(page):
    sys.path.insert(0, str(Path(__file__).resolve().parent/'Match'))
    from exact import lower
    sys.path.pop(0)
    def out(k):return page.locator('#'+k).text_content()
    for i in range(21):
        page.locator('#signs').fill(str(i))
        assert page.locator('#signs-grid .matched').count()==i==int(out('sign-n'))
        assert out('match-points').split()[0]==f'{100*(2*i-20)/218:.2f}'
        lo=lower(20,2*i-20)
        hi=-lower(20,20-2*i)
        assert out('sign-range')==f'Exact 95% interval from {100*lo/218:.2f} to {100*hi/218:.2f} points'
        assert out('five').split()[0]==('Clears' if lo>10.9 else 'Falls' if hi<10.9 else 'The')
    for name,n in [('halfSigns',10),('allSigns',20),('highSigns',19)]:
        page.click('#'+name)
        assert int(out('sign-n'))==n

def check_choice(page):
    def out(k):return page.locator('#'+k).text_content()
    def verify(a,b,s):
        n=max(0,a+b-100) if s else min(a,b)
        assert [int(out(i)) for i in ('both','onlyOffer','onlyQuiet','neither')]==[n,a-n,b-n,100-a-b+n]
        assert out('lift').split()[0]==str(min(a,b)-n)
        assert page.locator('#outcomes i').count()==100
    assert page.locator('#splitChoice').text_content()=='Least overlap'
    assert page.evaluate("new Set([...document.querySelectorAll('[id]')].map(e=>e.id)).size===document.querySelectorAll('[id]').length")
    verify(50,50,False)
    page.click('#splitChoice')
    verify(50,50,True)
    page.click('#highRates')
    verify(95,94,True)
    for s in [False,True]:
        page.click('#splitChoice' if s else '#nested')
        for a,b in [(0,100),(0,0),(23,72),(100,100),(100,32),(87,44),(1,50)]:
            page.locator('#offerRate').fill(str(a))
            page.locator('#quietRate').fill(str(b))
            verify(a,b,s)
    page.click('#resetChoice')
    verify(50,50,False)

with TemporaryDirectory() as tmp, sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=edge,headless=True)
 for width in [320,390,768,1240]:
    p=b.new_page(viewport={'width':width,'height':970})
    errs=[]
    p.on("pageerror",lambda e:errs.append(str(e)))
    p.goto((site/'ida-lab.html').as_uri())
    def check():
        assert not errs,errs
        assert p.evaluate('document.documentElement.scrollWidth')<=width
    check()
    check_next_action(p)
    check_both(p)
    check_match(p)
    check_choice(p)
    check()
    # Replay both archive controls before starting the separate timed task.
    from collections import Counter
    import ast
    saved=(site.parent/'apps/ida-lab/coverage/audit.txt').read_text(encoding='utf8')
    groups=ast.literal_eval(saved.split('usable set and count ')[1].splitlines()[0])
    selectors=p.locator('#leads button')
    keys=[s.upper() for s in selectors.all_text_contents()]
    assert keys==['O1','OZ','O2','AF7','AF8']
    oldmask=31
    for i in range(32):
        mask=31^(i^(i>>1))
        if i: selectors.nth((mask^oldmask).bit_length()-1).click()
        oldmask=mask
        chosen={v for k,v in enumerate(keys) if mask&(1<<k)}
        counts=Counter()
        for names,n in groups:
            counts[frozenset(chosen.intersection(names))]+=n
        none=counts.pop(frozenset(),0)
        gain=sum(n//2 for n in counts.values())
        assert p.locator('#passgrid i').count()==109
        assert p.locator('#passgrid .ok').count()==109-none
        assert p.locator('#maxgain').text_content()==f'{gain} of 109'
        assert p.locator('#gainpoints').text_content()==f'{gain*100/109:.2f}'
        check()
    pairs=(site.parent/'apps/ida-lab/coverage/pairs.txt').read_text(encoding='utf8')
    for j,key in enumerate(['quality','gated','oracle','unfiltered']):
        p.select_option('#method',index=j)
        line=next(row.split() for row in pairs.splitlines() if row.startswith(key+' '))
        assert float(p.locator('#points').text_content().split()[0])==float(line[-1])
        assert [int(s.split()[0]) for s in p.locator('#split span').all_text_contents()]==[int(line[k]) for k in (2,4,6)]
        check()
    print(width,'OK: 32 lead sets and four comparisons against archive counts')
    for key in ['note','quiet','stay']:
        p.click('#'+key)
        assert p.locator('#dismiss').is_visible()
        p.click('#dismiss')
    p.locator('#memory').fill('60')
    assert p.locator('#tau').text_content()=='60 seconds'
    p.click('#preview')
    p.keyboard.press('Escape')
    assert 'incomplete' in p.locator('#round').text_content()
    p.click('#again')
    p.evaluate("""() => {
      window.t0=0; window.frames=[];
      Object.defineProperty(performance, "now", {value:()=>window.t0});
      window.requestAnimationFrame=(fn)=>frames.push(fn);
      window.inc=(dt)=>{t0+=dt;frames.splice(0).forEach(f=>f(t0));};
      document.getElementById("full").click();inc(16);inc(60011);
    }""")
    assert p.locator('#ratings').is_visible()
    for j in range(8):
        p.evaluate("""() => {
            document.querySelector("#ratings button").click();inc(362);
            inc(955);respond("R");inc(7055);inc(20263);
            inc(421);respond(trial.target);inc(1591);
        }""")
        check()
    assert '8 of 8' in p.locator('#prompt').text_content()
    with p.expect_download() as download:p.click('#save')
    q=Path(tmp)/str(width)
    download.value.save_as(q.with_suffix('.json'))
    record=json.loads(q.with_suffix('.json').read_text(encoding='utf8'))
    save(q,1,record)
    result=eng.export_session(eng.read_session(q,True))
    assert all(x['z'] is not None for x in result['rows']),[x['reasons'] for x in result['rows']]
    dst=q/'out.json'
    dst.write_text(json.dumps({'sessions':[result]}),encoding='utf8')
    p.set_input_files('#file',str(dst))
    p.wait_for_selector('#trial')
    p.select_option('#trial',index=6)
    assert '0.421' in p.locator('#sample').text_content()
    check()
    print(width,'OK: choice, stop, full accelerated task, download, offline dual stream replay and inspection')
    p.close()
 b.close()
