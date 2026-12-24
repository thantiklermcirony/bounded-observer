"""Verify Camera/index.html offline. Pass --browser PATH for Playwright layout tests."""
from argparse import ArgumentParser
from html.parser import HTMLParser
import json
from pathlib import Path
import sys
import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O")
sys.dont_write_bytecode = True
from check import load, match, mixed_moment

PAGE = Path(__file__).resolve().with_name("index.html")


class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.refs, self.links = {}, set(), set()
        self.payload = None
        self.reading = False

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        assert tag not in ("iframe", "link", "object") and "src" not in d
        if "id" in d:
            assert d["id"] not in self.ids
            self.ids[d["id"]] = d
        if "for" in d:
            self.refs.add(d["for"])
        if "href" in d:
            self.links.add(d["href"])
        self.reading = d.get("id") == "counts"

    def handle_data(self, data):
        if self.reading:
            self.payload = json.loads(data)
            self.reading = False


def aggregate(z):
    return z.reshape(80, 10, 80, 10).sum((1, 3))


def reference():
    audit = Audit()
    audit.feed(PAGE.read_text(encoding="utf8"))
    assert audit.refs <= set(audit.ids) and audit.links == {"README.md", "../README.md"}
    assert [int(audit.ids["split"][x]) for x in ("min","max","step","value")] == [1,79,1,40]
    assert "checked" in audit.ids["restore"]
    assert audit.ids["ind"]["aria-pressed"] == "true"
    z = load()
    data = aggregate(z)
    assert np.array_equal(data, audit.payload)
    n = z.sum()
    print(f"PASS offline page, labels, defaults and all 6400 cells from {n} recorded counts")
    r,c = z.sum(1), z.sum(0)
    ordered = match(r,c)
    reversed_ranks = match(r,c[::-1])[:,::-1]
    u,v,t = map(mixed_moment, (ordered,reversed_ranks,z))
    w = (t-v)/(u-v)
    matrices = dict(real=data, ind=aggregate(np.outer(r,c)/n),
                    asc=aggregate(ordered), desc=aggregate(reversed_ranks),
                    mix=aggregate(w*ordered+(1-w)*reversed_ranks))
    for matrix in matrices.values():
        for axis in (0,1):
            assert np.allclose(matrix.sum(axis), data.sum(axis), rtol=0, atol=2e-9)
    print("PASS four alternatives aggregated from the original 800-bin marginal lists")
    return matrices


def summary(m, s, key, restore):
    def counts(a):
        return np.array([a[:s,:s].sum(),a[:s,s:].sum(),a[s:,:s].sum(),a[s:,s:].sum()])
    a, k, i = [counts(m[tag]) for tag in ("real", key, "ind")]
    n = a.sum()
    x, y = a[:2].sum()/n, a[::2].sum()/n
    return [x,y,(a[0]-i[0])/n,*(v[1:3].sum()/n for v in (a,k,i)),*(a if restore else i)]


def layout(page):
    issues = page.evaluate("""() => {
      const box = q=>q.getBoundingClientRect();
      const bad = [...document.querySelectorAll('main,nav,section,figure,table,td,button,canvas,.plot,.lines,input,footer')]
        .filter(q=>box(q).left<-.1||box(q).right>innerWidth+.1||q.scrollWidth>q.clientWidth+1);
      for(const plot of document.querySelectorAll('.plot')){
        const q=box(plot),z=box(plot.querySelector('.heat')),k=box(plot.querySelector('.lines'));
        if(z.left!==k.left||z.top!==k.top||z.width!==k.width||z.height!==k.height||
           Math.abs(z.width-z.height)>1||z.width<110||z.bottom>q.bottom+1) bad.push(plot);
      }
      const [a,b]=document.querySelectorAll('.heat');
      if(box(a).right>=box(b).left||Math.abs(box(a).top-box(b).top)>1) bad.push(b);
      if(document.documentElement.scrollWidth>innerWidth) bad.push(document.body);
      return bad.map(q=>q.id||q.className||q.tagName);
    }""")
    assert not issues, issues


def displayed(page, matrices, s, key, restore):
    actual = page.evaluate("""() => {
       const read=id=>document.getElementById(id).textContent;
       const digits=id=>Number(read(id).replaceAll(',',''));
       return [read("time"), document.querySelector('[aria-pressed="true"]').id,
         document.getElementById('restore').checked,
         read("observed"),read("artificial"),read("indRate"),...["a","b","c","d"].map(digits)];
    }""")
    ref = summary(matrices, s, key, restore)
    assert actual[:3] == [f"{800*s:,} ps",key,restore], actual
    assert actual[3:6] == [f"{v:.2%}" for v in ref[3:6]], actual
    assert max(abs(actual[6:]-np.asarray(ref[6:]))) <= .500001
    layout(page)


def visuals(page, matrix, side):
    rgb = page.evaluate("""id=>{
       const d=document.getElementById(id).getContext("2d").getImageData(0,0,800,800).data;
       const c=[];
       for(let i=5;i<800;i+=10)for(let j=5;j<800;j+=10){
          const a=4*(800*i+j);c.push(d[a],d[a+1],d[a+2]);
       }
       return c;
    }""","map"+str(side))
    palette = np.array([[8,28,43],[22,83,107],[23,166,153],[208,241,141],[255,246,205]])
    f = 4*np.log1p(matrix)/np.log1p(1000000)
    cols = np.stack([np.interp(f,range(5),c) for c in palette.T],axis=2)
    assert np.max(abs(np.array(rgb).reshape(80,80,3)-cols)) < .500001
    assert page.evaluate("""()=>['row','col'].every(id=>{
      const pixels=j=>{const c=document.getElementById(id+j);
        return c.getContext('2d').getImageData(0,0,c.width,c.height).data;};
      const a=pixels(0),b=pixels(1);
      return a.some(v=>v>0)&&a.every((v,i)=>Math.abs(v-b[i])<=1);
    })""")


def browser(path, matrices):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        app=p.chromium.launch(executable_path=path,headless=True)
        for width in (320,390,620,880,1200):
            page=app.new_page(viewport={"width":width,"height":940},offline=True)
            errors=[]
            page.on("pageerror",lambda e: errors.append(str(e)))
            page.on("request",lambda req: None if req.url.startswith("file:") else errors.append(req.url))
            page.goto(PAGE.as_uri())
            displayed(page,matrices,40,"ind",True)
            if width==1200:
                visuals(page,matrices["real"],0)
                rows=page.evaluate("""()=>Object.keys(maps).flatMap(k=>Array.from({length:79},(_,i)=>
                    [true,false].map(t=>{const a=sample(i+1,k,t);
                    return [k,i+1,t,[a.x,a.y,a.C,a.real,a.sim,a.ind,...a.cells]]})).flat())""")
                assert len(rows)==632
                for key,s,restore,values in rows:
                    d=np.abs(np.asarray(values)-summary(matrices,s,key,restore))
                    assert max(d[:6])<1e-13 and max(d[6:])<1e-7
                print("PASS all 79 splits x 4 constructed maps x 2 covariance settings")
            for key in ("ind","asc","desc","mix"):
                page.click("#"+key)
                displayed(page,matrices,40,key,True)
                if width==1200:
                    visuals(page,matrices[key],1)
            page.uncheck("#restore")
            displayed(page,matrices,40,"mix",False)
            page.locator("#split").press("Home")
            displayed(page,matrices,1,"mix",False)
            page.check("#restore")
            page.locator("#split").press("End")
            displayed(page,matrices,79,"mix",True)
            page.click("summary")
            page.click("#reset")
            displayed(page,matrices,40,"ind",True)
            assert not errors,errors
            page.close()
            print("PASS offline charts, controls, table, layout and reset at width",width)
        print("PASS measured and four artificial colour maps, identical marginal bars")
        app.close()


if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--browser",metavar="PATH",help="optional Chromium executable for Playwright")
    args=parser.parse_args()
    matrices=reference()
    if args.browser:
        browser(args.browser,matrices)
