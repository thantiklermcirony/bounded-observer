"""Rebuild the print edition from the supplied manuscript.
Run with Python, NumPy, ReportLab, pypdf and a local installation of pdfLaTeX.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from math import pi, log, sinh
import subprocess, re, os, shutil
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from pypdf import PdfReader, PdfWriter

root=Path(__file__).resolve().parent
text=(root/'Proof.md').read_text(encoding='utf8')
tex=r"""\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern,amsmath,amssymb,graphicx,xcolor}
\usepackage[left=24mm,right=24mm,top=25mm,bottom=25mm]{geometry}
\definecolor{ink}{HTML}{143D36}
\definecolor{link}{HTML}{006451}
\definecolor{ember}{HTML}{A8411B}
\usepackage[colorlinks,urlcolor=link]{hyperref}
\hypersetup{pdftitle={An exact preparation bound for finite quantum clocks and their records},pdfauthor={Daniel John Murray}}
\pagestyle{empty}
\setlength\parindent{0pt}\setlength\parskip{6.2pt}
\newcommand{\topic}[2]{\par\vspace{2pt}{\sffamily\bfseries\color{ember}#1\hspace{8pt}}{\Large\bfseries\color{ink}#2}\par}
\newcommand{\smallhead}[1]{{\sffamily\bfseries\color{link}#1}}
\begin{document}
\fontsize{10.9}{13.65}\selectfont
\setlength{\abovedisplayskip}{6pt}\setlength{\belowdisplayskip}{6pt}
\setlength{\abovedisplayshortskip}{3pt}\setlength{\belowdisplayshortskip}{4pt}
\emergencystretch=2em
"""
parts=text.split('## ')
def process(s):
    def link(m):
        title,url=m.groups()
        return (r'\href{'+url+'}{'+title+'}') if url.startswith('https://') else title
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',link,s)
    s=re.sub(r'\*\*([^*]+)\*\*',lambda m:r'\textbf{'+m[1]+'}',s)
    s=s.replace('*joint*',r'\emph{joint}').replace('–','--').replace('’',"'")
    s=re.sub(r'\$\$(.*?)\$\$',lambda m:r'\['+m[1]+r'\]',s,flags=re.S)
    return s.replace(' · ',r' \textperiodcentered{} ')
def section(i,num):
    heading,body=parts[i].strip().split('\n',1)
    paras=[p for p in body.strip().split('\n\n') if not p.startswith('[')]
    return (r'\topic{0'+str(num)+'}{'+heading.split('. ',1)[1]+'}\n'+process('\n\n'.join(paras))+'\n\n')
abstract=parts[0].split('**Abstract.** ')[1].strip()
tex+=r"""{\fontsize{23}{25.5}\selectfont\color{ink}\bfseries An exact preparation bound for finite\\ quantum clocks and their records\par}
{\sffamily\color{ember}Daniel John Murray\quad / \quad 22 December 2026\quad / \quad Working paper\par}
"""
tex+=r'{\small\textbf{Abstract.} '+process(abstract)+'\\par}\n'
tex+=section(2,1)
tex+=r"""
\newpage
"""+section(1,2)+r"""
\smallhead{How far could a wrong spectrum pass the test?}

Take probabilities proportional to $(4,2,1)$ and proposed energies $(0,1,2+\delta)$.
Compare two strings of equal length. Let $a,c$ be the differences in the counts of the first and last levels. The first string is more probable and more expensive precisely when
$0<a-c<\delta c$. Thus $c>1/\delta$, $a\ge c+1$, and at least $a+c$ copies are needed. A string of $a$ first levels and $c$ last levels versus all middle levels attains the first violation with $c=\lfloor1/\delta\rfloor+1$ and $a=c+1$.

At $\delta=0.05$ this takes 43 copies. At $\delta=0.001$ it takes 2,003. The populations may be extremely small. No finite number of successful swap tests proves the all-copy assumption.
\newpage
"""+section(3,3)+r"""
\newpage
"""+section(4,4)+section(5,5)+r"""
\newpage
"""+section(6,6).replace('For tests that could challenge the physical identification, see Tests.','')+r"""
\smallhead{An optimal clock hidden in correlations}

Let $|u_m\rangle$ be the optimal cyclic hand. Add $N-1$ independent uniform labels $x_i$ in $\{0,\ldots,K-1\}$ with a uniform reference, and start the hand at index $\sum_i x_i\bmod K$. At step $m$ its index is $m+\sum_i x_i\bmod K$. Reading all parts recovers $m$. Losing even one label averages the hand over its full orthonormal basis. Losing the hand leaves uniform labels. Every proper subset is stationary, including between ticks.

The preparation has entropy $(N-1)\log K$. Its reference energy rises by exactly that amount, since each hand state has the same energy populations. It still attains the minimum. An uncorrelated hand alongside the same uniform labels attains it too, while showing the time on one part. This written corollary needs no entanglement.

\smallhead{A check with an independent observable}

Measure the reference populations and choose one transition as a frequency standard. For another resolved transition, compare the measured frequency ratio to the magnitude of the corresponding log-odds ratio. A discrepancy beyond the stated errors challenges the common-generator assumption. Measuring both predictions from the same fitted energies would make this comparison circular.

\smallhead{Reproducibility}

The companion archive includes the manuscript, Lean 4 sources, axiom reports, and executable numerical tests. The formal entry points are \texttt{OddsLaw.one} and \texttt{OddsLaw.joint}. The independent minimum is \texttt{Attainment.minimum}. The equality case is \texttt{OddsLaw.exactPrice}. These proofs use the spectral representation of a mixed state. The choice of equilibrium generator and the operational meaning of perfect discrimination are model inputs.

\smallhead{Related work}

{\small
P. Skrzypczyk, R. Silva and N. Brunner. \href{https://arxiv.org/abs/1412.5485}{Passivity, complete passivity and virtual temperatures}. The equilibrium comparison.

A. Connes and C. Rovelli. \href{https://arxiv.org/abs/gr-qc/9406019}{Von Neumann algebra automorphisms and the time--thermodynamics relation}. The thermal time hypothesis.

P. J. Coles et al. \href{https://arxiv.org/abs/1805.07772}{Entropic energy--time uncertainty relation}. The information needed to distinguish times.

N. Margolus. \href{https://arxiv.org/abs/2111.00297}{The maximum distinctness of physical systems}. Energy spectra and distinguishable configurations.

P. Erker et al. \href{https://arxiv.org/abs/1609.06704}{Autonomous quantum clocks}. A dissipative model with a record of ticks.\par}
\end{document}
"""

ink=HexColor('#153D36')
green=HexColor('#066955')
ember=HexColor('#B04C22')
light=HexColor('#D0DCD5')
def label(c,x,y,s,sz=9,color=ink,font="Helvetica",right=False):
    c.setFont(font,sz)
    c.setFillColor(color)
    (c.drawRightString if right else c.drawString)(x,y,s)

def layer(path,page,W,H):
    c=canvas.Canvas(str(path),pagesize=(W,H),invariant=1)
    label(c,68,H-41,'THE BOUNDED OBSERVER',9,ink,'Helvetica-Bold')
    label(c,W-68,H-41,'TIME   /   MEMORY',9,ember,'Helvetica-Bold',True)
    c.setStrokeColor(light)
    c.line(68,H-50,W-68,H-50)
    c.line(68,49,W-68,49)
    label(c,68,33,'Research in progress    /    Mathematical result in a finite model',8.4,green)
    label(c,W-68,33,str(page).zfill(2),9,ink,'Helvetica-Bold',True)
    if page==1:
        label(c,68,183,'TWELVE READINGS AT UNIT SPACING',9,green,'Helvetica-Bold')
        label(c,W-68,183,'Minimum  3.7754 nats',9,ink,'Helvetica-Bold',True)
        P=lambda k,t:log(sinh(pi/t)/sinh(pi/(k*t)))
        for i,(dial,turns) in enumerate([(4,3),(6,2),(12,1)]):
            y=154-i*23
            label(c,68,y,f'{dial} positions, {turns} '+('lap' if turns==1 else 'laps'),9)
            c.setFillColor(ember)
            c.rect(192,y-2,330,11,fill=1,stroke=0)
            c.setFillColor(green)
            c.rect(192,y-2,330*P(dial,1)/P(12,1),11,fill=1,stroke=0)
        for x,color,tag in [(192,green,'Dial'),(260,ember,'Lap record')]:
            c.setFillColor(color)
            c.rect(x,83,8,8,fill=1,stroke=0)
            label(c,x+13,83,tag,8.7)
    if page==3:
        import numpy as np
        K,s=3,.5
        xj=np.pi*(2*np.arange(K)+1-K)/K
        def mat(x,d):
            mx=x[:,None]*np.arange(1,K)
            if d: return np.c_[0*x,0*x+1,-np.sin(mx)*np.arange(1,K),np.cos(mx)*np.arange(1,K)]
            return np.c_[0*x+1,x,np.cos(mx),np.sin(mx)]
        v=np.exp(-s*xj)
        coeff=np.linalg.solve(np.vstack([mat(xj,False),mat(xj,True)]),np.r_[v,-s*v])
        x=np.linspace(-2.65,2.88,601)
        y=np.exp(-s*x)-mat(x,False)@coeff
        assert min(y)>-1e-10 and np.max(abs(v-mat(xj,False)@coeff))<1e-10
        label(c,68,184,'THREE POINTS OF CONTACT',9,green,'Helvetica-Bold')
        label(c,W-68,184,'Residual g(x) at K = 3, t = 2',9,ink,'Helvetica',True)
        def xx(z):return 68+(W-136)*(z-x[0])/(x[-1]-x[0])
        c.line(68,97,W-68,97)
        c.setStrokeColor(green)
        c.setLineWidth(1.6)
        path=c.beginPath()
        for i in range(len(x)):
            (path.lineTo if i else path.moveTo)(xx(x[i]),97+68*y[i]/max(y))
        c.drawPath(path)
        c.setFillColor(ember)
        for j,z in enumerate(xj):
            c.setFillColor(ember)
            c.circle(xx(z),97,3.2,stroke=0,fill=1)
            label(c,xx(z)-9,80,['-2.094','  0','2.094'][j],8.5)
        label(c,68,107,'0',8.5)
        label(c,68,168,f'{max(y):.3f}',8)
    if page==4:
        label(c,68,181,'FOUR POSITIONS, THREE LAPS',9,green,'Helvetica-Bold')
        label(c,W-68,181,'Same position, different joint states',9,ink,'Helvetica',True)
        for lap in range(3):
            for k in range(4):
                x=80+35*k+158*lap
                c.setFillColor((green,ember,ink)[lap])
                c.circle(x,151,11,stroke=0,fill=1)
                label(c,x-2.5,148,str(k+1),9,HexColor('#ffffff'),'Helvetica-Bold')
                label(c,x-7,121,'t'+str(4*lap+k),9)
            label(c,68+158*lap,91,'Lap '+str(lap+1),9,(green,ember,ink)[lap],'Helvetica-Bold')
    c.save()

with TemporaryDirectory() as tmp:
    work=Path(tmp)
    (work/'body.tex').write_text(tex,encoding='utf8')
    exe=shutil.which('pdflatex')
    if not exe: raise RuntimeError('Install pdfLaTeX to typeset the equations.')
    flags=['--disable-installer'] if 'miktex' in exe.lower() else []
    args=[exe,*flags,'-halt-on-error','-no-shell-escape','-interaction=nonstopmode','body.tex']
    r=subprocess.run(args,cwd=work,capture_output=True,timeout=60)
    if r.returncode: raise ValueError(r.stdout[-1500:])
    for line in r.stdout.decode('utf8',errors='ignore').splitlines():
        if 'Overfull' in line or 'Missing character' in line: print(line)
    body=PdfReader(work/'body.pdf')
    out=PdfWriter()
    for page,pg in enumerate(body.pages,1):
        layer(work/'sheet.pdf',page,float(pg.mediabox.width),float(pg.mediabox.height))
        from io import BytesIO
        pg.merge_page(PdfReader(BytesIO((work/'sheet.pdf').read_bytes())).pages[0])
        out.add_page(pg)
    out.add_metadata({'/Title':'An exact preparation bound for finite quantum clocks and their records',
                      '/Author':'Daniel John Murray'})
    out.write(root/'Clock-and-record.pdf')
    print('Pages',len(body.pages))
