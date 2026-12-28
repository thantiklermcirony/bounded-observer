"""Offline test of the seam figure. Requires Python, Playwright and Chromium."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright


def layout(p):
    bad = p.evaluate("""()=>{
      const errors=[];
      if(document.documentElement.scrollWidth>innerWidth)errors.push('page');
      for(const node of document.querySelectorAll(
         'article,section,button,header,details,.counts,.tab,.face,.hist,.legend,.buttons,.rule,.switch'))
        if(node.scrollWidth>node.clientWidth+1)errors.push(node.id||node.className||node.tagName);
      for(const chart of document.querySelectorAll('svg')){
        const b=chart.getBBox(),v=chart.viewBox.baseVal;
        if(b.x<-.01||b.y<-.01||b.x+b.width>v.width+.01||b.y+b.height>v.height+.01)
          errors.push(chart.id||'icon');
      }
      const s=document.getElementById('sheet'),w=document.getElementById('window');
      if(!state.zoom&&s.clientWidth>w.clientWidth+1)errors.push('width');
      return errors;
    }""")
    assert not bad,bad


def totals(p):
    n,counts,stats,selected = p.evaluate(
        "[state.n,mesh.totals,distribution,mesh.faces[state.selected]]")
    assert counts == {"edge":3*n,"face":4*n-2,"mid":4*n-4}
    for mode in counts:
        den = (3 if mode=="edge" else 2)*n*n
        text = p.locator("#"+mode+"s").text_content()
        assert text == f"{counts[mode]} / {den}"
    trial = stats["trials"]
    if trial==12*n*n:
        assert stats["local"]==stats["global"]==[2*n*n]*6
    else:
        assert trial==2*n*n and stats["local"].count(trial)==1
    assert stats["miss"]*n*n==trial*(2*n-1)
    assert sum(stats["global"])==sum(stats["local"])==trial
    for values,sel in [("p","#wanted"),("h","#given")]:
        seq=" < ".join("ABC"[i] for i in sorted(range(3),key=lambda i:selected[values][i]))
        assert p.locator(sel).text_content()==seq
    return selected


def exhaustive(p):
    # All directions and leading axes, all shifts for n up to five.
    cases = p.evaluate("""()=>{
      let tests=0;
      for(let n=3;n<=16;n++)for(let k=0;k<6;k++)for(let rev of [false,true]){
        const limit=n<=5?n:2;
        for(let i=0;i<limit;i++)for(let j=0;j<limit;j++){
          const opt={n,k,x:i,y:j,reverse:rev}, m=model(opt);
          const {edge,face,mid}=m.totals;
          if(edge!==3*n||face!==4*n-2||mid!==4*n-4)throw Error('count');
          if(m.faces.length!==2*n*n||m.edges.length!==3*n*n)throw Error('size');
          if(m.faces.filter(f=>f.face&&!f.mid).length!==2)throw Error('reversal');
          const theta=k*Math.PI/3;
          const projection=([i,j])=>(i+j/2)*Math.cos(theta)+j*Math.sqrt(3)/2*Math.sin(theta);
          const h=m.map.height;
          for(const e of m.edges){
            const local=Math.sign(projection(e.b)-projection(e.a));
            const global=Math.sign(h(e.b)-h(e.a));
            if(local!==e.local||global!==e.actual||e.bad!==(global!==local))throw Error('edge');
          }
          for(const f of m.faces) {
            const target=order(f.v.map(projection));
            const got=order(f.v.map(h));
            if(f.goal!==target||f.got!==got||f.mid!==(target[1]!==got[1]))throw Error('rank');
          }
          for(const [a,b] of basis){
            if(h([i+n+a,j+b])!==h([i+a,j+b+n]))throw Error('border');
          }
          tests++;
        }
      }
      return tests;
    }""")
    print(cases,"assignments passed at n = 3 through 16. Six directions, both axis choices,")
    print("periodic heights, Euclidean projection signs, full rankings, middle labels and counts.")


def test():
    with sync_playwright() as pw:
        cfg = {"headless": True}
        if os.getenv("BROWSER_PATH"):
            cfg["executable_path"] = os.environ["BROWSER_PATH"]
        b = pw.chromium.launch(**cfg)
        p = b.new_page(offline=True)
        errors = []
        p.on("pageerror",lambda e: errors.append(str(e)))
        p.on("request",lambda r: errors.append(r.url) if not r.url.startswith("file:") else None)
        p.goto(Path(__file__).resolve().with_name("index.html").as_uri())
        exhaustive(p)
        for width in (320,375,540,768,810,960,1200):
            p.set_viewport_size({"width":width,"height":900})
            p.reload()
            assert totals(p)["mid"]
            layout(p)
            p.locator("#right").click()
            assert p.locator("#degrees").text_content()=="60°"
            p.locator("#left").click()
            for i in ("one","two"):
                old = p.locator("#sheet").inner_html()
                p.locator("#"+i).press("ArrowRight")
                assert old!=p.locator("#sheet").inner_html()
            p.locator("#swap").click()
            p.locator("#height").click()
            assert p.evaluate("state.heights && state.reverse")
            p.locator("#arrow").click()
            for mode in ("edge","face","mid"):
                p.locator(f'[data-mode="{mode}"]').click()
                p.locator("#match").click()
                assert not totals(p)[mode]
                p.locator("#next").click()
                assert totals(p)[mode]
                layout(p)
            p.locator("#keep").click()
            totals(p)
            assert p.evaluate("distribution.trials===2*state.n*state.n")
            p.locator("#forget").click()
            p.locator("#size").press("End")
            totals(p)
            layout(p)
            p.locator("#zoom").click()
            assert p.evaluate("state.zoom && document.querySelectorAll('#sheet text').length===289")
            layout(p)
            p.locator("#zoom").click()
            p.locator("#size").press("Home")
            totals(p)
            p.locator("#sheet").scroll_into_view_if_needed()
            x,y = p.evaluate("""()=>{
              const el=document.querySelector('[data-face="1"]'), b=el.getBoundingClientRect();
              return [b.x+b.width/2,b.y+b.height/3];
            }""")
            p.mouse.click(x,y)
            assert p.evaluate("state.selected===1")
            p.locator("summary").click()
            layout(p)
            print(width,"px passed. Cuts, direction, arrow view, face selection, zoom, rank charts and layout.")
        assert not errors,errors
        print("Offline Chromium passed with no external requests or page errors.")
        b.close()


if __name__=="__main__":
    test()
