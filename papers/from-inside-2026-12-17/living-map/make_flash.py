"""Reckons a flash of light in an even web with three ways across, and writes how_light_gets_round.html."""
import json
import numpy as np
from check_three_ways import after_ticks
LAST, N = 20, 64; CODE = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"


def flash(width):
    pages, beyond = [], []
    for T in range(LAST + 1):
        p = 0
        for spin in ((1, 0, 0, 0), (0, 1, 0, 0)): X, psi, _ = after_ticks(N, T, 0, width, spin=spin); p = p + (abs(psi) ** 2).sum(-1) / 2
        beyond.append(round(float(p[np.linalg.norm(X, axis=-1) > T + 1 + 3 * width].sum()), 4)); r = range(-LAST - 4, LAST + 5)
        cut = np.sqrt(np.array([[p[i % N, i % N, z % N] for i in r] for z in r[::-1]])); pages.append("".join(CODE[int(round(x))] for x in (cut / cut.max() * 61).ravel()))
    return {"pages": pages, "beyond": beyond}


PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>How light gets round</title>
<style>
:root{--bg:#f7f7f4;--ink:#1c1d21;--dim:#62656d;--line:#d3d4cd;--me:#b4530f;--you:#1f5fae}
@media(prefers-color-scheme:dark){:root{--bg:#131519;--ink:#eceded;--dim:#a0a4ad;--line:#343841;--me:#f0a05a;--you:#7db4f5}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif}
main{max-width:760px;margin:0 auto;padding:24px 20px 40px}h1{font-size:26px;margin:0 0 4px;line-height:1.2}p{margin:0 0 12px}.dim{color:var(--dim)}
#say{font-size:18px;font-weight:600;min-height:54px;margin:12px 0 8px}canvas{width:100%;max-width:640px;display:block;margin:0 auto 10px}
fieldset{border:0;padding:0;margin:0 0 8px;display:flex;flex-wrap:wrap;gap:6px 18px}fieldset label{display:flex;gap:8px;align-items:center}input{accent-color:var(--you)}
label.s{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:0 0 10px}input[type=range]{width:240px}
.key{display:flex;flex-wrap:wrap;gap:6px 22px;margin:0 0 14px}.key span::before{content:"";display:inline-block;width:26px;margin-right:8px;vertical-align:middle;border-top:3px solid var(--c)}.key .cut::before{border-top-style:dashed}
table{border-collapse:collapse;margin:0 0 14px;width:100%}th,td{text-align:left;padding:6px 12px 6px 0;border-bottom:1px solid var(--line);font-weight:400}thead th{color:var(--dim)}td{font-variant-numeric:tabular-nums}.wide{overflow-x:auto}
</style></head><body><main>
<h1>How light gets round</h1>
<p class="dim">An even web with three ways across, and the same law at every place. In a tick everything goes one door or none along each way. So by the web's own before and after, news may be anywhere in a cube. Here is a flash of light in the middle, in a cut that goes through four corners of that cube.</p>
<fieldset><label><input type="radio" name="f" value="sharp">Flash from one single place</label><label><input type="radio" name="f" value="soft" checked>Flash from a few places</label></fieldset>
<label class="s" for="t"><span id="lt"></span><input id="t" type="range" min="0" max="LAST" value="14"></label>
<div id="say" aria-live="polite"></div>
<canvas id="k" width="1280" height="960" role="img" aria-label="Where the flash is, with the cube it could be in and the ball that it fills"></canvas>
<p class="dim">A flash from a few places starts about five doors wide, so its ring is as wide. A flash from one single place is made of every kind of wave, fast-turning ones too. It is ragged, but it keeps to the ball.</p>
<div class="key dim"><span class="cut" style="--c:var(--dim)">the cube: where news could be</span><span style="--c:var(--me)">the ball: one door in a tick, alike in all directions</span></div>
<p class="dim"><strong>What is proved</strong> (<code>AllRound.lean</code>): no wave of light outruns the ball, if it turns by less than a quarter from door to door. And light that turns little in a tick goes nearly as fast in every direction (<code>light_goes_nearly_alike</code>). What differs goes by the square of that turn. Nobody put the ball in.</p>
<p class="dim"><strong>A body in this web</strong> keeps Einstein's time by its own wave, whichever way it goes, up to a bound that shrinks with the third power of its turn in a tick (<code>a_body_keeps_its_own_time</code>). Its clock over Einstein's, for a body that turns by 0.1 in a tick at rest:</p>
<div class="wide"><table><thead><tr><th>Speed</th><th>0.38</th><th>0.66</th><th>0.83</th><th>0.92</th></tr></thead><tbody>ROWS</tbody></table></div>
<p class="dim"><strong>What is put in:</strong> the web, with its three ways. Such walks are well known, from Succi and Benzi, Bialynicki-Birula, Meyer, and Arrighi, Nesme and Forets. The shade shows the root of how much light there is, so that faint light can be seen.</p>
</main><script>
const D=DATA,C='CODE',H=LAST+4,W=2*H+1,$=i=>document.getElementById(i),cx=$('k').getContext('2d');
function draw(){const f=D[document.querySelector('input[name=f]:checked').value],T=+$('t').value,q=f.pages[T],css=n=>getComputedStyle(document.documentElement).getPropertyValue(n).trim(),S=1280/(W*Math.SQRT2),X=i=>640+i*Math.SQRT2*S,Y=z=>480-z*S;
 cx.clearRect(0,0,1280,960);cx.fillStyle=css('--you');for(let r=0;r<W;r++)for(let c=0;c<W;c++){const a=C.indexOf(q[r*W+c])/61;if(a>.012){cx.globalAlpha=a;cx.fillRect(X(c-H-.5),Y(H-r+.5),S*Math.SQRT2+.6,S+.6)}}cx.globalAlpha=1;
 cx.lineWidth=3;cx.strokeStyle=css('--dim');cx.setLineDash([12,9]);cx.strokeRect(X(-T-.5),Y(T+.5),(2*T+1)*Math.SQRT2*S,(2*T+1)*S);cx.setLineDash([]);cx.strokeStyle=css('--me');cx.beginPath();cx.arc(640,480,(T+.5)*S,0,7);cx.stroke();
 $('lt').textContent=`After ${T} tick${T===1?'':'s'}`;const b=f.beyond[T],pc=b<.001?'less than 1 in 1,000':Math.round(b*1000)+' in 1,000';$('say').textContent=T===0?'The flash has just begun.':`News could be anywhere in the cube. Beyond the ball and a small margin there is ${pc} of the light.`}
document.querySelectorAll('input').forEach(i=>i.oninput=draw);matchMedia('(prefers-color-scheme:dark)').onchange=draw;draw();
</script></body></html>
"""

if __name__ == "__main__":
    from check_three_ways import DIRS, speed, turn, wave_for
    rows = ""
    for name, n in DIRS.items():
        if name == "anyhow": continue
        r = []
        for v in (.38, .66, .83, .92): k = wave_for(.1, n, v); u = speed(.1, k); r.append("<td>%.4f</td>" % ((turn(.1, k) - k @ u) / (.1 * np.sqrt(1 - u @ u))))
        rows += "<tr><th>%s</th>%s</tr>" % ({"along a way": "Along a way", "between two": "Between two ways", "between three": "Between all three"}[name], "".join(r))
    data = {"sharp": flash(0), "soft": flash(1.5)}; print("beyond the ball:", data["sharp"]["beyond"][1::4], data["soft"]["beyond"][1::4])
    html = PAGE.replace("ROWS", rows).replace("DATA", json.dumps(data)).replace("'CODE'", "'%s'" % CODE).replace("LAST", str(LAST)); open("how_light_gets_round.html", "w", encoding="utf-8", newline="\n").write(html); print(len(html) // 1024, "KB")
