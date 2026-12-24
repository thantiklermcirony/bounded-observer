"""Synthetic accelerated UI integration check. Optional Python Playwright and Chromium."""
from playwright.sync_api import sync_playwright
from tempfile import TemporaryDirectory
from simulate import save
import engine as eng
import json, sys
from pathlib import Path
site=Path(__file__).resolve().parents[2]/"site"
edge=sys.argv[1] if len(sys.argv)>1 else None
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
