"""Public navigation and working copies of the dated interactive studies."""
from html import escape as esc
from pathlib import Path
import json,posixpath,re
import discovery as d
import observation as obs
import holding as saved
import signals140 as signal
import relay192 as waves
import relay237 as records237
import relay252 as records252
import relay309 as records309
import relay327 as records327
import relay334 as records334
import relay363 as records363

COLLECTIONS={d.ROOT/r.ROOT:r for r in (records334,records363)}

REVIEW='papers/relay-2026-12-30b/'
REVIEW_GROUPS=(
    (445,451,'Can one observer leave a record for the next?'),
    (440,444,'What can two finite devices demand of one another?'),
    (434,439,'How often must an observer look and what must survive?'),
    (427,433,'Can we identify the parts and their interactions?'),
    (422,426,'How quickly can evidence reach a local reader?'),
    (417,421,'Can the apparatus supply its own clock and record?'),
    (412,416,'Which assumptions let a short record predict anything?'),
)

def review_entries():
    """Read titles from the checked edition. The archive carries a guide and replay per study."""
    summaries={
        412:'Two systems agree on a short list of answers. A bound on the number of independent comparisons changes what the next answer can be.',
        413:'Two clocks agree when tested separately. Comparing independent copies reveals a difference.',
        414:'A reference carried by the observer can supply a missing direction in a signal comparison.',
        415:'A finite instrument can compare phases when supplied with a starting state, relative orientation and a clock reading rule.',
        416:'Two schedules can agree on many timing statistics and give opposite answers on the same oscillating signal.',
        417:'Two lists of six events have exactly the same gaps. A different measurement separates the corresponding clocks.',
        418:'Four clocks agree on every return probability. Changing the interaction makes more of their spectra visible.',
        419:'A single hidden device faces tests that each visitor could pass separately. Can all the local readings fit one generator?',
        420:'Copies of an unknown state let a fixed detector probe the energies accessible from that state.',
        421:'A moving pointer and a durable record answer different questions when the next reader arrives late.',
        422:'The distance between a switch and a local reader constrains how soon the reader can respond.',
        423:'One light tracks crossings by a marked particle in a line where particles cannot pass each other.',
        424:'The initial distribution of particles changes how easily a record can travel along the line.',
        425:'The time needed to tell two signals apart depends on the difference in particle density on the two sides.',
        426:'Allow the mark to influence the motion and the limits for a passive mark can change.',
        427:'Under a completeness assumption, short sequences of operations identify which parts can act together.',
        428:'Which interactions can a controller generate and which are present when the controller is idle?',
        429:'Weighted averages test whether the measured interactions involve more than two parts at a time.',
        430:'A network without loops lets a small set of readings test for hidden interactions.',
        431:'A triangle defeats a proposed shortcut. Choosing what to measure on each link repairs the test.',
        432:'Short waits and calibrated readings test predictions of a proposed interaction law.',
        433:'Sampling short parts of an evolution bounds the error in a prediction over a longer interval.',
        434:'A single rate can miss a moving spin entirely. Compare a detector using several rates.',
        435:'The order needed at the start of a test and the total size of the instrument are different resources.',
        436:'Repeated visits to the same system can keep giving the same wrong impression.',
        437:'A difference can stay hidden if the available operations never reach it. Try changing the clock.',
        438:'Reading a warning once, reading it repeatedly and keeping the option to change the experiment have different costs.',
        439:'A finite observer can mistake a repeating sequence for fresh noise. Change what the observer can store.',
        440:'Small control errors can still identify a laboratory, but average accuracy can conceal failure on one preparation.',
        441:'With a fixed warning rule, inputs that can stay quiet with certainty set the long-run memory rate at fixed positive tolerance.',
        442:'The risk of ending the experiment can make an earlier reading more revealing than the last one.',
        443:'The examiner must carry its own storage and clock. A reversible laboratory reaches the memory bound for the specified noise model.',
        444:'How much initial entropy does a device need to halve its private storage rate in a binary noise model?',
        445:'When sign records overlap, a classical rule for deciding when to stop can fail an interference test.',
        446:'A single random frequency and fresh phase flips agree in undisturbed evolution. Interventions distinguish them.',
        447:'A bound on the total strength of the controls limits the private memory a simulator needs.',
        448:'How does the memory requirement grow when the examiner can intervene more often?',
        449:'One finite generator can work across time grids at fixed control cost. Unrestricted pulses expose a separate speed limit.',
        450:'A detector can run with no timed pulses. The assumed noise must supply energy as the gap increases.',
        451:'One detector activates another. Different frequency spectra can make repeated readings reliable or create a false alarm.',
    }
    return [dict(code=f'R{n}',folder=f'Draft-R{n}',guide=f'Where-we-stand-R{n}.md',
                 replay=f'R{n}-replay.txt',summary=summary,
                 title=waves.heading(d.ROOT/REVIEW/f'Draft-R{n}/README.md'))
            for n,summary in summaries.items()]

F='papers/records-2026-12-22/'
P=F+'collection/'
BASE=d.ROOT/F
C=BASE/'collection'
SOURCE=d.PAGE_OF+P
READ=d.PAGE_OF+F+'read/'
NEW='papers/renewal-2026-12-23/'
STUDIES=json.loads((d.ROOT/NEW/'order.json').read_text(encoding='utf8'))

MOTION='papers/motion-2026-12-23/'
MOTIONS=json.loads((d.ROOT/MOTION/'order.json').read_text(encoding='utf8'))

MEASURE='papers/measure-2026-12-24/'
MEASURE_ROOT=d.ROOT/MEASURE
MEASURES=json.loads((MEASURE_ROOT/'order.json').read_text(encoding='utf8'))
MEASURE_GROUPS=(
    (72,77,'Clocks inside the experiment'),
    (66,71,'What a finite observer can reconstruct'),
    (60,65,'The cost of a signal and the shape of a law'),
    (54,59,'Recording a result in a changing geometry'),
    (47,53,'Signals, expansion and gravity'),
    (41,46,'Which histories can a record distinguish?'),
)

RETURN='papers/return-2026-12-24/'
RETURNS=json.loads((d.ROOT/RETURN/'order.json').read_text(encoding='utf8'))
RETURN_GROUPS=(
    (97,101,'Can a record select a law of motion?'),
    (93,96,'What clocks leave in matter and light'),
    (89,92,'Detecting the loss of a record'),
    (84,88,'How a clock changes a measurement'),
    (78,83,'What a reader can keep'),
)

def measure_files(study,root):
    if root in COLLECTIONS:
        collection=COLLECTIONS[root]
        return [p for folder in [study['folder'], *study['supplements']]
                for p in sorted((root/folder).rglob('*'), key=lambda q:q.as_posix())
                if p.is_file() and collection.original(p.relative_to(root).as_posix())
                and not any(part.startswith('.') or part=='__pycache__' for part in p.relative_to(root).parts)]
    directory=root/study['folder']
    return sorted((p for p in directory.rglob('*') if p.is_file()
                   and (root != d.ROOT/records327.ROOT or records327.original(p.relative_to(root).as_posix()))
                   and not (root == d.ROOT/obs.ROOT and obs.original(p.relative_to(root).as_posix())!=p.relative_to(root).as_posix())
                   and not any(part.startswith('.') or part=='__pycache__' for part in p.relative_to(directory).parts)),
                  key=lambda p:p.relative_to(directory).as_posix())

def measure_names(file):
    """Map Lean declarations to the names and lines of this source, including nested namespaces."""
    names=[]
    stack=[]
    for line_no,line in enumerate(file.read_text(encoding='utf-8-sig').splitlines(),1):
        opening=re.match(r'^\s*(namespace|(?:noncomputable )?section)\b(?:\s+([\w.]+))?',line)
        if opening:
            stack.append(opening[2] if opening[1]=='namespace' else '')
        elif re.match(r'^\s*end(?:\s|$)',line) and stack:
            stack.pop()
        declaration=re.match(r"^\s*(?:(?:noncomputable|private|protected) )*(?:theorem|lemma|def|abbrev|structure) ([\w.']+)",line)
        if declaration:
            names.append([line_no,'.'.join([s for s in stack if s]+[declaration[1]])])
    return names

RELAY='papers/relay-2026-12-25/'
RELAY_STUDIES=[dict(code='R141',folder='Inside-R141',title='Both marks are there. Is the answer?',
    summary='Every simultaneous snapshot agrees. Reading one file and then the other reveals which apparatus preserves the sign.'),
    dict(code='R142',folder='Inside-R142',title='Can a reader remember which message came first?',
         summary='A reversible comparison can preserve the motion. In this model, recording the order changes it. An exact return test detects route dependence for one preparation.'),
    dict(code='R143',folder='Inside-R143',title='The earliest possible return',
         summary='A finite quantum receiver approaches the speed limit for a distant change to become readable. A weak entrance can improve the reading.'),
    dict(code='R144',folder='Inside-R144',title='Which echo came back?',
         summary='A switch changes the sign of a spin pattern. Changing what propagates can halve the leading round-trip time.'),
    dict(code='R145',folder='Inside-R145',title='Can a clock inside the experiment read both returns?',
         summary='One connected spin chain carries two patterns with different speeds. A programmed clock writes both answers into separate pointers.'),
    dict(code='R146',folder='Inside-R146',title='When does stability force a common signal cone?',
         summary='Forbidding strict energy crossings on a connected network of transitions can force equal speeds. In a three-dimensional matrix model, six lines can then settle the shape of the cone.'),
    dict(code='R147',folder='Inside-R147',title='Can a wave carry a message even if it always decays?',
         summary='A faster signal can survive the trip if the sender changes the packet and both ends grow with distance. Try changing the available space.'),
    dict(code='R148',folder='Inside-R148',title='Can two observers agree on every wave but disagree on one split?',
         summary='When one wave splits in two, conservation limits how the energy can divide. In a four-line example, even renaming the waves cannot account for a seven-to-one split.'),
    dict(code='R149',folder='Inside-R149',title='Which recoil can hide a disagreement between observers?',
         summary='A moving target can absorb the missing momentum. Compare the same event in two laboratories to find which transfers cancel after calibration and which could still change the result.'),
    dict(code='R150',folder='Inside-R150',title='Can two moving laboratories share a third signal speed?',
         summary='A pulse that starts later and finishes earlier wins without a stopwatch. With repeatable straight paths, the order of arrivals can distinguish two moving laboratories.'),
    dict(code='R151',folder='Inside-R151',title='What can four reflections tell us about matter?',
         summary='Four reflections test whether the initial and final states of a mirror each supply one calibration factor. If that rule holds throughout an interval, it fixes the shape of the energy curve.'),
    dict(code='R152',folder='Inside-R152',title='When does a finite record force a relativistic energy law?',
         summary='A fixed finite message that lets each end score the reflection ratio exactly on average forces the square-root law in this model. Repeated access to both settings can evade the result.'),
    dict(code='R153',folder='Inside-R153',title='Can a finite instrument prepare what it predicts?',
         summary='A message that predicts a reflection may still be too small to aim the pulse. Try one full pulse and two reduced pulses to test whether the same reduction works in both directions.'),
    dict(code='R154',folder='Inside-R154',title='Can a threshold fix the geometry of waves and matter together?',
         summary='Two beams just suffice to make a particle pair. If opposite fractional changes in their momenta never leave energy to spare at any threshold, the waves and the pair share one geometry.'),
    dict(code='R155',folder='Inside-R155',title='Can the ability to shed a pair select a common geometry?',
         summary='In a connected family of finite matrix models, a limit on the energy available to create pairs forces the same geometry across systems. A second test uses complete energy readings at 19 settings in three dimensions.'),
    dict(code='R156',folder='Inside-R156',title='Why can a third turn reveal what two turns miss?',
         summary='Start from one state in the finite model. With a sufficiently rich mixture of control sequences, up to three steps in three dimensions and exact energy moments through fourth order test the law on all reachable states. A pair of examples needs all three steps.'),
    dict(code='R157',folder='Inside-R157',title='Can a moving instrument test its own energy law?',
         summary='One fixed network tests a candidate law through a single alarm. Different laws of motion can give the same mean signal. The relative spacing of three identified energy levels can separate them in a simulation.'),
    dict(code='R158',folder='Inside-R158',title='Three levels, three changes of momentum',
         summary='In the common square-root model, a ratio at rest plus three at distinct known multiples of one momentum identify at most one positive mass assignment in rest-gap units. Two moving readings can leave a tie.'),
    dict(code='R159',folder='Inside-R159',title='Can a finite patch read a law of motion?',
         summary='Two short waves exactly recover a reading of a wave spanning the ring when the measurement fits the stated Fourier range. The study bounds contact effects, tests a law on six simulated readings and identifies what remains unknown in a published momentum scan.'),
    dict(code='R160',folder='Inside-R160',title='One return detector can test a common geometry',
         summary='A repeated yes-or-no measurement at two early times and a randomized delay tests a law in a finite model with calibrated timing and full preparation.'),
    dict(code='R161',folder='Inside-R161',title='How far can one detector see?',
         summary='One repeatable preparation can test a law on the states it can reach in a finite model. A timing change exposes a hidden connection in two synthetic examples.'),
    dict(code='R162',folder='Inside-R162',title='Two moving copies, a fixed number of holds',
         summary='A fixed preparation length suffices for an ideal test of one geometry on the accessible states. The number of trials is a separate cost.'),
    dict(code='R163',folder='Inside-R163',title='Four clock ticks can separate identical energy spectra',
         summary='Order separates two systems in a simulation. A single-carrier inequality fails on joint carriers. A response law can still preserve the metric.'),
    dict(code='R164',folder='Inside-R164',title='How much of an interaction can an observer see?',
         summary='Compare three pulses in reverse order. Then vary which sites a field distinguishes. In a six-spin model 44 exact probabilities can identify the independently evolving groups.'),
    dict(code='R165',folder='Inside-R165',title='What can a shared reference see?',
         summary='Two profiles identify interaction strengths in a specified spin register while leaving sign and energy ambiguities.'),
    dict(code='R166',folder='Inside-R166',title='Can observations establish the register itself?',
         summary='Return comparisons constrain the number of distinguishable states without a supplied particle list.'),
    dict(code='R167',folder='Inside-R167',title='Can equilibrium hide dynamics?',
         summary='A controlled comparison distinguishes motions with the same equilibrium.'),
    dict(code='R168',folder='Inside-R168',title='What makes a route usable?',
         summary='A signal can traverse a wire without delivering a reliable record. Limited data can hide which reader wins.'),
    dict(code='R169',folder='Inside-R169',title='Does communication imply common spacetime?',
         summary='Efficient signal conversion can coexist with different propagation speeds.'),
    dict(code='R170',folder='Inside-R170',title='Is rest an informative test?',
         summary='Counterflows expose energy discrepancies. With strong exchange and stability conditions they also constrain wave speeds.'),
    dict(code='R171',folder='Inside-R171',title='Can that argument fit in a finite apparatus?',
         summary='A three-copy exchange on a bounded range fixes the active wave law under stated calibration assumptions.'),
    dict(code='R172',folder='Inside-R172',title='How fast can the record appear?',
         summary='A sharp time bound depends on the occupied energy range and the number of elementary changes needed.'),
    dict(code='R173',folder='Inside-R173',title='Can moving instruments conceal the law?',
         summary='Two signal comparisons can break a clock-and-rod ambiguity and recover the spacetime interval.'),
    dict(code='R174',folder='Inside-R174',title='What fixes the first moment?',
         summary='Reassembly gives an operational calibration. Four local lapse settings constrain gravity and matter.'),
    dict(code='R175',folder='Inside-R175',title='Is one clock sufficient?',
         summary='One material timing rule suffices on a smooth class of initial data. A separate analytic route allows an unknown rate.'),
    dict(code='R176',folder='Inside-R176',title='Three regions and a wave',
         summary='With matched matter and clock states, two regions predict the expansion in a third and the tensor wave speed on the positive branch. Matching energy alone can fail.'),
    dict(code='R177',folder='Inside-R177',title='What can stay invisible for an entire history?',
         summary='An extra classical field can remain constant under every allowed clock and metric intervention. Disturbing that field directly can reveal a different signal speed.'),
    dict(code='R178',folder='Inside-R178',title='What a clock can reveal about a hidden field',
         summary='Changing the rate of a clock can excite pairs of quanta. A fast mode outside the assumed frequency band can fool a three-pulse test.'),
    dict(code='R179',folder='Inside-R179',title='The missing pairing',
         summary='Two assignments of couplings to modes pass the same static checks. A timed comparison of two clocks separates them with less than 1.5% error in the specified example.'),
    dict(code='R180',folder='Inside-R180',title='How much of a world can one clock reconstruct?',
         summary='One contact can recover the directions and periods of a specified layered model from ideal data. A ring and a cut wire can give identical readings in a wider class.'),
    dict(code='R181',folder='Inside-R181',title='What every pair can miss',
         summary='In a six-oscillator model every pair of contacts agrees across two alternatives. A third contact in the same experiment reveals the sign around a loop.'),
    dict(code='R182',folder='Inside-R182',title='When does a wait become a clock?',
         summary='Two pulse orders agree through seven ticks and reverse at eight. Under a repeatable quantum step the pattern needs at least nine occupied phases. Minimum mean waiting energy forces a cycle.'),
    dict(code='R183',folder='Inside-R183',title='Two quiet clocks',
         summary='At the minimum initial energy in a relative delay test, the joint state records nine distinct stages. Each clock on its own can look exactly the same at every stage.'),
    dict(code='R184',folder='Inside-R184',title='A clock that schedules its own comparison',
         summary='One fixed Hamiltonian carries a comparison to a readable output. In an expanding model, counting the energy of the device can change whether it can finish with certainty.'),
    dict(code='R185',folder='Inside-R185',title='Equal at both ends',
         summary='Each bit has two states whose energies coincide at preparation and again at readout. The two clock rules predict 98.03% and 50.00% sign agreement in this model.'),
    dict(code='R186',folder='Inside-R186',title='How much of a record can an observer lose?',
         summary='A small sample can approach a blank record while the full group still shows a change. In the limiting count model a mixture of Poisson rates can match 22 factorial moments. The 23rd separates them.'),
    dict(code='R187',folder='Inside-R187',title='When can a shared clock be read?',
         summary='Three bits give two clock rules almost the same score. Change the probe preparation slightly and the next comparison has opposite signs. Can a local observer collect the record?'),
    dict(code='R188',folder='Inside-R188',title='What do two untouched probes remember?',
         summary='Two isolated probes distinguish two clock rules in the model, even when the clock is discarded. Direct interaction can imitate the signal.'),
    dict(code='R189',folder='Inside-R189',title='The energy cost of copying a clock',
         summary='In the ring example a stationary copy reaches 80% at 3.75 energy units and 100% at 5. R190 shows that the lower cap also excludes the target.'),
    dict(code='R190',folder='Inside-R190',title='What can two observers learn from the same clock?',
         summary='Two suitable views recover the accessible energy levels in a finite model. Predicting what happens when two controls act together also requires a shared input reference.'),
    dict(code='R191',folder='Inside-R191',title='When can an observer restart a clock?',
         summary='A gap in possible changes of relative weights links the exchange law to unitary motion under continuous, coherent advances with admissible restarts. Every finite Hermitian generator remains possible.')]

RELAY_GROUPS=(
    (190,191,'What do two clocks have to share?'),
    (188,189,'Can a clock imitate gravity?'),
    (186,187,'Who can collect the record?'),
    (184,185,'What if the clock itself affects the expansion?'),
    (182,183,'What does a timed reversal require?'),
    (180,181,'How much can local clocks reconstruct?'),
    (178,179,'Which hidden modes can a clock excite?'),
    (176,177,'Can matched regions still hide a field?'),
    (173,175,'What can a running clock tell us about gravity?'),
    (169,172,'When do signals share a speed limit?'),
    (165,168,'What can a physical reader recover?'),
    (162,164,'Which interactions can shared measurements miss?'),
    (160,161,'Can one detector see the entire reachable system?'),
    (158,159,'How much of a law can a local instrument measure?'),
    (156,157,'What can a detector test from one starting state?'),
    (154,155,'When do waves and matter share one geometry?'),
    (151,153,'What can a moving mirror tell us?'),
    (148,150,'Can moving laboratories agree on the same event?'),
    (145,147,'Must reliable signals travel at the same speed?'),
    (141,144,'Who compares the records?'),
)

def measure_listing(items,release,studies,groups,prefix):
    """Scan the dated inputs, never the generated browser copies."""
    root=d.ROOT/release
    series={obs.ROOT:obs,saved.ROOT:saved,signal.ROOT:signal}.get(release)
    blocks=[]
    shortcuts=[]
    text_index={}
    by_code={s['code']:s for s in studies}
    for lo,hi,heading in groups:
        tag=f'{prefix}-{lo}'
        label=f'R{lo}–R{hi}' if lo!=hi else f'R{lo}'
        shortcuts.append(f'<a href="#{tag}"><b>{label}</b> {esc(heading)}</a>')
        blocks.append(f'<h3 id="{tag}"><span>{label}</span> {esc(heading)}</h3>')
        ordered=[by_code[f'R{number}'] for number in range(lo,hi+1)]
        if release==obs.ROOT and lo<=110<=hi:
            ordered.insert(111-lo,obs.NEXT)
        for study in ordered:
            code=study['code']
            folder=study['folder']
            url=d.PAGE_OF+release+folder+'/'
            read_url=series.READ_URL+folder+'/' if series else url
            files=measure_files(study,root)
            targets=[]
            if (series or root in COLLECTIONS or release in (REVIEW, RELAY, waves.ROOT, records237.ROOT, records252.ROOT, records309.ROOT, records327.ROOT)) and code.startswith('R'):
                guide=study.get('guide', code+'.md')
                files.append(root/guide)
                guide_url=series.READ_URL if series else d.PAGE_OF+release
                targets.append((guide_url+guide,'Guide'))
            if release in (records363.ROOT,REVIEW):
                replay=study['replay']
                if not (root/replay).is_file():
                    raise FileNotFoundError(root/replay)
                files.append(root/replay)
                targets.append((d.PAGE_OF+release+replay,'Replay log'))
            for file in files:
                part=file.relative_to(root).as_posix()
                ext=file.suffix
                kind={'.lean':'Lean','.md':'Writing','.html':'Interactive','.pdf':'PDF',
                      '.py':'Code','.c':'Code','.js':'Code','.qasm':'Code'}.get(ext,'Evidence and files')
                title=file.stem
                names=[]
                if ext=='.md':
                    text=file.read_text(encoding='utf-8-sig')
                    heading_match=re.search(r'^#\s+(.+)$',text,re.M)
                    title=heading_match[1] if heading_match else text.splitlines()[0].lstrip('# ')
                    if part==folder+'/README.md':
                        title=study['title']
                        text+=' '+study['summary']
                    # Only the vocabulary is needed for the all-words search.
                    text_index[part]=' '.join(sorted(set(re.findall(r'\w+',text.lower().replace('_',' ')))))
                elif ext=='.lean':
                    names=measure_names(file)
                    if root in COLLECTIONS or release in (REVIEW,records237.ROOT,records252.ROOT,records309.ROOT,records327.ROOT):
                        label='Lean · '+file.stem if (root in COLLECTIONS or release in (REVIEW,records309.ROOT,records327.ROOT)) and sum(v.suffix=='.lean' for v in files)>1 else 'Lean'
                        targets.append((d.PAGE_OF+release+part,label))
                    if series:
                        label='Lean' if series==obs else 'Lean · '+file.stem
                        targets.append((d.PAGE_OF+release+part,label))
                elif release==REVIEW and part=='Draft-R413/index.html':
                    # This older illustration is distributed as source only.
                    kind='Code'
                    title='Two clocks · HTML source'
                    targets.append((d.PAGE_OF+release+part,'HTML source'))
                elif ext=='.html':
                    title=re.search(r'<title>(.*?)</title>',file.read_text(encoding='utf8'),re.S|re.I)[1].strip()
                    section=file.relative_to(root/part.split('/')[0]).parts[0]
                    demo_label='Try it' if section in ('index.html','Demo','Explore') else section
                    if release==records334.ROOT:
                        demo_label=({'records.html':'Record test','writer.html':'Writer'}.get(section,'Try it')
                                    if part.startswith(folder+'/') else part.split('-R')[0].replace('-',' '))
                    if release==records363.ROOT:
                        demo_label='Try the count' if section=='Counts.html' else 'Try it'
                    if file.name=='backwards.html':
                        demo_label='Read backwards'
                    targets.append(('records/'+part,demo_label))
                elif ext=='.pdf':
                    targets.append(('records/'+part,'PDF · '+file.stem if root in COLLECTIONS else 'PDF'))
                items.append([part,kind,title,names])
            for name in ('Checks.md','verify.py'):
                if (root/folder/name).is_file():
                    targets.append(((read_url if name.endswith('.md') else url)+name,'Checks' if name.endswith('.md') else 'Verifier'))
                    break
            targets.append((d.FOLDER_OF+release+folder,'Files'))
            links=''.join(f'<a href="{esc(u)}">{esc(t)}</a>' for u,t in targets)
            number_text='Note' if study==obs.NEXT else code
            if release==records334.ROOT and folder.startswith('Draft-'):
                read_url=d.PAGE_OF+'docs/relay334/'+folder+'/'
            if release==records327.ROOT and code=="R331":
                read_url=d.PAGE_OF+"docs/relay327/"
            blocks.append(f'<div class="line22" id="{code}"><strong>{number_text}</strong><div><a href="{read_url}README.md">{esc(study["title"])}</a><p class="quiet22">{esc(study["summary"])}</p></div><span>{links}</span></div>')
    return ('<div class="jump24">'+''.join(shortcuts)+'</div>\n'+'\n'.join(blocks),text_index)

def measure_copies(release,studies):
    """Keep browser resources relative to each demonstration. Point research links to GitHub."""
    root=d.ROOT/release
    assets=set()
    for study in studies:
        code=study['code']
        for file in measure_files(study,root):
            if root in COLLECTIONS and file.suffix=='.pdf':
                yield 'records/'+file.relative_to(root).as_posix(),file.read_bytes()
            if file.suffix!='.html':
                continue
            part=file.relative_to(root).as_posix()
            name='records/'+part
            directory=posixpath.dirname(part)
            def rewrite(m):
                url=m[2]
                if not url or url.startswith(('#','/')) or re.match(r'^\w+:',url):
                    return m[0]
                path=posixpath.normpath(posixpath.join(directory,url))
                resource=path.split('#')[0].split('?')[0]
                if resource.endswith('.css'):
                    assets.add(resource)
                    return m[0]
                if resource.endswith(('.html','.pdf')):
                    if release==obs.ROOT and obs.original(resource)!=resource:
                        target=posixpath.relpath(obs.original(resource),directory)
                        return m[1]+target+path[len(resource):]+m[3]
                    return m[0]
                if release==signal.ROOT and resource.endswith('.md'):
                    return m[1]+signal.READ_URL+path+m[3]
                if release==saved.ROOT and resource.endswith('.md'):
                    return m[1]+saved.READ_URL+path+m[3]
                if release==obs.ROOT and resource.endswith('.md'):
                    return m[1]+obs.READ_URL+obs.original(path)+m[3]
                return m[1]+d.PAGE_OF+release+path+m[3]
            html=re.sub(r"""(href=["'])([^'"]*)(["'])""",rewrite,file.read_text(encoding='utf8'),flags=re.I)
            for src in re.findall(r"""<script\b[^>]*\bsrc=["']([^'"]+\.js)["']""",html,re.I):
                assets.add(posixpath.normpath(posixpath.join(directory,src)))
            # Some studies use the HTML convention of omitting head and body tags.
            # Give the site metadata and the return link an explicit home.
            if release==waves.ROOT:
                # Keep the original experiment code and data, cleaning CSS lines only.
                html=re.sub(r'<style>.*?</style>',lambda m:re.sub(r'(?m)[ \t]+$', '',m[0]),html,flags=re.S)
            if release==signal.ROOT or directory in ('Inside-R179','Inside-R180','Inside-R181'):
                html=re.sub(r'(?m)^ +$', '', html)
            if '</head>' not in html.lower():
                html=re.sub(r'(<html\b[^>]*>)',r'\1<head>',html,count=1,flags=re.I)
                html=re.sub(r'(?=<(?:header|main|body)\b)','</head>',html,count=1,flags=re.I)
            if not re.search(r'<body\b',html,re.I):
                html=html.replace('</head>','</head><body>',1).replace('</html>','</body></html>',1)
            if not re.search(r"""<meta\b[^>]*name=["']description["']""",html,re.I):
                desc='<meta name="description" content="'+esc(study['summary'])+'">'
                html=html.replace('</head>',desc+'</head>',1)
            back=posixpath.relpath('records.html',posixpath.dirname(name))+'#'+code
            nav=('<div style="font:500 14px/1.5 system-ui;padding:9px 4%;background:#123f38;color:white">'
                 f'<a style="color:white;text-decoration:underline" href="{back}">← {code} · All studies</a>'
                 f' &nbsp; / &nbsp; <a style="color:white;text-decoration:underline" href="{d.PAGE_OF+release+part}">Source</a></div>')
            if root in COLLECTIONS and study['folder'].startswith('Draft-'):
                nav+='<aside style="font:500 15px/1.5 system-ui;padding:10px 4%;background:#faebcd;color:#152b34">Review draft · Model predictions. No physical trials reported.</aside>'
            if code == 'R236':
                note=d.PAGE_OF+waves.ROOT+'CORRECTIONS.md'
                nav+=(f'<aside style="font:500 15px/1.5 system-ui;padding:10px 4%;background:#faebcd;color:#152b34">'
                      f'<a style="color:inherit;text-decoration:underline" href="{note}">R236 · Radial normalization correction</a></aside>')
            if code == 'R189':
                note=d.PAGE_OF+'papers/relay-2026-12-25/Inside-R190/Work.md'
                nav+=(f'<aside style="font:500 15px/1.5 system-ui;padding:12px 4%;background:#faebcd;color:#152b34">'
                      f'<strong>R190 correction.</strong> The 3.75 cap also excludes the target. At 5 units a positive clock copies the record. '
                      f'<a style="color:inherit;text-decoration:underline" href="{note}">See the energy check</a></aside>')
            html=re.sub(r'(<body\b[^>]*>)',lambda m:m[0]+nav,html,count=1,flags=re.I)
            yield name,d.put(html,name).rstrip()+'\n'
    for path in sorted(assets):
        yield 'records/'+path,(root/path).read_text(encoding='utf8')

def new_studies(studies=STUDIES,root=NEW):
    rows=[]
    for study in studies:
        folder,code=study['folder'],study['code']
        url=d.PAGE_OF+root+folder+'/'
        targets=[(url+'TwoContacts.lean','Lean'),(url+'results.txt','Numbers')] if code=='R23' else [(url+'Checks.md','Checks')]
        if study['pdf']:
            base='records/'+folder+'/'
            targets=[(base+'index.html','Try it'),(base+study['pdf'],'PDF')]+targets
        if code in ('R33','R34'):
            targets.append((url+'Trial.md','Trial'))
        links=''.join(f'<a href="{esc(u)}">{t}</a>' for u,t in targets)
        rows.append(f'<div class="line22" id="{code}"><strong>{code}</strong><div><a href="{url}README.md">{esc(study["title"])}</a><p class="quiet22">{esc(study["summary"])}</p></div><span>{links}</span></div>')
    return chr(10).join(rows)

def load():
    return json.loads((BASE/'catalog.json').read_text(encoding='utf8'))

def collection_guides(items,text_index):
    """Keep shared guides searchable without colliding with older README and CHECKS files."""
    root=d.ROOT/records363.ROOT
    guides={study['guide'] for study in records363.ENTRIES}
    links=[]
    pages=[p for p in sorted(root.glob('*.md'),key=lambda p:p.name) if p.name not in guides]
    for file in [*pages,d.ROOT/'proofs/relay363.md']:
        path=file.relative_to(d.ROOT).as_posix()
        title=waves.heading(file)
        items.append([path,'Writing',title,[]])
        text=file.read_text(encoding='utf-8-sig')
        text_index[path]=' '.join(sorted(set(re.findall(r'\w+',text.lower().replace('_',' ')))))
        if file.parent==root and file.name not in ('README.md','CHECKS.md'):
            links.append(f'<a href="{esc(d.PAGE_OF+path)}">{esc(title)}</a>')
    for name,kind,title in [('verify.py','Code','Collection verifier'),
                            ('COLLECTION-SHA256SUMS.txt','Evidence and files','Source checksums')]:
        if (root/name).is_file():
            path=records363.ROOT+name
            items.append([path,kind,title,[]])
            links.append(f'<a href="{esc(d.PAGE_OF+path)}">{title}</a>')
    return ''.join(links)

def portal(shell):
    data=load()
    obs.check()
    saved.check()
    signal.check()
    entries412=review_entries()
    rows412,text412=measure_listing(data['items'],REVIEW,entries412,REVIEW_GROUPS,'records412')
    for path in (REVIEW+'README.md','proofs/relay412.md','docs/finite-rescue-windows.md'):
        page=d.ROOT/path
        data['items'].append([path,'Writing',waves.heading(page),[]])
        text412[path]=' '.join(sorted(set(re.findall(r'\w+',page.read_text(encoding='utf8').lower().replace('_',' ')))))
    data['items'].append(['rescue-window.html','Interactive','Finite rescue windows in NRF2-active cancer · Illustrated article',[]])
    text412['rescue-window.html']=text412['docs/finite-rescue-windows.md']
    records363_rows,records363_text=measure_listing(data['items'],records363.ROOT,records363.ENTRIES,records363.GROUPS,'records363')
    guides363=collection_guides(data['items'],records363_text)
    records334_rows,records334_text=measure_listing(data['items'],records334.ROOT,records334.ENTRIES,records334.GROUPS,'records334')
    records327_rows,records327_text=measure_listing(data['items'],records327.ROOT,records327.ENTRIES,records327.GROUPS,'records327')
    records309_rows,records309_text=measure_listing(data['items'],records309.ROOT,records309.ENTRIES,records309.GROUPS,'records309')
    newest_rows,newest_text=measure_listing(data['items'],records252.ROOT,records252.ENTRIES,records252.GROUPS,'records252')
    records_rows,records_text=measure_listing(data['items'],records237.ROOT,records237.ENTRIES,records237.GROUPS,'records237')
    waves_rows,waves_text=measure_listing(data['items'],waves.ROOT,waves.ENTRIES,waves.GROUPS,'waves')
    relay_rows,relay_text=measure_listing(data["items"],RELAY,RELAY_STUDIES,RELAY_GROUPS,'relay')
    signal_rows,signal_text=measure_listing(data["items"],signal.ROOT,signal.ENTRIES,signal.GROUPS,'signal')
    saved_rows,saved_text=measure_listing(data["items"],saved.ROOT,saved.ENTRIES,saved.GROUPS,'holding')
    observation_rows,observation_text=measure_listing(data["items"],obs.ROOT,obs.ENTRIES,obs.GROUPS,'observation')
    return_rows,return_text=measure_listing(data["items"],RETURN,RETURNS,RETURN_GROUPS,'return')
    measure_rows,measure_text=measure_listing(data["items"],MEASURE,MEASURES,MEASURE_GROUPS,'measure')
    measure_text.update(return_text)
    measure_text.update(observation_text)
    measure_text.update(saved_text)
    measure_text.update(signal_text)
    measure_text.update(relay_text)
    measure_text.update(waves_text)
    measure_text.update(records_text)
    measure_text.update(newest_text)
    measure_text.update(records309_text)
    measure_text.update(records327_text)
    measure_text.update(records334_text)
    measure_text.update(records363_text)
    measure_text.update(text412)
    for prefix,folder in [('Witness','witness-2026-12-22'),('Window','window-2026-12-22')]+[(n,'memory-2026-12-23/'+n) for n in ('Inside-Protocol','Inside-Pace','Inside-Store','Memory-Timers','Inside-Delay','Inside-Phase','Inside-Absorption')]+[(s['folder'],'renewal-2026-12-23/'+s['folder']) for s in STUDIES]+[(s['folder'],'motion-2026-12-23/'+s['folder']) for s in MOTIONS]:
        fresh=d.ROOT/'papers'/folder
        for file in sorted(fresh.iterdir(),key=lambda p:p.name):
            if not file.is_file() or file.name.startswith('.'):continue
            typ={'.md':'Writing','.lean':'Lean','.py':'Code','.pdf':'PDF','.html':'Interactive'}.get(file.suffix,'Evidence and files')
            names=[]
            title=file.stem
            if typ=='Writing':
                title=file.read_text(encoding='utf8').splitlines()[0].lstrip('# ')
            if typ=='Lean':
                for i,line in enumerate(file.read_text(encoding='utf8').splitlines(),1):
                    found=re.match(r'^(?:theorem|def) (\w+)',line)
                    if found:names.append([i,file.stem+'.'+found[1]])
            data['items'].append([prefix+'/'+file.name,typ,title,names])
    group={'R':('From a return to a record','The reconstruction proof is R01. Follow the apparatus through matter, motion and memory. R13 is the writer result. R14 and R15 above test interactions and the limits of local records.'),
           'C':('The 52 chapters','The original chapter numbers run from clocks and gravitational models through the sky, matter, prediction and learning. Each guide explains its own premises.'),
           'S':('Companions and controls','A source reappearing in two editions counts once as an argument. S06 restores a direct link to the earlier ninth-tick study.')}
    body='''<style>
#collection{max-width:1080px;margin:auto;padding-bottom:4rem}
#collection h1{font-size:clamp(2.45rem,6vw,4.9rem);max-width:17ch;line-height:1.06}
#collection .lead22{max-width:73ch;font-size:1.14rem;line-height:1.6}
#collection h2{font-size:clamp(1.8rem,4vw,2.8rem);margin:2.5rem 0 1rem}
#collection .rail22{display:flex;gap:.7rem 1.4rem;flex-wrap:wrap;margin:1rem 0}
#collection a{text-decoration:underline;text-underline-offset:4px}
#collection .featured22{background:#143f38;color:#fffdf3;padding:clamp(1rem,3vw,2.1rem);border-radius:12px;margin:1.6rem 0;display:grid;grid-template-columns:1.45fr 1fr;gap:2rem;align-items:center}
#collection .featured22 h2{margin:0 0 .7rem;color:#fffdf3}
#collection .featured22 p{line-height:1.53;color:#e1f0e9}
#collection .featured22 a{color:#c3f2de}
#collection .featured22>div{min-width:0}
#collection .bars22 b{display:block;font-size:1.1rem;line-height:1.5}
#collection .bars22 i{display:block;height:13px;background:#a5ebc6;border-radius:2px;margin:.6rem 0 1.15rem}
#collection .bars22 small{color:#e1f0e9}
#collection .find22{border:1px solid #a1b4ad;border-radius:10px;padding:1.1rem;display:grid;grid-template-columns:1fr auto;gap:.75rem}
#collection input,#collection select{min-width:0;padding:.65rem;font:inherit;border:1px solid #537266;border-radius:4px;background:white;color:#143f38}
#collection .line22{display:grid;grid-template-columns:3.3rem 1fr auto;gap:.9rem;padding:1rem 0;border-top:1px solid #b9c6c2;align-items:baseline}
#collection .line22 strong{font:600 .92rem/1.5 monospace;color:#176753}
#collection .line22 a{font-size:.99rem}
#collection .line22 span{display:flex;gap:.5rem .9rem;flex-wrap:wrap}
#collection .line22>a{font-size:1.08rem;text-decoration:none;font-weight:550}
#collection .line22>a:hover{text-decoration:underline}
#collection .find22+div{overflow-wrap:anywhere;font-size:.98rem;padding:.65rem 0}
#collection .find22+div a{display:block;padding:.45rem 0}
#collection .quiet22{color:#42695f;font-size:.95rem;line-height:1.6}
#collection section{scroll-margin-top:2rem}
#collection .dated24 h3{margin:2.4rem 0 .8rem}
#collection .dated24 h3 span{display:block;font:600 .88rem/1.65 monospace;color:#176753;letter-spacing:.02em}
#collection .jump24{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:1rem 1.5rem;margin:1.6rem 0}
#collection .jump24 a{display:block;line-height:1.5;color:#143f38;font-size:1rem}
#collection .jump24 b{display:block;font:600 .85rem/1.6 monospace;color:#176753}
#collection .dated24 .line22 span{justify-content:flex-end;max-width:15rem}
#collection .dated24 .line22 div>a{font-size:1.08rem;font-weight:600}
#collection .dated24 .line22 p{margin:.3rem 0 0}
#collection .line22:target{background:#e6f2e9;box-shadow:0 0 0 .44rem #e6f2e9}
@media(max-width:735px){#collection .dated24 .line22 span{max-width:none;justify-content:flex-start}}
@media(max-width:735px){#collection .featured22,#collection .find22{grid-template-columns:1fr;gap:.8rem}#collection .line22{grid-template-columns:2.8rem 1fr;gap:.4rem}#collection .line22 span{grid-column:2}}
</style>
<div id="collection"><div class="opener"><p class="over">Daniel John Murray &nbsp; / &nbsp; Research in progress &nbsp; / &nbsp; 3 January 2027</p>
<h1>What can a record reveal?</h1>
<p class="lead22">A clock has to be made of something. So does the memory that counts its turns. Can the same mathematical law describe what is measured, the device that measures it and the information that survives?</p></div>
<div class="rail22"><a href="signs601.html">R601 · Compare six gases</a><a href="room600.html">R600 · A Room for a Record</a><a href="papers.html#reader601">R575–R601 · A gravitating reader</a><a href="papers.html#five-ticks">R571–R574 · What returns reveal</a></div>
<div class="rail22"><a href="records570.html">R554–R570 · Making a record</a><a href="records553.html">R546–R553 · Erasing a label</a><a href="records545.html">R501–R545 · Comparisons and prediction</a><a href="records500.html">R452–R500 · Clocks and feedback</a><a href="#records412">R412–R451 · What must a record keep?</a><a href="#records363">R363–@LATEST@ · What can a finite observer establish?</a><a href="#records334">R334–R362 · Who supplies the question?</a><a href="#records327">R327–R333 · Compare two records</a><a href="#records309">R309–R326 · What a record costs</a><a href="#records252">R252–R308 · When to look</a><a href="#records237">R237–R251 · Detectors, records and hidden motion</a><a href="#waves">R192–R236 · Geometry, matter and gravity</a><a href="#relay">R141–R191 · Clocks and readable records</a><a href="#find">Search through R451</a><a href="ida-silence.html">IDA · When silence is a message</a><a href="ida-invitation.html">IDA · The value of a signal</a><a href="ida-pause.html">IDA · Four ways to pause</a><a href="ida-lab.html#next-cue">IDA · Paired outcomes</a><a href="#signal">R128–R140 · Paying for a signal</a><a href="#holding">R117–R127 · Keeping the first answer</a><a href="#observation">@OBSPAN@ · Which laws can a detector see?</a><a href="#return">R78–R101 · What the record keeps</a><a href="#measure">R41–R77 · The observer inside the experiment</a><a href="#motion">R37–R40 · Shared motion</a><a href="#renewal">R23–R36 · What must a reader give back?</a><a href="#hand">R21–R22 · Can we trust the clock?</a><a href="#contact">R19–R20 · What survives mixing?</a><a href="#memory">R16–R18 · The memory test</a><a href="#R">R01–R13</a><a href="#witness">R14 · One bit</a><a href="#window">R15 · One third</a><a href="#C">52 chapters</a><a href="#S">Companions</a><a href="#find">Search proofs and files</a><a href="papers.html">Earlier editions</a></div>
<section id="records412" class="dated24">
<h2>What must a record keep?</h2>
<div class="rail22"><a href="@SRC412@Draft-R451/Relay.md">R451 · Two physical records</a><a href="@SRC412@Draft-R451/Revival.md">A false alarm</a><a href="rescue-window.html">Featured article · Finite rescue windows</a></div>
<p class="lead22">One machine imitates fresh noise. A second machine tests it. How much memory must each carry if neither can fetch more during the experiment?</p>
<div class="rail22"><a href="records/Draft-R444/index.html">R444 · Adjust the budgets</a><a href="records/Draft-R442/index.html">R442 · Choose when to stop</a><a href="records/Draft-R439/index.html">R439 · Change the observer</a></div>
<p>These finite models start with different assumptions about clocks, controls and the information available to a reader. Each replay records the checks run for that study. The proof guide identifies which steps Lean verifies.</p>
<div class="rail22"><a href="@SRC412@README.md">All 40 studies and supplements</a><a href="@SRC412@Where-we-stand-R451.md">Overview through R451</a><a href="@GITHUB@proofs/relay412.md">Lean coverage</a><a href="#find">Search files and proofs</a></div>
@ROWS412@
</section>
<section id="records363" class="dated24">
<h2>What can a finite observer establish?</h2>
<p class="lead22">Two devices agree at four scheduled visits. Change the timing in R408. A pair of visits can now reveal quantum memory in one device, while every triple in the other still admits an explanation with classical notes.</p>
<div class="rail22"><a href="records/Draft-R408/index.html">R408 · Look between visits</a><a href="records/Draft-R405/index.html">R405 · Feed in fresh qubits</a><a href="records/Draft-R403/index.html">R403 · Leave a sign unread</a><a href="records/Draft-R399/index.html">R399 · Follow a message</a><a href="records/Draft-R364/index.html">R364 · Compare two dials</a></div>
<p>R411 returns to the founding law. If the total count is known to be 100, the exchange test at 51 travellers forces the law at every size. The test still ranges over arbitrary paths and mixtures. These studies give mathematical results and model predictions. The proof guide identifies what Lean checks.</p>
<div class="rail22"><a href="@SRC363@Draft-R411/README.md">R411 · The exchange law</a><a href="@SRC363@Draft-R410/README.md">R410 · Four linked comparisons</a><a href="@SRC363@Draft-R407/README.md">R407 · How many visits?</a><a href="@OVERVIEW@">The whole programme</a></div>
<div class="rail22"><a href="@SRC363@README.md">All @TOTAL363@ studies and supplements</a>@GUIDES363@<a href="@SRC363@CHECKS.md">Reproduction checks</a><a href="@PROOF363@">Lean coverage</a><a href="@ZIP363@">Collection ZIP</a><a href="@RELAYPAPERS@Bounded-Observer-R363-R411.zip.sha256">SHA-256</a><a href="#find">Search files and proofs</a></div>
@ROWS363@
</section>
<section id="records334" class="dated24">
<h2>Who supplies the question?</h2>
<p class="lead22">Ask two people to compare their answers after they separate. Did their equipment know which questions were coming? A fair coin can be perfectly unpredictable to you while a device next door already has a copy.</p>
<div class="rail22"><a href="records/Draft-R362/index.html">R362 · Reverse the labels</a><a href="records/Inside-R360/index.html">R360 · Change the timing</a><a href="records/Inside-R358/index.html">R358 · Compare four observers</a><a href="records/Inside-R357/index.html">R357 · Test a clock</a><a href="@OVERVIEW@">The whole programme</a></div>
<p>R334–R360 follow the preparations, clocks and memory an observer needs. The two review drafts, R361 and R362, ask how to test the equipment itself. The win rates in R362 are calculated predictions for questions correlated with the apparatus. No physical trial is reported.</p>
<div class="rail22"><a href="@SRC334@README.md">All 29 studies and supplements</a><a href="@SRC334@R334-R362.md">Read the argument</a><a href="@SRC334@CHECKS.md">Reproduction checks</a><a href="@PROOF334@">Lean coverage</a><a href="@ZIP334@">Collection ZIP</a><a href="@RELAYPAPERS@Bounded-Observer-R334-R362.zip.sha256">SHA-256</a><a href="#find">Search files and proofs</a></div>
@ROWS334@
</section>
<section id="records327" class="dated24">
<h2>What can two records reveal together?</h2>
<p class="lead22">Take a triangle on a grid and rank its three readings. Two models predict all six rankings equally often on every triangle. Compare neighbours in the same trial and the difference appears.</p>
<div class="rail22"><a href="records/Inside-R333/index.html">R333 · Compare two triangles</a><a href="records/Inside-R332/index.html">R332 · Add a site</a><a href="@READ331@README.md">R331 · Two kinds of wave</a><a href="@SRC327@Inside-R330/Switch.md">R330 · Control a switch</a><a href="@OVERVIEW@">The whole programme</a></div>
<p>Could an observer inside the model carry out the test? A working instrument needs a clock, a memory and a way to vary the source. These studies track the cost of each operation and the assumptions about physical dynamics that remain.</p>
<div class="rail22"><a href="@SRC327@README.md">All @TOTAL327@ studies</a><a href="@SRC327@R327-R333.md">Read the argument</a><a href="@SRC327@CHECKS.md">Reproduction checks</a><a href="@PROOF327@">Lean coverage</a><a href="@ZIP327@">Collection ZIP</a><a href="@RELAYPAPERS@Bounded-Observer-R327-R333.zip.sha256">SHA-256</a><a href="#find">Search files and proofs</a></div>
@ROWS327@
</section>
<section id="records309" class="dated24">
<h2>What does it cost to keep a record?</h2>
<p class="lead22">The same six readings can tell two different stories. In one model every string of six bits is equally likely. Without a copy the writer can reverse the process with certainty. Leave a complete copy behind and its chance of returning to blank falls to one in 32.</p>
<div class="rail22"><a href="@SRC309@Inside-R325/Actuate.md">R325 · The cost of a copy</a><a href="@SRC309@Inside-R325/Memory.md">What one mark hides</a><a href="@SRC309@R326.md">R326 · Check two published tables</a><a href="@OVERVIEW@">The whole programme</a></div>
<p>Can two estimates have come from the same measurements? R326 tests one reconstruction against public quantum data. The first prediction fails. The arithmetic narrows the possible explanations without identifying how the original records were processed.</p>
<div class="rail22"><a href="@SRC309@README.md">All 18 studies in order</a><a href="@SRC309@R309-R326.md">Read the argument</a><a href="@SRC309@CHECKS.md">Reproduction checks</a><a href="@PROOF309@">Lean coverage</a><a href="@ZIP309@">Collection ZIP</a><a href="@RELAYPAPERS@Bounded-Observer-R309-R326.zip.sha256">SHA-256</a><a href="#find">Search files and proofs</a></div>
@ROWS309@
</section>
<section id="records252" class="dated24">
<h2>When does waiting help?</h2>
<p class="lead22">A reader travels around 32 sites. It can collect the signal on every tick, or let the wave evolve between three bursts of visits. In this model, the reader that waits recovers more of the state by the same deadline.</p>
<div class="rail22"><a href="records/Inside-R308/index.html">R308 · Try the timing test</a><a href="@NEWSRC@Inside-R308/Scaling.md">The clock proof</a><a href="records/Inside-R307/index.html">R307 · Seven of eleven</a><a href="records/Inside-R300/index.html">R300 · Memory and motion</a><a href="records/Inside-R254/index.html">R254 · A triangle and a clock</a></div>
<p>For the larger question, read <a href="@OVERVIEW@">What would a theory of everything have to show?</a> The studies below distinguish a mathematical result, the physical assumptions that make it applicable and the experiment that could test them.</p>
<div class="rail22"><a href="@NEWSRC@README.md">All 57 studies in order</a><a href="@NEWSRC@CHECKS.md">Reproduction checks</a><a href="@NEWPROOF@">Lean coverage</a><a href="@NEWZIP@">Collection ZIP</a><a href="@RELAYPAPERS@Bounded-Observer-R252-R308.zip.sha256">SHA-256</a><a href="#find">Search files and proofs</a></div>
@NEWROWS@
</section>
<section id="records237" class="dated24">
<h2>Where did the other wave go?</h2>
<p class="lead22">Two rings look identical at rest. Give the particles the same pattern of local phase changes and the mean energy cost agrees, too. Yet a detector can show waves travelling both ways in one ring and only one way in the other.</p>
<div class="rail22"><a href="records/Inside-R251/index.html">R251 · Try the detector</a><a href="@RECORDSSRC@Inside-R251/Clocks.md">Compare the clocks</a><a href="@RECORDSSRC@Inside-R251/Balance.md">Bound the missing response</a><a href="@RECORDSSRC@Inside-R251/Matter.md">What follows for matter?</a></div>
<p>Choose <strong>Equal speeds</strong>, then <strong>Slow partner</strong>. Watch the sum of the two kick costs. It stays fixed even as one wave slips below the detector’s threshold. Press <strong>Include both waves</strong> to find it again. The model exposes a limit of what we can infer about motion from measurements at rest.</p>
<h3>Three ways to test a missing signal</h3>
<p>Change where the signal starts. Give the receiver longer to listen. Or look in a direction the original test missed. These studies ask when silence can rule out a physical model and when it tells us about the instrument. The examples below are mathematical tests and simulations.</p>
<div class="rail22"><a href="records/Inside-R250/index.html">R250 · Change the launch</a><a href="records/Inside-R249/index.html">R249 · Change the deadline</a><a href="records/Inside-R246/index.html">R246 · Between directions</a><a href="records/Inside-R245/Detector.pdf">R245 · Read the detector paper (PDF)</a></div>
<div class="rail22"><a href="@RECORDSSRC@README.md">All 15 studies in order</a><a href="@RECORDSSRC@CHECKS.md">Reproduction checks</a><a href="@RECORDSPROOF@">Lean coverage</a><a href="@RECORDSZIP@">Collection ZIP</a><a href="@RELAYPAPERS@Bounded-Observer-R237-R251.zip.sha256">SHA-256</a><a href="#find">Search files and proofs</a></div>
@RECORDSROWS@
</section>
<section id="waves" class="dated24">
<h2>What does a detector change by looking?</h2>
<p class="lead22">Two waves begin with equal energy. One changes the shape of space. One moves through a material field. The detector reacts to the second wave and adds its own gravity to the experiment. Can it tell which wave arrived while leaving the rest of the system almost undisturbed?</p>
<div class="rail22"><a href="records/Inside-R236/index.html">R236 · Try the detector</a><a href="@WAVESSRC@Inside-R236/Record.md">Read the construction</a><a href="@WAVESSRC@Inside-R236/Cost.md">What it costs</a><a href="@WAVESSRC@CORRECTIONS.md">Normalization correction</a><a href="@WAVESSRC@Inside-R236/Checks.md">What Lean checks</a></div>
<p>Switch between <strong>Shape wave</strong> and <strong>Material wave</strong> at the end of the trial. Then press <strong>Lose coherence</strong>. In the model the information lives in the relative phase of two alternatives inside the detector. The price of keeping a fixed advantage at higher wave number grows quadratically for this specific way of measuring. A local preparation and readout remain open.</p>
<h3>How did we get here?</h3>
<p>Follow a wave backwards. Which clock timed it? Which material kept the record? Which motion and gravity laws could give the same answers? Each step specifies the measurements and assumptions it needs. These studies combine written arguments, selected Lean proofs, simulations and a separate reanalysis of published qubit data.</p>
<div class="rail22"><a href="#R192">Start at R192</a><a href="records/Inside-R204/index.html">R204 · What every pair can miss</a><a href="records/Inside-R223/index.html">R223 · Two geometries</a><a href="records/Inside-R235/index.html">R235 · What the clocks miss</a></div>
<div class="rail22"><a href="@WAVESSRC@README.md">All 45 studies in order</a><a href="@RELAYPAPERS@Bounded-Observer-R192-R236.zip">Collection ZIP</a><a href="@RELAYPAPERS@Bounded-Observer-R192-R236.zip.sha256">SHA-256</a><a href="#find">Search files and proofs</a><a href="#relay">Earlier studies</a></div>
@WAVESROWS@
</section>
<section id="relay" class="dated24">
<h2>What must stay the same when a clock restarts?</h2>
<p class="lead22">Wait a moment and use that instant as the new starting point. Can the wait quietly give one possible record more weight than another? R191 takes this question back to the original exchange law.</p>
<p>The law gives whole counts. If a new starting point obeys that same law on the same tests after a common change of gain, a nonzero shift in relative weights has a minimum size. Lean checks the finite obstruction. The paper then considers a single coherent, continuous advance with stationary, additive timing. If restarts work arbitrarily close to zero, removing the common gain leaves <strong>unitary motion</strong>. Every finite Hermitian generator still fits.</p>
<div class="rail22"><a href="@RELAYSRC@Inside-R191/Main.md">R191 · The counting argument</a><a href="@RELAYSRC@Inside-R191/LoadLaw.lean">Read the Lean proof</a><a href="@RELAYSRC@Inside-R191/Clock.md">From counts to motion</a><a href="@RELAYSRC@Inside-R191/Checks.md">What was verified?</a></div>
<h3>When do two clocks agree?</h3>
<p>Choose <strong>High contrast</strong> in R190. In the model, reversing two controls changes the probability of one outcome from almost zero to almost one. All 150 separate readings can survive a hidden rotation that swaps those predictions. To test alignment in R191, keep the phase at 90° per tick and the window at eight ticks. Switch from <strong>Aligned</strong> to <strong>45°</strong>. The mean probability of a click in the normally dark detector rises from zero to 25%, with every frequency unchanged.</p>
<div class="rail22"><a href="records/Inside-R190/index.html">R190 · Reverse two controls</a><a href="@RELAYSRC@Inside-R191/Calibration.md">Three fits to the same data</a><a href="records/Inside-R191/index.html">R191 · Turn one clock</a><a href="@RELAYSRC@Inside-R191/Compare.md">Read the comparison</a><a href="@RELAYSRC@Inside-R191/Dial.md">Calibrate a dial</a></div>
<h3>Can a clock imitate gravity?</h3>
<p>Try <strong>Direct coupling</strong> in R188 to see how the probes can give a misleading signal. Then compare <strong>Base case</strong> and <strong>Exact copy</strong> in R189. The energy cap of 3.75 limits the copy in the ring model, but R190 shows that the target also violates that cap. At 5 units a positive clock copies the selected record exactly. These simulations leave the gravitational law open.</p>
<div class="rail22"><a href="records/Inside-R188/index.html">R188 · Isolate two probes</a><a href="records/Inside-R189/index.html">R189 · Change the budget</a><a href="@RELAYSRC@Inside-R190/Work.md">R190 · Check the target’s energy</a><a href="@RELAYSRC@Inside-R190/Data.md">Check a public instrument trace</a></div>
<div class="rail22"><a href="@RELAYSRC@R188-R191.md">R188–R191 in order</a><a href="@RELAYPAPERS@Bounded-Observer-R188-R191.zip">Four-study archive</a><a href="@RELAYPAPERS@Bounded-Observer-R188-R191.zip.sha256">SHA-256</a><a href="#relay-190">Browse the studies</a><a href="@RELAYSRC@README.md">All @RELAYTOTAL@ studies</a><a href="#find">Search proofs and files</a></div>
<h3>Which clock rule can the observer read?</h3>
<p class="lead22">Change two bits and read a third. Two rules for time give almost the same score, close to 2. Now change how the third bit starts. The next comparison comes out near +1 for the square root of total energy and near −1 for a clock driven by mean energy.</p>
<p>In R187, switch between <strong>Square root</strong> and <strong>Mean energy</strong>. Watch the second reading change sign. Then choose <strong>Linear field</strong>. The first score cannot exceed 1 for the specified additive fields. Try <strong>Erase contrast</strong> to see how timing fluctuations can hide the signal.</p>
<div class="rail22"><a href="records/Inside-R187/index.html">R187 · Try the two readings</a><a href="@RELAYSRC@Inside-R187/Three.md">How the test works</a><a href="@RELAYSRC@Inside-R187/Budget.md">What timing can spoil</a><a href="@RELAYSRC@Inside-R187/Cone.md">Which signals must arrive?</a><a href="@RELAYSRC@Inside-R187/Checks.md">Reproduce R187</a></div>
<p>These are predictions in a model with one shared expansion rate for the mean rule and a quantum phase for each energy under the square-root rule. No experiment has been run. A nonlinear interaction can imitate the readings. Even a large difference across the whole system can leave one local observer with almost no evidence.</p>
<h3>Where does the clock come from?</h3>
<p>First ask what a device must remember to reverse a signal at just the right tick. Put its reference, timing and energy inside the model. Finally ask whether the observer can gather enough records to tell two predictions apart.</p>
<div class="rail22"><a href="records/Inside-R182/index.html">R182 · Wait eight ticks</a><a href="records/Inside-R183/index.html">R183 · Shift one clock</a><a href="records/Inside-R184/index.html">R184 · Follow the carrier</a><a href="records/Inside-R185/index.html">R185 · Compare the pair</a><a href="records/Inside-R186/index.html">R186 · Keep half the record</a><a href="@RELAYSRC@R182-R187.md">R182–R187 in order</a><a href="@RELAYSRC@README.md">All @RELAYTOTAL@ studies</a></div>
<div class="rail22"><a href="@RELAYPAPERS@Bounded-Observer-R182-R187.zip">R182–R187 archive</a><a href="@RELAYPAPERS@Bounded-Observer-R182-R187.zip.sha256">SHA-256</a><a href="#relay-186">Browse the studies</a><a href="#find">Search the proofs</a></div>
<h3>What every pair can miss</h3>
<p class="lead22">Choose any two of six clocks. Reset the apparatus and repeat with every other pair. Two models agree on every result. Connect a third clock before resetting the apparatus and the models give different answers.</p>
<p>R181 shows how the sign around a loop can escape every pair in a quadratic model. A separate example adds an interaction that needs three excited oscillators. Both comparisons use calculated responses. In the quadratic model, ideal clock histories determine the wave operator on the accessible part of the system, up to a choice of coordinates.</p>
<div class="rail22"><a href="records/Inside-R181/index.html">R181 · Try the third clock</a><a href="@RELAYSRC@Inside-R181/Signs.md">How many contacts?</a><a href="@RELAYSRC@Inside-R181/Echo.md">Test the interaction</a><a href="@RELAYSRC@Inside-R181/Clocks.md">Reconstruct the wave law</a><a href="@RELAYSRC@Inside-R181/Records.md">What survives without a wave model?</a><a href="@RELAYSRC@Inside-R181/Checks.md">Reproduce R181</a></div>
<h3>How does the clock reach the hidden system?</h3>
<p>R176 extends the material clock argument of R175 to a model with more general spatial curvature. R177 gives a classical field that stays quiet. R178 changes the assumptions by introducing quantum fluctuations and an external drive. In R179 the clocks and the hidden modes affect each other. R180 assumes a particular stack of layers. R181 drops that architecture and asks what the clocks can still identify.</p>
<div class="rail22"><a href="records/Inside-R176/index.html">R176 · Match three regions</a><a href="@RELAYSRC@Inside-R177/README.md">R177 · Find the quiet field</a><a href="records/Inside-R178/index.html">R178 · Try a false positive</a><a href="records/Inside-R179/index.html">R179 · Exchange two clocks</a><a href="records/Inside-R180/index.html">R180 · Find the hidden direction</a><a href="@RELAYSRC@R176-R181.md">R176–R181 in order</a><a href="@RELAYSRC@README.md">R141–R191 guide</a></div>
<h3>Can a clock test the law that makes it tick?</h3>
<p class="lead22">Imagine two pulses leaving a box in opposite directions. Your instrument says the box balances. Change what the detector counts. Does the balance survive?</p>
<p>R173 compares two moving instruments. R174 asks how to weight their signals. R175 tests a single clock rule on different preparations. In the stated model this restricts the gravitational law. A clock that adjusts its own rate can still conceal a current.</p>
<div class="rail22"><a href="records/Inside-R175/index.html">Hide a current</a><a href="records/Inside-R174/index.html">Balance the box</a><a href="records/Inside-R173/index.html">Try two signals</a><a href="@RELAYSRC@R165-R175.md">R165–R175 guide</a><a href="@RELAYSRC@Inside-R175/One.md">Read the derivation</a><a href="@RELAYSRC@Inside-R175/Checks.md">Reproduce the tests</a></div>
<h3>Which interactions can shared measurements miss?</h3>
<p class="lead22">Two spins can exchange their states while an instrument that compares their common motion sees nothing change. Let a control act more strongly on one site than another. That same exchange can now produce orthogonal states.</p>
<p>R162 counts the preparation steps in an ideal experiment. R163 finds a single-carrier law that fails on two copies and a geometry that survives. In R164, reversing three pulses tests whether another direction can obey that geometry. A separate experiment finds which parts move independently. The calculations use finite quantum models and synthetic data.</p>
<div class="rail22"><a href="records/Inside-R163/index.html">Try four clock ticks</a><a href="@RELAYSRC@Inside-R164/README.md">Reverse three pulses</a><a href="@RELAYSRC@Inside-R164/Profiles.md">Find hidden interactions</a><a href="@RELAYSRC@Inside-R164/Exchange.md">Recover signed couplings</a><a href="@RELAYSRC@Inside-R163/Geometry.md">Compare two records</a><a href="@RELAYSRC@Inside-R162/README.md">Count the steps</a><a href="@RELAYSRC@README.md">All @RELAYTOTAL@ studies</a></div>
<h3>How far can one detector see?</h3>
<p class="lead22">Prepare a system in three steps. Does it return to that state? In R161 two models agree on the leading signal at high momentum. Change the measurement. At one chosen time the first model predicts a certain return, the second about a 57% chance. Try the extra connection that makes the difference.</p>
<p>In a finite quantum model with repeatable controls, can one starting state reveal a shared quadratic law across the entire space accessible from that state? The exact test uses four preparation steps in three dimensions, or three with a more demanding measurement near zero time. The twenty-trial rule only distinguishes the two specific models in the example.</p>
<div class="rail22"><a href="records/Inside-R161/index.html">R161 · Find the hidden state</a><a href="@RELAYSRC@Inside-R161/README.md">The main argument</a><a href="@RELAYSRC@Inside-R161/Short.md">Three steps</a><a href="@RELAYSRC@Inside-R161/Echo.md">Test the controls</a><a href="@RELAYSRC@Inside-R161/Frame.md">Two moving copies</a><a href="@RELAYSRC@Inside-R161/Tip.md">Twenty trials</a><a href="@RELAYSRC@Inside-R161/Checks.md">What Lean checks</a><a href="@RELAYSRC@README.md">All @RELAYTOTAL@ studies and archives</a></div>
<h3>Why vary the delay?</h3>
<p>R160 assumes the preparation represents all relevant states equally. A single late reading can hide a split in energy levels. Varying the delay reveals the split in the example. A calibrated clock and repeated trials are essential to this limiting test.</p>
<div class="rail22"><a href="records/Inside-R160/index.html">R160 · Change the timing</a><a href="@RELAYSRC@Inside-R160/README.md">The detector test</a><a href="@RELAYSRC@Inside-R160/NoTag.md">Without an idle reference</a><a href="@RELAYSRC@Inside-R160/Checks.md">Checks and assumptions</a></div>
<h3>How much can two short waves reveal?</h3>
<p>Imagine trying to measure motion on a ring when you can only prepare a wave on part of it. In R159, repeat the preparation with a sign change halfway along it. The right combination of both readings gives the answer for a wave spanning the ring. The measurement’s Fourier range must fit half the patch. The smallest possible worst-case error multiplier for this linear reconstruction is two.</p>
<p>Try the approximation when another body can interfere. Then ask what happens if each instrument loses its energy zero. Under specific assumptions about motion on a lattice and the gaps between levels, a common geometry can still emerge in the limit. A common drift remains out of reach.</p>
<div class="rail22"><a href="records/Inside-R159/index.html">R159 · Try the two waves</a><a href="@RELAYSRC@Inside-R159/README.md">The local measurement</a><a href="@RELAYSRC@Inside-R159/Trial.md">Six simulated readings</a><a href="@RELAYSRC@Inside-R159/Width.md">What gaps can reveal</a><a href="@RELAYSRC@Inside-R159/Evidence.md">Check a published figure</a><a href="@RELAYSRC@Inside-R159/Checks.md">What Lean verifies</a></div>
<h3>When can the next reading break a tie?</h3>
<p>Three tones give a ratio of two gaps. In the R158 example it starts at 2 and reaches 2.05 and 2.15 after one and two steps of momentum. Two sets of masses explain all three readings under the common square-root law. At three steps the predictions split, one at 2.26186 and the other at 2.24132.</p>
<div class="rail22"><a href="records/Inside-R158/index.html">R158 · Change the third reading</a><a href="@RELAYSRC@Inside-R158/README.md">The uniqueness proof</a><a href="@RELAYSRC@Inside-R158/Pair.md">Two bodies on seven sites</a><a href="@RELAYSRC@Inside-R158/Checks.md">Checks and assumptions</a></div>
<h3>Can a moving detector test its own energy law?</h3>
<p>In R157, waves reach a single alarm along different paths. When the proposed internal law holds on every state the model can reach, the waves cancel there at all times. The converse holds with exact cancellation and coherent access to all the required couplings. A finite run without a click can still miss a small signal.</p>
<p>Now move the instrument. Different laws of motion give the same long-run average in the example. To tell them apart, track three energy levels with a common momentum in each run. Divide the full span by the gap between the two lowest levels. Under the square-root law, raising momentum along one ray must raise the ratio. The simulated rival drops from 4.874 to 4.766, a reversal even allowing ±0.05 per reading.</p>
<div class="rail22"><a href="records/Inside-R157/index.html">R157 · Move the instrument</a><a href="@RELAYSRC@Inside-R157/README.md">Follow the paths</a><a href="@RELAYSRC@Inside-R157/Motion.md">Check the ratio test</a><a href="@RELAYSRC@Inside-R157/Checks.md">What Lean verifies</a></div>
<h3>What does the detector need to see?</h3>
<p>R155 uses complete energy readings at 19 settings in a finite model with three momentum directions. Two models agree at the first 18. The last reading separates them. R156 starts instead with one prepared state, changes the controls up to three times and compares exact energy moments on the states it can reach.</p>
<div class="rail22"><a href="records/Inside-R156/index.html">R156 · Try the third turn</a><a href="@RELAYSRC@Inside-R156/README.md">Why two can fall short</a><a href="records/Inside-R155/index.html">R155 · Try the two models</a><a href="@RELAYSRC@Inside-R155/Finite.md">Why 19 settings work</a><a href="@RELAYSRC@Inside-R155/Rate.md">Can the detector see the change?</a></div>
<p><a href="#relay-145">What can a return time tell us?</a> Start with two pulses racing to the same clock. Let the reflector move, then change the question. How much energy do two beams need to make a pair of particles?</p>
<div class="rail22"><a href="records/Inside-R150/index.html">R150 · Race two pulses</a><a href="records/Inside-R151/index.html">R151 · Move the mirror</a><a href="records/Inside-R153/index.html">R153 · Reduce the pulse</a><a href="records/Inside-R154/index.html">R154 · Compare two beams</a></div>
<h3>IDA · When silence is a message</h3>
<p>You are more likely to get an offer to check a puzzle when its next step changes. If no offer arrives by the deadline, what can you infer? Try an invented example where the meaning of silence changes the ranking of two reminder rules. A separate calculation shows why 100 people per group would leave an earlier example inconclusive. No benefit has been measured.</p>
<div class="rail22"><a href="ida-silence.html">Test two examples</a><a href="@IDASRC@Silence/README.md">The proposed comparison</a><a href="@IDASRC@Silence/Silence.lean">Lean steps</a><a href="@IDASRC@Frozen/README.md">Sampling uncertainty</a><a href="@IDASRC@Frozen/Frozen.lean">Lean bounds</a></div>
<h3>IDA · Is one more reading worth the cost?</h3>
<p>Suppose someone would welcome either quiet or an offer to check a reminder. Would a signal help us decide when to offer? Try an invented table where the value of a signal changes once we account for missing outcomes and the burden of measuring. A request or refusal always takes priority.</p>
<div class="rail22"><a href="ida-invitation.html">Compare the options</a><a href="@IDASRC@Invitation/README.md">What to measure first</a><a href="@IDASRC@Invitation/Choice.md">The decision proof</a><a href="@IDASRC@Invitation/Invitation.lean">Lean steps</a><a href="@IDASRC@Invitation/Checks.md">Verification</a></div>
<h3>IDA · What happens during a quiet pause?</h3>
<p>In a separate design exercise, put a fictional parcel task aside. Choose when you learn about a reminder and whether the break includes questions. All four routes offer the same card on return. Coming back to the task cannot by itself tell us how a quiet pause felt. The walkthrough collects no answers.</p>
<div class="rail22"><a href="ida-pause.html">Try four routes</a><a href="@IDASRC@Pause/README.md">Read the proposed comparison</a><a href="@IDASRC@Pause/Quiet.lean">Check the proof</a><a href="@IDASRC@Pause/Strata.md">Compare two groups</a></div>
<div class="rail22"><a href="@IDASRC@Wear/README.md">IDA · Wearing a sensor</a><a href="@IDASRC@Asking/README.md">IDA · Asking before the cue</a><a href="@IDASRC@Coordination/README.md">IDA · What must the note say?</a><a href="@IDASRC@TimingReplay/README.md">IDA · Check the disclosure time</a></div>
@RELAYROWS@
</section>
@SIGNAL@
@HOLDING@
@OBSERVATION@
<section id="return" class="dated24">
<div class="featured22"><div>
<p><strong>R101 · A test with one bit</strong></p>
<h2>Can a record select a law of motion?</h2>
<p>Send one bit along two routes. Recombine the waves and record which output fired. Knowing the controls, can a reader use the output label and remaining signal to recover the bit perfectly after every prior journey?</p>
<p>Assume a homogeneous, continuous-time unitary wave with at least two active directions, finite propagation and irreducible internal dynamics. Perfect recovery in every comparison forces a Dirac law up to a common drift. Change to discrete ticks and the conclusion can fail.</p>
<div class="rail22"><a href="records/R101/Explore/index.html">Explore R101</a><a href="@RETURN@R101/Cone/README.md">Read the assumptions and proof</a></div></div>
<div class="bars22"><b>Another test with archived data</b><p>40 parity contacts per layout<br>13 Sycamore layouts<br><strong>520 of 520 contacts recovered</strong></p>
<small>The researchers hid the column names and shuffled the columns. The algorithm knew the circuit family. This tests reconstruction separately from the wave calculation.</small>
<div class="rail22"><a href="@RETURN@R101/Map/README.md">See the method and timing errors</a></div></div></div>
<section id="find"><h2>Find a proof or a paper</h2><p class="quiet22">Search by question, file, definition or theorem name. For R41–R451 you can also search the words in the papers. The checks for each study specify what has been verified. For all indexed libraries use the <a href="proofs.html">combined Lean directory</a>.</p>
<div class="find22"><input type="search" id="lookup22" aria-label="Search research files" placeholder="Try first answer, R125, register_bound or Dirac"><select id="kind22" aria-label="Source type"><option value="">All files</option>'''
    for typ in ['Writing','Lean','Interactive','PDF','Code','Evidence and files']:
        body+=f'<option value="{typ}">{typ} ({sum(x[1]==typ for x in data["items"])})</option>'
    body+='</select></div><div id="matches22" aria-live="polite"></div></section>'
    body+='''<h2>What can survive a measurement?</h2>
<p class="lead22">R78–R101 · Follow a bit from a working reader to an interference experiment. Compare <a href="@RETURN@R101/Engine/README.md">three cosmological models with a seven-step quantum reader</a>. At a common density fraction, the calculated chances of finding the reader at its final step are 100%, 10.54% and 0.21%. The separate Sycamore study uses archived measurements.</p>
<div class="rail22"><a href="@RETURN@README.md">Reading guide</a><a href="@RETURNPROOF@">Lean proof index</a><a href="@RETURN@CHECKS.md">Checks and limits</a><a href="@RETURN@R101/README.md">R101 research map</a><a href="@RETURN@After-R78/README.md">A second observer</a><a href="@RETURN@Pressure.md">Measurement pressure</a></div>
@RETURNROWS@
</section>
<section id="measure" class="dated24">
<div class="featured22"><div>
<p><strong>R77 · Two clocks, one signal</strong></p>
<h2>Can a stronger probe hide a weaker response?</h2>
<p>Double the strength of a probe and halve the clock’s response per unit of strength. In one model, every reading agrees when two internal levels shift apart. Move them together and the clocks give different answers.</p>
<div class="rail22"><a href="records/R77/Demo/index.html">Compare the clocks</a><a href="@MEASURE@R77/Port/README.md">How the test works</a><a href="@MEASURE@R77/Inverse/README.md">The inverse problem</a></div></div>
<div class="bars22"><b>One detector, same setting</b><p>Clock A · 10.00%</p><i style="width:37.78%"></i><p>Clock B · 26.47%</p><i style="background:#ffb780"></i>
<small>Predicted probabilities for the +X preparation with a common shift. The values assume the balanced interaction and a calibrated reference. No laboratory data.</small></div></div>
<h2>From hidden histories to moving clocks</h2>
<p class="lead22">R41–R77 · Ongoing research. Each title opens the study, including its assumptions. The demonstrations show model predictions. The proof index separates checked statements from the conclusions that still need a physical test.</p>
<div class="rail22"><a href="@MEASURE@README.md">Reading guide</a><a href="@MEASUREPROOF@">Lean proof index</a><a href="@MEASURE@CHECKS.md">Checks and limits</a><a href="#R77">R77 clock study</a></div>
@MEASUREROWS@
</section>
<section id="motion" style="scroll-margin-top:4rem">
<h2>From a working reader to shared motion</h2>
<p class="lead22">R37–R40 · Follow what a reader can hide, which motion a record can select and what happens when two clocks share a part.</p>
<div class="rail22"><a href="@MOTION@README.md">Replay four studies</a><a href="@MOTIONPROOF@">89 new Lean statements</a><a href="@MOTION@Inside-SharedMotion/Checks.md">Proof coverage</a></div>
@MOTIONROWS@
</section>
<section id="renewal" style="scroll-margin-top:4rem">
<div class="featured22"><div><h2>Which clock wins?</h2>
<p>Two clock designs. Eight possible offsets. Guess the right offset and leave the clocks ready for another observer. The winner changes twice when we change the memory available to the reader.</p>
<div class="rail22"><a href="records/Inside-Meter/index.html">Change the reader</a><a href="records/Inside-Meter/Inside-meter.pdf">Read R36</a><a href="@NEW@README.md">Replay all 14 studies</a></div></div>
<div class="bars22"><b>One known answer slot</b><p>B wins by 2/128</p><b>Two equally likely slots</b><p>A wins by 1/256</p><b>Two slots and a returned bit</b><p>B wins by 1/128</p><small>Exact finite model. The bit can remain correlated with the answer. No experimental data.</small></div></div>
<h2>From a contact to a working reader</h2><p class="lead22">R23–R36 · Start with one reused cell. Follow what changes when an observer has to supply a blank record, identify its clock and leave an apparatus someone else can use.</p>
<div class="rail22"><a href="#R30">Go to the clocks</a><a href="#R33">Go to the time law</a><a href="#R35">Go to the two readings</a><a href="@INDEX@">562 new proof entries</a></div>
@STUDIES@
</section>
<section class="featured22"><div><h2>Catch the clock in the act</h2><p>Three machines copy a bit perfectly and return to the start. Stop halfway and compare the same joint event on two inputs. Under precise restrictions, the difference reveals a constraint on which parts interact.</p>
<div class="rail22"><a href="records/00-RELAY.html">Try the model</a><a href="records/Inside-Relay/Clock-writes.pdf">Read the paper</a><a href="@SRC@Inside-Relay/RelayLaw.lean#L100">Read the theorem</a></div></div>
<div class="bars22"><b>50 points · Minimum preparation cost</b><i></i><b>25 points · Pairwise at the width limit</b><i style="width:50%;background:#ffb780"></i>
<small>Probability difference in percentage points. Exact model values, pending physical testing.</small></div></section>
<p class="lead22"><strong>What remains open?</strong> Different interactions can have identical energy levels and preparation cost. The programme has yet to derive the actual interaction, particle spectrum or cosmic history of our universe from the starting rule.</p>
<div class="rail22"><a href="@ROOT@README.md">Premises and results</a><a href="@ROOT@CHECKS.md">Reproduce the checks</a><a href="@READ@Inside-Relay/Tests.md">Controls and proposed test</a><a href="@ROOT@PROOFS.md">Formal sources</a><a href="claims.html?kind=F">Failed extensions</a></div>
<section id="witness" style="scroll-margin-top:4rem">
<h2>Can one bit settle the question?</h2>
<p class="lead22"><strong>R14 · Testing a proposed interaction.</strong> Two model machines have opposite interactions involving every bit. At equilibrium every measurement on fewer than all the bits agrees. Prepare the first bit in an equal positive superposition and the others in zero. Now measure the first bit along the Y axis.</p>
<div class="featured22" style="background:#243953">
<div>
<label for="bits22">Machine size · <output id="nbits22" for="bits22">6 bits</output></label>
<input id="bits22" type="range" min="2" max="10" value="6" style="display:block;width:100%;margin:.8rem 0;accent-color:#a5ebc6">
<label for="time22">Elapsed time · <output id="when22" for="time22">1.00</output> × reference time</label>
<input id="time22" type="range" min="0" max="200" value="100" style="display:block;width:100%;margin:.8rem 0;accent-color:#a5ebc6">
<label><input id="prep22" type="checkbox" checked style="width:1.2em;height:1.2em;accent-color:#a5ebc6;vertical-align:middle"> Prepare the input before running</label>
<p id="sector22" style="font-size:1rem">62 nonempty proper subsets agree at equilibrium. Squared distance between the equilibrium marks = 1/64.</p>
</div>
<div class="bars22" aria-live="polite">
<small>Probability of a positive Y reading</small>
<b>Machine A · <output id="probA22">100%</output></b><i id="barA22"></i>
<b>Machine B · <output id="probB22">0%</output></b><i id="barB22" style="width:0%;background:#ffb780"></i>
<small id="note22">After preparation the two signs rotate the first bit in opposite directions.</small>
</div></div>
<p class="quiet22">Try more bits. The distance between the equilibrium marks shrinks while the timed contrast remains. Uncheck preparation to read the equilibrium state. The reference time is π divided by twice the natural logarithm of 3. These are exact model probabilities, with a full interaction across the machine and a calibrated clock.</p>
<div class="rail22"><a href="@WIT@README.md">Paper and counterexample</a><a href="@WIT@WitnessLaw.lean#L56">Combined theorem</a><a href="@WIT@Checks.md">32 local proof checks</a><a href="@WIT@results.txt">Model calculations</a></div>
<script>
(()=>{
 const id=k=>document.getElementById(k+'22');
 function refresh(){
   const N=Number(id('bits').value),n=2**N,t=Number(id('time').value)/100,prep=id('prep').checked;
   id('nbits').value=N+' bits';id('when').value=t.toFixed(2);
   id('sector').textContent=(n-2)+' nonempty proper subsets agree at equilibrium. Squared distance between the equilibrium marks = 1/'+n+'.';
   const signal=prep?Math.sin(t*Math.PI/2):0;
   for(const [name,p] of [['A',50*(1+signal)],['B',50*(1-signal)]]){
      id('prob'+name).value=Number(p.toFixed(2))+'%';id('bar'+name).style.width=p+'%';
   }
   id('note').textContent=prep?'After preparation the two signs rotate the first bit in opposite directions.':'At equilibrium the first bit is maximally mixed in both machines.';
 }
 for(const k of ['bits','time','prep'])id(k).addEventListener('input',refresh);
 refresh();
})()
</script></section>
<section id="window" style="scroll-margin-top:4rem">
<h2>Can a memory tell what wrote it?</h2>
<p class="lead22"><strong>R15 · A test at one third of a tick.</strong> Change the preparation to three plus signs. In this finite model the direct writer gives three minus signs with probability <strong>18.75%</strong>. For a fixed sum of one- and two-qubit terms on these qubits the ceiling is <strong>6.25%</strong> at the same energy range. Widen that range and the difference can disappear. These predictions await physical testing.</p>
<p>The same paper constructs two worlds with different energy spectra that agree on every accessible local history. Both can protect a three-bit record against one phase flip.</p>
<div class="rail22"><a href="records/Window/index.html">Change the range</a><a href="records/Window/Which-law.pdf">Nine-page paper</a><a href="@WIN@Checks.md">72 Lean statements</a><a href="@WIN@WindowLaw.lean#L75">Combined theorem</a><a href="@WIN@Trial.md">Experiment and controls</a></div>
</section>
<section id="memory" style="scroll-margin-top:4rem">
<h2>What did the memory cost?</h2>
<p class="lead22">A bit can supply all the energy for the change it records. Reverse the role of the bit. With stable calibration, two measurements separate the energy of the system from the energy of the memory. The model fails to identify the gap if the memory never changes.</p>
<div class="rail22"><a href="records/Inside-Store/index.html">Reverse the bit</a><a href="@MEM@README.md">Reading order and checks</a><a href="@MEM@Inside-Store/Apparatus.md">Why the first experiment fails</a></div>
<div class="line22" id="R16"><strong>R16</strong><a href="@MEM@Inside-Protocol/README.md">How long can a laboratory predict itself?</a><span><a href="@MEM@Inside-Protocol/Checks.md">9 Lean statements</a><a href="@MEM@Inside-Protocol/protocol.txt">Results</a></span></div>
<div class="line22" id="R17"><strong>R17</strong><a href="@MEM@Inside-Pace/README.md">Can time reveal an invisible swap?</a><span><a href="records/Inside-Pace/index.html">Try it</a><a href="records/Inside-Pace/Invisible-swap.pdf">PDF</a><a href="@MEM@Inside-Pace/Checks.md">34 statements</a></span></div>
<div class="line22" id="R18"><strong>R18</strong><a href="@MEM@Inside-Store/README.md">Can a memory measure the law that moves it?</a><span><a href="records/Inside-Store/index.html">Try it</a><a href="@MEM@Inside-Store/GapRead.lean">Lean</a><a href="@MEM@Inside-Store/Checks.md">32 statements</a></span></div>
<p class="quiet22">R16 and R17 each start from R15. R18 tests the assumptions of R17. The independent reference, available interactions and measurement method remain inputs. Local proof checks cover the stated mathematics. No new hardware results are claimed.</p>
</section>
<section id="hand" style="scroll-margin-top:4rem">
<h2>The bit that never flipped</h2>
<p class="lead22">Sort readings of an isolated bit by the position of an internal clock. The chance of reading 1 can go from 10% to 90% with zero flips. Try reversing the clock links, then see what it costs to start a working memory at zero.</p>
<div class="rail22"><a href="records/Inside-Absorption/index.html">Run the comparison</a><a href="records/Inside-Absorption/Internal-record.pdf">Read the paper</a><a href="@MEM@Inside-Absorption/Checks.md">Check the derivation</a></div>
<div class="line22" id="R21"><strong>R21</strong><a href="@MEM@Inside-Phase/README.md">Every population agrees. The futures still diverge.</a><span><a href="@MEM@Inside-Phase/Phase.lean">7 statements</a><a href="@MEM@Inside-Phase/phase.txt">Results</a></span></div>
<div class="line22" id="R22"><strong>R22</strong><a href="@MEM@Inside-Absorption/README.md">A record without an outside clock</a><span><a href="@MEM@Inside-Absorption/Checks.md">41 new statements</a><a href="@MEM@Inside-Absorption/price.txt">Memory cost</a></span></div>
<p class="quiet22">R21 tests why the R20 mixing assumption matters. R22 constructs a fixed quantum apparatus that implements the comparison. It needs a specified circuit, calibrated clock and fresh cells. The calculations have yet to be tested on hardware.</p>
</section>
<section id="contact">
<h2>One reading, three futures</h2>
<p class="lead22">Sample one member of each group. The starting odds are identical. After mixing, one group puts about a third of its members in a previously empty level. Another stays at zero. In this model a second reading from the same group reveals why.</p>
<div class="line22" id="R19"><strong>R19</strong><a href="@MEM@Memory-Timers/README.md">Can a random clock calibrate itself against a memory?</a><span><a href="@MEM@Memory-Timers/FlipRatio.lean">10 statements</a><a href="@MEM@Memory-Timers/population.txt">Calculations</a></span></div>
<div class="line22" id="R20"><strong>R20</strong><a href="@MEM@Inside-Delay/README.md">One reading, three futures</a><span><a href="records/Inside-Delay/index.html">Try it</a><a href="@MEM@Inside-Delay/Room.md">Finite bound</a><a href="@MEM@Inside-Delay/Checks.md">51 statements</a></span></div>
<div class="rail22"><a href="@MEM@Inside-Delay/Source.md">Where the probabilities come from</a><a href="@MEM@Inside-Delay/Law.md">Identifying the interaction</a><a href="@MEM@Inside-Delay/Trial.md">Two new tests of R15</a></div>
<p class="quiet22">R19 compares two specified models. R20 derives the earlier reference in a particular interaction with a matched initial mean. Its finite-group bound assumes random contact, dephasing and time to mix. The results are calculations awaiting physical tests.</p>
</section>
'''
    for key,(title,note) in group.items():
        body+=f'<section id="{key}"><h2>{title}</h2><p class="quiet22">{note}</p>'
        for r in data['sections']:
            if r['code'][0]!=key:continue
            k=r['path']+'/'
            urls=[('records/'+r['live'],'Try it')] if r['live'] else []
            if r['entry']:urls.append((SOURCE+k+r['entry'],'Lean'))
            if r['check']:urls.append(((READ if r['check'].endswith('.md') else SOURCE)+k+r['check'],'Checks'))
            urls.append((d.FOLDER_OF+P+k[:-1],'Files'))
            links=''.join(f'<a href="{esc(u)}">{t}</a>' for u,t in urls)
            body+=f'<div class="line22" id="{r["code"]}"><strong>{r["code"]}</strong><a href="{READ+k}README.md">{esc(r["title"])}</a><span>{links}</span></div>'
        body+='</section>'
    body+='''<div class="rail22"><a href="@INTERNAL@">Triangle and clock supplement</a><a href="@ROOT@ORDER.md">Printable reading order</a><a href="#find">Back to search</a></div></div>
<script type="application/json" id="terms24">'''+json.dumps(measure_text,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')+'''</script>
<script type="application/json" id="inventory22">'''+json.dumps(data['items'],ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')+'''</script>
<script>
(()=>{
 const el=id=>document.getElementById(id),data=JSON.parse(el('inventory22').textContent);
 const terms=JSON.parse(el('terms24').textContent);
 const clean=x=>x.toLowerCase().replace(/[^\\p{L}\\p{N}]+/gu,' ').trim();
 const rows=data.map(([p,k,t,n])=>[p,k,t,n,clean(p+' '+t+' '+(n||[]).map(r=>r[1]).join(' '))]);
 const input=el('lookup22'),type=el('kind22'),out=el('matches22');
 function search(){
   out.replaceChildren();const q=clean(input.value),kind=type.value;
   if(!q&&!kind)return;
   const words=q.split(' ');
   const found=rows.filter(([p,k,t,n,s])=>(!kind||k===kind)&&words.every(w=>s.includes(w)||(terms[p]||'').includes(w)));
   if(q){
     const rank=([p,k,t,n,s])=>(n||[]).some(r=>clean(r[1])===q||clean(r[1].split('.').at(-1))===q)?0:
       clean(p)===q+' readme md'||clean(t)===q||clean(p.split('/').at(-1))===q?1:
       s.includes(q)?2:words.every(w=>s.includes(w))?3:4;
     const ranks=new Map(found.map(row=>[row,rank(row)]));
     found.sort((a,b)=>ranks.get(a)-ranks.get(b));
   }
   const h=document.createElement('strong');h.textContent=found.length+' matching files'+(found.length>60?' · First 60 shown. Add a term to narrow the list.':'');out.append(h);
   for(const [p,k,t,n] of found.slice(0,60)){
    const last=q.split(' ').at(-1);
    const hit=n&&q&&(n.find(r=>clean(r[1])===q)||n.find(r=>clean(r[1].split('.').at(-1))===q)||n.find(r=>clean(r[1]).includes(q))||n.find(r=>clean(r[1]).split(' ').at(-1)===last)||n.find(r=>clean(r[1]).includes(last)));
    const a=document.createElement('a');
    const next=['Inside-Protocol/','Inside-Pace/','Inside-Store/','Memory-Timers/','Inside-Delay/','Inside-Phase/','Inside-Absorption/'].some(folder=>p.startsWith(folder));
    const motion=@MOTIONFOLDERS@.includes(p.split('/')[0]);
    const renewal=@FOLDERS@.includes(p.split('/')[0]);
    const folder=p.split('/')[0];
    const release=@FOLDERS412@.includes(folder)?'@SRC412@':(p==='@ROOT412@README.md'||p==='proofs/relay412.md'||p==='docs/finite-rescue-windows.md')?'@GITHUB@':@FOLDERS363@.includes(folder)?'@SRC363@':(p.startsWith('@ROOT363@')||p==='proofs/relay363.md')?'@GITHUB@':@FOLDERS334@.includes(folder)?'@SRC334@':@FOLDERS327@.includes(folder)?'@SRC327@':@FOLDERS309@.includes(folder)?'@SRC309@':@NEWFOLDERS@.includes(folder)?'@NEWSRC@':@RECORDSFOLDERS@.includes(folder)?'@RECORDSSRC@':@WAVESFOLDERS@.includes(folder)?'@WAVESSRC@':@RELAYFOLDERS@.includes(folder)?'@RELAYSRC@':@SIGNALFOLDERS@.includes(folder)?(k==='Writing'?'@SIGNALREAD@':'@SIGNALURL@'):@SAVEFOLDERS@.includes(folder)?(k==='Writing'?'@SAVEREAD@':'@SAVEURL@'):@OBSFOLDERS@.includes(folder)?(k==='Writing'?'@OBSREAD@':'@OBSURL@'):@RETURNFOLDERS@.includes(folder)?'@RETURN@':@MEASUREFOLDERS@.includes(folder)?'@MEASURE@':'';
    if(p==='rescue-window.html'){a.href=p;}else if(release){
      a.href=['Interactive','PDF'].includes(k)?'records/'+p:release+p+(hit?'#L'+hit[0]:'');
    }else a.href=motion?(['Interactive','PDF'].includes(k)?'records/'+p:'@MOTION@'+p+(hit?'#L'+hit[0]:'')):renewal?(['Interactive','PDF'].includes(k)?'records/'+p:'@NEW@'+p+(hit?'#L'+hit[0]:'')):next?(['Interactive','PDF'].includes(k)?'records/'+p:'@MEM@'+p+(hit?'#L'+hit[0]:'')):p.startsWith('Window/')?(['Interactive','PDF'].includes(k)?'records/'+p:'@WIN@'+p.slice(7)+(hit?'#L'+hit[0]:'')):p.startsWith('Witness/')?'@WIT@'+p.slice(8)+(hit?'#L'+hit[0]:''):(['Interactive','PDF'].includes(k)?'records/':k==='Writing'?'@READ@':'@SRC@')+p+(hit?'#L'+hit[0]:'');
    a.textContent=p+(hit?' · '+hit[1]+' · line '+hit[0]:k==='Writing'?' · '+t:'');out.append(a)
   }
 }
 input.oninput=search;type.onchange=search;search()
})()
</script>'''
    files412=[study[k] for study in entries412 for k in ('folder','guide','replay')]
    body=body.replace('@ROWS412@',rows412).replace('@SRC412@',d.PAGE_OF+REVIEW)
    body=body.replace('@ROOT412@',REVIEW).replace('@FOLDERS412@',json.dumps(files412))
    files363=[f for study in records363.ENTRIES for f in [study['folder'],study['guide'],study['replay'],*study['supplements']]]
    body=body.replace('@ROWS363@',records363_rows).replace('@SRC363@',d.PAGE_OF+records363.ROOT)
    body=body.replace('@TOTAL363@',str(len(records363.ENTRIES))).replace('@FOLDERS363@',json.dumps(files363))
    body=body.replace('@GUIDES363@',guides363).replace('@PROOF363@',d.PAGE_OF+'proofs/relay363.md')
    body=body.replace('@ZIP363@',d.REPO+'/raw/refs/heads/main/papers/Bounded-Observer-R363-R411.zip')
    body=body.replace('@ROOT363@',records363.ROOT).replace('@GITHUB@',d.PAGE_OF)
    files334=[f for study in records334.ENTRIES for f in [study['folder'],study['guide'],*study['supplements']]]
    body=body.replace('@ROWS334@',records334_rows).replace('@SRC334@',d.PAGE_OF+records334.ROOT)
    body=body.replace('@FOLDERS334@',json.dumps(files334))
    body=body.replace('@PROOF334@',d.PAGE_OF+'proofs/relay334.md')
    body=body.replace('@ZIP334@',d.REPO+'/raw/refs/heads/main/papers/Bounded-Observer-R334-R362.zip')
    files327=[r['folder'] for r in records327.ENTRIES]+[r['code']+'.md' for r in records327.ENTRIES]
    body=body.replace('@READ331@',d.PAGE_OF+'docs/relay327/')
    body=body.replace('@ROWS327@',records327_rows).replace('@SRC327@',d.PAGE_OF+records327.ROOT)
    body=body.replace('@TOTAL327@',str(len(records327.ENTRIES))).replace('@FOLDERS327@',json.dumps(files327))
    body=body.replace('@PROOF327@',d.PAGE_OF+'proofs/relay327.md')
    body=body.replace('@ZIP327@',d.REPO+'/raw/refs/heads/main/papers/Bounded-Observer-R327-R333.zip')
    files309=[r['folder'] for r in records309.ENTRIES]+[r['code']+'.md' for r in records309.ENTRIES]
    body=body.replace('@ROWS309@',records309_rows).replace('@SRC309@',d.PAGE_OF+records309.ROOT)
    body=body.replace('@FOLDERS309@',json.dumps(files309))
    body=body.replace('@PROOF309@',d.PAGE_OF+'proofs/relay309.md')
    body=body.replace('@ZIP309@',d.REPO+'/raw/refs/heads/main/papers/Bounded-Observer-R309-R326.zip')
    newest_files=[r['folder'] for r in records252.ENTRIES]+[r['code']+'.md' for r in records252.ENTRIES]
    body=body.replace('@NEWROWS@',newest_rows).replace('@NEWSRC@',d.PAGE_OF+records252.ROOT)
    body=body.replace('@NEWFOLDERS@',json.dumps(newest_files))
    body=body.replace('@NEWPROOF@',d.PAGE_OF+'proofs/relay252.md')
    body=body.replace('@NEWZIP@',d.REPO+'/raw/refs/heads/main/papers/Bounded-Observer-R252-R308.zip')
    body=body.replace('@OVERVIEW@',d.PAGE_OF+'docs/programme-overview.md')
    records_files=[r['folder'] for r in records237.ENTRIES]+[r['code']+'.md' for r in records237.ENTRIES]
    body=body.replace('@RECORDSROWS@',records_rows).replace('@RECORDSSRC@',d.PAGE_OF+records237.ROOT)
    body=body.replace('@RECORDSFOLDERS@',json.dumps(records_files))
    body=body.replace('@RECORDSPROOF@',d.PAGE_OF+'proofs/relay237.md')
    body=body.replace('@RECORDSZIP@',d.REPO+'/raw/refs/heads/main/papers/Bounded-Observer-R237-R251.zip')
    waves_files=[r['folder'] for r in waves.ENTRIES]+[r['code']+'.md' for r in waves.ENTRIES]
    body=body.replace('@WAVESROWS@',waves_rows).replace('@WAVESSRC@',d.PAGE_OF+waves.ROOT)
    body=body.replace('@WAVESFOLDERS@',json.dumps(waves_files))
    body=body.replace('@RELAYROWS@',relay_rows).replace('@RELAYSRC@',d.PAGE_OF+RELAY)
    relay_files=[r['folder'] for r in RELAY_STUDIES]+[r['code']+'.md' for r in RELAY_STUDIES]
    body=body.replace('@RELAYFOLDERS@',json.dumps(relay_files)).replace('@IDASRC@',d.PAGE_OF+'apps/ida-lab/')
    signal_files=[r['folder'] for r in signal.ENTRIES]+[r['code']+'.md' for r in signal.ENTRIES]
    body=body.replace('@SIGNAL@',signal.portal()).replace('@SIGNALROWS@',signal_rows)
    body=body.replace('@SIGNALFOLDERS@',json.dumps(signal_files)).replace('@SIGNALURL@',signal.URL).replace('@SIGNALREAD@',signal.READ_URL)
    saved_files=[r['folder'] for r in saved.ENTRIES]+[r['code']+'.md' for r in saved.ENTRIES]
    body=body.replace('@HOLDING@',saved.portal()).replace('@HOLDINGROWS@',saved_rows)
    body=body.replace('@SAVEFOLDERS@',json.dumps(saved_files)).replace('@SAVEURL@',saved.URL).replace('@SAVEREAD@',saved.READ_URL)
    sources=[r['folder'] for r in obs.ENTRIES+[obs.NEXT]]+[r['code']+'.md' for r in obs.ENTRIES]
    body=body.replace('@OBSERVATION@',obs.portal()).replace('@OBSERVATIONROWS@',observation_rows)
    body=body.replace('@OBSFOLDERS@',json.dumps(sources)).replace('@OBSURL@',obs.URL).replace('@OBSREAD@',obs.READ_URL)
    body=body.replace('@RELAYPAPERS@',d.PAGE_OF+'papers/')
    body=body.replace('@RELAYTOTAL@',str(len(RELAY_STUDIES)))
    body=body.replace('@OBSPAN@',obs.SPAN).replace('@LATEST@',records363.ENTRIES[-1]['code'])
    body=body.replace('@RETURNROWS@',return_rows).replace('@RETURN@',d.PAGE_OF+RETURN).replace('@RETURNPROOF@',d.PAGE_OF+'proofs/return.md').replace('@RETURNFOLDERS@',json.dumps([r['folder'] for r in RETURNS]))
    body=body.replace('@MEASUREROWS@',measure_rows).replace('@MEASURE@',d.PAGE_OF+MEASURE).replace('@MEASUREPROOF@',d.PAGE_OF+'proofs/measure.md').replace('@MEASUREFOLDERS@',json.dumps([r['folder'] for r in MEASURES]))
    body=body.replace('@MOTIONROWS@',new_studies(MOTIONS,MOTION)).replace('@MOTION@',d.PAGE_OF+MOTION).replace('@MOTIONPROOF@',d.PAGE_OF+'proofs/motion.md').replace('@MOTIONFOLDERS@',json.dumps([r['folder'] for r in MOTIONS]))
    body=body.replace('@STUDIES@',new_studies()).replace('@NEW@',d.PAGE_OF+NEW).replace('@INDEX@',d.PAGE_OF+'proofs/renewal.md').replace('@FOLDERS@',json.dumps([r['folder'] for r in STUDIES]))
    body=body.replace('@MEM@',d.PAGE_OF+'papers/memory-2026-12-23/').replace('@WIN@',d.PAGE_OF+'papers/window-2026-12-22/').replace('@WIT@',d.PAGE_OF+'papers/witness-2026-12-22/').replace('@SRC@',SOURCE).replace('@READ@',READ).replace('@ROOT@',d.PAGE_OF+F).replace('@INTERNAL@',d.PAGE_OF+'papers/internal-record-2026-12-21/README.md')
    return shell('records','What can a record reveal?', 'Explore Bounded Observer through R451. Compare finite observers, choose when to stop a test, and check the memory cost of imitating fresh noise.',body)

def copies():
    yield from measure_copies(records363.ROOT,records363.ENTRIES)
    yield from measure_copies(records334.ROOT,records334.ENTRIES)
    yield from measure_copies(records327.ROOT,records327.ENTRIES)
    yield from measure_copies(records309.ROOT,records309.ENTRIES)
    yield from measure_copies(records252.ROOT,records252.ENTRIES)
    yield from measure_copies(records237.ROOT,records237.ENTRIES)
    yield from measure_copies(waves.ROOT,waves.ENTRIES)
    yield from measure_copies(RELAY,RELAY_STUDIES)
    yield from measure_copies(signal.ROOT,signal.ENTRIES)
    yield from measure_copies(saved.ROOT,saved.ENTRIES)
    yield from measure_copies(obs.ROOT,obs.ENTRIES)
    yield from measure_copies(RETURN,RETURNS)
    yield from measure_copies(MEASURE,MEASURES)
    for p in sorted(C.rglob('*.html')):
        part=p.relative_to(C).as_posix()
        name='records/'+part
        def link(m):
            url=m[2]
            if not url or url.startswith(('#','http:','https:','mailto:','data:','javascript:')):return m[0]
            path=posixpath.normpath(posixpath.join(posixpath.dirname(part),url))
            if path.split('#')[0].endswith(('.html','.pdf')):return m[0]
            return m[1]+(READ if path.split('#')[0].endswith('.md') else SOURCE)+path+m[3]
        s=re.sub(r'''(href=["'])([^'"]*)(["'])''',link,p.read_text(encoding='utf8'),flags=re.I)
        if 'const link=(f,title,cls=' in s:
            s=s.replace("href=\"'+path+'/'+f+'\"", """href="'+(/\\.(html|pdf)$/.test(f)?'':f.endsWith('.md')?'"""+READ+"""':'"""+SOURCE+"""')+path+'/'+f+'" """.strip())
        # A few older pages rely on optional HTML head and body tags.
        if '</head>' not in s.lower():
            s=re.sub(r'(<html\b[^>]*>)',r'\1<head>',s,count=1,flags=re.I)
            s=re.sub(r'(?=<(?:body|header|main|nav|section|div)\b)',r'</head>',s,count=1,flags=re.I)
        if 'name="description"' not in s.lower():
            s=s.replace('</head>','<meta name="description" content="An interactive working model from Daniel John Murray’s Bounded Observer programme. Read the linked study for assumptions and limits."></head>',1)
        nav='<div style="font:500 14px/1.4 system-ui;padding:9px 4%;background:#123f38;color:white"><a style="color:white;text-decoration:underline" href="'+d.BASE+'records.html">← Bounded Observer · All studies</a> &nbsp; / &nbsp; <a style="color:white;text-decoration:underline" href="'+SOURCE+part+'">Source</a></div>'
        if re.search(r'<body\b',s,re.I):s=re.sub(r'(<body\b[^>]*>)',lambda m:m[0]+nav,s,count=1,flags=re.I)
        else:s=s.replace('</head>','</head><body>'+nav,1)
        yield name,'\n'.join(line.rstrip() for line in d.put(s,name).splitlines()).rstrip()+'\n'
    src=d.ROOT/'papers/window-2026-12-22/index.html'
    name='records/Window/index.html'
    html=src.read_text(encoding='utf8')
    html=re.sub(r'href="([\w.-]+\.(?:lean|txt|md))"',lambda m:'href="'+d.PAGE_OF+'papers/window-2026-12-22/'+m[1]+'"',html)
    html=html.replace('<nav>','<nav><a href="../../records.html#window">All studies</a>',1)
    html=html.replace('</head>','<meta name="description" content="Test how an energy bound separates fixed quantum interactions after one third of a clock tick. A model comparison by Daniel John Murray."></head>')
    yield name,d.put(html,name).rstrip()+'\n'

    for folder,desc in [
        ('Inside-Pace','Compare two clock models by reversing an exchange and a wait in a finite quantum system.'),
        ('Inside-Absorption','See how a clock creates an apparent change in an untouched bit. Explore the preparation cost for a working memory.'),
        ('Inside-Delay','Compare three preparations and see when two observations reveal the information that survives random contacts.'),
        ('Inside-Store','Change a memory bit and reverse its role to see when the cost of a rearrangement can be recovered.')]:
        rel='papers/memory-2026-12-23/'+folder+'/'
        name='records/'+folder+'/index.html'
        html=(d.ROOT/rel/'index.html').read_text(encoding='utf8')
        html=re.sub(r'href="([\w.-]+\.(?:lean|txt|md|py))"',lambda m:'href="'+d.PAGE_OF+rel+m[1]+'"',html)
        html=html.replace('<nav>','<nav><a href="../../records.html#memory">All studies</a>',1)
        html=html.replace('</head>','<meta name="description" content="'+desc+'"></head>')
        if folder=='Inside-Absorption':
            html=html.replace('records.html#memory','records.html#hand')
        if folder=='Inside-Delay':
            html=html.replace('records.html#memory','records.html#contact')
        yield name,d.put(html,name).rstrip()+'\n'

    for study in STUDIES+MOTIONS:
        if not study['pdf']:
            continue
        folder=study['folder']
        rel=(MOTION if study in MOTIONS else NEW)+folder+'/'
        name='records/'+folder+'/index.html'
        html=(d.ROOT/rel/'index.html').read_text(encoding='utf8')
        html=re.sub(r'href="([\w.-]+\.(?:lean|txt|md|py|tex|json)(?:#[\w-]+)?)"',lambda m:'href="'+d.PAGE_OF+rel+m[1]+'"',html)
        html=html.replace('<nav>','<nav><a href="../../records.html#'+study['code']+'">All studies</a>',1)
        html=html.replace('</head>','<meta name="description" content="'+esc(study['summary'])+'"></head>')
        yield name,d.put(html,name).rstrip()+chr(10)
