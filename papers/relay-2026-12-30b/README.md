# Can a finite world build its own measuring instrument?

**Daniel John Murray · Bounded Observer · 30 December 2026 · Research supplement**

[Original review ZIP](../Bounded-Observer-R412-R451-review.zip) · [Archive digest](../Bounded-Observer-R412-R451-review.zip.sha256) · [537 Lean results](../../proofs/relay412.md) · [Computing](../../branches/computing/README.md)

This reading copy adapts Markdown formulas for GitHub, adds a related-work note to R439 and updates the local file digests. All code, Lean sources and calculation logs are identical to the archived originals. The original archive unpacks under Review. The commands work from either directory.

Start with [the programme overview](Where-we-stand-R451.md), [the ring experiment](Draft-R419/index.html) or [a three-row software example](Computing-R415/README.md). The aim is to describe the world and the observers it can support from one basis. These studies give conditional mathematical results. No unique dynamics, new laboratory measurement or complete physical theory is claimed.

## Read in order

1. [When is a short record enough?](Draft-R412/README.md) and [a rolling-window example](Computing-R412/README.md).
2. [Can we reconstruct the possible future comparisons?](Draft-R413/README.md) Try [two clocks](Draft-R413/index.html) in a browser.
3. [What can reveal a missing sign?](Draft-R414/README.md) See also [the proposed detector](R414-detector/README.md).
4. [Can one generator run the whole apparatus?](Draft-R415/Apparatus.md) Then reverse the question with [a record that forces a return](Draft-R415/Record.md) and [the published data](Draft-R415/Evidence.md).
5. [Can a code update itself?](Computing-R415/README.md) This is a teaching example for the software branch. It contains no upstream patches.
6. [Which dynamics can a disagreement force?](Draft-R416/Clock.md) A [48-run timing comparison](Draft-R416/Jitter.md) is proposed.
7. [The same six numbers in software and physics](Draft-R417/History.md). Try the [midpoint experiment](Draft-R417/Echo.md), then [build the instrument](Draft-R417/Machine.md). [All R417 studies and formal scope](Draft-R417/README.md).
8. [Can you identify a spectrum without a clock reading?](Draft-R418/README.md) Try [interactive controls](Draft-R418/index.html), [the stopping rule](Draft-R418/Stops.md) and [the signed intervention](Draft-R418/Static.md).
9. [Do separate observers share one process?](Draft-R419/README.md) Try [the game](Draft-R419/Game.md), [one bit around a ring](Draft-R419/index.html) and [the common generator test](Draft-R419/Main.md).
10. [What does the observer have to build?](Draft-R420/README.md) See [the three-copy comparison](Draft-R420/Triangle.md), [a finite pointer](Draft-R420/Pointer.md) and [a check for biased stops](Draft-R420/Dependent.md).
11. [Which answers survive a reading window?](Draft-R421/Window.md) See [two fixed drives](Draft-R421/Drives.md), [the calibration experiment](Draft-R421/Wait.md) and [the guide](Draft-R421/README.md).
12. [How long does a local record take?](Draft-R422/README.md) Compare [one switch](Draft-R422/Chain.md) with [uncertain settings](Draft-R422/Bands.md).
13. [Read a count from one bit](Draft-R423/Flow.md) · [The finite calculation](Draft-R423/Certificate.md) · [The whole argument](Draft-R423/README.md).
14. [What an imperfect supply costs](Draft-R424/Supply.md) · [A sharp transition](Draft-R424/Transition.md) · [Five qubits and two exchanges](Draft-R424/Degree.md) · [Guide](Draft-R424/README.md).
15. [One law for the waiting time](Draft-R425/Bridge.md) · [Current fluctuations on graphs](Draft-R425/Graph.md) · [Reading a mostly blank flag](Draft-R425/Reader.md).
16. [An active mark](Draft-R426/README.md) · [Several origins](Draft-R426/Origins.md) · [The nonlocal limit](Draft-R426/Blocks.md).
17. [Reconstructing the parts](Draft-R427/README.md) · [Three or four operations](Draft-R427/Jacobi.md) · [A physical check](Draft-R427/Echo.md).
18. [Which interactions run?](Draft-R428/README.md) · [The sixth derivative](Draft-R428/Signs.md) · [A timing test](Draft-R428/Response.md).
19. [Checking the pair assumption](Draft-R429/Order.md) · [Verification guide](Draft-R429/README.md).
20. [What a hidden system could change](Draft-R430/Forest.md) · [Verification guide](Draft-R430/README.md).
21. [One or two readings per link](Draft-R431/README.md) · [The triangle counterexample](Draft-R431/Triangle.md).
22. [Testing a law using finite waits](Draft-R432/README.md) · [Prediction at a chosen accuracy](Draft-R432/Pulse.md).
23. [Random paths and a sharp prediction bound](Draft-R433/README.md) · [Two counters](Draft-R433/Record.md).
24. [A finite detector](Draft-R434/README.md) · [Interactive blind-time example](Draft-R434/index.html).
25. [What a reliable test costs](Draft-R435/README.md) · [The limiting theorem](Draft-R435/Window.md).
26. [One system, many visits](Draft-R436/README.md) · [Try the retention experiment](Draft-R436/index.html) · [When the same record fails](Draft-R436/Prefix.md).
27. [What can repetition reveal?](Draft-R437/README.md) · [The shared clock](Draft-R437/Bell.md) · [Try it](Draft-R437/index.html).
28. [What does a lasting record cost?](Draft-R438/README.md) · [A different next experiment](Draft-R438/Process.md).
29. [What can a finite observer tell apart?](Draft-R439/README.md) · [The memory rate](Draft-R439/Main.md).
30. [Which laboratory do the controls identify?](Draft-R440/README.md) · [Written proof](Draft-R440/Repair.md).
31. [What memories grow until the first warning?](Draft-R441/README.md) · [Written proof](Draft-R441/Main.md).
32. [When is the strongest test?](Draft-R442/README.md) · [Written proof](Draft-R442/Main.md).
33. [How large must the whole room be?](Draft-R443/README.md) · [Written proof](Draft-R443/Main.md).
34. [How much randomness must already be inside?](Draft-R444/README.md) · [Written proof](Draft-R444/Main.md).
35. [What if the record is partial?](Draft-R445/README.md) · [Written proof](Draft-R445/Main.md).
36. [How much memory is hidden by a zero rate?](Draft-R446/README.md) · [Written proof](Draft-R446/Main.md).
37. [Who pays for the rapid interventions?](Draft-R447/README.md) · [Written proof](Draft-R447/Main.md).
38. [How control sets the memory exponent](Draft-R448/README.md) · [Written proof](Draft-R448/Main.md).
39. [Can more hidden memory replace speed?](Draft-R449/README.md) · [Written proof](Draft-R449/Main.md).
40. [What has to power a random phase flip?](Draft-R450/README.md) · [Written proof](Draft-R450/Main.md).
41. [Will a later observer find the same record?](Draft-R451/README.md) · [Written proof](Draft-R451/Main.md).

## Check this edition

Extract the entire folder. From its root run the following with Python 3.11, NumPy 2.3.3 and SciPy 1.16.2.

    python -B Computing-R412/window.py
    python -B Draft-R412/verify.py --numeric
    python -B Draft-R413/verify.py --numeric
    python -B Draft-R414/verify.py --numeric
    python -B R414-detector/readout.py
    python -B Draft-R415/verify.py --numeric
    python -B Computing-R415/carry.py
    python -B Draft-R416/verify.py --numeric
    python -B Draft-R417/verify.py --numeric
    python -B Draft-R418/verify.py --numeric
    python -B Draft-R419/verify.py --numeric
    python -B Draft-R420/verify.py --numeric
    python -B Draft-R421/verify.py --numeric
    python -B Draft-R422/verify.py --numeric
    python -B Draft-R423/verify.py --numeric
    python -B Draft-R424/verify.py --numeric
    python -B Draft-R425/verify.py --numeric
    python -B Draft-R426/verify.py --numeric
    python -B Draft-R427/verify.py --numeric
    python -B Draft-R428/verify.py --numeric
    python -B Draft-R429/verify.py --numeric
    python -B Draft-R430/verify.py --numeric
    python -B Draft-R431/verify.py --numeric
    python -B Draft-R432/verify.py --numeric
    python -B Draft-R433/verify.py --numeric
    python -B Draft-R434/verify.py --numeric
    python -B Draft-R435/verify.py --numeric
    python -B Draft-R436/verify.py --numeric
    python -B Draft-R437/verify.py --numeric
    python -B Draft-R438/verify.py --numeric
    python -B Draft-R439/verify.py --numeric
    python -B Draft-R440/verify.py --numeric
    python -B Draft-R441/verify.py --numeric
    python -B Draft-R442/verify.py --numeric
    python -B Draft-R443/verify.py --numeric
    python -B Draft-R444/verify.py --numeric
    python -B Draft-R445/verify.py --numeric
    python -B Draft-R446/verify.py --numeric
    python -B Draft-R447/verify.py --numeric
    python -B Draft-R448/verify.py --numeric
    python -B Draft-R449/verify.py --numeric
    python -B Draft-R450/verify.py --numeric
    python -B Draft-R451/verify.py --numeric

For Lean use the built [formal project at the R411 revision](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Replace FORMAL with its absolute directory. The two earlier Lean source imports in earlier/ are unchanged copies from the same revision under papers/relay-2026-12-29.

    python -B Draft-R412/verify.py --lean FORMAL --earlier earlier
    python -B Draft-R413/verify.py --lean FORMAL
    python -B Draft-R414/verify.py --lean FORMAL
    python -B Draft-R415/verify.py --lean FORMAL
    python -B Draft-R416/verify.py --lean FORMAL
    python -B Draft-R417/verify.py --lean FORMAL
    python -B Draft-R418/verify.py --lean FORMAL
    python -B Draft-R419/verify.py --lean FORMAL
    python -B Draft-R420/verify.py --lean FORMAL
    python -B Draft-R421/verify.py --lean FORMAL
    python -B Draft-R422/verify.py --lean FORMAL
    python -B Draft-R423/verify.py --lean FORMAL
    python -B Draft-R424/verify.py --lean FORMAL
    python -B Draft-R425/verify.py --lean FORMAL
    python -B Draft-R426/verify.py --lean FORMAL
    python -B Draft-R427/verify.py --lean FORMAL
    python -B Draft-R428/verify.py --lean FORMAL
    python -B Draft-R429/verify.py --lean FORMAL
    python -B Draft-R430/verify.py --lean FORMAL
    python -B Draft-R431/verify.py --lean FORMAL
    python -B Draft-R432/verify.py --lean FORMAL
    python -B Draft-R433/verify.py --lean FORMAL
    python -B Draft-R434/verify.py --lean FORMAL
    python -B Draft-R435/verify.py --lean FORMAL
    python -B Draft-R436/verify.py --lean FORMAL
    python -B Draft-R437/verify.py --lean FORMAL
    python -B Draft-R438/verify.py --lean FORMAL
    python -B Draft-R439/verify.py --lean FORMAL
    python -B Draft-R440/verify.py --lean FORMAL
    python -B Draft-R441/verify.py --lean FORMAL
    python -B Draft-R442/verify.py --lean FORMAL
    python -B Draft-R443/verify.py --lean FORMAL
    python -B Draft-R444/verify.py --lean FORMAL
    python -B Draft-R445/verify.py --lean FORMAL
    python -B Draft-R446/verify.py --lean FORMAL
    python -B Draft-R447/verify.py --lean FORMAL
    python -B Draft-R448/verify.py --lean FORMAL
    python -B Draft-R449/verify.py --lean FORMAL
    python -B Draft-R450/verify.py --lean FORMAL
    python -B Draft-R451/verify.py --lean FORMAL

The archive manifest excludes itself. Internal manifests and the [R412](R412-replay.txt), [R413](R413-replay.txt), [R414](R414-replay.txt), [R415](R415-replay.txt), [R416](R416-replay.txt), [R417](R417-replay.txt), [R418](R418-replay.txt), [R419](R419-replay.txt), [R420](R420-replay.txt), [R421](R421-replay.txt), [R422](R422-replay.txt), [R423](R423-replay.txt), [R424](R424-replay.txt), [R425](R425-replay.txt), [R426](R426-replay.txt), [R427](R427-replay.txt), [R428](R428-replay.txt), [R429](R429-replay.txt), [R430](R430-replay.txt), [R431](R431-replay.txt), [R432](R432-replay.txt), [R433](R433-replay.txt), [R434](R434-replay.txt), [R435](R435-replay.txt), [R436](R436-replay.txt), [R437](R437-replay.txt), [R438](R438-replay.txt), [R439](R439-replay.txt), [R440](R440-replay.txt), [R441](R441-replay.txt), [R442](R442-replay.txt), [R443](R443-replay.txt), [R444](R444-replay.txt), [R445](R445-replay.txt), [R446](R446-replay.txt), [R447](R447-replay.txt), [R448](R448-replay.txt), [R449](R449-replay.txt), [R450](R450-replay.txt) and [R451](R451-replay.txt) receipts give per-study details. [Software license](LICENSE) · [Content license](LICENSE-CONTENT).
