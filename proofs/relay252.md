# R252–R308 · Which records can a finite observer recover?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/relay-2026-12-28/)

R252–R270 ask how spectra, moving clocks and measurements of first contact constrain an observer’s reconstruction. R271–R287 examine delayed records, finite memory and the physical operations needed to read a signal. R288–R300 study interventions, precision, internal clocks and questions asked after the interaction. R301–R308 compare recovery strategies when collecting a signal changes what arrives later. Lean checks selected steps. The studies give the remaining arguments, calculations and limits of the models.

[Read the collection](../papers/relay-2026-12-28/README.md) · [Replay the checks](../papers/relay-2026-12-28/CHECKS.md) · [Find a study](#guides-and-checks) · [Browse declarations](#lean-sources) · [Earlier studies](relay237.md)

## Which conclusions follow in Lean?

**A missing response.** [`Record252.tail_fraction`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L67) bounds the total weight of responses whose squared deviation reaches or exceeds a positive threshold. The bound is the weighted sum of squared deviations divided by that threshold. The [one-setting experiment](../papers/relay-2026-12-28/Inside-R252/One.md) explains how three outcome frequencies reveal this sum for the visible energies.

**A measurement that forgets where and when.** [`Record269.injective_response`](../papers/relay-2026-12-28/Inside-R269/Record.lean#L97) proves that a particular matrix separates all fifteen real input coordinates. The [two-tick protocol](../papers/relay-2026-12-28/Inside-R269/Tomography.md) derives the matrix from eight settings with three outcomes each. Its inputs are outcome probabilities estimated over repeated preparations.

**A clock that keeps a copy.** [`Record293.perfect_copy`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L186) forces the return probability to equal 41/81 under the perfect-copy constraint. The [clock calculation](../papers/relay-2026-12-28/Inside-R293/Clock.md) derives this constraint for one inverse operation and explains why a phase change can mimic the same probability. The clock position itself returns with certainty.

**A question chosen later.** [`Record300.late_bound`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L66) bounds a weighted sum of advantages for orthogonal question columns under norm constraints. Equality fixes the vector assigned to every input word. The [memory argument](../papers/relay-2026-12-28/Inside-R300/Aim.md) connects those vectors to a finite quantum apparatus.

**A detector that changes the signal.** [`Record308.pauli_bound`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L86) gives the Bell score ceiling from three component inequalities. [`Record308.matched_equal`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L90) checks the value when all three bounds are attained. The [receiver proof](../papers/relay-2026-12-28/Inside-R308/Receiver.md) supplies the physical assumptions and construction. The [timing comparison](../papers/relay-2026-12-28/Inside-R308/Timing.md) separately tests which visits improve recovery.

## How the count works

The index matches each declaration to its source line, axiom query and saved compiler report. Use the individual study checks for fresh Lean builds. The count measures named results in the sources. It does not measure the number of physical claims established.

R267 includes [R266](#inside-r266record) for replay. R268 includes both R266 and [R267](#inside-r267record). The [builder](build_index.py) compares all 3 copied sources and their reports with the originals. The 86 repeated declaration occurrences cover 57 distinct results already listed at their first appearance. The table credits each result there once.

## Guides and checks

| Guide | Study | Replay | Named results |
| --- | --- | --- | ---: |
| [R252](../papers/relay-2026-12-28/R252.md) | [Which measurements can an observer leave out?](../papers/relay-2026-12-28/Inside-R252/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R252/Checks.md) | 17 |
| [R253](../papers/relay-2026-12-28/R253.md) | [One change, nine sites](../papers/relay-2026-12-28/Inside-R253/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R253/Checks.md) | 11 |
| [R254](../papers/relay-2026-12-28/R254.md) | [A triangle and one clock](../papers/relay-2026-12-28/Inside-R254/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R254/Checks.md) | 24 |
| [R255](../papers/relay-2026-12-28/R255.md) | [Can a finite ring hide its mirror?](../papers/relay-2026-12-28/Inside-R255/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R255/Checks.md) | 21 |
| [R256](../papers/relay-2026-12-28/R256.md) | [What can an embedded probe learn from two readings?](../papers/relay-2026-12-28/Inside-R256/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R256/Checks.md) | 23 |
| [R257](../papers/relay-2026-12-28/R257.md) | [Which winding belongs to a particle?](../papers/relay-2026-12-28/Inside-R257/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R257/Checks.md) | 20 |
| [R258](../papers/relay-2026-12-28/R258.md) | [One missing level](../papers/relay-2026-12-28/Inside-R258/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R258/Checks.md) | 30 |
| [R259](../papers/relay-2026-12-28/R259.md) | [What must escape a finite interior?](../papers/relay-2026-12-28/Inside-R259/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R259/Checks.md) | 26 |
| [R260](../papers/relay-2026-12-28/R260.md) | [What can a small boundary hide?](../papers/relay-2026-12-28/Inside-R260/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R260/Checks.md) | 46 |
| [R261](../papers/relay-2026-12-28/R261.md) | [Can a weak route return a whole message?](../papers/relay-2026-12-28/Inside-R261/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R261/Checks.md) | 26 |
| [R262](../papers/relay-2026-12-28/R262.md) | [What can an observer recover before a deadline?](../papers/relay-2026-12-28/Inside-R262/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R262/Checks.md) | 41 |
| [R263](../papers/relay-2026-12-28/R263.md) | [R263 · What survives a meeting?](../papers/relay-2026-12-28/Inside-R263/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R263/Checks.md) | 41 |
| [R264](../papers/relay-2026-12-28/R264.md) | [R264 · What can seven records recover?](../papers/relay-2026-12-28/Inside-R264/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R264/Checks.md) | 39 |
| [R265](../papers/relay-2026-12-28/R265.md) | [Which clock does a record keep?](../papers/relay-2026-12-28/Inside-R265/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R265/Checks.md) | 37 |
| [R266](../papers/relay-2026-12-28/R266.md) | [Do moving clocks agree?](../papers/relay-2026-12-28/Inside-R266/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R266/Checks.md) | 29 |
| [R267](../papers/relay-2026-12-28/R267.md) | [A clock made of positions](../papers/relay-2026-12-28/Inside-R267/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R267/Checks.md) | 28 |
| [R268](../papers/relay-2026-12-28/R268.md) | [A clock that looks random](../papers/relay-2026-12-28/Inside-R268/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R268/Checks.md) | 20 |
| [R269](../papers/relay-2026-12-28/R269.md) | [What the detector missed](../papers/relay-2026-12-28/Inside-R269/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R269/Checks.md) | 15 |
| [R270](../papers/relay-2026-12-28/R270.md) | [R270 · A clock changes sides](../papers/relay-2026-12-28/Inside-R270/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R270/Checks.md) | 21 |
| [R271](../papers/relay-2026-12-28/R271.md) | [R271 · What the observer brings](../papers/relay-2026-12-28/Inside-R271/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R271/Checks.md) | 17 |
| [R272](../papers/relay-2026-12-28/R272.md) | [R272 · One endpoint, no interior labels](../papers/relay-2026-12-28/Inside-R272/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R272/Checks.md) | 16 |
| [R273](../papers/relay-2026-12-28/R273.md) | [R273 · The same echo, a different answer](../papers/relay-2026-12-28/Inside-R273/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R273/Checks.md) | 24 |
| [R274](../papers/relay-2026-12-28/R274.md) | [R274 · What falling clocks remember](../papers/relay-2026-12-28/Inside-R274/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R274/Checks.md) | 33 |
| [R275](../papers/relay-2026-12-28/R275.md) | [R275 · One slope, two futures](../papers/relay-2026-12-28/Inside-R275/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R275/Checks.md) | 27 |
| [R276](../papers/relay-2026-12-28/R276.md) | [R276 · What left, and when?](../papers/relay-2026-12-28/Inside-R276/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R276/Checks.md) | 14 |
| [R277](../papers/relay-2026-12-28/R277.md) | [R277 · When do short records fix the whole rule?](../papers/relay-2026-12-28/Inside-R277/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R277/Checks.md) | 19 |
| [R278](../papers/relay-2026-12-28/R278.md) | [R278 · Can the same qubit answer both observers?](../papers/relay-2026-12-28/Inside-R278/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R278/Checks.md) | 23 |
| [R279](../papers/relay-2026-12-28/R279.md) | [R279 · What can two observers agree on?](../papers/relay-2026-12-28/Inside-R279/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R279/Checks.md) | 22 |
| [R280](../papers/relay-2026-12-28/R280.md) | [R280 · How a missing outcome can rule out an entire class of models](../papers/relay-2026-12-28/Inside-R280/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R280/Checks.md) | 29 |
| [R281](../papers/relay-2026-12-28/R281.md) | [R281 · One device, many tests](../papers/relay-2026-12-28/Inside-R281/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R281/Checks.md) | 56 |
| [R282](../papers/relay-2026-12-28/R282.md) | [R282 · What can the outside world rule out?](../papers/relay-2026-12-28/Inside-R282/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R282/Checks.md) | 44 |
| [R283](../papers/relay-2026-12-28/R283.md) | [R283 · What the next observation reveals](../papers/relay-2026-12-28/Inside-R283/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R283/Checks.md) | 40 |
| [R284](../papers/relay-2026-12-28/R284.md) | [R284 · When a finite source gives itself away](../papers/relay-2026-12-28/Inside-R284/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R284/Checks.md) | 40 |
| [R285](../papers/relay-2026-12-28/R285.md) | [R285 · How much must the observer remember?](../papers/relay-2026-12-28/Inside-R285/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R285/Checks.md) | 35 |
| [R286](../papers/relay-2026-12-28/R286.md) | [R286 · When the source and the observer use the same rule](../papers/relay-2026-12-28/Inside-R286/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R286/Checks.md) | 39 |
| [R287](../papers/relay-2026-12-28/R287.md) | [R287 · What can five cells tell us?](../papers/relay-2026-12-28/Inside-R287/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R287/Checks.md) | 37 |
| [R288](../papers/relay-2026-12-28/R288.md) | [R288 · What one qubit can remember](../papers/relay-2026-12-28/Inside-R288/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R288/Checks.md) | 35 |
| [R289](../papers/relay-2026-12-28/R289.md) | [R289 · When two questions supply their own test](../papers/relay-2026-12-28/Inside-R289/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R289/Checks.md) | 22 |
| [R290](../papers/relay-2026-12-28/R290.md) | [R290 · A precise boundary for perfect identification](../papers/relay-2026-12-28/Inside-R290/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R290/Checks.md) | 25 |
| [R291](../papers/relay-2026-12-28/R291.md) | [R291 · How fast can a record arrive?](../papers/relay-2026-12-28/Inside-R291/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R291/Checks.md) | 36 |
| [R292](../papers/relay-2026-12-28/R292.md) | [R292 · What would have happened without the reader?](../papers/relay-2026-12-28/Inside-R292/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R292/Checks.md) | 45 |
| [R293](../papers/relay-2026-12-28/R293.md) | [R293 · Can an observer undo a measurement and keep a copy?](../papers/relay-2026-12-28/Inside-R293/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R293/Checks.md) | 47 |
| [R294](../papers/relay-2026-12-28/R294.md) | [R294 · Where is the clock halfway through a tick?](../papers/relay-2026-12-28/Inside-R294/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R294/Checks.md) | 20 |
| [R295](../papers/relay-2026-12-28/R295.md) | [R295 · Four times, one detector](../papers/relay-2026-12-28/Inside-R295/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R295/Checks.md) | 13 |
| [R296](../papers/relay-2026-12-28/R296.md) | [R296 · From an order of waits to a quantum clock](../papers/relay-2026-12-28/Inside-R296/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R296/Checks.md) | 32 |
| [R297](../papers/relay-2026-12-28/R297.md) | [R297 · When the average hides memory](../papers/relay-2026-12-28/Inside-R297/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R297/Checks.md) | 29 |
| [R298](../papers/relay-2026-12-28/R298.md) | [R298 · What the third reading reveals](../papers/relay-2026-12-28/Inside-R298/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R298/Checks.md) | 17 |
| [R299](../papers/relay-2026-12-28/R299.md) | [R299 · Can the device remember what it measured?](../papers/relay-2026-12-28/Inside-R299/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R299/Checks.md) | 23 |
| [R300](../papers/relay-2026-12-28/R300.md) | [R300 · When movement is the answer](../papers/relay-2026-12-28/Inside-R300/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R300/Checks.md) | 19 |
| [R301](../papers/relay-2026-12-28/R301.md) | [R301 · What does silence reveal?](../papers/relay-2026-12-28/Inside-R301/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R301/Checks.md) | 17 |
| [R302](../papers/relay-2026-12-28/R302.md) | [R302 · What can an observer recover by waiting?](../papers/relay-2026-12-28/Inside-R302/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R302/Checks.md) | 30 |
| [R303](../papers/relay-2026-12-28/R303.md) | [R303 · How much of a message can a finite reader recover?](../papers/relay-2026-12-28/Inside-R303/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R303/Checks.md) | 32 |
| [R304](../papers/relay-2026-12-28/R304.md) | [R304 · When the light can return](../papers/relay-2026-12-28/Inside-R304/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R304/Checks.md) | 30 |
| [R305](../papers/relay-2026-12-28/R305.md) | [R305 · What the reader gives away](../papers/relay-2026-12-28/Inside-R305/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R305/Checks.md) | 30 |
| [R306](../papers/relay-2026-12-28/R306.md) | [R306 · One site out of reach](../papers/relay-2026-12-28/Inside-R306/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R306/Checks.md) | 36 |
| [R307](../papers/relay-2026-12-28/R307.md) | [Seven of eleven](../papers/relay-2026-12-28/Inside-R307/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R307/Checks.md) | 30 |
| [R308](../papers/relay-2026-12-28/R308.md) | [When waiting beats reading every tick](../papers/relay-2026-12-28/Inside-R308/README.md) | [Checks](../papers/relay-2026-12-28/Inside-R308/Checks.md) | 31 |

## Lean sources

**57 sources · 1,629 theorems and lemmas**

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Inside-R252.Record](#inside-r252record) | Which measurements can an observer leave out? | 17 |
| [Inside-R253.Record](#inside-r253record) | One change, nine sites | 11 |
| [Inside-R254.Record](#inside-r254record) | A triangle and one clock | 24 |
| [Inside-R255.Record](#inside-r255record) | Can a finite ring hide its mirror? | 21 |
| [Inside-R256.Record](#inside-r256record) | What can an embedded probe learn from two readings? | 23 |
| [Inside-R257.Record](#inside-r257record) | Which winding belongs to a particle? | 20 |
| [Inside-R258.Record](#inside-r258record) | One missing level | 30 |
| [Inside-R259.Record](#inside-r259record) | What must escape a finite interior? | 26 |
| [Inside-R260.Record](#inside-r260record) | What can a small boundary hide? | 46 |
| [Inside-R261.Record](#inside-r261record) | Can a weak route return a whole message? | 26 |
| [Inside-R262.Record](#inside-r262record) | What can an observer recover before a deadline? | 41 |
| [Inside-R263.Record](#inside-r263record) | R263 · What survives a meeting? | 41 |
| [Inside-R264.Record](#inside-r264record) | R264 · What can seven records recover? | 39 |
| [Inside-R265.Record](#inside-r265record) | Which clock does a record keep? | 37 |
| [Inside-R266.Record](#inside-r266record) | Do moving clocks agree? | 29 |
| [Inside-R267.Record](#inside-r267record) | A clock made of positions | 28 |
| [Inside-R268.Record](#inside-r268record) | A clock that looks random | 20 |
| [Inside-R269.Record](#inside-r269record) | What the detector missed | 15 |
| [Inside-R270.Record](#inside-r270record) | R270 · A clock changes sides | 21 |
| [Inside-R271.Record](#inside-r271record) | R271 · What the observer brings | 17 |
| [Inside-R272.Record](#inside-r272record) | R272 · One endpoint, no interior labels | 16 |
| [Inside-R273.Record](#inside-r273record) | R273 · The same echo, a different answer | 24 |
| [Inside-R274.Record](#inside-r274record) | R274 · What falling clocks remember | 33 |
| [Inside-R275.Record](#inside-r275record) | R275 · One slope, two futures | 27 |
| [Inside-R276.Record](#inside-r276record) | R276 · What left, and when? | 14 |
| [Inside-R277.Record](#inside-r277record) | R277 · When do short records fix the whole rule? | 19 |
| [Inside-R278.Record](#inside-r278record) | R278 · Can the same qubit answer both observers? | 23 |
| [Inside-R279.Record](#inside-r279record) | R279 · What can two observers agree on? | 22 |
| [Inside-R280.Record](#inside-r280record) | R280 · How a missing outcome can rule out an entire class of models | 29 |
| [Inside-R281.Record](#inside-r281record) | R281 · One device, many tests | 56 |
| [Inside-R282.Record](#inside-r282record) | R282 · What can the outside world rule out? | 44 |
| [Inside-R283.Record](#inside-r283record) | R283 · What the next observation reveals | 40 |
| [Inside-R284.Record](#inside-r284record) | R284 · When a finite source gives itself away | 40 |
| [Inside-R285.Record](#inside-r285record) | R285 · How much must the observer remember? | 35 |
| [Inside-R286.Record](#inside-r286record) | R286 · When the source and the observer use the same rule | 39 |
| [Inside-R287.Record](#inside-r287record) | R287 · What can five cells tell us? | 37 |
| [Inside-R288.Record](#inside-r288record) | R288 · What one qubit can remember | 35 |
| [Inside-R289.Record](#inside-r289record) | R289 · When two questions supply their own test | 22 |
| [Inside-R290.Record](#inside-r290record) | R290 · A precise boundary for perfect identification | 25 |
| [Inside-R291.Record](#inside-r291record) | R291 · How fast can a record arrive? | 36 |
| [Inside-R292.Record](#inside-r292record) | R292 · What would have happened without the reader? | 45 |
| [Inside-R293.Record](#inside-r293record) | R293 · Can an observer undo a measurement and keep a copy? | 47 |
| [Inside-R294.Record](#inside-r294record) | R294 · Where is the clock halfway through a tick? | 20 |
| [Inside-R295.Record](#inside-r295record) | R295 · Four times, one detector | 13 |
| [Inside-R296.Record](#inside-r296record) | R296 · From an order of waits to a quantum clock | 32 |
| [Inside-R297.Record](#inside-r297record) | R297 · When the average hides memory | 29 |
| [Inside-R298.Record](#inside-r298record) | R298 · What the third reading reveals | 17 |
| [Inside-R299.Record](#inside-r299record) | R299 · Can the device remember what it measured? | 23 |
| [Inside-R300.Record](#inside-r300record) | R300 · When movement is the answer | 19 |
| [Inside-R301.Record](#inside-r301record) | R301 · What does silence reveal? | 17 |
| [Inside-R302.Record](#inside-r302record) | R302 · What can an observer recover by waiting? | 30 |
| [Inside-R303.Record](#inside-r303record) | R303 · How much of a message can a finite reader recover? | 32 |
| [Inside-R304.Record](#inside-r304record) | R304 · When the light can return | 30 |
| [Inside-R305.Record](#inside-r305record) | R305 · What the reader gives away | 30 |
| [Inside-R306.Record](#inside-r306record) | R306 · One site out of reach | 36 |
| [Inside-R307.Record](#inside-r307record) | Seven of eleven | 30 |
| [Inside-R308.Record](#inside-r308record) | When waiting beats reading every tick | 31 |

## Inside-R252.Record

[Open `papers/relay-2026-12-28/Inside-R252/Record.lean`](../papers/relay-2026-12-28/Inside-R252/Record.lean) · 173 lines · [Study](../papers/relay-2026-12-28/Inside-R252/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R252/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record252.ratios`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L24) | — | — |
| [`Record252.state_overlap`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L30) | — | — |
| [`Record252.population`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L38) | — | — |
| [`Record252.variance`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L46) | — | — |
| [`Record252.one_line`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L56) | — | — |
| [`Record252.tail_fraction`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L67) | — | — |
| [`Record252.exterior`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L76) | — | — |
| [`Record252.line_pair`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L84) | — | — |
| [`Record252.unknown_scale`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L90) | — | — |
| [`Record252.corrected_pair`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L95) | — | — |
| [`Record252.orthogonal_missing`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L103) | — | — |
| [`Record252.gap_shift`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L110) | — | — |
| [`Record252.missing_overlap`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L117) | — | — |
| [`Record252.connected_dials`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L123) | — | — |
| [`Record252.ordered_response`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L128) | — | — |
| [`Record252.cut_change`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L135) | — | — |
| [`Record252.symmetric_middle`](../papers/relay-2026-12-28/Inside-R252/Record.lean#L143) | — | — |

## Inside-R253.Record

[Open `papers/relay-2026-12-28/Inside-R253/Record.lean`](../papers/relay-2026-12-28/Inside-R253/Record.lean) · 129 lines · [Study](../papers/relay-2026-12-28/Inside-R253/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R253/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record253.pin_comm`](../papers/relay-2026-12-28/Inside-R253/Record.lean#L25) | — | — |
| [`Record253.symmetry`](../papers/relay-2026-12-28/Inside-R253/Record.lean#L30) | — | — |
| [`Record253.stationary_system`](../papers/relay-2026-12-28/Inside-R253/Record.lean#L37) | — | — |
| [`Record253.nonnegative_cost`](../papers/relay-2026-12-28/Inside-R253/Record.lean#L44) | — | — |
| [`Record253.zero_cost_iff`](../papers/relay-2026-12-28/Inside-R253/Record.lean#L49) | — | — |
| [`Record253.strict_weight`](../papers/relay-2026-12-28/Inside-R253/Record.lean#L66) | — | — |
| [`Record253.unique_coefficients`](../papers/relay-2026-12-28/Inside-R253/Record.lean#L70) | — | — |
| [`Record253.equal_on_edges`](../papers/relay-2026-12-28/Inside-R253/Record.lean#L83) | — | — |
| [`Record253.no_zero`](../papers/relay-2026-12-28/Inside-R253/Record.lean#L92) | — | — |
| [`Record253.error_bound`](../papers/relay-2026-12-28/Inside-R253/Record.lean#L100) | — | — |
| [`Record253.six_sites`](../papers/relay-2026-12-28/Inside-R253/Record.lean#L106) | — | — |

## Inside-R254.Record

[Open `papers/relay-2026-12-28/Inside-R254/Record.lean`](../papers/relay-2026-12-28/Inside-R254/Record.lean) · 171 lines · [Study](../papers/relay-2026-12-28/Inside-R254/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R254/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record254.reversal`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L23) | — | — |
| [`Record254.echo_ratio`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L27) | — | — |
| [`Record254.small_echo`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L33) | — | — |
| [`Record254.reversal_preserves`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L38) | — | — |
| [`Record254.boost_coefficients`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L42) | — | — |
| [`Record254.compose_two_reflections`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L48) | — | — |
| [`Record254.time_space_invariant`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L55) | — | — |
| [`Record254.block_complement`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L59) | — | — |
| [`Record254.shrink`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L65) | — | — |
| [`Record254.line_stays`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L69) | — | — |
| [`Record254.time_trace`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L71) | — | — |
| [`Record254.rotation_square`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L74) | — | — |
| [`Record254.tilt_square`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L81) | — | — |
| [`Record254.symmetric_reading`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L86) | — | — |
| [`Record254.three_space`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L89) | — | — |
| [`Record254.mixed_tie`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L97) | — | — |
| [`Record254.transverse_reading`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L101) | — | — |
| [`Record254.swapped_ratio`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L105) | — | — |
| [`Record254.secant`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L112) | — | — |
| [`Record254.interpolation_error`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L118) | — | — |
| [`Record254.axis_agreement`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L121) | — | — |
| [`Record254.pure_and_mixed`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L128) | — | — |
| [`Record254.duration_error`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L131) | — | — |
| [`Record254.residue_shift`](../papers/relay-2026-12-28/Inside-R254/Record.lean#L134) | — | — |

## Inside-R255.Record

[Open `papers/relay-2026-12-28/Inside-R255/Record.lean`](../papers/relay-2026-12-28/Inside-R255/Record.lean) · 179 lines · [Study](../papers/relay-2026-12-28/Inside-R255/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R255/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record255.balance`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L23) | — | — |
| [`Record255.charge_norm`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L26) | — | — |
| [`Record255.current_pair`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L29) | — | — |
| [`Record255.parity`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L35) | — | — |
| [`Record255.left_inverse`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L52) | — | — |
| [`Record255.right_inverse`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L57) | — | — |
| [`Record255.lattice_pairing`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L62) | — | — |
| [`Record255.mirror_difference`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L67) | — | — |
| [`Record255.mirror_positive`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L70) | — | — |
| [`Record255.winding`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L74) | — | — |
| [`Record255.twist_norm`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L83) | — | — |
| [`Record255.detuning`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L87) | — | — |
| [`Record255.pure_iff`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L93) | — | — |
| [`Record255.three_settings`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L103) | — | — |
| [`Record255.disk`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L114) | — | — |
| [`Record255.invert`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L120) | — | — |
| [`Record255.identify`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L128) | — | — |
| [`Record255.finite_balance`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L134) | — | — |
| [`Record255.finite_dependencies`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L137) | — | — |
| [`Record255.broken_fourth_moment`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L141) | — | — |
| [`Record255.spread`](../papers/relay-2026-12-28/Inside-R255/Record.lean#L143) | — | — |

## Inside-R256.Record

[Open `papers/relay-2026-12-28/Inside-R256/Record.lean`](../papers/relay-2026-12-28/Inside-R256/Record.lean) · 253 lines · [Study](../papers/relay-2026-12-28/Inside-R256/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R256/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record256.moment_pair`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L26) | — | — |
| [`Record256.moment_square`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L36) | — | — |
| [`Record256.response_constraint`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L44) | — | — |
| [`Record256.second_constraint`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L55) | — | — |
| [`Record256.inverse_witness`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L67) | — | — |
| [`Record256.upper_inverse`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L75) | — | — |
| [`Record256.upper_square`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L93) | — | — |
| [`Record256.inverse_opt`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L113) | — | — |
| [`Record256.square_opt`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L121) | — | — |
| [`Record256.crossover`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L130) | — | — |
| [`Record256.residual_variance`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L135) | — | — |
| [`Record256.residual_inverse`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L138) | — | — |
| [`Record256.rayleigh`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L141) | — | — |
| [`Record256.residual_at_threshold`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L144) | — | — |
| [`Record256.both_bounds`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L154) | — | — |
| [`Record256.two_root`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L178) | — | — |
| [`Record256.fifth`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L185) | — | — |
| [`Record256.swing_difference`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L191) | — | — |
| [`Record256.swing_bound`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L198) | — | — |
| [`Record256.swing_strict`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L204) | — | — |
| [`Record256.reciprocal_gap`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L218) | — | — |
| [`Record256.tangent_gap`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L221) | — | — |
| [`Record256.calibration`](../papers/relay-2026-12-28/Inside-R256/Record.lean#L225) | — | — |

## Inside-R257.Record

[Open `papers/relay-2026-12-28/Inside-R257/Record.lean`](../papers/relay-2026-12-28/Inside-R257/Record.lean) · 150 lines · [Study](../papers/relay-2026-12-28/Inside-R257/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R257/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record257.complete_square`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L26) | — | — |
| [`Record257.port_pole`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L29) | — | — |
| [`Record257.port_zero`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L35) | — | — |
| [`Record257.signs`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L37) | — | — |
| [`Record257.double_extension`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L42) | — | — |
| [`Record257.leaf_ratio`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L45) | — | — |
| [`Record257.residue_bound`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L51) | — | — |
| [`Record257.leaf_inverse_bound`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L55) | — | — |
| [`Record257.zero_gap`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L59) | — | — |
| [`Record257.port_projection`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L61) | — | — |
| [`Record257.lifted_pair`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L70) | — | — |
| [`Record257.extra_charge`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L76) | — | — |
| [`Record257.filter_bound`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L80) | — | — |
| [`Record257.filter_max`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L86) | — | — |
| [`Record257.finite_readout`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L93) | — | — |
| [`Record257.threshold`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L108) | — | — |
| [`Record257.schur_shift`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L112) | — | — |
| [`Record257.row_reduction`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L117) | — | — |
| [`Record257.rank_one_identity`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L123) | — | — |
| [`Record257.delayed_first`](../papers/relay-2026-12-28/Inside-R257/Record.lean#L126) | — | — |

## Inside-R258.Record

[Open `papers/relay-2026-12-28/Inside-R258/Record.lean`](../papers/relay-2026-12-28/Inside-R258/Record.lean) · 230 lines · [Study](../papers/relay-2026-12-28/Inside-R258/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R258/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record258.end_obstruction`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L26) | — | — |
| [`Record258.no_wrap`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L32) | — | — |
| [`Record258.trace_mismatch`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L42) | — | — |
| [`Record258.unit_leakage`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L45) | — | — |
| [`Record258.axial_cancel`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L49) | — | — |
| [`Record258.cup_defect`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L51) | — | — |
| [`Record258.invariant_edge`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L54) | — | — |
| [`Record258.invariant_sum`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L56) | — | — |
| [`Record258.clock_shift`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L58) | — | — |
| [`Record258.full_correction`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L62) | — | — |
| [`Record258.telescopes`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L67) | — | — |
| [`Record258.dressing`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L74) | — | — |
| [`Record258.inverse_dressing`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L81) | — | — |
| [`Record258.encoded_phase`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L86) | — | — |
| [`Record258.charge_range`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L96) | — | — |
| [`Record258.penalty`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L99) | — | — |
| [`Record258.convex_lower`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L102) | — | — |
| [`Record258.compress_code`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L108) | — | — |
| [`Record258.rotated_code`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L112) | — | — |
| [`Record258.clock_pair_block`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L122) | — | — |
| [`Record258.clock_factor`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L125) | — | — |
| [`Record258.odd_level`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L128) | — | — |
| [`Record258.simple_root_value`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L133) | — | — |
| [`Record258.root_count`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L138) | — | — |
| [`Record258.no_odd_trace`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L148) | — | — |
| [`Record258.car_involution`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L159) | — | — |
| [`Record258.paired_range`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L164) | — | — |
| [`Record258.static_bound`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L167) | — | — |
| [`Record258.probe_margin`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L170) | — | — |
| [`Record258.extension_capacity`](../papers/relay-2026-12-28/Inside-R258/Record.lean#L174) | — | — |

## Inside-R259.Record

[Open `papers/relay-2026-12-28/Inside-R259/Record.lean`](../papers/relay-2026-12-28/Inside-R259/Record.lean) · 179 lines · [Study](../papers/relay-2026-12-28/Inside-R259/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R259/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record259.width_bound`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L28) | — | — |
| [`Record259.frame_exact`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L35) | — | — |
| [`Record259.joint_frames`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L56) | — | — |
| [`Record259.word_frames`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L60) | — | — |
| [`Record259.count_frames`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L64) | — | — |
| [`Record259.joint_to_word`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L68) | — | — |
| [`Record259.word_to_count`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L72) | — | — |
| [`Record259.saturation`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L76) | — | — |
| [`Record259.at_last`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L78) | — | — |
| [`Record259.no_full_at_four`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L84) | — | — |
| [`Record259.lost_rank_cost`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L88) | — | — |
| [`Record259.missed_three`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L94) | — | — |
| [`Record259.routing_cost`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L97) | — | — |
| [`Record259.one_word_bound`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L100) | — | — |
| [`Record259.mixed_count`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L106) | — | — |
| [`Record259.observer_frames`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L110) | — | — |
| [`Record259.local_probe_classes`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L114) | — | — |
| [`Record259.web_factor`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L118) | — | — |
| [`Record259.trace_flat`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L124) | — | — |
| [`Record259.below_95`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L131) | — | — |
| [`Record259.above_95`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L132) | — | — |
| [`Record259.power_polynomial`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L134) | — | — |
| [`Record259.double_hit`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L138) | — | — |
| [`Record259.six_hits`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L140) | — | — |
| [`Record259.measured_sectors`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L142) | — | — |
| [`Record259.joint_fails_if_empty`](../papers/relay-2026-12-28/Inside-R259/Record.lean#L145) | — | — |

## Inside-R260.Record

[Open `papers/relay-2026-12-28/Inside-R260/Record.lean`](../papers/relay-2026-12-28/Inside-R260/Record.lean) · 398 lines · [Study](../papers/relay-2026-12-28/Inside-R260/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R260/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record260.anchor_balance`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L28) | — | — |
| [`Record260.anchor_size`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L45) | — | — |
| [`Record260.anchor_margin`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L55) | — | — |
| [`Record260.rope_gradient`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L67) | — | — |
| [`Record260.support_rate`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L75) | — | — |
| [`Record260.support_derivative`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L79) | — | — |
| [`Record260.slope_floor`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L85) | — | — |
| [`Record260.slope_ceiling`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L88) | — | — |
| [`Record260.ratio_identity`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L91) | — | — |
| [`Record260.shell_jump`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L95) | — | — |
| [`Record260.first_length`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L98) | — | — |
| [`Record260.lighter_ratio`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L104) | — | — |
| [`Record260.lighter_scale`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L109) | — | — |
| [`Record260.supported_rate`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L116) | — | — |
| [`Record260.support_price`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L135) | — | — |
| [`Record260.thin_change`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L146) | — | — |
| [`Record260.geometric_gain`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L149) | — | — |
| [`Record260.drop_bound`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L152) | — | — |
| [`Record260.radial_rate`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L159) | — | — |
| [`Record260.comparison_gap`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L162) | — | — |
| [`Record260.ratio_continuous`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L167) | — | — |
| [`Record260.radial_layer`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L171) | — | — |
| [`Record260.square_telescope`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L187) | — | — |
| [`Record260.stack_step`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L189) | — | — |
| [`Record260.length_cost`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L193) | — | — |
| [`Record260.dimer_pair`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L196) | — | — |
| [`Record260.full_charge_cost`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L199) | — | — |
| [`Record260.optical_residual`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L209) | — | — |
| [`Record260.optical_tangent`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L215) | — | — |
| [`Record260.four_stations`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L236) | — | — |
| [`Record260.RN_control`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L268) | — | — |
| [`Record260.dust_cell`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L275) | — | — |
| [`Record260.dust_density`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L279) | — | — |
| [`Record260.ordered_collapse`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L282) | — | — |
| [`Record260.outer_cell`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L285) | — | — |
| [`Record260.station_cost`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L289) | — | — |
| [`Record260.cell_centroid`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L292) | — | — |
| [`Record260.curvature_gap`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L295) | — | — |
| [`Record260.outer_identity`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L298) | — | — |
| [`Record260.flat_price`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L302) | — | — |
| [`Record260.stretch_forbidden`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L304) | — | — |
| [`Record260.travel_time`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L309) | — | — |
| [`Record260.cubic_bound`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L322) | — | — |
| [`Record260.sharpened_rate`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L332) | — | — |
| [`Record260.sharpened_mid`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L339) | — | — |
| [`Record260.sharpened_low`](../papers/relay-2026-12-28/Inside-R260/Record.lean#L343) | — | — |

## Inside-R261.Record

[Open `papers/relay-2026-12-28/Inside-R261/Record.lean`](../papers/relay-2026-12-28/Inside-R261/Record.lean) · 205 lines · [Study](../papers/relay-2026-12-28/Inside-R261/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R261/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record261.blend_range`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L27) | — | — |
| [`Record261.blend_trace`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L39) | — | — |
| [`Record261.blend_det`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L44) | — | — |
| [`Record261.blend_other`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L48) | — | — |
| [`Record261.cap_sum`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L54) | — | — |
| [`Record261.tail_obstruction`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L68) | — | — |
| [`Record261.capped_target`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L73) | — | — |
| [`Record261.vacuum_limit`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L76) | — | — |
| [`Record261.norm_conservation`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L83) | — | — |
| [`Record261.shifted_square`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L87) | — | — |
| [`Record261.norm_at_four`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L92) | — | — |
| [`Record261.tilt_trace`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L96) | — | — |
| [`Record261.tilt_det`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L100) | — | — |
| [`Record261.second_tilt`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L104) | — | — |
| [`Record261.launch`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L109) | — | — |
| [`Record261.charge_hit`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L112) | — | — |
| [`Record261.cumulative`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L119) | — | — |
| [`Record261.all_arrivals`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L128) | — | — |
| [`Record261.arrival_parity`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L135) | — | — |
| [`Record261.left_vector`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L138) | — | — |
| [`Record261.derivative_at_four`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L143) | — | — |
| [`Record261.residual_base`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L149) | — | — |
| [`Record261.exponential_tail`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L151) | — | — |
| [`Record261.two_readings`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L161) | — | — |
| [`Record261.signal`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L167) | — | — |
| [`Record261.lower_exponent`](../papers/relay-2026-12-28/Inside-R261/Record.lean#L170) | — | — |

## Inside-R262.Record

[Open `papers/relay-2026-12-28/Inside-R262/Record.lean`](../papers/relay-2026-12-28/Inside-R262/Record.lean) · 402 lines · [Study](../papers/relay-2026-12-28/Inside-R262/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R262/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record262.transform`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L34) | — | — |
| [`Record262.ratio_strict`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L41) | — | — |
| [`Record262.R_zero`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L47) | — | — |
| [`Record262.Z_strict`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L54) | — | — |
| [`Record262.R_deriv`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L60) | — | — |
| [`Record262.stationary_R`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L77) | — | — |
| [`Record262.only_two_positive`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L87) | — | — |
| [`Record262.polynomial_cap`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L96) | — | — |
| [`Record262.step_down`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L105) | — | — |
| [`Record262.only_one_zero`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L112) | — | — |
| [`Record262.unique_optimum`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L141) | — | — |
| [`Record262.partial_shift`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L173) | — | — |
| [`Record262.complementary`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L179) | — | — |
| [`Record262.polarization_norm`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L186) | — | — |
| [`Record262.transfer_polynomial`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L190) | — | — |
| [`Record262.two_peaks`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L197) | — | — |
| [`Record262.angles`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L200) | — | — |
| [`Record262.arc_test`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L215) | — | — |
| [`Record262.damping_bound`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L226) | — | — |
| [`Record262.zero_product`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L236) | — | — |
| [`Record262.scaled_cubic`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L241) | — | — |
| [`Record262.smooth_join`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L248) | — | — |
| [`Record262.schur_identity`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L252) | — | — |
| [`Record262.critical_constants`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L257) | — | — |
| [`Record262.lifetime_sector`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L265) | — | — |
| [`Record262.threshold_plus`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L269) | — | — |
| [`Record262.two_time_det`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L276) | — | — |
| [`Record262.first_only`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L279) | — | — |
| [`Record262.two_time_read`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L281) | — | — |
| [`Record262.earliest_sign`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L286) | — | — |
| [`Record262.earliest_unique`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L289) | — | — |
| [`Record262.source_power`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L303) | — | — |
| [`Record262.successive_power`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L305) | — | — |
| [`Record262.overlap_rows`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L309) | — | — |
| [`Record262.overlap_reduction`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L316) | — | — |
| [`Record262.eliminate_coin`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L322) | — | — |
| [`Record262.four_bins`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L328) | — | — |
| [`Record262.common_gain`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L334) | — | — |
| [`Record262.radius_error`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L338) | — | — |
| [`Record262.rectangle`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L347) | — | — |
| [`Record262.sign_control`](../papers/relay-2026-12-28/Inside-R262/Record.lean#L354) | — | — |

## Inside-R263.Record

[Open `papers/relay-2026-12-28/Inside-R263/Record.lean`](../papers/relay-2026-12-28/Inside-R263/Record.lean) · 371 lines · [Study](../papers/relay-2026-12-28/Inside-R263/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R263/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record263.odds_pos`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L36) | — | — |
| [`Record263.port_pos`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L39) | — | — |
| [`Record263.flux_over_weight`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L45) | — | — |
| [`Record263.flux_paid`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L50) | — | — |
| [`Record263.kernel_unique`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L54) | — | — |
| [`Record263.hit_pos`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L59) | — | — |
| [`Record263.miss_ratio`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L62) | — | — |
| [`Record263.hit_lt_one`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L70) | — | — |
| [`Record263.log_miss`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L75) | — | — |
| [`Record263.ordered_composition`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L81) | — | — |
| [`Record263.coordinate_unique`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L88) | — | — |
| [`Record263.boost_den`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L101) | — | — |
| [`Record263.boost_inside`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L105) | — | — |
| [`Record263.boost_odds`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L112) | — | — |
| [`Record263.boost_invariance`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L125) | — | — |
| [`Record263.time_from_stationary_phase`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L131) | — | — |
| [`Record263.invert_record`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L136) | — | — |
| [`Record263.record_formula`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L141) | — | — |
| [`Record263.efficiency_identity`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L156) | — | — |
| [`Record263.calibration`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L160) | — | — |
| [`Record263.equal_gap_test`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L172) | — | — |
| [`Record263.unequal_speeds_same_hit`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L176) | — | — |
| [`Record263.incoming_weight`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L179) | — | — |
| [`Record263.hit_order`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L184) | — | — |
| [`Record263.odds_injective`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L191) | — | — |
| [`Record263.conserved_ratio`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L197) | — | — |
| [`Record263.common_shift`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L201) | — | — |
| [`Record263.only_boost`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L210) | — | — |
| [`Record263.deadline_equivalence`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L228) | — | — |
| [`Record263.inverse_correction`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L232) | — | — |
| [`Record263.two_orientations`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L235) | — | — |
| [`Record263.tag_orthogonal`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L242) | — | — |
| [`Record263.boost_moves_right`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L258) | — | — |
| [`Record263.boost_moves_left`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L265) | — | — |
| [`Record263.bounded_band_breaks_boost`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L272) | — | — |
| [`Record263.no_band_relabelling`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L279) | — | — |
| [`Record263.inverse_weight`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L295) | — | — |
| [`Record263.correction_floor`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L301) | — | — |
| [`Record263.correction_cap`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L308) | — | — |
| [`Record263.cap_attained`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L316) | — | — |
| [`Record263.correction_recovers`](../papers/relay-2026-12-28/Inside-R263/Record.lean#L319) | — | — |

## Inside-R264.Record

[Open `papers/relay-2026-12-28/Inside-R264/Record.lean`](../papers/relay-2026-12-28/Inside-R264/Record.lean) · 283 lines · [Study](../papers/relay-2026-12-28/Inside-R264/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R264/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record264.observable_unchanged`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L32) | — | — |
| [`Record264.distant_expectation`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L36) | — | — |
| [`Record264.reverse_control`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L42) | — | — |
| [`Record264.undo_known_change`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L45) | — | — |
| [`Record264.turn_is_involution`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L51) | — | — |
| [`Record264.phase_weight`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L56) | — | — |
| [`Record264.sign_attains`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L60) | — | — |
| [`Record264.sign_optimal`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L65) | — | — |
| [`Record264.bell_ceil`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L73) | — | — |
| [`Record264.amplitudes_to_turn`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L78) | — | — |
| [`Record264.parity_turn`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L83) | — | — |
| [`Record264.isometry_scale`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L86) | — | — |
| [`Record264.coherent_decoder_bound`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L89) | — | — |
| [`Record264.lower_below_upper`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L98) | — | — |
| [`Record264.three_perfect`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L105) | — | — |
| [`Record264.single_perfect`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L108) | — | — |
| [`Record264.scalar_upper_square`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L111) | — | — |
| [`Record264.scalar_upper`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L115) | — | — |
| [`Record264.isotropic_sharp`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L121) | — | — |
| [`Record264.phase_miss_loss`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L123) | — | — |
| [`Record264.phase_total_loss`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L129) | — | — |
| [`Record264.wire_count`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L138) | — | — |
| [`Record264.example_gate_bound`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L140) | — | — |
| [`Record264.example_gap`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L142) | — | — |
| [`Record264.numerator`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L146) | — | — |
| [`Record264.crossing_strict`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L153) | — | — |
| [`Record264.unique_switch`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L166) | — | — |
| [`Record264.normalize_delivery`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L175) | — | — |
| [`Record264.shared_contact`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L185) | — | — |
| [`Record264.missed_pair`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L190) | — | — |
| [`Record264.sent_mono`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L197) | — | — |
| [`Record264.contact_inverse`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L206) | — | — |
| [`Record264.half_speed`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L216) | — | — |
| [`Record264.interaction_preserves`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L218) | — | — |
| [`Record264.two_sign_changes`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L222) | — | — |
| [`Record264.opposite_sector`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L226) | — | — |
| [`Record264.conjugate_global`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L230) | — | — |
| [`Record264.extract_branch`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L235) | — | — |
| [`Record264.odd_repetition`](../papers/relay-2026-12-28/Inside-R264/Record.lean#L238) | — | — |

## Inside-R265.Record

[Open `papers/relay-2026-12-28/Inside-R265/Record.lean`](../papers/relay-2026-12-28/Inside-R265/Record.lean) · 372 lines · [Study](../papers/relay-2026-12-28/Inside-R265/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R265/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record265.frame_right`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L48) | — | — |
| [`Record265.frame_left`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L56) | — | — |
| [`Record265.canonical_route`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L59) | — | — |
| [`Record265.route_formula`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L67) | — | — |
| [`Record265.path_independent`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L74) | — | — |
| [`Record265.flat_of_paths`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L78) | — | — |
| [`Record265.energy_nonnegative`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L92) | — | — |
| [`Record265.energy_zero`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L96) | — | — |
| [`Record265.dark_iff_flat`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L110) | — | — |
| [`Record265.score_pair`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L114) | — | — |
| [`Record265.energy_scaling`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L126) | — | — |
| [`Record265.local_cancellation`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L131) | — | — |
| [`Record265.bright_calibration`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L136) | — | — |
| [`Record265.branch_orthogonal`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L146) | — | — |
| [`Record265.block_separation`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L153) | — | — |
| [`Record265.remove_frames`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L164) | — | — |
| [`Record265.dark_grid`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L170) | — | — |
| [`Record265.trimer`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L177) | — | — |
| [`Record265.pair_identity_scalar`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L187) | — | — |
| [`Record265.earliest`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L208) | — | — |
| [`Record265.earliest_extremes`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L212) | — | — |
| [`Record265.gain_max`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L216) | — | — |
| [`Record265.gain_at_optimum`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L223) | — | — |
| [`Record265.two_ticks_force`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L237) | — | — |
| [`Record265.common_passes`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L246) | — | — |
| [`Record265.exact_clock_criterion`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L252) | — | — |
| [`Record265.every_direction`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L259) | — | — |
| [`Record265.every_path`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L264) | — | — |
| [`Record265.store_power`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L271) | — | — |
| [`Record265.tag_independent`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L277) | — | — |
| [`Record265.finite_to_all`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L282) | — | — |
| [`Record265.clock_unique`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L288) | — | — |
| [`Record265.same_inverse`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L294) | — | — |
| [`Record265.from_average_loss`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L307) | — | — |
| [`Record265.loss_over_horizon`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L315) | — | — |
| [`Record265.weighted_step`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L322) | — | — |
| [`Record265.inversions`](../papers/relay-2026-12-28/Inside-R265/Record.lean#L327) | — | — |

## Inside-R266.Record

[Open `papers/relay-2026-12-28/Inside-R266/Record.lean`](../papers/relay-2026-12-28/Inside-R266/Record.lean) · 276 lines · [Study](../papers/relay-2026-12-28/Inside-R266/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R266/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record266.rest_products`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L32) | — | — |
| [`Record266.three_laws`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L50) | — | — |
| [`Record266.mirror_kills_drift`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L61) | — | — |
| [`Record266.model_sq`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L71) | — | — |
| [`Record266.separated`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L85) | — | — |
| [`Record266.distinct_angles`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L94) | — | — |
| [`Record266.common_scale`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L103) | — | — |
| [`Record266.two_carrier_classification`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L113) | — | — |
| [`Record266.no_strict_shift`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L126) | — | — |
| [`Record266.calibrated_derivative`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L133) | — | — |
| [`Record266.angle_derivative`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L141) | — | — |
| [`Record266.both_lifts`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L149) | — | — |
| [`Record266.both_negative`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L151) | — | — |
| [`Record266.first_negative`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L153) | — | — |
| [`Record266.second_negative`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L155) | — | — |
| [`Record266.vertex_fraction`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L158) | — | — |
| [`Record266.all_fractions`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L160) | — | — |
| [`Record266.all_agree`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L162) | — | — |
| [`Record266.one_clock`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L165) | — | — |
| [`Record266.rest_kernel`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L167) | — | — |
| [`Record266.phase_count`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L177) | — | — |
| [`Record266.gap_step`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L187) | — | — |
| [`Record266.gap_positive`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L192) | — | — |
| [`Record266.three_cancel`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L208) | — | — |
| [`Record266.two_pass`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L216) | — | — |
| [`Record266.third_breaks`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L221) | — | — |
| [`Record266.finite_sample_count`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L229) | — | — |
| [`Record266.scalar_or_split`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L232) | — | — |
| [`Record266.weak_gap`](../papers/relay-2026-12-28/Inside-R266/Record.lean#L237) | — | — |

## Inside-R267.Record

[Open `papers/relay-2026-12-28/Inside-R267/Record.lean`](../papers/relay-2026-12-28/Inside-R267/Record.lean) · 299 lines · [Study](../papers/relay-2026-12-28/Inside-R267/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R267/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record267.local_trace`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L33) | — | — |
| [`Record267.encounter_columns`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L48) | — | — |
| [`Record267.inner_R`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L63) | — | — |
| [`Record267.inner_L`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L70) | — | — |
| [`Record267.reach_R`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L77) | — | — |
| [`Record267.reach_L`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L84) | — | — |
| [`Record267.short_return`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L91) | — | — |
| [`Record267.odd_mass`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L99) | — | — |
| [`Record267.two_endpoints`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L102) | — | — |
| [`Record267.odd_recover`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L105) | — | — |
| [`Record267.dial`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L108) | — | — |
| [`Record267.cross_recover`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L114) | — | — |
| [`Record267.orientation`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L121) | — | — |
| [`Record267.pair_separates`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L127) | — | — |
| [`Record267.through_middle`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L133) | — | — |
| [`Record267.capacity_two`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L146) | — | — |
| [`Record267.all_pairs`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L159) | — | — |
| [`Record267.one_orientation`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L169) | — | — |
| [`Record267.parity_flip`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L191) | — | — |
| [`Record267.exposure`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L197) | — | — |
| [`Record267.phase_from_counts`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L202) | — | — |
| [`Record267.interval`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L209) | — | — |
| [`Record267.three_branches`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L216) | — | — |
| [`Record267.calibrated_sign`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L230) | — | — |
| [`Record267.tree_signs`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L235) | — | — |
| [`Record267.two_controls`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L248) | — | — |
| [`Record267.observed_rate`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L251) | — | — |
| [`Record267.reference_bound`](../papers/relay-2026-12-28/Inside-R267/Record.lean#L261) | — | — |

## Inside-R268.Record

[Open `papers/relay-2026-12-28/Inside-R268/Record.lean`](../papers/relay-2026-12-28/Inside-R268/Record.lean) · 240 lines · [Study](../papers/relay-2026-12-28/Inside-R268/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R268/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record268.angular_data`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L34) | — | — |
| [`Record268.admissible`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L40) | — | — |
| [`Record268.speed_support`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L47) | — | — |
| [`Record268.velocity_discriminant`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L52) | — | — |
| [`Record268.stationary_quadratic`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L59) | — | — |
| [`Record268.lifted_roots`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L67) | — | — |
| [`Record268.paired_action`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L81) | — | — |
| [`Record268.discrete_shell`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L84) | — | — |
| [`Record268.observable_shell`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L89) | — | — |
| [`Record268.different_curvature`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L99) | — | — |
| [`Record268.contrast_identity`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L107) | — | — |
| [`Record268.trace_overlap`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L114) | — | — |
| [`Record268.visibility`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L119) | — | — |
| [`Record268.opposite_weights`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L125) | — | — |
| [`Record268.three_endpoints`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L128) | — | — |
| [`Record268.separate_arms`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L144) | — | — |
| [`Record268.parity_moments`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L149) | — | — |
| [`Record268.arc_scale`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L162) | — | — |
| [`Record268.clockDerivative`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L168) | — | — |
| [`Record268.normalized_clock_slow`](../papers/relay-2026-12-28/Inside-R268/Record.lean#L190) | — | — |

## Inside-R269.Record

[Open `papers/relay-2026-12-28/Inside-R269/Record.lean`](../papers/relay-2026-12-28/Inside-R269/Record.lean) · 170 lines · [Study](../papers/relay-2026-12-28/Inside-R269/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R269/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record269.positive_scale`](../papers/relay-2026-12-28/Inside-R269/Record.lean#L55) | — | — |
| [`Record269.response_certificate`](../papers/relay-2026-12-28/Inside-R269/Record.lean#L57) | — | — |
| [`Record269.integer_product`](../papers/relay-2026-12-28/Inside-R269/Record.lean#L76) | — | — |
| [`Record269.real_product`](../papers/relay-2026-12-28/Inside-R269/Record.lean#L83) | — | — |
| [`Record269.exact_recovery`](../papers/relay-2026-12-28/Inside-R269/Record.lean#L90) | — | — |
| [`Record269.injective_response`](../papers/relay-2026-12-28/Inside-R269/Record.lean#L97) | — | — |
| [`Record269.settings_needed`](../papers/relay-2026-12-28/Inside-R269/Record.lean#L106) | — | — |
| [`Record269.recover_site`](../papers/relay-2026-12-28/Inside-R269/Record.lean#L112) | — | — |
| [`Record269.recover_duration`](../papers/relay-2026-12-28/Inside-R269/Record.lean#L116) | — | — |
| [`Record269.unique_tag`](../papers/relay-2026-12-28/Inside-R269/Record.lean#L120) | — | — |
| [`Record269.cost_in_durations`](../papers/relay-2026-12-28/Inside-R269/Record.lean#L128) | — | — |
| [`Record269.signed_gap`](../papers/relay-2026-12-28/Inside-R269/Record.lean#L135) | — | — |
| [`Record269.conic_relation`](../papers/relay-2026-12-28/Inside-R269/Record.lean#L138) | — | — |
| [`Record269.conic_squares`](../papers/relay-2026-12-28/Inside-R269/Record.lean#L145) | — | — |
| [`Record269.finite_triangle`](../papers/relay-2026-12-28/Inside-R269/Record.lean#L149) | — | — |

## Inside-R270.Record

[Open `papers/relay-2026-12-28/Inside-R270/Record.lean`](../papers/relay-2026-12-28/Inside-R270/Record.lean) · 181 lines · [Study](../papers/relay-2026-12-28/Inside-R270/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R270/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record270.triangle_budget`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L16) | — | — |
| [`Record270.robust_excess`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L28) | — | — |
| [`Record270.cross_forced`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L32) | — | — |
| [`Record270.strict_sign`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L37) | — | — |
| [`Record270.indefinite`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L43) | — | — |
| [`Record270.middle_products`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L49) | — | — |
| [`Record270.middle_speed`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L55) | — | — |
| [`Record270.interval_agreement`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L61) | — | — |
| [`Record270.third_coefficients`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L67) | — | — |
| [`Record270.joining`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L72) | — | — |
| [`Record270.fourth_test`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L84) | — | — |
| [`Record270.clock_plane`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L94) | — | — |
| [`Record270.gain_unique`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L101) | — | — |
| [`Record270.contact_polynomial`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L108) | — | — |
| [`Record270.placement_invariant`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L111) | — | — |
| [`Record270.mixture_strict`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L116) | — | — |
| [`Record270.interval_direct`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L129) | — | — |
| [`Record270.alternating_products`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L135) | — | — |
| [`Record270.exponential_coefficients`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L143) | — | — |
| [`Record270.competing_rate`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L149) | — | — |
| [`Record270.null_control`](../papers/relay-2026-12-28/Inside-R270/Record.lean#L155) | — | — |

## Inside-R271.Record

[Open `papers/relay-2026-12-28/Inside-R271/Record.lean`](../papers/relay-2026-12-28/Inside-R271/Record.lean) · 185 lines · [Study](../papers/relay-2026-12-28/Inside-R271/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R271/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record271.unital_entry`](../papers/relay-2026-12-28/Inside-R271/Record.lean#L17) | — | — |
| [`Record271.unital_bound`](../papers/relay-2026-12-28/Inside-R271/Record.lean#L22) | — | — |
| [`Record271.projector_witness`](../papers/relay-2026-12-28/Inside-R271/Record.lean#L27) | — | — |
| [`Record271.fixed_weight_ceiling`](../papers/relay-2026-12-28/Inside-R271/Record.lean#L35) | — | — |
| [`Record271.reset_witness`](../papers/relay-2026-12-28/Inside-R271/Record.lean#L40) | — | — |
| [`Record271.condition_bound`](../papers/relay-2026-12-28/Inside-R271/Record.lean#L49) | — | — |
| [`Record271.condition_witness`](../papers/relay-2026-12-28/Inside-R271/Record.lean#L58) | — | — |
| [`Record271.rank_floor`](../papers/relay-2026-12-28/Inside-R271/Record.lean#L65) | — | — |
| [`Record271.one_slot_side`](../papers/relay-2026-12-28/Inside-R271/Record.lean#L70) | — | — |
| [`Record271.slot_capacity`](../papers/relay-2026-12-28/Inside-R271/Record.lean#L78) | — | — |
| [`Record271.no_defect_from_all_splits`](../papers/relay-2026-12-28/Inside-R271/Record.lean#L84) | — | — |
| [`Record271.log_entry`](../papers/relay-2026-12-28/Inside-R271/Record.lean#L92) | — | — |
| [`Record271.entropy_dual`](../papers/relay-2026-12-28/Inside-R271/Record.lean#L103) | — | — |
| [`Record271.dual_separation`](../papers/relay-2026-12-28/Inside-R271/Record.lean#L117) | — | — |
| [`Record271.reshape_gram`](../papers/relay-2026-12-28/Inside-R271/Record.lean#L122) | — | — |
| [`Record271.entropy_pointer`](../papers/relay-2026-12-28/Inside-R271/Record.lean#L132) | — | — |
| [`Record271.balance_slope`](../papers/relay-2026-12-28/Inside-R271/Record.lean#L152) | — | — |

## Inside-R272.Record

[Open `papers/relay-2026-12-28/Inside-R272/Record.lean`](../papers/relay-2026-12-28/Inside-R272/Record.lean) · 208 lines · [Study](../papers/relay-2026-12-28/Inside-R272/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R272/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record272.chronological_cancellation`](../papers/relay-2026-12-28/Inside-R272/Record.lean#L18) | — | — |
| [`Record272.mixed_product`](../papers/relay-2026-12-28/Inside-R272/Record.lean#L27) | — | — |
| [`Record272.survival_ratio`](../papers/relay-2026-12-28/Inside-R272/Record.lean#L38) | — | — |
| [`Record272.even_response`](../papers/relay-2026-12-28/Inside-R272/Record.lean#L42) | — | — |
| [`Record272.error_average`](../papers/relay-2026-12-28/Inside-R272/Record.lean#L45) | — | — |
| [`Record272.preceding_zero`](../papers/relay-2026-12-28/Inside-R272/Record.lean#L55) | — | — |
| [`Record272.backward_unique`](../papers/relay-2026-12-28/Inside-R272/Record.lean#L74) | — | — |
| [`Record272.one_invisible_end`](../papers/relay-2026-12-28/Inside-R272/Record.lean#L100) | — | — |
| [`Record272.third_link`](../papers/relay-2026-12-28/Inside-R272/Record.lean#L103) | — | — |
| [`Record272.shifted_signal`](../papers/relay-2026-12-28/Inside-R272/Record.lean#L115) | — | — |
| [`Record272.signal_modes`](../papers/relay-2026-12-28/Inside-R272/Record.lean#L127) | — | — |
| [`Record272.finite_modes_identifiable`](../papers/relay-2026-12-28/Inside-R272/Record.lean#L159) | — | — |
| [`Record272.path_deep_term`](../papers/relay-2026-12-28/Inside-R272/Record.lean#L168) | — | — |
| [`Record272.two_orders`](../papers/relay-2026-12-28/Inside-R272/Record.lean#L174) | — | — |
| [`Record272.real_residue`](../papers/relay-2026-12-28/Inside-R272/Record.lean#L177) | — | — |
| [`Record272.visible_mode`](../papers/relay-2026-12-28/Inside-R272/Record.lean#L183) | — | — |

## Inside-R273.Record

[Open `papers/relay-2026-12-28/Inside-R273/Record.lean`](../papers/relay-2026-12-28/Inside-R273/Record.lean) · 239 lines · [Study](../papers/relay-2026-12-28/Inside-R273/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R273/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record273.anomaly_commutator`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L22) | — | — |
| [`Record273.mixed_gives_commutation`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L28) | — | — |
| [`Record273.commuting_products`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L34) | — | — |
| [`Record273.exchange_sign`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L40) | — | — |
| [`Record273.vanish_mask`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L44) | — | — |
| [`Record273.isolate_lag`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L52) | — | — |
| [`Record273.scalar_lag_recurrence`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L64) | — | — |
| [`Record273.guard_ideal`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L73) | — | — |
| [`Record273.normal_square_zero`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L87) | — | — |
| [`Record273.normal_nilpotent`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L94) | — | — |
| [`Record273.anomalies_zero`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L105) | — | — |
| [`Record273.masked_sum`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L124) | — | — |
| [`Record273.self_calibration`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L137) | — | — |
| [`Record273.raw_dark`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L140) | — | — |
| [`Record273.guard_plateau`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L144) | — | — |
| [`Record273.plateau_by_bound`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L149) | — | — |
| [`Record273.gain_from_tap`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L167) | — | — |
| [`Record273.guard_zero`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L177) | — | — |
| [`Record273.mixed_swap`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L181) | — | — |
| [`Record273.vacuum_swap`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L184) | — | — |
| [`Record273.chain_unique`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L187) | — | — |
| [`Record273.count_certificate`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L193) | — | — |
| [`Record273.scalar_fit`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L202) | — | — |
| [`Record273.transfer_bound`](../papers/relay-2026-12-28/Inside-R273/Record.lean#L207) | — | — |

## Inside-R274.Record

[Open `papers/relay-2026-12-28/Inside-R274/Record.lean`](../papers/relay-2026-12-28/Inside-R274/Record.lean) · 233 lines · [Study](../papers/relay-2026-12-28/Inside-R274/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R274/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record274.tune_zero`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L13) | — | — |
| [`Record274.tune_at_one`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L15) | — | — |
| [`Record274.tune_slope`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L17) | — | — |
| [`Record274.same_slope`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L22) | — | — |
| [`Record274.adjusted_doubt`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L38) | — | — |
| [`Record274.adjusted_read`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L41) | — | — |
| [`Record274.keep_rulers`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L46) | — | — |
| [`Record274.keep_table`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L50) | — | — |
| [`Record274.any_reachable_answer`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L57) | — | — |
| [`Record274.independent_of_finite_control`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L60) | — | — |
| [`Record274.same_web_different_finite_readings`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L80) | Two admissible interiors on a single example of the actual released web. | — |
| [`Record274.coin_slope`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L98) | — | — |
| [`Record274.rare_versus_weak`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L105) | — | — |
| [`Record274.tidal_combination`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L109) | — | — |
| [`Record274.invert_Q`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L112) | — | — |
| [`Record274.tidal_mass`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L115) | — | — |
| [`Record274.history_P`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L118) | — | — |
| [`Record274.history_accel`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L122) | — | — |
| [`Record274.first_order_reduction`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L125) | — | — |
| [`Record274.weight_from_p`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L128) | — | — |
| [`Record274.averaged_balance`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L131) | — | — |
| [`Record274.kernel_from_radial`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L135) | — | — |
| [`Record274.reciprocal_radius`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L138) | — | — |
| [`Record274.recover_Q`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L143) | — | — |
| [`Record274.recover_flux`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L148) | — | — |
| [`Record274.first_jet_difference`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L152) | — | — |
| [`Record274.quotient_difference`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L155) | — | — |
| [`Record274.branch_covariance`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L161) | — | — |
| [`Record274.memory_monotone_integrand`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L165) | — | — |
| [`Record274.local_late_estimates`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L173) | — | — |
| [`Record274.two_plateau_data`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L178) | — | — |
| [`Record274.label_ambiguity`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L186) | — | — |
| [`Record274.late_first_correction`](../papers/relay-2026-12-28/Inside-R274/Record.lean#L194) | — | — |

## Inside-R275.Record

[Open `papers/relay-2026-12-28/Inside-R275/Record.lean`](../papers/relay-2026-12-28/Inside-R275/Record.lean) · 357 lines · [Study](../papers/relay-2026-12-28/Inside-R275/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R275/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record275.step_power`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L15) | — | — |
| [`Record275.powers_right`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L26) | — | — |
| [`Record275.live_step`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L36) | — | — |
| [`Record275.live_zero`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L39) | — | — |
| [`Record275.live_bound`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L41) | — | — |
| [`Record275.response_step`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L54) | — | — |
| [`Record275.step_error`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L61) | — | — |
| [`Record275.finite_estimate`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L78) | — | — |
| [`Record275.repeated_limit`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L99) | — | — |
| [`Record275.quadratic_budget`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L110) | — | — |
| [`Record275.finite_from_derivative`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L119) | — | — |
| [`Record275.raw_derivative`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L141) | — | — |
| [`Record275.divide_survival`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L148) | — | — |
| [`Record275.quarter_test`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L156) | — | — |
| [`Record275.transfer_iff`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L169) | — | — |
| [`Record275.edge_estimate`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L191) | — | — |
| [`Record275.third_contracts`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L210) | — | — |
| [`Record275.third_read`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L221) | — | — |
| [`Record275.extrapolate`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L230) | — | — |
| [`Record275.finite_screen`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L243) | — | — |
| [`Record275.failed_branch`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L253) | — | — |
| [`Record275.measured_screen`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L260) | — | — |
| [`Record275.rare_upper`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L267) | — | — |
| [`Record275.loop_turn`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L284) | — | — |
| [`Record275.port_sum`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L289) | — | — |
| [`Record275.other_ports`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L305) | — | — |
| [`Record275.reversible_port`](../papers/relay-2026-12-28/Inside-R275/Record.lean#L318) | — | — |

## Inside-R276.Record

[Open `papers/relay-2026-12-28/Inside-R276/Record.lean`](../papers/relay-2026-12-28/Inside-R276/Record.lean) · 147 lines · [Study](../papers/relay-2026-12-28/Inside-R276/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R276/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record276.local_isometry`](../papers/relay-2026-12-28/Inside-R276/Record.lean#L13) | — | — |
| [`Record276.later_cancels`](../papers/relay-2026-12-28/Inside-R276/Record.lean#L19) | — | — |
| [`Record276.discard_circuit`](../papers/relay-2026-12-28/Inside-R276/Record.lean#L25) | — | — |
| [`Record276.global_twirl`](../papers/relay-2026-12-28/Inside-R276/Record.lean#L32) | — | — |
| [`Record276.swap_system`](../papers/relay-2026-12-28/Inside-R276/Record.lean#L39) | — | — |
| [`Record276.pair_weights`](../papers/relay-2026-12-28/Inside-R276/Record.lean#L47) | — | — |
| [`Record276.additive_bound`](../papers/relay-2026-12-28/Inside-R276/Record.lean#L50) | — | — |
| [`Record276.floor_bound`](../papers/relay-2026-12-28/Inside-R276/Record.lean#L58) | — | — |
| [`Record276.active_bound`](../papers/relay-2026-12-28/Inside-R276/Record.lean#L68) | — | — |
| [`Record276.relative_bound`](../papers/relay-2026-12-28/Inside-R276/Record.lean#L74) | — | — |
| [`Record276.signal_persists`](../papers/relay-2026-12-28/Inside-R276/Record.lean#L86) | — | — |
| [`Record276.untouched_rate`](../papers/relay-2026-12-28/Inside-R276/Record.lean#L91) | — | — |
| [`Record276.gates_needed`](../papers/relay-2026-12-28/Inside-R276/Record.lean#L112) | — | — |
| [`Record276.blind_floor`](../papers/relay-2026-12-28/Inside-R276/Record.lean#L125) | — | — |

## Inside-R277.Record

[Open `papers/relay-2026-12-28/Inside-R277/Record.lean`](../papers/relay-2026-12-28/Inside-R277/Record.lean) · 325 lines · [Study](../papers/relay-2026-12-28/Inside-R277/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R277/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record277.extend`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L38) | — | — |
| [`Record277.common_expansion`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L51) | — | — |
| [`Record277.finite_to_all`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L65) | — | — |
| [`Record277.one_frame_per_observer`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L73) | — | — |
| [`Record277.dark_iff`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L101) | — | — |
| [`Record277.metric_fixed`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L104) | — | — |
| [`Record277.candidate_unique`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L116) | — | — |
| [`Record277.all_branches`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L130) | — | — |
| [`Record277.all_overlaps`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L138) | — | — |
| [`Record277.observed_iff`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L156) | — | — |
| [`Record277.learned_history`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L167) | — | — |
| [`Record277.basis_separates`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L177) | — | — |
| [`Record277.rival_complete`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L184) | — | — |
| [`Record277.square_budget`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L200) | — | — |
| [`Record277.accumulate`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L214) | — | — |
| [`Record277.price_le`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L225) | — | — |
| [`Record277.no_cheaper_leak`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L252) | — | — |
| [`Record277.branch_cost`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L264) | — | — |
| [`Record277.gram_extension`](../papers/relay-2026-12-28/Inside-R277/Record.lean#L270) | — | — |

## Inside-R278.Record

[Open `papers/relay-2026-12-28/Inside-R278/Record.lean`](../papers/relay-2026-12-28/Inside-R278/Record.lean) · 194 lines · [Study](../papers/relay-2026-12-28/Inside-R278/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R278/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record278.code_fixes`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L19) | — | — |
| [`Record278.exact_floor`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L22) | — | — |
| [`Record278.common_floor`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L32) | — | — |
| [`Record278.branch_square`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L39) | — | — |
| [`Record278.rigid_weight`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L43) | — | — |
| [`Record278.response_budget`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L53) | — | — |
| [`Record278.half_ceiling`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L58) | — | — |
| [`Record278.balanced`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L65) | — | — |
| [`Record278.equalize`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L70) | — | — |
| [`Record278.clamp_at_cap`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L80) | — | — |
| [`Record278.aligned_decreases`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L94) | — | — |
| [`Record278.crossed_increases`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L99) | — | — |
| [`Record278.crossed_decreases`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L105) | — | — |
| [`Record278.choose_smaller`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L111) | — | — |
| [`Record278.two_budget`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L116) | — | — |
| [`Record278.two_ceiling`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L119) | — | — |
| [`Record278.two_equal`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L123) | — | — |
| [`Record278.two_boundary`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L126) | — | — |
| [`Record278.crossed_boundary`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L135) | — | — |
| [`Record278.fourSigns_eq`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L143) | — | — |
| [`Record278.golden_fourth`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L149) | — | — |
| [`Record278.golden_orthogonal`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L159) | — | — |
| [`Record278.aligned_shortfall`](../papers/relay-2026-12-28/Inside-R278/Record.lean#L164) | — | — |

## Inside-R279.Record

[Open `papers/relay-2026-12-28/Inside-R279/Record.lean`](../papers/relay-2026-12-28/Inside-R279/Record.lean) · 252 lines · [Study](../papers/relay-2026-12-28/Inside-R279/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R279/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record279.pos_total`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L22) | — | — |
| [`Record279.pos_determines`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L26) | — | — |
| [`Record279.conserves`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L37) | — | — |
| [`Record279.column`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L46) | — | — |
| [`Record279.encoded`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L52) | — | — |
| [`Record279.runs`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L56) | — | — |
| [`Record279.all_sectors`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L63) | — | — |
| [`Record279.echo`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L74) | — | — |
| [`Record279.preserves`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L80) | — | — |
| [`Record279.rows`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L91) | — | — |
| [`Record279.loss`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L103) | — | — |
| [`Record279.defect_nonneg`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L128) | — | — |
| [`Record279.spectral`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L133) | — | — |
| [`Record279.certificate`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L142) | — | — |
| [`Record279.dual_next`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L153) | — | — |
| [`Record279.bin_pos`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L165) | — | — |
| [`Record279.bin_rec`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L170) | — | — |
| [`Record279.bin_down`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L173) | — | — |
| [`Record279.step_conv`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L181) | — | — |
| [`Record279.unit_conv`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L202) | — | — |
| [`Record279.floor_all`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L209) | — | — |
| [`Record279.flat_long`](../papers/relay-2026-12-28/Inside-R279/Record.lean#L217) | — | — |

## Inside-R280.Record

[Open `papers/relay-2026-12-28/Inside-R280/Record.lean`](../papers/relay-2026-12-28/Inside-R280/Record.lean) · 260 lines · [Study](../papers/relay-2026-12-28/Inside-R280/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R280/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record280.wedge`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L19) | — | — |
| [`Record280.pair_bound`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L25) | — | — |
| [`Record280.reconstruct`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L29) | — | — |
| [`Record280.vanish`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L41) | — | — |
| [`Record280.mix`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L47) | — | — |
| [`Record280.leak`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L51) | — | — |
| [`Record280.witness`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L57) | — | — |
| [`Record280.detector`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L66) | — | — |
| [`Record280.schur`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L77) | — | — |
| [`Record280.normal_test`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L82) | — | — |
| [`Record280.active`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L94) | — | — |
| [`Record280.free_cutoff`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L100) | — | — |
| [`Record280.conditional_floor`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L104) | — | — |
| [`Record280.weight_fit`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L109) | — | — |
| [`Record280.weighted_loss`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L114) | — | — |
| [`Record280.flat_floor`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L122) | — | — |
| [`Record280.cutoff_witness`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L129) | — | — |
| [`Record280.confidence`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L136) | — | — |
| [`Record280.weighted_product`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L154) | — | — |
| [`Record280.minor_triangle`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L160) | — | — |
| [`Record280.schmidt_cost`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L167) | — | — |
| [`Record280.pure_bound`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L175) | — | — |
| [`Record280.pairing_step`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L188) | — | — |
| [`Record280.cost_sum`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L195) | — | — |
| [`Record280.pairing_limit`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L200) | — | — |
| [`Record280.paired_cutoff`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L207) | — | — |
| [`Record280.budget_split`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L212) | — | — |
| [`Record280.residual`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L217) | — | — |
| [`Record280.paired_confidence`](../papers/relay-2026-12-28/Inside-R280/Record.lean#L221) | — | — |

## Inside-R281.Record

[Open `papers/relay-2026-12-28/Inside-R281/Record.lean`](../papers/relay-2026-12-28/Inside-R281/Record.lean) · 450 lines · [Study](../papers/relay-2026-12-28/Inside-R281/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R281/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record281.filter`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L20) | — | — |
| [`Record281.filter_exact`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L28) | — | — |
| [`Record281.cauchy_pair`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L38) | — | — |
| [`Record281.tail`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L41) | — | — |
| [`Record281.exact_tail`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L46) | — | — |
| [`Record281.dark_obstruction`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L49) | — | — |
| [`Record281.raw_budget`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L53) | — | — |
| [`Record281.confidence`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L57) | — | — |
| [`Record281.curvature`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L67) | — | — |
| [`Record281.quadratic_room`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L71) | — | — |
| [`Record281.integer_drop`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L77) | — | — |
| [`Record281.plateau`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L82) | — | — |
| [`Record281.kernel_budget`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L93) | — | — |
| [`Record281.low_null`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L99) | — | — |
| [`Record281.four`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L107) | — | — |
| [`Record281.six`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L111) | — | — |
| [`Record281.seven`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L116) | — | — |
| [`Record281.quaternion`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L122) | — | — |
| [`Record281.row_orthogonal`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L129) | — | — |
| [`Record281.factor`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L133) | — | — |
| [`Record281.signed_order`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L142) | — | — |
| [`Record281.gate`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L145) | — | — |
| [`Record281.grouped`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L148) | — | — |
| [`Record281.split`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L151) | — | — |
| [`Record281.phase_same_counts`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L156) | — | — |
| [`Record281.exact_gate`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L160) | — | — |
| [`Record281.thermal_ratio`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L166) | — | — |
| [`Record281.calibration_real`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L170) | — | — |
| [`Record281.calibration_imag`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L173) | — | — |
| [`Record281.strength_fraction`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L176) | — | — |
| [`Record281.step_loss`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L179) | — | — |
| [`Record281.bell_test`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L184) | — | — |
| [`Record281.fractional_budget`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L187) | — | — |
| [`Record281.gate_from_dark`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L193) | — | — |
| [`Record281.two_beat_loss`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L199) | — | — |
| [`Record281.empty_twice`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L204) | — | — |
| [`Record281.empty_zero`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L211) | — | — |
| [`Record281.both_swap`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L218) | — | — |
| [`Record281.split_balance`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L232) | — | — |
| [`Record281.concurrence_limit`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L235) | — | — |
| [`Record281.sharp_bell`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L239) | — | — |
| [`Record281.transfer_floor`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L245) | — | — |
| [`Record281.pulse_obstruction`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L251) | — | — |
| [`Record281.feed_product`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L255) | — | — |
| [`Record281.pointwise`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L260) | — | — |
| [`Record281.det_chart`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L264) | — | — |
| [`Record281.chart_rank`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L267) | — | — |
| [`Record281.anisotropic`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L272) | — | — |
| [`Record281.overlap_cap`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L275) | — | — |
| [`Record281.leakage_relax`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L278) | — | — |
| [`Record281.no_binary_product`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L288) | The obstruction holds for arbitrary complex coefficients, even at tiny scale. | — |
| [`Record281.branch_impossible`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L314) | — | — |
| [`Record281.source_columns`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L322) | — | — |
| [`Record281.vanish`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L341) | — | — |
| [`Record281.four_settings`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L353) | In a finite refined ensemble the forbidden probabilities at four preparations cannot all vanish if the first input ever gives 00. | — |
| [`Record281.local_leakage`](../papers/relay-2026-12-28/Inside-R281/Record.lean#L389) | — | — |

## Inside-R282.Record

[Open `papers/relay-2026-12-28/Inside-R282/Record.lean`](../papers/relay-2026-12-28/Inside-R282/Record.lean) · 387 lines · [Study](../papers/relay-2026-12-28/Inside-R282/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R282/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record282.pair_support`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L24) | — | — |
| [`Record282.edge_xz`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L53) | — | — |
| [`Record282.edge_y`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L56) | — | — |
| [`Record282.packing_identity`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L68) | — | — |
| [`Record282.cross_bound`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L71) | — | — |
| [`Record282.packing_necessary`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L77) | — | — |
| [`Record282.packing_sufficient`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L93) | — | — |
| [`Record282.packed_iff`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L149) | — | — |
| [`Record282.uniform`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L153) | — | — |
| [`Record282.threshold_ident`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L158) | — | — |
| [`Record282.route_charge`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L161) | — | — |
| [`Record282.pair_sum_bound`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L164) | — | — |
| [`Record282.one_sided`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L171) | — | — |
| [`Record282.evolution`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L174) | — | — |
| [`Record282.readout`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L177) | — | — |
| [`Record282.resource`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L181) | — | — |
| [`Record282.error_budget`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L191) | — | — |
| [`Record282.young_weight`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L197) | — | — |
| [`Record282.cap_comparison`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L200) | — | — |
| [`Record282.dual_budget`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L206) | — | — |
| [`Record282.corner_rate`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L214) | — | — |
| [`Record282.odd_fill`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L216) | — | — |
| [`Record282.first_tail`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L220) | — | — |
| [`Record282.last_tail`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L224) | — | — |
| [`Record282.scale_middle`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L229) | — | — |
| [`Record282.scale_sufficient`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L232) | — | — |
| [`Record282.bell_amplitude`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L240) | — | — |
| [`Record282.test_score`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L243) | — | — |
| [`Record282.flagged_score`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L249) | — | — |
| [`Record282.corrected_score`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L253) | — | — |
| [`Record282.boundary_score`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L259) | — | — |
| [`Record282.any_bet`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L263) | — | — |
| [`Record282.normalizer`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L268) | — | — |
| [`Record282.rail_effect`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L271) | — | — |
| [`Record282.phase_score`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L274) | — | — |
| [`Record282.sharing_bound`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L277) | — | — |
| [`Record282.guess_cost`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L281) | — | — |
| [`Record282.erase_point`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L284) | — | — |
| [`Record282.exclusion_dual`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L289) | — | — |
| [`Record282.cap_error`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L296) | — | — |
| [`Record282.spectral_cost`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L309) | — | — |
| [`Record282.bell_direct`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L317) | — | — |
| [`Record282.branch_score`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L328) | — | — |
| [`Record282.note_threshold`](../papers/relay-2026-12-28/Inside-R282/Record.lean#L337) | — | — |

## Inside-R283.Record

[Open `papers/relay-2026-12-28/Inside-R283/Record.lean`](../papers/relay-2026-12-28/Inside-R283/Record.lean) · 368 lines · [Study](../papers/relay-2026-12-28/Inside-R283/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R283/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record283.gain_eq_tv`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L24) | — | — |
| [`Record283.local_bound`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L39) | — | — |
| [`Record283.local_sharp`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L46) | — | — |
| [`Record283.test_bound`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L53) | — | — |
| [`Record283.test_sharp`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L59) | — | — |
| [`Record283.push_swap`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L73) | — | — |
| [`Record283.residence`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L79) | — | — |
| [`Record283.variation_floor`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L94) | — | — |
| [`Record283.variation_attained`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L101) | — | — |
| [`Record283.column_mass`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L109) | — | — |
| [`Record283.normalize_push`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L121) | — | — |
| [`Record283.normalize_life`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L127) | — | — |
| [`Record283.green_optimum`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L132) | — | — |
| [`Record283.tent_life`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L147) | — | — |
| [`Record283.tent_slope`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L151) | — | — |
| [`Record283.centered`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L156) | — | — |
| [`Record283.energy_change`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L158) | — | — |
| [`Record283.middle_saturation`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L161) | — | — |
| [`Record283.root_bound`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L169) | — | — |
| [`Record283.overlap_dual`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L174) | — | — |
| [`Record283.charge_split`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L198) | — | — |
| [`Record283.level_bound`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L204) | — | — |
| [`Record283.remaining`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L208) | — | — |
| [`Record283.one_contact`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L211) | — | — |
| [`Record283.clear_tag`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L215) | — | — |
| [`Record283.width_floor`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L217) | — | — |
| [`Record283.pure_width_floor`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L220) | — | — |
| [`Record283.uniform_amplitude`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L223) | — | — |
| [`Record283.negative_ratio`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L229) | — | — |
| [`Record283.adjacent_covariance`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L235) | — | — |
| [`Record283.range_test`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L251) | — | — |
| [`Record283.conserved_path`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L267) | — | — |
| [`Record283.path_multiplicity`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L275) | — | — |
| [`Record283.survival_difference`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L278) | — | — |
| [`Record283.expected_range`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L287) | — | — |
| [`Record283.lifetime_step`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L291) | — | — |
| [`Record283.survival_sum`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L302) | — | — |
| [`Record283.reciprocal_law`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L311) | — | — |
| [`Record283.bridge_step`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L318) | — | — |
| [`Record283.bounds_from_support`](../papers/relay-2026-12-28/Inside-R283/Record.lean#L320) | — | — |

## Inside-R284.Record

[Open `papers/relay-2026-12-28/Inside-R284/Record.lean`](../papers/relay-2026-12-28/Inside-R284/Record.lean) · 351 lines · [Study](../papers/relay-2026-12-28/Inside-R284/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R284/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record284.reflection_step`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L22) | — | — |
| [`Record284.reflected_fraction`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L26) | — | — |
| [`Record284.product_failure`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L33) | — | — |
| [`Record284.thin_product`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L37) | — | — |
| [`Record284.ratio_term`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L56) | — | — |
| [`Record284.half_escape`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L65) | — | — |
| [`Record284.projection_block`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L77) | — | — |
| [`Record284.rates_curve`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L86) | — | — |
| [`Record284.rates_sum`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L90) | — | — |
| [`Record284.test_deficit`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L105) | — | — |
| [`Record284.local_heat`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L108) | — | — |
| [`Record284.contraction`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L111) | — | — |
| [`Record284.eigen_bound`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L116) | — | — |
| [`Record284.adjacent_rate`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L119) | — | — |
| [`Record284.full_defect`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L125) | — | — |
| [`Record284.local_squared`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L130) | — | — |
| [`Record284.center_sum`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L133) | — | — |
| [`Record284.incident_bound`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L139) | — | — |
| [`Record284.matching_second`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L150) | — | — |
| [`Record284.parallel_bound`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L159) | — | — |
| [`Record284.parallel_third`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L170) | — | — |
| [`Record284.guaranteed_batch`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L176) | — | — |
| [`Record284.repeated_blocks`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L180) | — | — |
| [`Record284.seventeen`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L189) | — | — |
| [`Record284.charge_drift`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L193) | — | — |
| [`Record284.bare_lower`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L204) | — | — |
| [`Record284.balanced_update`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L215) | — | — |
| [`Record284.memory_gram`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L227) | — | — |
| [`Record284.calibrated_deficit`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L235) | — | — |
| [`Record284.uniform_projection`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L244) | — | — |
| [`Record284.uniform_attainment`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L254) | — | — |
| [`Record284.path_square`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L257) | — | — |
| [`Record284.dimension_bound`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L264) | — | — |
| [`Record284.passive_cost`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L267) | — | — |
| [`Record284.first_sector`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L274) | — | — |
| [`Record284.passive_excess`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L277) | — | — |
| [`Record284.endpoint_penalty`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L284) | — | — |
| [`Record284.error_budget`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L289) | — | — |
| [`Record284.repeated_no_reset`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L292) | — | — |
| [`Record284.variance_floor`](../papers/relay-2026-12-28/Inside-R284/Record.lean#L303) | — | — |

## Inside-R285.Record

[Open `papers/relay-2026-12-28/Inside-R285/Record.lean`](../papers/relay-2026-12-28/Inside-R285/Record.lean) · 299 lines · [Study](../papers/relay-2026-12-28/Inside-R285/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R285/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record285.hidden_cut`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L20) | — | — |
| [`Record285.retained_row`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L24) | — | — |
| [`Record285.same_level`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L35) | — | — |
| [`Record285.minor_sum`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L40) | — | — |
| [`Record285.order_pass`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L45) | — | — |
| [`Record285.weight_compare`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L56) | — | — |
| [`Record285.cdf_order`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L64) | — | — |
| [`Record285.quantile`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L66) | — | — |
| [`Record285.broad_exit`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L74) | — | — |
| [`Record285.translated_cover`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L77) | — | — |
| [`Record285.cover_choice`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L80) | — | — |
| [`Record285.weighted_prefix`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L89) | — | — |
| [`Record285.two_sector`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L99) | — | — |
| [`Record285.clear_flow`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L108) | — | — |
| [`Record285.transfer`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L115) | — | — |
| [`Record285.clear_one`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L123) | — | — |
| [`Record285.clear_zero`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L131) | — | — |
| [`Record285.terminal_charge`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L139) | — | — |
| [`Record285.terminal_capacity`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L142) | — | — |
| [`Record285.clear_sum`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L149) | — | — |
| [`Record285.ratio_product`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L158) | — | — |
| [`Record285.budget_clear`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L168) | — | — |
| [`Record285.dark_ideal`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L175) | — | — |
| [`Record285.norm_two`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L177) | — | — |
| [`Record285.comparison`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L180) | — | — |
| [`Record285.comparison_complex`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L188) | — | — |
| [`Record285.loss_elsewhere`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L195) | — | — |
| [`Record285.certified_miss`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L198) | — | — |
| [`Record285.example608`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L215) | — | — |
| [`Record285.no_register_price`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L221) | — | — |
| [`Record285.no_register_attain`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L234) | — | — |
| [`Record285.range_count`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L242) | — | — |
| [`Record285.noisy_price`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L246) | — | — |
| [`Record285.interior_excludes`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L251) | — | — |
| [`Record285.zero_slack`](../papers/relay-2026-12-28/Inside-R285/Record.lean#L259) | — | — |

## Inside-R286.Record

[Open `papers/relay-2026-12-28/Inside-R286/Record.lean`](../papers/relay-2026-12-28/Inside-R286/Record.lean) · 304 lines · [Study](../papers/relay-2026-12-28/Inside-R286/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R286/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record286.same_hold`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L20) | — | — |
| [`Record286.link_gauge`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L24) | — | — |
| [`Record286.transfer`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L31) | — | — |
| [`Record286.positive_transfer`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L37) | — | — |
| [`Record286.common_weight`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L40) | — | — |
| [`Record286.profile_step`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L53) | — | — |
| [`Record286.balanced_reverse`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L59) | — | — |
| [`Record286.reflector_displacement`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L68) | — | — |
| [`Record286.reflector_sends`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L75) | — | — |
| [`Record286.similarity_step`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L79) | — | — |
| [`Record286.similarity_powers`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L91) | — | — |
| [`Record286.diagonal_vector`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L108) | — | — |
| [`Record286.total_slice`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L121) | — | — |
| [`Record286.width_slice`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L125) | — | — |
| [`Record286.threshold6`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L130) | — | — |
| [`Record286.threshold7`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L137) | — | — |
| [`Record286.guard_keeps`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L146) | — | — |
| [`Record286.guard_confines`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L149) | — | — |
| [`Record286.one_stock`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L153) | — | — |
| [`Record286.double_stock`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L156) | — | — |
| [`Record286.sum_guard`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L159) | — | — |
| [`Record286.guard_equivalence`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L169) | — | — |
| [`Record286.drop_unseen`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L175) | — | — |
| [`Record286.packed_injective`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L185) | — | — |
| [`Record286.packed_shrinks`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L189) | — | — |
| [`Record286.last_code`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L192) | — | — |
| [`Record286.one_turn_gain`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L195) | — | — |
| [`Record286.signed_step`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L203) | — | — |
| [`Record286.potential_step`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L206) | — | — |
| [`Record286.service_sector`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L209) | — | — |
| [`Record286.bit_rev`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L212) | — | — |
| [`Record286.dephased_record`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L214) | — | — |
| [`Record286.one_return`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L227) | — | — |
| [`Record286.reverse_unique`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L237) | — | — |
| [`Record286.error_projection`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L241) | — | — |
| [`Record286.unique_positive`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L246) | — | — |
| [`Record286.conditional_limit`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L252) | — | — |
| [`Record286.tail_calibration`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L256) | — | — |
| [`Record286.trial_tail`](../papers/relay-2026-12-28/Inside-R286/Record.lean#L259) | — | — |

## Inside-R287.Record

[Open `papers/relay-2026-12-28/Inside-R287/Record.lean`](../papers/relay-2026-12-28/Inside-R287/Record.lean) · 303 lines · [Study](../papers/relay-2026-12-28/Inside-R287/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R287/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record287.longer_climb`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L20) | — | — |
| [`Record287.reflected_climb`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L27) | — | — |
| [`Record287.commute_through`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L33) | — | — |
| [`Record287.same_eigenvalue`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L42) | — | — |
| [`Record287.ladder_unique`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L55) | — | — |
| [`Record287.no_zero_hold`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L70) | — | — |
| [`Record287.width_selector`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L84) | — | — |
| [`Record287.rank_step`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L90) | — | — |
| [`Record287.rank_record`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L94) | — | — |
| [`Record287.record_from_turn`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L102) | — | — |
| [`Record287.illegal_sweep`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L104) | — | — |
| [`Record287.range_intersection`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L106) | — | — |
| [`Record287.kernel_minor`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L111) | — | — |
| [`Record287.pair_minor`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L114) | — | — |
| [`Record287.ordered_convolution`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L119) | — | — |
| [`Record287.distortion`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L130) | — | — |
| [`Record287.change_of_measure`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L145) | — | — |
| [`Record287.normalized_spread`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L151) | — | — |
| [`Record287.gram_insert`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L158) | — | — |
| [`Record287.independent_guard`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L168) | — | — |
| [`Record287.test_horizon`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L171) | — | — |
| [`Record287.sample_order`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L176) | — | — |
| [`Record287.target_order`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L179) | — | — |
| [`Record287.sum_squares`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L183) | — | — |
| [`Record287.coarse_gap`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L186) | — | — |
| [`Record287.pair_gap`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L188) | — | — |
| [`Record287.repeated_gap`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L194) | — | — |
| [`Record287.overlap_bound`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L199) | — | — |
| [`Record287.pair_losses`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L202) | — | — |
| [`Record287.local_to_window`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L204) | — | — |
| [`Record287.telescoping_expectations`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L209) | — | — |
| [`Record287.enlarge`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L217) | — | — |
| [`Record287.rate_cap`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L221) | — | — |
| [`Record287.least_mass`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L223) | — | — |
| [`Record287.normalization_error`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L229) | — | — |
| [`Record287.geometric_budget`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L236) | — | — |
| [`Record287.compression_budget`](../papers/relay-2026-12-28/Inside-R287/Record.lean#L250) | — | — |

## Inside-R288.Record

[Open `papers/relay-2026-12-28/Inside-R288/Record.lean`](../papers/relay-2026-12-28/Inside-R288/Record.lean) · 290 lines · [Study](../papers/relay-2026-12-28/Inside-R288/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R288/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record288.query_window`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L25) | — | — |
| [`Record288.no_early_crossing`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L28) | — | — |
| [`Record288.cos_sixth_bound`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L33) | — | — |
| [`Record288.height_factor`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L38) | — | — |
| [`Record288.strength`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L58) | — | — |
| [`Record288.echo_threshold`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L65) | — | — |
| [`Record288.all_large_widths`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L80) | — | — |
| [`Record288.chord_factor`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L89) | — | — |
| [`Record288.equal_mixing_best`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L97) | — | — |
| [`Record288.remaining_overlap`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L102) | — | — |
| [`Record288.positive_fresh`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L111) | — | — |
| [`Record288.split_margin`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L116) | — | — |
| [`Record288.narrow_tail`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L120) | — | — |
| [`Record288.mismatch_identity`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L128) | — | — |
| [`Record288.pass_phase`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L133) | — | — |
| [`Record288.wrong_ports`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L137) | — | — |
| [`Record288.wrong_orthogonal`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L144) | — | — |
| [`Record288.echo_branch`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L149) | — | — |
| [`Record288.split_cancel`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L155) | — | — |
| [`Record288.accumulate`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L163) | — | — |
| [`Record288.smoothing_sign`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L171) | — | — |
| [`Record288.unit_disc`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L175) | — | — |
| [`Record288.decision_component`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L179) | — | — |
| [`Record288.mismatch_crossing`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L186) | — | — |
| [`Record288.midpoint_limit`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L189) | — | — |
| [`Record288.nonzero_noise`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L194) | — | — |
| [`Record288.early_denominator`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L197) | — | — |
| [`Record288.late_phase`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L200) | — | — |
| [`Record288.prefix_bound`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L207) | — | — |
| [`Record288.response_bound`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L211) | — | — |
| [`Record288.phase_sum`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L221) | — | — |
| [`Record288.two_error_bound`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L227) | — | — |
| [`Record288.net_angle`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L233) | — | — |
| [`Record288.cut_gain`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L240) | — | — |
| [`Record288.margin_at_four`](../papers/relay-2026-12-28/Inside-R288/Record.lean#L244) | — | — |

## Inside-R289.Record

[Open `papers/relay-2026-12-28/Inside-R289/Record.lean`](../papers/relay-2026-12-28/Inside-R289/Record.lean) · 394 lines · [Study](../papers/relay-2026-12-28/Inside-R289/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R289/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record289.question_parts`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L30) | — | — |
| [`Record289.unit_cut`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L36) | — | — |
| [`Record289.alternate`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L67) | — | — |
| [`Record289.weight_positive`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L79) | — | — |
| [`Record289.ray_overlap`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L84) | — | — |
| [`Record289.observed_gap`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L107) | — | — |
| [`Record289.return_angle`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L115) | — | — |
| [`Record289.uniform_criterion`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L142) | Two measured moments certify one overlap for every continuation. | — |
| [`Record289.uniform_powers`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L180) | — | — |
| [`Record289.herald_minus`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L196) | — | — |
| [`Record289.born_once`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L200) | — | — |
| [`Record289.odd_yield`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L205) | — | — |
| [`Record289.even_yield`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L210) | — | — |
| [`Record289.change_test`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L215) | — | — |
| [`Record289.flag_identity`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L222) | — | — |
| [`Record289.paired_weight`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L231) | — | — |
| [`Record289.rises`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L235) | — | — |
| [`Record289.parity_phase`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L239) | — | — |
| [`Record289.pair_formula`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L246) | — | — |
| [`Record289.pair_compact`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L251) | — | — |
| [`Record289.angular_average`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L279) | — | — |
| [`Record289.error_budget`](../papers/relay-2026-12-28/Inside-R289/Record.lean#L345) | — | — |

## Inside-R290.Record

[Open `papers/relay-2026-12-28/Inside-R290/Record.lean`](../papers/relay-2026-12-28/Inside-R290/Record.lean) · 259 lines · [Study](../papers/relay-2026-12-28/Inside-R290/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R290/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record290.integer_eigen`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L21) | — | — |
| [`Record290.recurrence`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L33) | — | — |
| [`Record290.pair_entry`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L60) | — | — |
| [`Record290.two_layers`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L64) | — | — |
| [`Record290.reader_vector`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L71) | — | — |
| [`Record290.overlap_coordinate`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L77) | — | — |
| [`Record290.layer_sign`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L80) | — | — |
| [`Record290.square_integral`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L83) | — | — |
| [`Record290.necessary`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L88) | — | — |
| [`Record290.no_finite_rows`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L103) | — | — |
| [`Record290.rational_test`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L112) | — | — |
| [`Record290.rational_return`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L117) | — | — |
| [`Record290.signed_paths`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L124) | — | — |
| [`Record290.uniform_weight_one`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L131) | — | — |
| [`Record290.route_zero`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L135) | — | — |
| [`Record290.eight_identity`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L154) | — | — |
| [`Record290.eight_zero`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L160) | — | — |
| [`Record290.primitive_factor`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L163) | — | — |
| [`Record290.path_factor`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L177) | — | — |
| [`Record290.paths_exact`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L184) | — | — |
| [`Record290.finite_budget`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L197) | — | — |
| [`Record290.leakage`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L200) | — | — |
| [`Record290.gap_count`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L215) | — | — |
| [`Record290.placement`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L220) | — | — |
| [`Record290.fourth_order`](../papers/relay-2026-12-28/Inside-R290/Record.lean#L227) | — | — |

## Inside-R291.Record

[Open `papers/relay-2026-12-28/Inside-R291/Record.lean`](../papers/relay-2026-12-28/Inside-R291/Record.lean) · 371 lines · [Study](../papers/relay-2026-12-28/Inside-R291/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R291/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record291.switch_polynomial`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L21) | — | — |
| [`Record291.half_saving`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L28) | — | — |
| [`Record291.switched_bound`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L36) | — | — |
| [`Record291.two_runs`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L54) | — | — |
| [`Record291.middle`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L63) | — | — |
| [`Record291.first_bayes`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L69) | — | — |
| [`Record291.first_minimax`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L75) | — | — |
| [`Record291.balanced`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L81) | — | — |
| [`Record291.complete_or_guess`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L86) | — | — |
| [`Record291.barrier_first`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L95) | — | — |
| [`Record291.shift_barrier`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L102) | — | — |
| [`Record291.barrier_nonneg`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L107) | — | — |
| [`Record291.barrier_grid`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L121) | — | — |
| [`Record291.occupied_grid`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L150) | — | — |
| [`Record291.clock_width`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L161) | — | — |
| [`Record291.controlled_leakage`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L185) | — | — |
| [`Record291.moment_dual`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L191) | — | — |
| [`Record291.probability_gap`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L201) | — | — |
| [`Record291.clock_cost`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L206) | — | — |
| [`Record291.phase_cost`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L213) | — | — |
| [`Record291.least_motion`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L216) | — | — |
| [`Record291.sparse_cost`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L220) | — | — |
| [`Record291.endpoint_loss`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L230) | — | — |
| [`Record291.interpolating_weights`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L233) | — | — |
| [`Record291.dimension_from_factors`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L249) | — | — |
| [`Record291.twelve_readings`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L262) | — | — |
| [`Record291.prime_readings`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L277) | — | — |
| [`Record291.no_small_room`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L286) | — | — |
| [`Record291.error_certificate`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L289) | — | — |
| [`Record291.amplitude_saving`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L294) | — | — |
| [`Record291.cut_average`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L300) | — | — |
| [`Record291.cut_floor`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L306) | — | — |
| [`Record291.cut_root`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L314) | — | — |
| [`Record291.interval_trace`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L318) | — | — |
| [`Record291.twelve_five`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L324) | — | — |
| [`Record291.twelve_six`](../papers/relay-2026-12-28/Inside-R291/Record.lean#L329) | — | — |

## Inside-R292.Record

[Open `papers/relay-2026-12-28/Inside-R292/Record.lean`](../papers/relay-2026-12-28/Inside-R292/Record.lean) · 310 lines · [Study](../papers/relay-2026-12-28/Inside-R292/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R292/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record292.signed_operator`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L19) | — | — |
| [`Record292.pool_operator`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L23) | — | — |
| [`Record292.balanced_schedule`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L29) | — | — |
| [`Record292.singleton_schedule`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L35) | — | — |
| [`Record292.signed_coin`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L43) | — | — |
| [`Record292.transfer_mean`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L46) | — | — |
| [`Record292.compose_coin`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L49) | — | — |
| [`Record292.reflection_bound`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L53) | — | — |
| [`Record292.coin_bound`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L59) | — | — |
| [`Record292.simulate_flip`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L65) | — | — |
| [`Record292.simulate_coin`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L70) | — | — |
| [`Record292.blind_coin`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L75) | — | — |
| [`Record292.distinguish`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L77) | — | — |
| [`Record292.normalized_spread`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L82) | — | — |
| [`Record292.mix_sign`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L87) | — | — |
| [`Record292.invert_two`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L90) | — | — |
| [`Record292.weak_interval`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L95) | — | — |
| [`Record292.weak_converse`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L101) | — | — |
| [`Record292.hidden_extremes`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L112) | — | — |
| [`Record292.diameter_attained`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L121) | — | — |
| [`Record292.seven_cuts`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L130) | — | — |
| [`Record292.projective_zero`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L132) | — | — |
| [`Record292.one_draw_risk`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L137) | — | — |
| [`Record292.small_signal`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L140) | — | — |
| [`Record292.equal_risk`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L146) | — | — |
| [`Record292.rectangle`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L152) | — | — |
| [`Record292.patch_potential`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L155) | — | — |
| [`Record292.rectangle_test`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L158) | — | — |
| [`Record292.signed_path`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L163) | — | — |
| [`Record292.signed_ceiling`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L172) | — | — |
| [`Record292.linear_cost`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L178) | — | — |
| [`Record292.classical_joint`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L182) | — | — |
| [`Record292.sharp_uniform`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L185) | — | — |
| [`Record292.averaged_bound`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L191) | — | — |
| [`Record292.score_gauge`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L197) | — | — |
| [`Record292.adaptive_bound`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L207) | — | — |
| [`Record292.bias_product`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L219) | — | — |
| [`Record292.endpoint_calibration`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L225) | — | — |
| [`Record292.single_trial_lower`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L231) | — | — |
| [`Record292.signed_stability`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L235) | — | — |
| [`Record292.match_bound`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L241) | — | — |
| [`Record292.gap_bound`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L244) | — | — |
| [`Record292.rotate_saturates`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L247) | — | — |
| [`Record292.three_scores`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L250) | — | — |
| [`Record292.effective_mean`](../papers/relay-2026-12-28/Inside-R292/Record.lean#L253) | — | — |

## Inside-R293.Record

[Open `papers/relay-2026-12-28/Inside-R293/Record.lean`](../papers/relay-2026-12-28/Inside-R293/Record.lean) · 287 lines · [Study](../papers/relay-2026-12-28/Inside-R293/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R293/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record293.split_operator`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L19) | — | — |
| [`Record293.average_operator`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L22) | — | — |
| [`Record293.signed_support`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L28) | — | — |
| [`Record293.complementary_difference`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L37) | — | — |
| [`Record293.orthogonal_probe`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L40) | — | — |
| [`Record293.hidden_gap`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L43) | — | — |
| [`Record293.complementary_effects`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L48) | — | — |
| [`Record293.spectral_overlap`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L51) | — | — |
| [`Record293.guaranteed_ray`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L55) | — | — |
| [`Record293.prefix_weight`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L58) | — | — |
| [`Record293.time_budget`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L61) | — | — |
| [`Record293.threshold`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L70) | — | — |
| [`Record293.deflation_bound`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L72) | — | — |
| [`Record293.small_projection`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L79) | — | — |
| [`Record293.subspace_budget`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L85) | — | — |
| [`Record293.core_cancellation`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L88) | — | — |
| [`Record293.core_gap`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L93) | — | — |
| [`Record293.core_contrast`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L95) | — | — |
| [`Record293.core_divergence`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L101) | — | — |
| [`Record293.scale_hard`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L111) | — | — |
| [`Record293.label_pair`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L121) | — | — |
| [`Record293.six_axes_impossible`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L127) | — | — |
| [`Record293.paired_dimension`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L130) | — | — |
| [`Record293.no_short_tape`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L133) | — | — |
| [`Record293.schedule_step`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L140) | — | — |
| [`Record293.schedule_count`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L143) | — | — |
| [`Record293.two_costs`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L149) | — | — |
| [`Record293.leakage_square`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L156) | — | — |
| [`Record293.three_residues`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L163) | — | — |
| [`Record293.sector_minima`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L166) | — | — |
| [`Record293.width_tick`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L170) | — | — |
| [`Record293.perfect_width`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L173) | — | — |
| [`Record293.lamp_reset`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L176) | — | — |
| [`Record293.marker_law`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L179) | — | — |
| [`Record293.copy_bound`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L183) | — | — |
| [`Record293.perfect_copy`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L186) | — | — |
| [`Record293.real_part_only`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L189) | — | — |
| [`Record293.perfect_reset`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L192) | — | — |
| [`Record293.error_cost`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L198) | — | — |
| [`Record293.upper_contact`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L209) | — | — |
| [`Record293.gap_contact`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L212) | — | — |
| [`Record293.complementary_rotation`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L214) | — | — |
| [`Record293.residual`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L216) | — | — |
| [`Record293.norm_witness`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L219) | — | — |
| [`Record293.support_plane`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L222) | — | — |
| [`Record293.sharp_support`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L228) | — | — |
| [`Record293.noise_inverse`](../papers/relay-2026-12-28/Inside-R293/Record.lean#L231) | — | — |

## Inside-R294.Record

[Open `papers/relay-2026-12-28/Inside-R294/Record.lean`](../papers/relay-2026-12-28/Inside-R294/Record.lean) · 145 lines · [Study](../papers/relay-2026-12-28/Inside-R294/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R294/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record294.two_lifts`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L20) | — | — |
| [`Record294.halves`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L30) | — | — |
| [`Record294.sign_squares`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L41) | — | — |
| [`Record294.no_fourth_lift`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L51) | — | — |
| [`Record294.four_splits`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L54) | — | — |
| [`Record294.deficit`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L56) | — | — |
| [`Record294.unpaired`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L59) | — | — |
| [`Record294.one_axis`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L61) | — | — |
| [`Record294.two_norms`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L64) | — | — |
| [`Record294.unpaired_norms`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L67) | — | — |
| [`Record294.weight_floor`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L70) | — | — |
| [`Record294.phase_safe`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L79) | — | — |
| [`Record294.phase_one`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L86) | — | — |
| [`Record294.mixed_defect`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L92) | — | — |
| [`Record294.trace_defect`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L95) | — | — |
| [`Record294.scalar_loss`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L101) | — | — |
| [`Record294.patch_loss`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L106) | — | — |
| [`Record294.pooled_quadratic`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L110) | — | — |
| [`Record294.test_floor`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L114) | — | — |
| [`Record294.square_cut`](../papers/relay-2026-12-28/Inside-R294/Record.lean#L118) | — | — |

## Inside-R295.Record

[Open `papers/relay-2026-12-28/Inside-R295/Record.lean`](../papers/relay-2026-12-28/Inside-R295/Record.lean) · 167 lines · [Study](../papers/relay-2026-12-28/Inside-R295/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R295/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record295.factor`](../papers/relay-2026-12-28/Inside-R295/Record.lean#L31) | — | — |
| [`Record295.majorant`](../papers/relay-2026-12-28/Inside-R295/Record.lean#L39) | — | — |
| [`Record295.signs`](../papers/relay-2026-12-28/Inside-R295/Record.lean#L46) | — | — |
| [`Record295.three_contacts`](../papers/relay-2026-12-28/Inside-R295/Record.lean#L59) | — | — |
| [`Record295.finite_moments`](../papers/relay-2026-12-28/Inside-R295/Record.lean#L67) | — | — |
| [`Record295.four_tests`](../papers/relay-2026-12-28/Inside-R295/Record.lean#L93) | — | — |
| [`Record295.weighted_square`](../papers/relay-2026-12-28/Inside-R295/Record.lean#L96) | — | — |
| [`Record295.finite_weighted_floor`](../papers/relay-2026-12-28/Inside-R295/Record.lean#L100) | — | — |
| [`Record295.minimax_poly`](../papers/relay-2026-12-28/Inside-R295/Record.lean#L117) | — | — |
| [`Record295.root_unique`](../papers/relay-2026-12-28/Inside-R295/Record.lean#L121) | — | — |
| [`Record295.node_moments`](../papers/relay-2026-12-28/Inside-R295/Record.lean#L129) | — | — |
| [`Record295.force_support`](../papers/relay-2026-12-28/Inside-R295/Record.lean#L137) | — | — |
| [`Record295.tail_cost`](../papers/relay-2026-12-28/Inside-R295/Record.lean#L146) | — | — |

## Inside-R296.Record

[Open `papers/relay-2026-12-28/Inside-R296/Record.lean`](../papers/relay-2026-12-28/Inside-R296/Record.lean) · 450 lines · [Study](../papers/relay-2026-12-28/Inside-R296/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R296/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record296.exponents`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L26) | — | — |
| [`Record296.cut_nonempty`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L39) | — | — |
| [`Record296.repeat_le`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L43) | — | — |
| [`Record296.repeat_lt`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L48) | — | — |
| [`Record296.upper`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L56) | — | — |
| [`Record296.bounded`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L70) | — | — |
| [`Record296.lower_time`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L75) | — | — |
| [`Record296.upper_time`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L80) | — | — |
| [`Record296.time_mono`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L85) | — | — |
| [`Record296.move_across`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L91) | — | — |
| [`Record296.sort_power`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L101) | — | — |
| [`Record296.sorted_bounds`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L120) | — | — |
| [`Record296.sum_error`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L128) | — | — |
| [`Record296.time_mul`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L156) | — | — |
| [`Record296.time_unit`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L166) | — | — |
| [`Record296.time_one`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L176) | — | — |
| [`Record296.time_pow`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L182) | — | — |
| [`Record296.time_inv`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L188) | — | — |
| [`Record296.scale_strict`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L194) | — | — |
| [`Record296.unique_time`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L199) | — | — |
| [`Record296.trace_square`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L248) | — | — |
| [`Record296.expand_loss`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L271) | — | — |
| [`Record296.dist_loss`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L274) | — | — |
| [`Record296.positive_loss`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L279) | — | — |
| [`Record296.invisible`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L284) | — | — |
| [`Record296.doubling`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L292) | — | — |
| [`Record296.unitaries`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L320) | — | — |
| [`Record296.reverse_loss`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L325) | — | — |
| [`Record296.amplify`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L334) | — | — |
| [`Record296.continuous_loss`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L354) | — | — |
| [`Record296.same_action`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L380) | — | — |
| [`Record296.ordered_law`](../papers/relay-2026-12-28/Inside-R296/Record.lean#L394) | — | — |

## Inside-R297.Record

[Open `papers/relay-2026-12-28/Inside-R297/Record.lean`](../papers/relay-2026-12-28/Inside-R297/Record.lean) · 371 lines · [Study](../papers/relay-2026-12-28/Inside-R297/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R297/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record297.reset_step`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L23) | — | — |
| [`Record297.ratio_odds`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L31) | — | — |
| [`Record297.norm_range`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L41) | — | — |
| [`Record297.norm_top`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L49) | — | — |
| [`Record297.gain_pos`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L59) | — | — |
| [`Record297.gain_double`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L63) | — | — |
| [`Record297.gain_diff`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L69) | — | — |
| [`Record297.gain_mono`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L76) | — | — |
| [`Record297.gain_lt`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L83) | — | — |
| [`Record297.gain_gap`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L91) | — | — |
| [`Record297.gain_product`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L99) | — | — |
| [`Record297.force_one`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L107) | — | — |
| [`Record297.two_scale`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L119) | — | — |
| [`Record297.strip_ratio`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L137) | — | — |
| [`Record297.pass_iff`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L144) | — | — |
| [`Record297.squared_gap`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L160) | — | — |
| [`Record297.finite_gap`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L169) | — | — |
| [`Record297.contact_law`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L187) | — | — |
| [`Record297.false_pass`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L196) | — | — |
| [`Record297.pooled_iff`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L205) | — | — |
| [`Record297.tree_fixed`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L215) | — | — |
| [`Record297.finite_tree`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L221) | — | — |
| [`Record297.tree_matches`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L230) | — | — |
| [`Record297.annihilate`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L236) | — | — |
| [`Record297.finite_support_test`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L256) | — | — |
| [`Record297.gain_lipschitz`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L280) | — | — |
| [`Record297.monotone_loss`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L304) | — | — |
| [`Record297.pooled_pass`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L311) | — | — |
| [`Record297.covariance_identity`](../papers/relay-2026-12-28/Inside-R297/Record.lean#L336) | — | — |

## Inside-R298.Record

[Open `papers/relay-2026-12-28/Inside-R298/Record.lean`](../papers/relay-2026-12-28/Inside-R298/Record.lean) · 308 lines · [Study](../papers/relay-2026-12-28/Inside-R298/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R298/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record298.mixed`](../papers/relay-2026-12-28/Inside-R298/Record.lean#L23) | — | — |
| [`Record298.poly_sum`](../papers/relay-2026-12-28/Inside-R298/Record.lean#L43) | — | — |
| [`Record298.square_sum`](../papers/relay-2026-12-28/Inside-R298/Record.lean#L65) | — | — |
| [`Record298.force_support`](../papers/relay-2026-12-28/Inside-R298/Record.lean#L88) | — | — |
| [`Record298.extend_moments`](../papers/relay-2026-12-28/Inside-R298/Record.lean#L108) | — | — |
| [`Record298.all_moments`](../papers/relay-2026-12-28/Inside-R298/Record.lean#L139) | — | — |
| [`Record298.closed_in`](../papers/relay-2026-12-28/Inside-R298/Record.lean#L158) | — | — |
| [`Record298.common_period`](../papers/relay-2026-12-28/Inside-R298/Record.lean#L180) | — | — |
| [`Record298.circle_coords`](../papers/relay-2026-12-28/Inside-R298/Record.lean#L196) | — | — |
| [`Record298.rightmost`](../papers/relay-2026-12-28/Inside-R298/Record.lean#L202) | — | — |
| [`Record298.square_step`](../papers/relay-2026-12-28/Inside-R298/Record.lean#L211) | — | — |
| [`Record298.narrow_cycle`](../papers/relay-2026-12-28/Inside-R298/Record.lean#L218) | — | — |
| [`Record298.direct_phase`](../papers/relay-2026-12-28/Inside-R298/Record.lean#L238) | — | — |
| [`Record298.cleared`](../papers/relay-2026-12-28/Inside-R298/Record.lean#L251) | — | — |
| [`Record298.three_lengths`](../papers/relay-2026-12-28/Inside-R298/Record.lean#L259) | — | — |
| [`Record298.robust_margin`](../papers/relay-2026-12-28/Inside-R298/Record.lean#L272) | — | — |
| [`Record298.numerical_floor`](../papers/relay-2026-12-28/Inside-R298/Record.lean#L280) | — | — |

## Inside-R299.Record

[Open `papers/relay-2026-12-28/Inside-R299/Record.lean`](../papers/relay-2026-12-28/Inside-R299/Record.lean) · 323 lines · [Study](../papers/relay-2026-12-28/Inside-R299/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R299/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record299.tr_sum`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L22) | — | — |
| [`Record299.tr_nonneg`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L26) | — | — |
| [`Record299.tr_mono`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L29) | — | — |
| [`Record299.tr_diag`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L35) | — | — |
| [`Record299.tr_scale`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L38) | — | — |
| [`Record299.tr_one`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L41) | — | — |
| [`Record299.bound_by_rank`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L44) | — | — |
| [`Record299.amp_cap`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L92) | — | — |
| [`Record299.probe`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L102) | — | — |
| [`Record299.uniform_domination`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L116) | — | — |
| [`Record299.word_cap`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L130) | — | — |
| [`Record299.record_converse`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L149) | — | — |
| [`Record299.seed_split`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L174) | — | — |
| [`Record299.seed_range`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L179) | — | — |
| [`Record299.seed_mass`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L195) | — | — |
| [`Record299.seed_error`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L206) | — | — |
| [`Record299.event_cap`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L217) | — | — |
| [`Record299.perfect_record`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L239) | — | — |
| [`Record299.spread`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L252) | — | — |
| [`Record299.guessing_purity`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L265) | — | — |
| [`Record299.three_call_purity`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L278) | — | — |
| [`Record299.telescoping`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L282) | — | — |
| [`Record299.information_capacity`](../papers/relay-2026-12-28/Inside-R299/Record.lean#L288) | — | — |

## Inside-R300.Record

[Open `papers/relay-2026-12-28/Inside-R300/Record.lean`](../papers/relay-2026-12-28/Inside-R300/Record.lean) · 239 lines · [Study](../papers/relay-2026-12-28/Inside-R300/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R300/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record300.energy`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L27) | — | — |
| [`Record300.pairing`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L45) | — | — |
| [`Record300.deficit`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L55) | — | — |
| [`Record300.late_bound`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L66) | — | — |
| [`Record300.four_flips`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L88) | — | — |
| [`Record300.reflection`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L98) | — | — |
| [`Record300.mirror`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L112) | — | — |
| [`Record300.axial_square`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L118) | — | — |
| [`Record300.square_of_sum`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L124) | — | — |
| [`Record300.mirror_square`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L130) | — | — |
| [`Record300.shell`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L136) | — | — |
| [`Record300.plane_rival`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L150) | — | — |
| [`Record300.anchor`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L156) | — | — |
| [`Record300.rigidity`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L174) | — | — |
| [`Record300.norm_bound`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L180) | — | — |
| [`Record300.three_questions`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L196) | — | — |
| [`Record300.one_list`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L200) | — | — |
| [`Record300.cone_interval`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L203) | — | — |
| [`Record300.error_bar`](../papers/relay-2026-12-28/Inside-R300/Record.lean#L208) | — | — |

## Inside-R301.Record

[Open `papers/relay-2026-12-28/Inside-R301/Record.lean`](../papers/relay-2026-12-28/Inside-R301/Record.lean) · 140 lines · [Study](../papers/relay-2026-12-28/Inside-R301/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R301/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record301.four_too_small`](../papers/relay-2026-12-28/Inside-R301/Record.lean#L18) | — | — |
| [`Record301.room_gap`](../papers/relay-2026-12-28/Inside-R301/Record.lean#L20) | — | — |
| [`Record301.counts`](../papers/relay-2026-12-28/Inside-R301/Record.lean#L24) | — | — |
| [`Record301.high_excess`](../papers/relay-2026-12-28/Inside-R301/Record.lean#L28) | — | — |
| [`Record301.district`](../papers/relay-2026-12-28/Inside-R301/Record.lean#L33) | — | — |
| [`Record301.square_floor`](../papers/relay-2026-12-28/Inside-R301/Record.lean#L40) | — | — |
| [`Record301.constant_shift`](../papers/relay-2026-12-28/Inside-R301/Record.lean#L43) | — | — |
| [`Record301.expand_upper`](../papers/relay-2026-12-28/Inside-R301/Record.lean#L56) | — | — |
| [`Record301.expand_lower`](../papers/relay-2026-12-28/Inside-R301/Record.lean#L62) | — | — |
| [`Record301.extra_bound`](../papers/relay-2026-12-28/Inside-R301/Record.lean#L68) | — | — |
| [`Record301.top_excludes`](../papers/relay-2026-12-28/Inside-R301/Record.lean#L81) | — | — |
| [`Record301.low_excludes`](../papers/relay-2026-12-28/Inside-R301/Record.lean#L88) | — | — |
| [`Record301.rank_high`](../papers/relay-2026-12-28/Inside-R301/Record.lean#L100) | — | — |
| [`Record301.rank_low`](../papers/relay-2026-12-28/Inside-R301/Record.lean#L102) | — | — |
| [`Record301.candidate`](../papers/relay-2026-12-28/Inside-R301/Record.lean#L105) | — | — |
| [`Record301.relative_variance`](../papers/relay-2026-12-28/Inside-R301/Record.lean#L110) | — | — |
| [`Record301.haar_reduction`](../papers/relay-2026-12-28/Inside-R301/Record.lean#L113) | — | — |

## Inside-R302.Record

[Open `papers/relay-2026-12-28/Inside-R302/Record.lean`](../papers/relay-2026-12-28/Inside-R302/Record.lean) · 317 lines · [Study](../papers/relay-2026-12-28/Inside-R302/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R302/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record302.slot_deficit`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L20) | — | — |
| [`Record302.room_cut`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L24) | — | — |
| [`Record302.slots`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L29) | — | — |
| [`Record302.probe_bound`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L34) | — | — |
| [`Record302.spectral_identity`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L46) | — | — |
| [`Record302.top_sum`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L54) | — | — |
| [`Record302.moments`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L72) | — | — |
| [`Record302.weighted_square`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L79) | — | — |
| [`Record302.measured_line`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L84) | — | — |
| [`Record302.expand_upper`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L109) | — | — |
| [`Record302.expand_lower`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L115) | — | — |
| [`Record302.extra_bound`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L121) | — | — |
| [`Record302.top_excludes`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L134) | — | — |
| [`Record302.bottom_near`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L142) | — | — |
| [`Record302.bottom_mean`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L155) | — | — |
| [`Record302.clock_flag`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L170) | — | — |
| [`Record302.powered_flag`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L174) | — | — |
| [`Record302.tail_slope`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L177) | — | — |
| [`Record302.involution`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L185) | — | — |
| [`Record302.inverse`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L191) | — | — |
| [`Record302.first`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L196) | — | — |
| [`Record302.cosine`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L208) | — | — |
| [`Record302.projection_recurrence`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L222) | — | — |
| [`Record302.trial_c`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L242) | — | — |
| [`Record302.trial_a`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L248) | — | — |
| [`Record302.trial_b`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L254) | — | — |
| [`Record302.ten_launches`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L258) | — | — |
| [`Record302.thirteen_launches`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L261) | — | — |
| [`Record302.scaled_recurrence`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L265) | — | — |
| [`Record302.certificate_radius`](../papers/relay-2026-12-28/Inside-R302/Record.lean#L282) | — | — |

## Inside-R303.Record

[Open `papers/relay-2026-12-28/Inside-R303/Record.lean`](../papers/relay-2026-12-28/Inside-R303/Record.lean) · 264 lines · [Study](../papers/relay-2026-12-28/Inside-R303/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R303/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record303.channel_guess_bound`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L25) | — | — |
| [`Record303.ray_marginal`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L35) | — | — |
| [`Record303.ray_posterior`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L39) | — | — |
| [`Record303.posterior_normalized`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L43) | — | — |
| [`Record303.small_projection_budget`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L47) | — | — |
| [`Record303.posterior_mean_bound`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L56) | — | — |
| [`Record303.posterior_mean_lower`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L68) | — | — |
| [`Record303.normalized_projection`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L78) | — | — |
| [`Record303.net_deviation`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L99) | — | — |
| [`Record303.two_words_orthogonal`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L107) | — | — |
| [`Record303.sign_preserves_norm`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L113) | — | — |
| [`Record303.parity_filter`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L117) | — | — |
| [`Record303.sign_instrument_mass`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L121) | — | — |
| [`Record303.parity_degraded_by_flip`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L124) | — | — |
| [`Record303.seven_visibility_bound`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L127) | — | — |
| [`Record303.eight_visibility`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L132) | — | — |
| [`Record303.missed_common_block`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L135) | — | — |
| [`Record303.vacuum_floor`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L150) | — | — |
| [`Record303.support_48`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L152) | — | — |
| [`Record303.eleven_qubits`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L156) | — | — |
| [`Record303.signed_merge`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L158) | — | — |
| [`Record303.orthogonal_branch_loss`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L161) | — | — |
| [`Record303.entire_binary_record`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L174) | — | — |
| [`Record303.polar_success`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L180) | — | — |
| [`Record303.propagated_error`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L183) | — | — |
| [`Record303.no_exact_read`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L191) | — | — |
| [`Record303.three_more_blocks`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L197) | — | — |
| [`Record303.fixed_lifetime_storage`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L200) | — | — |
| [`Record303.same_number_terms`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L204) | — | — |
| [`Record303.shifted_charges_distinct`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L213) | — | — |
| [`Record303.fresh_reference_loss`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L218) | — | — |
| [`Record303.finite_reference_256`](../papers/relay-2026-12-28/Inside-R303/Record.lean#L227) | — | — |

## Inside-R304.Record

[Open `papers/relay-2026-12-28/Inside-R304/Record.lean`](../papers/relay-2026-12-28/Inside-R304/Record.lean) · 254 lines · [Study](../papers/relay-2026-12-28/Inside-R304/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R304/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record304.turn_twice`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L29) | — | — |
| [`Record304.exact_transfer`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L34) | — | — |
| [`Record304.error_after_reflections`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L53) | — | — |
| [`Record304.calibration_overlap`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L59) | — | — |
| [`Record304.bad_component`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L66) | — | — |
| [`Record304.preserve_kernel`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L73) | — | — |
| [`Record304.one_click_forces_phase`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L77) | — | — |
| [`Record304.unit_phase_real_part`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L86) | — | — |
| [`Record304.quarter_required`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L95) | — | — |
| [`Record304.fifteen_fails`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L99) | — | — |
| [`Record304.sixteen_works`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L104) | — | — |
| [`Record304.tilt_possible`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L109) | — | — |
| [`Record304.packet_dimensions`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L114) | — | — |
| [`Record304.amplified_success`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L118) | — | — |
| [`Record304.quarter_perfect`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L121) | — | — |
| [`Record304.stable_reflection`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L132) | — | — |
| [`Record304.robust_recalibration`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L140) | — | — |
| [`Record304.projected_inverse`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L145) | — | — |
| [`Record304.one_step_error`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L148) | — | — |
| [`Record304.setting_in_range`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L160) | — | — |
| [`Record304.unambiguous_hand`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L165) | — | — |
| [`Record304.shared_four`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L172) | — | — |
| [`Record304.clock_returns`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L175) | — | — |
| [`Record304.counts`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L179) | — | — |
| [`Record304.cycle_slack`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L182) | — | — |
| [`Record304.cubic_lower`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L185) | — | — |
| [`Record304.imperfect_three_stage`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L192) | — | — |
| [`Record304.two_reflections`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L198) | — | — |
| [`Record304.hidden_relabeling`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L205) | — | — |
| [`Record304.projected_record`](../papers/relay-2026-12-28/Inside-R304/Record.lean#L212) | — | — |

## Inside-R305.Record

[Open `papers/relay-2026-12-28/Inside-R305/Record.lean`](../papers/relay-2026-12-28/Inside-R305/Record.lean) · 255 lines · [Study](../papers/relay-2026-12-28/Inside-R305/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R305/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record305.quad_constant`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L28) | — | — |
| [`Record305.quad_minus`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L33) | — | — |
| [`Record305.quad_scale`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L38) | — | — |
| [`Record305.quad_binary`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L47) | — | — |
| [`Record305.plane_bound`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L57) | — | — |
| [`Record305.chord_bound`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L61) | — | — |
| [`Record305.equal_endpoints`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L74) | — | — |
| [`Record305.mass_bound`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L78) | — | — |
| [`Record305.rayleigh`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L85) | — | — |
| [`Record305.chord_error`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L93) | — | — |
| [`Record305.centered_variance`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L101) | — | — |
| [`Record305.branch_floor`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L114) | — | — |
| [`Record305.all_branches`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L121) | — | — |
| [`Record305.dual_majorant`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L126) | — | — |
| [`Record305.sum_majorant`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L131) | — | — |
| [`Record305.kraus_bound`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L137) | — | — |
| [`Record305.branch_perfect`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L143) | — | — |
| [`Record305.zero_sum_l1`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L150) | — | — |
| [`Record305.tetra_lower`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L166) | — | — |
| [`Record305.tetra_attained`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L171) | — | — |
| [`Record305.polar_error`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L176) | — | — |
| [`Record305.ring_tail`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L179) | — | — |
| [`Record305.guess_gain`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L181) | — | — |
| [`Record305.guarantee_gap`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L184) | — | — |
| [`Record305.schedule_upper`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L188) | — | — |
| [`Record305.witness_lower`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L194) | — | — |
| [`Record305.sqrt_transfer`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L203) | — | — |
| [`Record305.two_scores`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L210) | — | — |
| [`Record305.game_margin`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L216) | — | — |
| [`Record305.printed_bracket`](../papers/relay-2026-12-28/Inside-R305/Record.lean#L219) | — | — |

## Inside-R306.Record

[Open `papers/relay-2026-12-28/Inside-R306/Record.lean`](../papers/relay-2026-12-28/Inside-R306/Record.lean) · 245 lines · [Study](../papers/relay-2026-12-28/Inside-R306/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R306/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record306.fragment_total`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L25) | — | — |
| [`Record306.fragment_norm`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L29) | — | — |
| [`Record306.sector_average`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L35) | — | — |
| [`Record306.decision_witness`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L41) | — | — |
| [`Record306.challenge_witness`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L50) | — | — |
| [`Record306.no_better_processing`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L57) | — | — |
| [`Record306.payoff_order`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L63) | — | — |
| [`Record306.no_hit_one`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L68) | — | — |
| [`Record306.exposure_bound`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L75) | — | — |
| [`Record306.switch_test`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L79) | — | — |
| [`Record306.slope_identity`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L84) | — | — |
| [`Record306.no_gain`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L87) | — | — |
| [`Record306.rotated_trace`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L94) | — | — |
| [`Record306.norm_stable`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L100) | — | — |
| [`Record306.support_loss`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L104) | — | — |
| [`Record306.endpoint_constant`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L110) | — | — |
| [`Record306.combined_risk`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L115) | — | — |
| [`Record306.square_penalty`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L121) | — | — |
| [`Record306.uniform_lift`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L126) | — | — |
| [`Record306.active_cross`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L134) | — | — |
| [`Record306.cancel_exposure`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L139) | — | — |
| [`Record306.pair_cauchy`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L144) | — | — |
| [`Record306.near_threshold`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L148) | — | — |
| [`Record306.slope_five`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L150) | — | — |
| [`Record306.finite_five`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L154) | — | — |
| [`Record306.thin_test`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L161) | — | — |
| [`Record306.distinct_receipts`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L168) | — | — |
| [`Record306.gain_from_cover`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L171) | — | — |
| [`Record306.deficit_from_access`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L174) | — | — |
| [`Record306.two_outcomes`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L177) | — | — |
| [`Record306.shifted_sum`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L181) | — | — |
| [`Record306.pair_penalty`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L191) | — | — |
| [`Record306.four_site_success`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L196) | — | — |
| [`Record306.pair_frequency`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L199) | — | — |
| [`Record306.independent_trials`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L201) | — | — |
| [`Record306.phase_ambiguity`](../papers/relay-2026-12-28/Inside-R306/Record.lean#L204) | — | — |

## Inside-R307.Record

[Open `papers/relay-2026-12-28/Inside-R307/Record.lean`](../papers/relay-2026-12-28/Inside-R307/Record.lean) · 213 lines · [Study](../papers/relay-2026-12-28/Inside-R307/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R307/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record307.cutoff`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L25) | — | — |
| [`Record307.spectrum`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L33) | — | — |
| [`Record307.flat`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L43) | — | — |
| [`Record307.realCS`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L50) | — | — |
| [`Record307.purity`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L59) | — | — |
| [`Record307.purity_ninety`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L69) | — | — |
| [`Record307.purity_classical`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L79) | — | — |
| [`Record307.occupation_limit`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L82) | — | — |
| [`Record307.diagonal_loss`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L87) | — | — |
| [`Record307.threshold_odd`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L90) | — | — |
| [`Record307.threshold_even`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L91) | — | — |
| [`Record307.even_excluded`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L93) | — | — |
| [`Record307.odd_included`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L96) | — | — |
| [`Record307.spherical_count`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L99) | — | — |
| [`Record307.incompatible_cap`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L103) | — | — |
| [`Record307.four_weight_identity`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L107) | — | — |
| [`Record307.unique_peak`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L110) | — | — |
| [`Record307.exact_tags`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L119) | — | — |
| [`Record307.three_tags`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L122) | — | — |
| [`Record307.tag_budget`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L125) | — | — |
| [`Record307.gram_overlap`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L128) | — | — |
| [`Record307.bell_scalar_bound`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L131) | — | — |
| [`Record307.angle_shared`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L138) | — | — |
| [`Record307.commutator_floor`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L146) | — | — |
| [`Record307.separated_crowd`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L149) | — | — |
| [`Record307.product_compression`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L155) | — | — |
| [`Record307.quarter_sandwich`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L160) | — | — |
| [`Record307.bell_range_identity`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L167) | — | — |
| [`Record307.weight_sum`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L174) | — | — |
| [`Record307.projection_error`](../papers/relay-2026-12-28/Inside-R307/Record.lean#L178) | — | — |

## Inside-R308.Record

[Open `papers/relay-2026-12-28/Inside-R308/Record.lean`](../papers/relay-2026-12-28/Inside-R308/Record.lean) · 250 lines · [Study](../papers/relay-2026-12-28/Inside-R308/README.md) · [Compiler report](../papers/relay-2026-12-28/Inside-R308/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record308.odd_cancel`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L26) | The inaccessible mode drops out of the double bracket. | — |
| [`Record308.double_bracket`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L36) | — | — |
| [`Record308.invisible_repeated`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L43) | — | — |
| [`Record308.erase_three`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L49) | — | — |
| [`Record308.rotate_product`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L56) | — | — |
| [`Record308.stream_norm`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L66) | — | — |
| [`Record308.stream_order`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L74) | — | — |
| [`Record308.matched_gap`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L80) | — | — |
| [`Record308.effect_contrast`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L83) | — | — |
| [`Record308.pauli_bound`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L86) | — | — |
| [`Record308.matched_equal`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L90) | — | — |
| [`Record308.monotone_bell`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L93) | — | — |
| [`Record308.residual_cut`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L96) | — | — |
| [`Record308.twin_limit`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L114) | — | — |
| [`Record308.triple_limit`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L117) | — | — |
| [`Record308.accumulated`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L121) | Triangle-inequality part of a controlled reference comparison. | — |
| [`Record308.minimum_ticks`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L129) | — | — |
| [`Record308.three_pole_numerator`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L134) | — | — |
| [`Record308.simple_root`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L138) | — | — |
| [`Record308.decay_constant`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L142) | — | — |
| [`Record308.control_product`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L145) | — | — |
| [`Record308.product_error`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L150) | — | — |
| [`Record308.joint_cost`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L154) | — | — |
| [`Record308.threshold_fill`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L162) | — | — |
| [`Record308.drift_three`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L177) | — | — |
| [`Record308.drift_every`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L183) | — | — |
| [`Record308.frequency_band`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L189) | — | — |
| [`Record308.passes_reader`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L196) | — | — |
| [`Record308.common_pair`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L200) | — | — |
| [`Record308.independent_pair`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L205) | — | — |
| [`Record308.positive_feedback_root`](../papers/relay-2026-12-28/Inside-R308/Record.lean#L210) | — | — |
