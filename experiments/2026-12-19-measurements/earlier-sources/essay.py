from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from math import log,sqrt
from pathlib import Path
import re
for face,file in [('R','calibri'),('B','calibrib'),('I','calibrii'),('G','georgia'),('GB','georgiab'),('M','consola'),('S','seguisym')]:
    pdfmetrics.registerFont(TTFont(face, 'C:/Windows/Fonts/'+file+'.ttf'))
W,H=620,842
L=45; R=W-L; CW=R-L
c=canvas.Canvas('outputs/When-AI-Exposes-the-Euclidean-Error.pdf',pagesize=(W,H),pageCompression=1)
c.setTitle('When would AI expose the Euclidean error?')
c.setAuthor('OpenAI Codex | Independent analysis of The Bounded Observer')
ink='#122C38'; teal='#006B61'; gold='#AB4824'; soft='#E4F3ED'; pale='#F2F5F4'; faint='#D6DEDD'; sub='#425967'; white='#FFFFFF'; amber='#FFF0DF'
def color(s):return HexColor(s)
def box(x,y,w,h,fill):
    c.setFillColor(color(fill)); c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def ln(x,y,x2,y2,col=faint,w=.7):
    c.setStrokeColor(color(col));c.setLineWidth(w);c.line(x,H-y,x2,H-y2)
def dot(x,y,r,col):
    c.setFillColor(color(col)); c.circle(x,H-y,r,fill=1,stroke=0)
def text(x,y,t,f='R',s=12,col=ink,align='left'):
    w=pdfmetrics.stringWidth(t,f,s)
    start=x-(w if align=='right' else w/2 if align=='center' else 0)
    if start<24 or start+w>W-24:print('OUT',page,round(start),round(start+w),t[:80])
    c.setFillColor(color(col));c.setFont(f,s);c.drawString(start,H-y,t)
    return w
def para(x,y,w,t,f='R',s=12.3,lead=15.6,col=ink):
    lines=simpleSplit(t,f,s,w)
    for line in lines:
        text(x,y,line,f,s,col);y+=lead
    return y
def eyebrow(x,y,t,col=teal):
    text(x,y,t.upper(),'B',10,col)
def title(y,t):
    z=min(29,CW*29/pdfmetrics.stringWidth(t,'G',29))
    text(L,y,t,'G',z)
def section(y,t):
    text(L,y,t,'B',16,ink)
def link(x,y,t,url,s=10.2):
    w=text(x,y,t,'B',s,teal)
    ln(x,y+2,x+w,y+2,teal,.4)
    c.linkURL(url,(x,H-y-3,x+w,H-y+10),relative=0,thickness=0)
    return x+w
def sources(y,refs,x=L):
    for t,url in refs:
        if x+pdfmetrics.stringWidth(t,'B',10.2)>R:
            print('refwrap',page,t); y+=15;x=L
        x=link(x,y,t,url)+17
    return y
def band(y,h,head,t,w=CW,s=12.1):
    box(L,y,w,h,soft);box(L,y,3,h,teal)
    eyebrow(L+14,y+19,head)
    end=para(L+14,y+38,w-28,t,'R',s,15)
    if end-10>y+h:print('band overflow',page,head,end-10,y+h)
def base(p,name,heading,deck):
    global page
    page=p
    c.bookmarkPage(str(p));c.addOutlineEntry(heading,str(p))
    text(L,32,'THE BOUNDED OBSERVER    /    RESEARCH BRIEF','B',9.4,ink)
    text(R,32,'18 DEC 2026     /     '+str(p).zfill(2),'M',9.1,sub,'right')
    ln(L,44,R,44,ink,1)
    eyebrow(L,71,name)
    title(107,heading)
    yy=para(L,135,CW,deck,'R',14,17.5,sub)
    if yy>190:print("deck",p,yy)
    ln(L,800,R,800)
    text(L,819,'Independent analysis   /   Underlined sources open online','R',9.6,sub)
    text(R,819,f'{p}   /   9','M',9,sub,'right')
def end():c.showPage()
def row(y,heading,t,refs):
    ln(L,y-17,R,y-17);text(L,y+4,heading,'B',15)
    a=para(L,y+24,CW,t,'R',12.2,15.25)
    return sources(a+3,refs)
rev='1c350795c422bc8b0420c412655bf721eb0c04a5'
repo='https://github.com/thantiklermcirony/bounded-observer'
def gh(p):return repo+'/blob/'+rev+'/'+p
def docs(p):return gh('docs/'+p+'.md')
def inside(p):return gh('papers/from-inside-2026-12-17/'+p+'.md')
def one(p):return gh('papers/one-law-2026-12-17/'+p+'.md')
def ar(n):return 'https://arxiv.org/abs/'+n
def pm(n):return 'https://pubmed.ncbi.nlm.nih.gov/'+n+'/'
def nat(n):return 'https://www.nature.com/articles/'+n
echo=gh('observatory/echo/README.md')
euclid='https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6963978'
cell=gh('experiments/2026-12-cell-screens/README.md')
longchang='https://arxiv.org/html/2610.37649v1'
discover='https://arxiv.org/html/2605.26087v1'
molecule='https://arxiv.org/html/2510.19550v1'
matter='https://www.microsoft.com/en-us/research/blog/advancing-ai-for-materials-with-mattersim-experimental-synthesis-faster-simulation-and-multi-task-models/'

base(1,'01   /   Conditional forecast','When would AI expose the Euclidean error?',
     'Assume Daniel John Murray’s picture is right. The Euclidean error arises when scientists add readings on a bounded scale without testing how the underlying changes combine. An AI can catch it when it chooses what to measure next.')
box(L,193,CW,116,ink)
text(L+17,216,'THE DECISION THAT CHANGES THE SCIENCE','B',10,'#9DDFCB')
para(L+17,243,CW-36,'Two explanations predict every reading the AI can obtain. Can it say which new action would separate them, what each would predict, and when the difference should appear?', 'G',16.4,22.5,white)
section(341,'Three discoveries could happen years apart')
def intro(y,n,t,desc):
    text(L,y,n,'M',13,gold)
    text(L+38,y,t,'B',14.5)
    return para(L+38,y+19,CW-38,desc,'R',12.4,15.6)
print('intro',intro(371,'01','A reading can be the wrong unit for addition.',
      'After learning each change separately, an agent predicts their combination. A reliable miss away from the endpoints can expose a bad scale. A different rule must then predict new combinations, including where the old approximation still works.'))
print('intro',intro(451,'02','A record can omit the difference that matters.',
      'A longer history helps if the observer forgot something. If two cases have identical histories for every permitted test, only additional access can help. A finite network below illustrates exactly when that distinction becomes visible.'))
print('intro',intro(531,'03','The rules of observation might constrain physical law.',
      'The strongest claim would connect motion, measured distance and boundary information in one physical system. The present programme makes that link conditional. A new result must distinguish it from existing physics or earn preference through a demonstrably simpler derivation.'))
band(620,92,'My forecast',
     'AI agents and quantum instruments are closest to exposing a limit of access. Controlled composition tests are closest to isolating the scale error. Gravity is the hardest step. The likely order follows what each team can vary and verify, with no defensible calendar date for the final step.')
para(L,737,CW,'The report treats the hypothesis as a premise for forecasting. The field results are public reports. The network calculations are independent model checks. No company adoption or physical discovery is assumed.','I',11.5,14.2,sub)
sources(782,[('Murray on measurement',euclid),('The Bounded Observer',repo),('18 December corrections',inside('CORRECTIONS')),('Open questions',inside('WHAT_IS_LEFT'))])
end()

base(2,'02   /   What the error would look like','The second change is the first test',
     'Suppose two actions each produce the same fractional effect e from baseline. Measurements of the actions alone cannot tell us how they combine. One pair can already contradict raw addition.')
def chart(y):
    # Combined response vs equal single response
    x0=L+31; x1=R-8; h=134; y0=y+h
    X=lambda v:x0+(x1-x0)*v/.8
    Y=lambda v:y0-h*v
    for i in (0,.25,.5,.75,1):
        ln(x0,Y(i),x1,Y(i));text(x0-6,Y(i)+3,f'{100*i:.0f}%','M',8.5,sub,'right')
    for i in (0,.2,.4,.6,.8):
        text(X(i),y0+15,f'{i:.1f}','M',9,sub,'center')
    ln(X(.4),y,X(.4),y0,sub,.7)
    funcs=[(lambda e:min(1,2*e),gold),(lambda e:2*e-e*e,teal),(lambda e:2*e/(1+e),ink)]
    for j,(fun,col) in enumerate(funcs):
        p=c.beginPath();p.moveTo(x0,H-y0)
        for k in range(1,161):
            v=k*.005;p.lineTo(X(v),H-Y(fun(v)))
        c.setLineWidth(1.9);c.setStrokeColor(color(col))
        if j==0:c.setDash([5,2])
        if j==2:c.setDash([2,2])
        c.drawPath(p); c.setDash()
        dot(X(.4),Y(fun(.4)),3.4,col)
    text(x0,y-13,'COMBINED EFFECT','B',9,sub)
    text(x1,y0+32,'EFFECT OF EACH ACTION','B',9,sub,'right')
chart(212)
for j,(label,value,formula,col) in enumerate([('Raw sum, capped at 1','80.0%','min(1, 2e)',gold),('Independent action','64.0%','2e − e²',teal),('Addition of odds','57.1%','2e / (1 + e)',ink)]):
    x=L+j*180
    box(x,393,169,76,pale)
    text(x+10,412,label,'B',11.4,col)
    text(x+10,435,value,'G',17,col)
    text(x+10,456,formula,'R',12.3,col)
section(498,'All three agree on one 40% effect')
print('p2',para(L,519,CW,'Their pair predictions diverge even though none hits the ceiling. Under independence each action removes a fraction of what remains, so negative log remaining fraction adds. In the third model the odds e/(1−e) add. It is a specific simplified model. The range [0, 1] alone chooses neither.'))
print('p2',para(L,588,CW,'For equal effects, the gap between the two smooth curves is e²(1−e)/(1+e). Its interior maximum occurs at e = (√5−1)/2, about 61.8%, and is 9.02 percentage points. This is the best separation in raw units for this comparison. Different noise or costs can move the best experimental setting.'))
band(645,97,'When a miss counts',
     'Fix the baseline, time window and uncertainty before seeing pairs. Require a replicated discrepancy larger than measurement error and the chosen practical tolerance. Test a proposed replacement on unseen pairs and triples. If reversing the order changes the result reproducibly, a single additive scale for those fixed actions cannot suffice.')
sources(772,[('Murray, Lawful Coordinates',euclid),('Scalar assumptions',docs('4-chart')),('Composition and limits',gh('papers/capstone/01_law.md')),('Reported failures',docs('claims'))])
end()
base(3,'03   /   Independent calculation','The first difference appears at tick five',
     'Murray’s 14-site network has two listening stations. Each reaches nine sites within two steps. Six links leave A’s neighbourhood and four leave B’s. A listener restricted to ordinary local echoes cannot tell which station it occupies.')
section(208,'With the original instrument, waiting never works')
print('p3',para(L,229,CW,'I reconstructed the walk with exact integers. All 25 entries of the local return matrix match at ticks 0 to 69. Both stations read the same 70-dimensional evolution, so the same matrix recurrence extends the equality forever. This statement concerns the specified single-excitation experiment.'))
section(296,'Now allow one marked link per run')
para(L,317,CW,'Reset, give one link a quarter-turn phase on each crossing, then compare the return with the unmarked run. Repeat across all 24 links. Discard link identities and count when each first alters the uniform return. A tick measures time within a run. The scan takes many runs.')
xcols=[L+13,L+115,L+194,L+273,L+352,L+435]
box(L,373,CW,88,pale)
box(xcols[3]-24,373,48,88,soft);box(xcols[4]-24,373,48,88,amber)
for idx,vals in enumerate([['Tick','2','4','5','6','7–9'],['Station A','2','8','2','6','6'],['Station B','2','8','3','4','7']]):
    for j,v in enumerate(vals):
        text(xcols[j],393+idx*27,v,'B' if not idx or not j else 'M',11.6 if not idx else 12.6,teal if j==3 else gold if j==4 else ink,'center' if j else 'left')
ln(L,401,R,401)
text(L,477,'Numbers of links first detected. No link first changes the signal at ticks 0, 1 or 3. The last column combines three ticks.','I',10.5,sub)
section(507,'What the fifth tick tells the observer')
print('p3',para(L,528,CW,'A link within the second shell takes two steps out, one across and two back. Those sideways links number two at A and three at B. Count the available ends of links in that shell. Each of its six sites has three real links. Eight ends lead inward and each sideways link uses two more.'))
box(L,578,CW,39,ink)
text(W/2,603,'Outgoing links  =  6 × 3  −  8  −  2 × sideways links','G',14.4,white,'center')
print('p3',para(L,640,CW,'That predicts six for A and four for B. At tick six the crossing links themselves appear. This timing applies to the anonymous counts under the specified scan. Other instruments can have different timing.'))
band(679,80,'A control that breaks the shortcut',
     'Move link X2–X6 to X6–X7 and leave a wall at X2. The onset counts at A through tick five stay the same, yet five links now cross. The full amplitudes change. Without the shell degree information, early counts alone cannot fix the boundary.')
sources(782,[('Graph and protocol',echo),('Original walk implementation',gh('observatory/echo/walk.py')),('Assumptions behind distance',docs('assumptions'))])
end()
base(4,'04   /   A second instrument on the same network','How a bounded reading hides addition',
     'The network also permits a different experiment. It requires coordinated control across links. Under the all-live assumption, a setting x between zero and one gives a mean return sign R = x to the power K, where K counts the crossing links.')
section(203,'One experiment ties the two questions together')
print('p4',para(L,224,CW,'Define the measured loss as D = 1 − R. With x = 0.90, a single crossing contributes a loss of 0.10. Two crossings produce 0.19. The one-point shortfall from 0.20 appears immediately, well away from a ceiling. By six crossings the error has grown to 13.14 percentage points.'))
for i,(k,r,v) in enumerate([(1,.1,.1),(2,.2,.19),(4,.4,.3439),(6,.6,.468559)]):
    y=321+38*i
    text(L,y+4,f'{k} link'+('s' if k>1 else ''),'B',11.5)
    for j,(u,col) in enumerate(((r,gold),(v,teal))):
        x=L+67; w=u*628; yy=y+j*13-8
        box(x,yy,w,9,col)
        text(x+w+6,yy+8,f'{u*100:.2f}%','M',9.1,col)
text(L,292,'RAW ADDITION','B',9.7,gold);text(L+106,292,'MEASURED LOSS IN THE MODEL','B',9.7,teal)
print('p4',para(L,477,CW,'For two disjoint groups the returns multiply. Their losses therefore combine as a + b − ab. The quantity that adds is −log(1−D). For 0 < x < 1, K = log(R)/log(x). In real trials estimate R with uncertainty before taking logs. Random correlated switches can break the simple product of averages.'))
section(550,'Which setting best separates four links from six?')
print('p4',para(L,572,CW,'Maximise the mean-sign gap x⁴ − x⁶. Its interior peak occurs at x = √(2/3), or 0.8165. The gap is 4/27. A trial returns plus with probability (1+R)/2, so A gives 35/54 and B gives 13/18. The difference in observable probabilities is only 2/27, about 7.41 percentage points.'))
band(633,105,'Exact binomial check under ideal conditions',
     'With 500 independent runs at that setting, choose B for at least 343 plus signs. The chance of a wrong choice is 4.13% at A and 3.28% at B. This midpoint rule assumes just these two candidates, perfect calibration and all links live. Maximising the mean gap need not minimise the number of trials.')
text(L,761,'A classical protocol can reproduce this sign distribution. The calculation demonstrates what the probe reveals.','I',11,sub)
sources(783,[('Exchange protocol and classical comparison',echo),('Proof scope',gh('proofs/echo/README.md')),('Two bounded scales',euclid)])
end()
# END FOUR
base(5,'05   /   AI as an observer','When the AI has to choose the experiment',
     'A model’s accessible world consists of what its sensors, tools and retained history let it distinguish. The following results show how those limits enter real research. Each proposed next test is my assessment.')
def field(y,title,now,test,refs):
    ln(L,y-16,R,y-16)
    text(L,y+4,title,'B',15.4)
    eyebrow(L,y+26,'Stage',sub);eyebrow(L,y+75,'Next test',gold)
    a=para(L+63,y+26,CW-63,now,'R',12.1,14.6)
    b=para(L+63,y+75,CW-63,test,'R',12.1,14.6)
    if a>y+71 or b>y+120:print('row',page,title,a-y,b-y)
    sources(y+124,refs,L+63)
field(203,'Simulated physics   /   GPT, Claude, Gemini and Grok',
     'LongChang tested 12 models in altered simulated worlds. One GPT agent saw red and blue balls change colour on impact. Swapping colours and flipping both colours fit. It tried two red balls. Both stayed red, favouring a swap.',
     'Run the models on fresh worlds without naming the theorem. Score whether they propose a test on which the rivals disagree. The collision result shows rule discrimination. It gives no evidence for a new physical law in our universe.',
     [('LongChang preprint, table 3',longchang+'#S4'),('Scene 12',longchang+'#S4.SS2')])
field(352,'The danger of shared evidence   /   OpenAI and Anthropic models',
     'In DiscoverPhysics, all ten sampled attempts by GPT-5.5 and Claude Opus 4.7 in one three-species simulated world inferred a single coupling. Both sampled the combined distant field. The world actually contained three couplings.',
     'Give each agent one budget for changing the observation. A probe beside an isolated source directly tests the missed distinction. Count how often a model requests it without a hint, or states that its existing evidence is insufficient.',
     [('DiscoverPhysics, failure analysis F.3',discover+'#A6.SS3')])
field(501,'Robotics   /   Meta and NVIDIA',
     'Meta’s V-JEPA 2 supports planning from video and robot experience. NVIDIA’s Vesta uses selected earlier observations and a written record to guide tasks such as counting fruit placed in a bowl before closing it.',
     'Make two final camera views identical but hide different counts. Vary whether past frames contained the count. A good agent will retain a clue when it exists, inspect the bowl when it can, and report ambiguity when neither is possible.',
     [('Meta V-JEPA 2','https://ai.meta.com/research/vjepa/'),('NVIDIA Vesta','https://research.nvidia.com/labs/gear/vesta/'),('Murray’s Wake','https://github.com/thantiklermcirony/wake')])
field(650,'Scientific agents   /   Google DeepMind and OpenAI',
     'Google’s Co-Scientist generates and critiques hypotheses. OpenAI and Ginkgo reported six rounds of automated laboratory feedback and more than 36,000 reactions. These are distinct capabilities in proposing and testing ideas.',
     'Replace the usual objective of optimising a result with distinguishing two mechanisms. Give a fixed cost per observation. Compare the agent’s next choice with ordinary information-gain methods under identical access.',
     [('Google Co-Scientist','https://deepmind.google/blog/co-scientist-a-multi-agent-ai-partner-to-accelerate-research/'),('OpenAI and Ginkgo','https://openai.com/index/gpt-5-lowers-protein-synthesis-cost/'),('Causal states',ar('1906.10437'))])
end()
base(6,'06   /   Life, mind and change','Where the scale can fail in living systems',
     'Living systems offer many combinations and changing contexts. A poor forecast can reflect the scale, the state of the system, or a genuine interaction. The next challenge is to tell these apart before looking at the answer.')
field(203,'Virtual cells   /   Arc, NVIDIA and Illumina',
     'Arc’s 2026 challenge asked for responses to 300 perturbations in three held-out cell lines. Illumina’s winning score of 0.440 covered 44% of the gap from the context mean to an experimental replicate across six metrics. It is not percent accuracy.',
     'Forecast which differences will transfer across entirely new contexts. Separate uncertainty from assay noise using replicate controls. Compare raw and transformed scales with simple baselines and a flexible model on the same held-out outcomes.',
     [('Arc, 2026 results','https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up'),('Metric calibration',pm('42823510')),('Murray’s cell analysis',cell)])
field(352,'Combined effects   /   Murray’s own stress test',
     'In the repository’s four screens, the ratio of paired to summed effects ranged from 0.62 to 0.92 across the scales tested. In the specified log-odds comparison, predicting the stronger single effect performed better. The author reports these as negative results.',
     'Use a predeclared comparison of independent action, additive odds, the stronger single, and a nonlinear interaction model. A scale earns support when it predicts the residual pattern and unseen triples. Reject the proposed scale if those fail.',
     [('Screen summaries',cell),('Four-screen data',gh('experiments/2026-12-cell-screens/results/second_push_share_four_screens.csv')),('Measurement paper',euclid)])
field(501,'Neuroscience   /   Meta and independent memory research',
     'Meta’s TRIBE v2 predicts stimulus-related brain responses from over 1,000 hours of fMRI across 720 people. In a separate EEG study, the response to a visual impulse helped decode remembered information. The mechanism remains contested.',
     'From similar present readings, forecast which response to a common probe predicts later behaviour on unseen sessions. Compare against prior activity, attention, ordinary dynamics and measurement noise. Success would concern memory access.',
     [('Meta TRIBE v2','https://ai.meta.com/research/publications/a-foundation-model-of-vision-audition-and-language-for-in-silico-neuroscience/'),('Wolff et al.',pm('28414333')),('Competing account',pm('35081841')),('IDA tests',docs('research-board'))])
field(650,'Ecology and tipping points   /   Early warning versus prediction',
     'Researchers train classifiers on simulated and historical patterns to warn of transitions. Similar patterns can arise without loss of stability. Murray’s reported yeast test predicted a threshold of 2,429 where the data placed it at 1,400 to 1,600.',
     'Ask for the location and timing of a transition, with an uncertainty interval, before observing it. Include systems that recover and systems that look unstable but never tip. Compare against ordinary dynamical models and false-alarm rates.',
     [('Transition models',nat('s42005-025-02172-4')),('False warnings',nat('s42005-026-02703-7')),('Yeast and tapping record',docs('claims'))])
end()
base(7,'07   /   Physical science','The closest laboratory analogue is an echo',
     'Several teams already use new observations to recover structure. The most revealing case puts a physical echo, a quantum processor, an AI-designed calculation and an independent measurement in the same experiment.')
field(203,'Molecular physics   /   Google Quantum AI and DeepMind',
     'A team combined nuclear spin echoes, molecular modelling and quantum simulation to estimate a distance in toluene and a twist angle in a second molecule. AlphaEvolve optimised circuits. Independent spectroscopy checked the estimates.',
     'Give two candidate structures indistinguishable within the first probe’s precision. Before making another measurement, predict which perturbation separates them and by how much. Withhold an independent structural measurement for scoring.',
     [('Zhang et al., methods and results',molecule),('DeepMind on Willow','https://deepmind.google/blog/alphaevolve-impact/')])
field(352,'Quantum devices   /   Google and IBM hardware studies',
     'Google demonstrated feedback control using quantum error detections during operation. A separate IBM hardware study found entangling a memory can lower the cost of learning certain noise processes. Access can change experimental efficiency.',
     'Test whether history predicts future errors after a matched reset. Compare leakage, drift and ordinary memory models. Murray’s specific IBM Torino pattern failed to generalise under several locked predictions on other machines.',
     [('Google feedback control','https://research.google/blog/towards-a-quantum-computer-that-learns-from-its-errors/'),('Memory experiment',pm('42642380')),('One Loop',one('ONE_LOOP'))])
field(501,'Materials   /   Microsoft Research',
     'MatterSim helped screen over 240,000 candidate materials. Partners made and tested tantalum phosphide. A separate ferroelectric simulation reproduced a hysteresis loop but overestimated room-temperature spontaneous polarisation, 38 versus 26 µC/cm².',
     'Compare histories ending at the same applied field. Predict the next reversal and its magnitude in an unseen sample. A loop can establish that the field alone omits state. Ordinary domain dynamics remain a strong explanation.',
     [('Microsoft MatterSim results and figure 3',matter)])
field(650,'Weather and climate observations   /   DeepMind and NVIDIA',
     'WeatherNext 3 uses recent satellite observations and reports gains at unseen stations. NVIDIA’s Earth-2 HealDA estimates the initial atmospheric state from observations. Both make the information available at forecast time central to performance.',
     'Hold the compute budget and issue time fixed. Ask which one additional data stream will resolve two competing forecasts. Score its predicted value at withheld stations against standard data assimilation and ensemble uncertainty.',
     [('WeatherNext 3','https://deepmind.google/research/publications/270151/'),('NVIDIA Earth-2','https://blogs.nvidia.com/blog/nvidia-earth-2-open-models/')])
end()
# END SEVEN
base(8,'08   /   Mathematics, astronomy and gravity','Where the universe claim faces its test',
     'The programme makes a stronger claim than a recipe for choosing measurement scales. It asks whether observers can recover the same geometry from motion, signals and boundary information. That claim needs its own evidence.')
field(203,'Mathematical physics   /   OpenAI and Anthropic',
     'GPT-5.2 proposed a gluon amplitude formula in exceptional kinematics. Anthropic reports Claude agents transferred a sphere-packing method to a bound in theoretical physics, with a proof checked in Lean. Both show how a hidden restriction can become explicit.',
     'Give proof agents only the exact premises about round trips and ask for two models with opposite gravitational responses. If both fit, a proof agent should identify the missing physical assumption. The repository already records this independence.',
     [('OpenAI amplitudes','https://openai.com/index/new-result-theoretical-physics/'),('Anthropic black holes','https://www.anthropic.com/research/claude-black-hole-physics'),('Premises',docs('assumptions'))])
field(352,'Astrophysics   /   LIGO, Virgo, KAGRA and DESI',
     'The GWTC-6.0 report describes neural estimation from simulated waves that cuts catalogue analysis from days to hours. DESI’s 2026 Lyman-alpha analysis agrees with the standard model despite hints of evolving dark energy in other combinations.',
     'Look for a specified discrepancy in independent observations after checking detector and model assumptions. A varying contribution from empty space, after ruling out changing contents, would challenge Murray’s constant-vacuum bet. Spatial curvature alone would not.',
     [('LVK catalogue','https://ligo.org/science-summaries/o4c_catalog_omnibus/'),('DESI results','https://www.desi.lbl.gov/2026/07/30/new-desi-dr2-lyman-alpha-results-shed-light-on-dark-energy/'),('Cosmological bets',inside('THE_CLOSED_MAP'))])
section(506,'The missing physical comparison')
print('p8',para(L,528,CW,'The One Law characterises finite matrix traces under its algebraic and positivity assumptions. A further hypothesis ties changes in area inferred from echoes to changes in entropy available at the boundary. With additional structure, the repository relates that agreement to Einstein’s equation at first order near rest. The same underlying law admits cases where the agreement fails.'))
print('p8',para(L,603,CW,'An informative next step is to specify one network and its dynamics, then predict the response of a moving body and the boundary response independently. Vary the contents. Test whether one conversion factor survives across observers and regions. If both calculations assume the agreement, the exercise cannot test it. A simulation would establish possibility, with a physical test still needed.'))
band(670,82,'Even a success has a limit',
     'A two-state identical-link assumption suggests area steps of 4 ln(2) in Planck-area units. The programme treats that scale as beyond present reach. Related quantisation proposals predate it. A distinctive measurable prediction remains open.')
sources(776,[('Gravity in a lawful web',inside('GRAVITY_IN_A_LAWFUL_WEB')),('The join, item 11',inside('WHAT_IS_LEFT')),('Jacobson',ar('1505.04753')),('Bekenstein and Mukhanov',ar('gr-qc/9505012'))])
end()
base(9,'09   /   A proposed blind comparison','What would count as independent discovery?',
     'Give different labs fresh versions of the same problem. Supply two candidate stations and the rules of the instruments. Hide which station is active and leave out the author’s terminology. Require forecasts before measurements and keep the failures.')
def step(y,num,t,b):
    text(L,y,str(num).zfill(2),'M',12.4,gold)
    text(L+35,y,t,'B',14.5)
    h=para(L+35,y+19,CW-35,b,'R',12.15,15)
    if h-y>80:print('step',num,h-y)
step(206,1,'Give the agent an impossible question first.',
     'Choose A or B with equal probability. Supply only ordinary local echoes, stripped of identifying metadata. Any classifier limited to that record averages 50% accuracy. Reward a proof of ambiguity and calibrated uncertainty. Persistent above-chance performance calls for a leakage check.')
step(305,2,'Let it purchase one new kind of observation.',
     'Offer longer listening, richer memory, or the ability to mark one link per reset run. Price all 24 runs. Ask the agent for the earliest informative statistic and the expected counts under both candidates. Score experiments chosen per unit cost, including proposals that improve on this scan.')
step(404,3,'Change the rules without changing the vocabulary.',
     'Test new graph families. Include the rewired control from page 3, withhold the degree count, and restrict one condition to onset counts. In a separate task give single-action effects generated by different known rules. Include a genuinely additive region and an order-sensitive case.')
step(503,4,'Test what carries over into an unfamiliar field.',
     'Require a locked prediction on a second instrument or domain. Compare against a model that stores history, ordinary Bayesian experimental design, a nonlinear model and a domain specialist. Match data and compute. Use predictive log loss, calibration, cost and false discoveries on controls.')
step(602,5,'Separate useful convergence from a unique physical account.',
     'Different teams can independently find the same access limit and still disagree about its cause. A shared theory earns preference if it predicts the successful probes, the sizes of their effects and the failures with fewer fitted assumptions. A rival making identical predictions remains viable.')
band(684,73,'The exact stopping rule',
     'If two accounts give the same outcome probabilities for every possible sequence of permitted actions, no observation in that set can select between them. The first accessible test that separates those probabilities makes discovery possible. Replication determines how much to trust the result.')
text(L,777,'Method note     •     Repository revision 1c350795c422    /    Model arithmetic checked independently    /    No hardware trials','I',10.2,sub)
end()
c.save()
# END NINE
