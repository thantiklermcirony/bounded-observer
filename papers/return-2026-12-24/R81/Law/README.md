# Which way did the record travel?

**Daniel John Murray · Bounded Observer programme · R81 · Local theoretical study**

[Guide](../README.md) · [R80 detector](../../R80/Capture/README.md) · [Reverse-rate follow-up](../Return/README.md) · [Calculations](check.py) · [Output](results.txt) · [Lean](Law.lean) · [Compiler report](Lean-log.txt)

A detector stores a record, releases it and later stores it again. Give an observer the **entire history of when storage was occupied**. Even with perfect timing, the observer can miss every sign of a directional circulation. Give them two marks identifying which ports were used and the original bounded addition law appears. How precisely they can read it depends on the physical size of their reference.

Three questions have different answers. Is there a preferred direction in the statistics? Can the observer identify which end came first? Could a finite reversible system imitate the evidence?

## 1. Same clock, different circulation

Add the reverse jump $`\sqrt\eta\,|8\rangle\langle s|\otimes I`$ to the R80 capture jump $`\sqrt\kappa\,|s\rangle\langle8|\otimes I`$, with both rates positive. Here $s$ denotes storage. Use the scalar clock in its history basis. At stationarity the ready fraction is $\kappa/(\kappa+9\eta)$. Each arrival starts a fresh exponential waiting time in storage. Each release puts the clock at site 8. Subsequent active durations are independent draws from the return-time law. Timing is independent of the data in this construction.

The stationary two-state indication of occupancy is time reversible. In a random inspection the containing interval has the duration-weighted law for its type and the point of inspection is uniform inside it. Reversal exchanges elapsed and remaining time. Intervals on either side are independent with the same alternating duration laws in either direction. This argument applies to the stationary jump record. An externally chosen launch at site 0 or repeated interventions measuring the clock need their own reversal protocol.

Give each jump two possible ports. Multiply the capture operator by $\sqrt p,\sqrt{1-p}$ respectively and the release operator by $\sqrt q,\sqrt{1-q}$, where $`0<p,q<1`$. Assume independently generated marks, physical port identity preserved on reversal and no further backaction. Both terms in each Lindblad dissipator sum to the original terms. Thus even the complete reduced generator is independent of $p,q$. In the marked record the net excess of captures over releases at port one is $p-q$ **per visit**. These ports can be monitored channels, or an observer could append direction-dependent random tags after the fact. Independent verification of physical ports matters. The observed asymmetry alone gives no heat cost.

A complete visit has one capture and one release. Reversing the visit swaps the marks. If the marks differ, the two possible orders have probabilities $a=p(1-q)$ and $b=(1-p)q$ before conditioning. Write $x=2p-1$, $y=2q-1$. Their signed contrast satisfies

$$
 U=\frac{a-b}{a+b}=\frac{x-y}{1-xy}=x\oplus(-y),
 \qquad u\oplus v=\frac{u+v}{1+uv}.
$$

This is the Einstein form of the programme's bounded composition law in R76. For $p=2/3,\ q=1/3$, the contrast is $3/5$ and the half-log likelihood step is $\log 2$. Reversing gives the R76 step $-3/5$. Here the factor of four comes from port frequencies. In R76 it came from amplitude doubling. Equality of these readings does not imply equal dynamics.

For a word with $k$ more visits of the first unequal order than of the opposite one, the forward to reversed probability ratio is $(a/b)^k$. The bounded difference divided by sum therefore adds by $\oplus$ for independent portions. Pooling outcomes cannot increase total variation, by the triangle inequality. Pooling all ports erases the full signal. Path reversal as a measure of time-direction information has established precedents, including [Parrondo, Van den Broeck and Kawai](https://arxiv.org/abs/0904.1573).

## 2. Exact cost of a finite reversible substitute

Fix the number of complete visits in advance. The experiment here reads the port words, without timing. Reverse the word order and swap the two marks in each visit to obtain $w^\dagger$. Let $P$ be the independent-port law. Suppose a competitor has a stationary reversible reference path law, a reversal-compatible observation and an initial density relative to that reference between $m>0$ and $M$. Only the initial distribution changes. Set $C=M/m$. A reference event and its reversal have equal weight, so the competitor satisfies $Q(E)\le C Q(E^\dagger)$ for every event. Preparation on a strict subset can give infinite contrast and falls outside the finite bound.

The best possible total variation error for these words is exactly

```math
 d_C=\frac{\sum_w[P(w)-C P(w^\dagger)]_+}{1+C}.
```

Take the event where the bracket is positive. If both event probabilities change by at most $\epsilon$, the sum in the numerator cannot exceed $(1+C)\epsilon$. Conversely move each positive excess divided by $1+C$ from that word to its reverse. The two new probabilities are in ratio $C$. All other pairs already pass. This realizes the stated distance within the word constraints.

**A finite dynamical realization attains it.** Take each length-$`n`$ word as a hidden tape state. Each tick emits its leading pair and rotates the tape left. Time reversal swaps marks in each pair and reads the tape backwards starting at the current leading pair. This involution conjugates rotation to inverse rotation. The adjusted law $Q$ is invariant under cyclic rotation since $P$ is. The reference $\pi(w)=(Q(w)+Q(w^\dagger))/2$ is invariant under rotation and time reversal. The initial density $Q/\pi$ lies between $2/(1+C)$ and $2C/(1+C)$. This is a finite reversible dynamics with a potentially time-asymmetric preparation. It stores a whole word in advance. The result prices density contrast and leaves tape capacity as an additional resource.

| Five visits with $p=2/3,q=1/3$ | Minimum total variation error |
|---:|---:|
| $C=1$ | 35.5154% |
| $C=4$ | 9.6124% |
| $C=16$ | 1.4393% |
| $C=64$ | 0.1251% |
| $C=1024$ | 0 |

For $n$ visits the exact match requires $C\ge 4^n$ in this example. To challenge the five-visit mimic, ask whether the sixth pair differs from the first. The tape predicts zero. The independent machine predicts $1-\sum_{i,j}P(i,j)^2=56/81$. A larger preloaded tape could defer the disagreement. This is a test of a specific substitute. The cost theorem concerns classical port observations. A lossy readout may require much less preparation contrast to imitate.

## 3. A bounded reader without an external phase

Now hide the direct port labels. Encode each mark as a qubit in $|+X\rangle$ or $|-X\rangle$, in a common phase convention. The averaged pair is $\rho(x)\otimes\rho(y)$ with $\rho(u)=(I+uX)/2$. Its reversed version swaps $x,y$. Give the observer an independent reference with $D$ consecutive levels at the qubit energy spacing. Average the **whole** preparation over common phase, or equivalently allow invariant effects. The preparation of relative phases, fresh carriers and aligned reference is an input. The two hypotheses mean reversed order of stored marks, without any known clock label revealing which was first.

With equal prior odds let the advantage mean twice the optimal guessing probability minus one. With unrestricted phase readout this is $|p-q|$. With the stated reference, the exact optimum is

```math
 |p-q|G_D,\qquad
 G_D=\max_{a_i\ge0,\ \sum a_i=1}\sum_{i=1}^D\sqrt{a_i(Aa)_i},\qquad
 (Aa)_i=\frac{a_{i-1}+a_{i+1}}2,\quad a_0=a_{D+1}=0.
```

**Reduction.** The difference of the signal states is $(p-q)(X\otimes I-I\otimes X)/2$. Convexity of the trace norm allows a pure reference and diagonal phase rotations make its amplitudes $\sqrt{a_i}$. Label the energy levels $1,\ldots,D$. At total energy $i+1$ the difference couples the antisymmetric single-excitation state at reference level $i$ to $00$ at $i+1$ and $11$ at $i-1$. The two edge magnitudes are $|p-q|\sqrt{a_i a_{i\pm1}/2}$. The nonzero eigenvalues, if present, are plus and minus the length of that two-component vector. Project onto its positive and negative eigenspaces and use fair signs for null sectors. This attains half the trace norm, since any binary effect can collect at most the sum of positive eigenvalues.

**Quantitative distinction.** One isolated mark has gain $\cos(\pi/(D+1))$ by the [single-use comparison](../../R79/Witness/README.md). The joint guessing task loses only order $(D+1)^{-4}$, against order $(D+1)^{-2}$ for the isolated mark. These are gains relative to their respective ideal tests. An arbitrary physical encoding could make the distinction disappear, for example by using locally readable degenerate orthogonal labels.

| Reference levels | One mark | Two-mark direction |
|---:|---:|---:|
| 1 | 0 | 0 |
| 2 | 0.500000 | 0.707107 |
| 4 | 0.809017 | 0.918559 |
| 9 | 0.951057 | 0.989195 |
| 10 | 0.959493 | 0.991981 |
| 16 | 0.982973 | 0.998059 |
| 32 | 0.995472 | 0.999809 |

Padding with zeros preserves the old gain. Thus retaining 99% of the ideal advantage first becomes possible at **10 levels** jointly and **22 levels** for an isolated mark. In the example $|p-q|=1/3$ even a perfect reader guesses correctly on only two visits out of three on average.

## 4. Bounds on the optimum

For strictly positive $t_i$, the arithmetic-geometric mean bound gives

```math
 G_D\le\max_i (1/t_i+(At)_i)/2 .
```

Indeed twice each summand is bounded by $`a_i/t_i+t_i(Aa)_i`$. Sum and use symmetry. The [code](check.py) searches for a trial $a$ with approximately equal coefficients at $`t_i=\sqrt{a_i/(Aa)_i}`$. It then rounds $a$ to a rational distribution, takes downward integer square roots for a primal lower bound, and separately uses positive rational $t$ for the upper bound. The brackets are narrower than $10^{-11}$ before rounding. The accuracy of the optimizer is immaterial to validity.

Here is a uniform proof of the power law. Set $n=D+1$. Extend $a$ by zero to sites $0,n$ and include the mass of $b=Aa$ there. Both distributions have total one. Write $H=\sum_i\sqrt{a_i b_i}$. The potential $f_i=i(n-i)$ vanishes at the ends and $f-Af=1$ on the interior. Hence $\sum f_i(a_i-b_i)=1$. Factoring the difference of squares and applying Cauchy–Schwarz gives
$$
 1\le (n^2/4)\sqrt{2(1-H)}\sqrt{2(1+H)},\qquad
 1-G_D\ge2/n^4 .
$$

For the other direction take $a_i=f_i^4/Z$. Summing fourth powers of this quadratic gives $630Z=n^9+20n^3-21n\ge n^9$. For an interior site put $h=f_i$ and $z=n-2i$. Then $1\le h\le n^2/4$, $|z|\le h$, and
$$
 Z b_i=(h-1)^4+6(h-1)^2 z^2+z^4 .
$$
Subtract $h^4$ and take absolute values. The first difference is at most $4h^3$ in magnitude, the middle term at most $6h^2 n^2$, and the last at most $h^2 n^2$. Thus $|\sqrt{Z b_i}-h^2|\le 8n^2$ by dividing by $\sqrt{Z b_i}+h^2$. The two boundary contributions to $2Z(1-H)$ together are $(n-1)^4$. Adding all squares gives $2Z(1-H)\le64n^5$, hence $1-G_D\le20160/n^4$. These broad constants establish the rate. Use the certificates for small ladders.

## 5. Detecting a direction without assigning it

Let $J_{ij}=|01\rangle\langle10|+|10\rangle\langle01|$ on two named carriers, with identity elsewhere. If their parameters are $u,v$, then $2\langle J_{ij}\rangle=uv$. This comparison conserves energy without any reference. On **two independent visits with a shared phase**, number the ordered carriers $1,2,3,4$. Use separate batches for incompatible settings. Then
$$
 (x-y)^2=2\langle J_{13}+J_{24}-2J_{14}\rangle,\qquad
 |U|^2=\frac{2\langle J_{13}+J_{24}-2J_{14}\rangle}
 {(1-2\langle J_{12}\rangle)^2}.
$$
A positive numerator rejects the equal-port null under the independence and encoding assumptions. If each expectation has absolute error at most $\epsilon$, the measured numerator must exceed $8\epsilon$ to pass this conservative test. A single visit without a reference cannot do this in general. The preparations $(x,y)=(0.8,0.2)$ and $(0.4,0.4)$ have identical one-visit averaged states since only $xy$ survives. Their two-visit numerators are 0.36 and zero.

When $p+q=1$, reversal sends $(x,y)$ to $(-x,-y)$. This is a common phase shift of $\pi$. **Without a phase reference, no number of such visits reveals which orientation is forward**, although two visits can expose broken port symmetry. This exact failure holds for any joint invariant measurement.

To determine the sign, calibrate a swap-odd invariant observable on the two carriers and a common reference. The signed measurement above is one such observable, taking zero expectation on null sectors. For any fixed such observable the expectation is $g(p-q)$ by antisymmetry and linearity. Measure $g$ separately with known opposite marks $p=1,q=0$. With nonzero stable gain the ratio gives $p-q$ and $U=2(p-q)/(1-2\langle J_{12}\rangle)$. If calibration and signal estimates are $g_0,m_0$ with errors $\delta_g,\delta_m$, and $g_0>\delta_g$, the magnitude $|p-q|$ lies between $\max(0,|m_0|-\delta_m)/(g_0+\delta_g)$ and $(|m_0|+\delta_m)/(g_0-\delta_g)$, intersected with $[0,1]$. A gain varying with hidden direction defeats this inference. A reference reset independently in unrelated phase on every mark also invalidates the two-visit bridge.

The common bounded law here follows from independent evidence and the chosen signed contrast. It cannot by itself select a physical generator. The reversible tape, the invisible ports and the phase-limited tests specify where additional evidence would have to enter.

## Verification and context

Run **python -B check.py** with NumPy and SciPy. It checks jump generators, every five-visit word, reversible substitutes, 169 exchange tests, direct quantum matrices through 16 reference levels, 255 polynomial checks and rational brackets through selected sizes up to 64. Run **lean -j3 -DwarningAsError=true Law.lean** with Mathlib available. [Twenty Lean results](Lean-log.txt) cover the scalar UHL expression, calibration and exchange identities, event bounds and redistribution algebra, finite sum bounds, potential and fourth-power estimates. The quantum reduction, renewal argument, tape construction, polynomial sum and application of the inequalities are written arguments. The definition of bounded addition is restated for a standalone build.

For background see [quantum reference frames and symmetry restrictions](https://arxiv.org/abs/quant-ph/0610030) and [energy conservation in measurement](https://arxiv.org/abs/1211.2101). All numerical examples are calculations. No laboratory validation or priority claim is made.
