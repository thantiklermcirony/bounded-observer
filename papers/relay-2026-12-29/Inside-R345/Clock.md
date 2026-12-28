# A clock and a record made of the same exchanges

**Daniel John Murray · Bounded Observer · R345 · Fixed discrete step**

[Guide](README.md) · [Which networks work](Graph.md) · [Lean amplitudes](Return.lean) · [Clock checks](Clock.py) · [Output](Clock.txt)

A written sequence of commands leaves a difficult question. Who knows when to issue them? Here the same step repeats forever. Some of the systems can serve as clocks for the others. One can even form a stationary ensemble in which a comparison with the clock reveals a record. The discrete step, its synchrony and the prepared state remain assumptions.

## 1. Two periods in four sites

Use the [one exchange](Graph.md) on a square. A step $U$ applies the gates on edges 01 and 23, followed by 12 and 30. The two gates in each layer act on disjoint sites. Initialize site 0 occupied, site 1 with bit $b$, and sites 2 and 3 empty. Write $A=|1000\rangle$ and $B=|1100\rangle$ in site order.

With $|j\rangle$ denoting a single occupied site, direct multiplication gives

$$
UA=(|0\rangle+i|1\rangle-|2\rangle+i|3\rangle)/2,\quad
U^2 A=-|2\rangle,\quad U^4 A=A.
$$

For the other input use pairs of site labels as kets.

$$
UB=(|01\rangle+i|02\rangle+i|13\rangle-|23\rangle)/2,\quad
U^2B=(|01\rangle-|12\rangle-|03\rangle-|23\rangle)/2,\quad U^3B=B.
$$

[Lean checks these amplitudes from the four local gates](Return-log.txt). The sixth step is two steps modulo four and zero modulo three. Hence

```math
U^6|1b00\rangle=(-1)^{1-b}|b\,b\,(1-b)\,0\rangle,\qquad
U^{12}|1b00\rangle=|1b00\rangle .
```

**Site 1 has its bit back. Site 0 reports that bit. Site 2 reports its complement.** The second half of the cycle restores the initial apparatus when left undisturbed. There is no permanent trace in an isolated square after a full period. Reading a superposition changes which coherence can be restored.


### How this example connects to the founding law

[Return.lean](Return.lean) uses the [original return law](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) in the full matrix algebra on the sixteen occupation strings. It builds the columns of the six-step map from the actual four local updates. For either launch, transporting its one-dimensional projector gives the projector at the specified final string. Any diagonal yes event therefore retains that projector or annihilates it. The law assigns all the point projectors the same value. For a general admissible return functional the answer is its value on the launched point or on zero.

Using the matrix trace, `one_law_iff_quantum` supplies an instance of the law. Here the two values are 1 and 0. The final theorem `joint` gives weight 1 for observing the original bit on both sites together. This checks the link from the supplied apparatus to an actual prepared return. The law alone leaves the gate, graph, preparation and order of contacts free. Each local update is unitary by its two-by-two block. The Lean proof uses the two relevant columns directly, without a separate theorem on unitarity of the full matrix.

## 2. A version of the R344 experiment with no externally named read time

Take one such square per input spin, with independent blanks but an arbitrary joint state on the original spins. The map on each string at tick six copies its occupations into the new sites. The projectors for reading the site-0 string pull back to the occupation projectors of the input. This works for entangled inputs since different strings land in disjoint output strings. The extra phase is constant within each total-occupation sector.

In particular 120 squares suffice to obtain the five [R344 categories](../Input-R344/RatioTrials.md) on fresh preparations. The count rule needs only these probabilities. The apparatus is still given the spins, the occupation tests, a way to collect results, and a repeatable source. The new issue is when a reading counts.

Prepare additional independent squares as references. All squares take the same number of steps. For a joint preparation $\sigma$ denote the product of the one-square steps by $V$. The mixture

$$
\bar\sigma=\frac1{12}\sum_{j=0}^{11}V^j\sigma(V^\dagger)^j
$$

is stationary since each prepared subspace returns exactly at step 12. This removes the absolute origin of the tick. The squares share a relative phase of preparation. If they were averaged **independently**, the clock would say nothing about the data. This finite mixed-state construction is related to [Page and Wootters on internal clock readings](https://doi.org/10.1103/PhysRevD.27.2885). We do not derive the choice of stationary ensemble.

### Clock with only occupation readout

Use $i\ge1$ references initialized as $A$ and $j\ge1$ as $B$. Declare a timing flag when every $A$ reference is at site 2 and every $B$ reference is back on the pair 01. The corresponding single-square probabilities by residue are

| Reference | Period | Probabilities in residue order starting at zero |
|---|---:|---|
| $A$ | 4 | 0, 1/4, 1, 1/4 |
| $B$ | 3 | 1, 1/4, 1/4 |

The residues are independent and uniform before conditioning because every pair occurs exactly once in 12 ticks. Set $u=4^{-i}$, $v=4^{-j}$. Conditional on the common time, reference outcomes are independent and unrelated to the unknown data. The probability of a flag and the fraction of flags at a wrong tick are

$$
P(\mathrm{flag})=\frac{(1+2u)(1+2v)}{12},\quad
P(\mathrm{wrong\ tick}\mid\mathrm{flag})=1-\frac{1}{(1+2u)(1+2v)} .
$$

With eight references of each kind the wrong-tick fraction is below **0.00006104**. The flag probability is about 0.08334. For fixed $i+j$ balancing the two counts minimizes $u+v$ with fixed product, so 16 is the smallest total meeting 0.0001 by this particular rule. For one data square the exact conditional joint failure rates at sites 0 and 1 are $u/(1+2u)$ and $3v/[2(1+2v)]$ for inputs 0 and 1. They follow by weighting the two residue tables of success, $(0,1/2,1,1/2)$ and $(1,1/4,1/4)$ respectively.

For **any number of synchronized data squares**, the accepted distribution of the whole output string is a mixture containing the desired distribution with weight at least one minus the wrong-tick fraction. Its total variation error is at most that fraction, without a factor of 120. The timing cost is shared. With 120 data squares and 16 reference squares this construction uses 544 sites. In the ideal-clock model the remaining part of the 0.0001 total budget is less than 0.000039 for other errors if one reserves the full timing bound.

The [28,800-input decision](../Input-R344/RatioTrials.md) now needs 28,800 **accepted** preparations. Independent attempts with independent, uniform common ticks need about 345,579 on average. A timing flag is an explicit selection, separate from the original scan. Keep every attempted preparation in the log. Use the conditional design only when the flag is demonstrably independent of the input and no outcome is used for acceptance. Repeatedly reading the same isolated orbit does not give fresh trials. The earlier all-outcomes protocol does not automatically license selection on a real apparatus.

### Exact confirmation with stronger local measurements

Three reference squares suffice if joint projectors within one square can be measured. On the first $A$ square test site 2. On the second project onto $(|0\rangle+|2\rangle)/\sqrt2$. The first test excludes residue 0. The second excludes odd residues. Together they accept residue 2 modulo four with probability $1/2$.

On a $B$ reference project onto the normalized vector proportional to $B-(UB+U^2B)/3$. The three orbit vectors have mutual inner product $1/2$. The test annihilates the last two and accepts $B$ with probability $2/3$. Requiring all three successes selects tick six exactly, at rate $1/36$ under the uniform mixture. The stronger measurement is a new resource. In contrast, for any finite collection of independent $A,B$ references read solely in the occupation basis, the definite word seen at tick six also has positive probability at tick one. Such a rule cannot unambiguously herald six.

### Exact confirmation with routing instead of a joint projector

Allow the same pulse on two **paths** with three and four sites and a different fixed schedule. A pair of repeated pulses on one edge interchanges occupation labels. Each step on each path swaps the disjoint pairs starting at 0,2,4 and so on, then those starting at 1,3,5 and so on. This uses four pulse layers, with the measurement squares idle for two. The resulting position permutations are cycles of lengths three and four. Place one excitation at position 0 on each path. The positions are 0 and 3 together exactly at step six modulo 12. Only occupation readings are needed. Uniform timing gives one accepted preparation in 12 on average.

Within **permutation routing** a marker separating six from all other ticks indefinitely must have an orbit period divisible by twelve. Cycle lengths with least common multiple divisible by twelve require at least seven positions, attained by 3 and 4. This bound does not apply to arbitrary quantum clocks. For an initially coherent data state the path clocks contribute only an input-independent phase. The same stationary mixture argument applies with the new global step.

## 3. Where an external observer is still hidden

A fixed step is a specified law of change. It still supplies the graph, order, synchronized updates, common preparation and permission to compare records. A clock reading correlates with a useful event in a stationary state. It does not force anyone to read it, protect that reading across the next cycle or pay for a new preparation. [Continuous evolution](Square.md) removes the discrete schedule under different assumptions. Keeping those choices distinct prevents counting a supplied external clock twice.
