"""Offline checks for Return.html using local Carrier and Lifetime calculations.
Python 3.10+, NumPy, SciPy and Playwright with a compatible browser.
Use --images to record optional local screenshots in temp.
"""
from pathlib import Path
import math
import cmath
import sys
import os
import shutil

root = Path(__file__).resolve().parent
for package in ('page-deps','test-deps'):
    if (root.parent / package).is_dir():
        sys.path.insert(0, str(root.parent / package))
import numpy as np
from playwright.sync_api import sync_playwright
from carrier import tick
from lifetime import reference, exact

MODES = ['intact','flip','swap','restore','wrong_action','rescue']


def explicit(b, mode, side):
    # Follow an initially delocalized payload including the outgoing bus,
    # two flags, waits, the loading command and the full junction.
    payload = np.array([.6,.8j])
    z = np.zeros((118,2,2,2),complex)
    z[-1,0,side,:] = payload
    z = tick(z,b,b)
    if mode in ('flip','rescue'):
        z = z[:,::-1].copy()
    if mode in ('swap','restore'):
        z = z.swapaxes(1,2).copy()
    if mode == 'restore':
        z = z.swapaxes(1,2).copy()
    out = []
    for _ in range(101):
        assert np.isclose(np.vdot(z,z),1)
        out.append(np.sum(abs(z[:10])**2,axis=(1,2,3)))
        z = tick(z,b,None,mode in ('wrong_action','rescue'))
    return np.array(out)


def verify_experiments(page):
    cases = page.evaluate("""()=>[0,1].flatMap(setting=>
        modeNames.map(name=>({setting,name,sim:experiment(setting,name)})))""")
    assert {(r['setting'],r['name']) for r in cases} == {
        (b,m) for b in range(2) for m in MODES}
    for case in cases:
        b, mode, data = case['setting'], case['name'], case['sim']
        slots = (explicit(b,mode,0)+explicit(b,mode,1))/2
        np.testing.assert_allclose(slots,data['slots'],rtol=0,atol=3e-14)
        survival = slots.sum(axis=1)
        np.testing.assert_allclose(survival,data['P'],rtol=0,atol=3e-14)
        np.testing.assert_allclose(-np.diff(np.r_[1,survival]),data['lost'],rtol=0,atol=3e-14)
        lim = .5 if mode=='swap' else float(mode in ('intact','restore','rescue'))
        assert lim == data['limit']
        miss = np.asarray(exact(4,5,100),float)
        np.testing.assert_allclose(lim+(1-lim)*miss,data['P'],rtol=0,atol=2e-14)
    print('Verified 12,120 slot probabilities and all 1,212 inside and exit values,',
          'including both alternatives of a fair swap.')
    # Exercise the visible map, timeline and table in addition to numerical data.
    rendered = page.evaluate("""()=>{
      const seen=[];
      for (const setting of [0,1])for(const name of modeNames){
        b=setting;mode=name;configure();
        for(let tick=0;tick<=100;tick++){
          move(tick);
          const shown=Array.from(el('slotValues').querySelectorAll('.slotrow')).slice(1)
            .flatMap(row=>Array.from(row.children).slice(1).map(x=>x.textContent));
          if(shown.some((v,k)=>v!==pct(exp.slots[t][k])))throw Error('Slot label');
          if(nodes.some((v,k)=>!v.querySelector('.arc').getAttribute('stroke-dasharray')
            .startsWith(String(exp.slots[t][k])+' ')))throw Error('Slot arc');
          if(el('survival').textContent!==pct(exp.P[t])||el('escaped').textContent!==pct(1-exp.P[t]))
            throw Error('Mass label');
          seen.push(+el('raw').textContent.split(' = ')[1]);
        }
      }
      b=0;mode='flip';t=4;configure();return seen;
    }""")
    np.testing.assert_allclose(rendered,[v for c in cases for v in c['sim']['P']],
                               rtol=0,atol=5.01e-9)
    print('All time steps also checked against the slot arcs, labels and readouts.')


def verify_alternatives(page):
    # Independent arithmetic in physical slots, without the renewal formula.
    cases = [(n,m,180,180) for n in range(1,25) for m in range(1,25)]
    cases += [(4,12,180,181),(5,7,154,38),(24,23,0,1)]
    cases += [(1+(i*17)%24,1+(i*13)%24,i,(i*11)%360) for i in range(360)]
    vals = page.evaluate("""rows=>rows.map(c=>{
        const v=run(...c);return [v.P,v.limit,v.mean,v.delta,v.period];
    })""",cases)
    for (n,m,alpha,beta),(timeline,limit,mean,delta,period) in zip(cases,vals,strict=True):
        A = cmath.exp(1j*math.radians(alpha))
        B = cmath.exp(1j*math.radians(beta))
        expected_mean, expected_limit = reference(n,m,.5,A,B)
        assert abs(limit-expected_limit)<1.e-11
        if expected_mean is None:
            assert mean is None and delta==0
        else:
            assert math.isclose(mean,expected_mean,rel_tol=1.e-10),(n,m,alpha,beta,mean,expected_mean)
        assert period==math.lcm(n,m)
        l,r = [1/math.sqrt(2)]+[0j]*(n-1), [1/math.sqrt(2)]+[0j]*(m-1)
        for survival in timeline:
            inside = sum(abs(u)**2 for u in l+r)
            assert abs(inside-survival)<3.e-13
            entry = (l[-1]*A+r[-1]*B)/2
            l,r=[entry]+l[:-1],[entry]+r[:-1]
    print('Verified',len(cases),'custom timing and phase combinations through tick 100,',
          'including limiting fractions and mean exit times.')


def screen(page,width):
    assert page.evaluate('document.documentElement.scrollWidth') <= width
    bad=page.evaluate("""()=>[...document.querySelectorAll(
     'h1,h2,p,button,summary,details,.digits div,.controls,.slotrow,.keys,.dials,.state,header,.lab')]
     .filter(e=>e.clientWidth && e.scrollWidth>e.clientWidth+2)
     .map(e=>[e.tagName,e.id,e.className,e.clientWidth,e.scrollWidth])""")
    assert not bad,(width,bad)
    boxes=page.evaluate("""()=>['network','trace','altChart'].map(id=>{
        const e=el(id),v=e.viewBox.baseVal;
        if(e.clientWidth===0)return [];
        const b=e.getBBox();
        return [b.x,b.y,v.width-(b.x+b.width),v.height-(b.y+b.height)];
    })""")
    assert all(min(x,default=0)>=-1 for x in boxes),(width,boxes)


def shot(page,width,name):
    if '--images' in sys.argv and width in (1280,390):
        folder=root/'temp'
        folder.mkdir(exist_ok=True)
        page.screenshot(path=str(folder / f'return-{name}-{width}.png'),full_page=True)


def exercise(page,width):
    def click(s):
        page.locator(s).click()
    def check(**kwargs):
        for ident,want in kwargs.items():
            actual=page.locator('#'+ident).text_content()
            assert actual==want,(width,ident,actual,want)
    def mode(m):
        click(f'[data-mode="{m}"]')
    def at(t):
        click(f'[data-t="{t}"]')
    screen(page,width)
    check(timeLabel='Tick 4',survival='75%',escaped='25%',limit='0%',flag='1',rule='1',
          nLabel='4 ticks',mLabel='5 ticks',leftMass='12.5%',rightMass='62.5%')
    shot(page,width,'opening')
    at(3)
    check(survival='100%')
    click('#next')
    check(survival='75%')
    click('#prev')
    page.locator('#tick').focus()
    page.keyboard.press('ArrowRight')
    check(escaped='25%')
    at(24)
    check(survival='24%')
    mode('intact')
    check(survival='100%',limit='100%',flag='0')
    mode('flip')
    at(100)
    check(survival='3%',limit='0%')
    mode('swap')
    check(survival='51.5%',limit='50%',flag='0 or 1',mLabel='4 or 5 ticks')
    click('#expand')
    assert page.locator('.slotrow').count()==3
    mode('restore')
    check(survival='100%',limit='100%',flag='0')
    mode('wrong_action')
    check(survival='3%',limit='0%',flag='0',rule='0')
    mode('rescue')
    check(survival='100%',limit='100%',flag='1',rule='0')
    click('[data-b="1"]')
    check(survival='100%',limit='100%',flag='0',rule='0',nLabel='5 ticks',mLabel='5 ticks')
    mode('swap')
    at(4)
    check(survival='87.5%',escaped='12.5%',limit='50%')
    plot=page.locator('#trace')
    pt=plot.evaluate("""e=>({x:e.clientWidth*(58+4.06*50)/480,y:e.clientHeight/2})""")
    if width<=390:
        plot.tap(position=pt)
    else:
        plot.click(position=pt)
    check(timeLabel='Tick 50')
    click('#advanced summary')
    check(altLimit='50%',altMean='∞')
    click('[data-case="4,12,180,181"]')
    check(altLimit='0%')
    click('[data-case="4,5,180,180"]')
    check(altLimit='0%',altMean='20.25',altLast='3%')
    click('[data-case="5,7,180,180"]')
    check(altLimit='16.67%',altMean='∞')
    page.locator('#m').select_option('5')
    check(altLimit='100%')
    click('[data-case="4,12,180,180"]')
    click('#methods summary')
    shot(page,width,'explore')
    screen(page,width)
    if width==1280:
        at(100)
        click('#play')
        page.wait_for_function('t>=1 && t<5',timeout=2400)
        click('#play')
        assert page.evaluate('timer===null')
        page.evaluate('move(99)')
        click('#play')
        page.wait_for_function('t===100 && timer===null',timeout=2400)


def launch(play):
    options=[os.environ.get('RETURN_BROWSER'),shutil.which('chromium'),
             shutil.which('google-chrome'),shutil.which('msedge'),
             r'C:\Program Files\Google\Chrome\Application\chrome.exe',
             r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
             '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
    exe=next((s for s in options if s and Path(s).is_file()),None)
    return play.chromium.launch(headless=True,executable_path=exe)


def main():
    if not __debug__:
        raise SystemExit('Enable assertions.')
    errors,network=[],[]
    with sync_playwright() as play:
        browser=launch(play)
        try:
            widths=(1280,1000,800,730,390,360,320)
            for width in widths:
                p=browser.new_page(viewport=dict(width=width,height=880),offline=True,has_touch=width<=390)
                p.on('pageerror',lambda e:errors.append(str(e)))
                p.on('request',lambda r:network.append(r.url) if not r.url.startswith('file:') else None)
                p.goto((root/'Return.html').as_uri())
                if width==1280:
                    verify_experiments(p)
                    verify_alternatives(p)
                exercise(p,width)
                p.close()
            assert not errors and not network,(errors,network)
            print('Offline interaction checks passed at widths',widths)
        finally:
            browser.close()


if __name__=='__main__':
    main()
