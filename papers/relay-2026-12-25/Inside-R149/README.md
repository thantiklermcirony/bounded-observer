# Which recoil can hide a disagreement between observers?

**Daniel John Murray · Bounded Observer R149 · 25 December 2026 · Research draft**

[Explore the test](index.html) · [Algebra and counting in Lean](Recoil.lean) · [Calculations](check.py) · [Results](check.txt) · [Verification scope](Checks.md)

A wave splits. One observer reports a three-to-one division of energy, another seven to one. Both give the same three signed ratios of momentum to energy. In R148 the second report could not balance on its own. But a laboratory is made of matter. What if it took the missing impulse?

**A single laboratory can hide almost all evidence of that impulse in the final state of a moving target.** An [explicit model](Mover.md) demonstrates this at finite mass. If two observers compare the very same run there is a stronger test. Use the two daughter waves to calibrate one combination of the readers' energy and momentum accounts. Any amount of ordinary recoil that respects this calibration cancels. Other transfers have to leave a precisely specified difference.

This gives a conditional route from a finite apparatus to a common signal law. Its restriction is substantial. A finite number of displayed digits places no upper bound on the number of different transfers an unobserved environment can accept.

## 1. A comparison in which ordinary recoil cancels

Use signed one-dimensional momentum in fixed units. Denote the first observer's energy and momentum by $(e,p)$, the second's by $(E,P)$. Both assign additive, conserved totals to the **whole** experiment. Include the source, clock, supports, control and anything that escapes. Assume matched records for the following three types. The displayed values can instead be limiting values with the error control below.

| Wave | First momentum per energy | Second momentum per energy | Second energy per unit first energy |
|---|---:|---:|---:|
| Left standard | $z-h$ | $z-h$ | $L$ |
| Parent | $z$ | $z$ | arbitrary positive |
| Right standard | $z+k$ | $z+k$ | $R$ |

Take $h,k>0$ and $L>R>0$. Define

$$
a=\frac{hL+kR}{h+k},\qquad
\gamma=\frac{hk(L-R)}{h+k},\qquad
D=(P-zE)-a(p-ze)+\gamma e.
$$

**[P, algebra]** This difference is additive. It vanishes on the two standards. On a parent of first energy $e$ it is exactly $\gamma e$, regardless of which energy the second observer assigns that parent. All three claims follow by substitution. [Formal steps](Recoil.lean)

The apparatus must therefore gain $\gamma e$ in $D$ when one parent becomes only those daughters. It can exchange arbitrarily large amounts in the span of the standard transfers without paying a single unit of that bill. If all its possible changes obey the calibration, the split is impossible. The expression does not presume a universally linear change between observers. It **tests** one linear combination on other transfers. Calling all recoil calibrated without checking would already decide the question.

**R148 numbers.** Choose $z=-3/4$, $h=3/4$, $k=9/4$, $L=7/3$, $R=1$. The balanced first split assigns fractions $3/4,1/4$. The second assigns energies $7e/4,e/4$. Here $a=4/3$, $\gamma=3/4$. The required difference per unit of second outgoing energy is $(3/4)/2=3/8$, exactly the earlier shortfall.

### A low-energy exclusion [D]

Suppose every allowed change of apparatus $D$ is either zero or has magnitude at least $\delta>0$. If the measured balance requires a change in $[\gamma e-\epsilon,\gamma e+\epsilon]$ strictly inside $(0,\delta)$, there is no permitted transition. The [gapTest](Recoil.lean) statement checks this step.

A fixed finite set of sharp apparatus readings suffices. So does an infinite set with a gap in its **allowed differences**. A gap in energy above a ground state alone does not suffice. If the parent energies approach zero and the total discrepancy from imperfect line assignments and calibration is $o(e)$, any nonzero conversion support at arbitrarily small energies therefore forces equal gains, or failure of one of the premises. Swap left and right for the opposite inequality. This rules out an invariant intermediate ray with unequal gains **if** its conversion is available at these scales. It has no force for a forbidden conversion, an unresolved resonance or a continuum that takes arbitrarily small transfers.

For approximate data the bound belongs on the combined account. For example an input contributes uncertainty at most $|\Delta(P-zE)|+|a||\Delta(p-ze)|+|\gamma||\Delta e|$ for fixed calibration. Include the two outputs and any uncertainty in $a,\gamma,z$ separately. A bound on a mean alone cannot exclude spectral tails.

## 2. How much information would the missing transfer have to carry?

**[D]** Prepare the same apparatus independently of a uniformly selected challenge $w$ from $M$ choices. Let the apparatus have $d$ distinct eigenvalues of the comparison observable $D$. Each successful challenge requires a transfer belonging to an interval $I_w$. Require the intervals to be disjoint and all to miss zero. Allow arbitrary degeneracies, input coherence and private memory within each sector. Then

$$
\Pr(\text{success})\le \min(1,(d-1)/M).
$$

For clarity, here is the extra quantum premise. There is one spectral observable for the difference on the full apparatus. For the experiment it is enough to have the following support rule on its successful operations. Writing $\Pi_x$ for its sector projectors, every success operator $K_{w,j}$ has

$$
\Pi_y K_{w,j}\Pi_x=0\quad\text{if }y-x\notin I_w,\qquad
\sum_j K_{w,j}^\dagger K_{w,j}\le I.
$$

Exact conservation of the total difference by the interaction, independently prepared inputs and a resolved output with the stipulated incoming and outgoing spectral support give this rule by projecting onto total sectors. The detector and any reference it consumes must be in the account. Two spreadsheets of mean energies cannot justify such projectors. If the physical reading operations are incompatible, the common conserved observable and operational support need a separate construction.

For each starting sector $x$ at most $d-1$ words can reach a permitted sector. Each permitted final sector admits at most one word, and the starting value itself admits none. If $A_w$ projects onto the possible starting sectors for word $w$, then $K_{w,j}=K_{w,j} A_w$. The probability is at most $\mathrm{tr}(\rho A_w)$, for the same initial apparatus state $\rho$ on all words. Summing gives the result even for coherent inputs. The [Lean proof](Recoil.lean) includes the finite counts with and without exclusion of a diagonal entry, and the weighted argument with the weaker count $d$. The projection argument is written.

When intervals overlap but no possible nonzero transfer belongs to more than $b$ intervals, the numerator becomes $b(d-1)$. Add one for each admissible zero request at a fixed starting sector, counting them only once per word. For sharp incoming restrictions with mean excluded probability $\tau$, and a contractive success map, splitting the input vector into its allowed and excluded components gives the bound $(\sqrt{(d-1)/M}+\sqrt{\tau})^2$ for the original disjoint positive case. Here the input restriction acts on the independent signal, leaving the apparatus preparation intact. Use a purification if needed, then the triangle inequality for the direct sum over challenges. Clipping at one is understood.

### A fixed total energy budget

For $m$ binary decisions let $M=2^m$ and use total first energies $j E_{\max}/M$ for $j=1,\ldots,M$. A compulsory first pulse of size $E_{\max}/M$ and optional pulses with binary weights implement these totals if the gain and calibration are the same on every pulse. Require success on the entire sequence. Charge all setting-dependent inputs and all exchanges between pulses. The demands have spacing $\gamma E_{\max}/M$. Radius strictly below half that spacing gives the disjoint case. With 256 choices and 17 sectors, at most **one in sixteen** can succeed on average. The required resolution gets exponentially finer in the number of choices. There is no claim of recording arbitrarily many digits at a fixed precision.

### A construction attaining the limit

Here is an abstract finite quantum law that exposes the cost of a hidden register. Set $E_{\max}=1$ and use the four-line numbers. For each choice $j$ supply orthogonal incoming and outgoing configurations with the following charges.

| Configuration | $e$ | $p$ | $E$ | $P$ |
|---|---:|---:|---:|---:|
| Parent | $j/M$ | $-3j/(4M)$ | $2j/M$ | $-3j/(2M)$ |
| Pair | $j/M$ | $-3j/(4M)$ | $2j/M$ | $-9j/(4M)$ |

On the apparatus set the first three charges constant and the fourth to $3s/(4M)$ at integer level $`0\le s<d`$. Couple parent and level $s$ to pair and level $s+j$ by a unit real matrix element and its adjoint whenever both exist, leaving the rest idle. These are disjoint two-state swaps. The generator commutes with all four additive totals. At time $\pi/2$ all matched states convert and unmatched inputs remain. Starting at zero attains the bound. A degenerate pointer can be included in the two configurations. The [numerical replay](check.py) constructs the full direct sum one block at a time and checks unitarity and all four commutators.

This is a unitary model with conserved **assigned charges**. If one uses the first energy as free Hamiltonian the interaction is an additional commuting term. A common spatial translation interpretation and actual moving reference bodies have not been derived. The fourth coordinate of the store deliberately changes without costing any of the first three. The example proves what the accounting permits. It cannot establish that a physical observer has such a register.

## 3. Three independent ways to try to break the test

* [Give the target a mass](Mover.md). In one account a target can absorb a kick while its final state approaches free motion. An exactly resonant variant conserves the free energy too. The required range in kick units increases. This rules out using a nearly unchanged final target as a substitute for the balance check.
* [Change the energy settings](Loop.md). If the unobserved impulse and energy transfer are fixed across trials, the scales 1, 2, 3 can still give a false fit with different labels. At 1, 5, 15 every assignment misses by at least $21/128$ in the stated normalized error. A transfer proportional to the setting defeats that test.
* [Randomize the direction](Walk.md). In a one-observer model eight allowed steps across the reservoir force a long-run expected failure fraction of at least $1/25$ under independent fair exact kicks. With only a minimum kick the sharp bound drops to $1/46$. Predictable alternation defeats both conclusions.

These controls concern different resources and separate assumptions. They are not independent confirmations of a physical theory.

## 4. Physical interpretation

A [single trapped atom experiment](https://doi.org/10.1103/93zb-lws3) changed the momentum uncertainty of the recoiling atom and measured a change in interference visibility. That is a real reason to distinguish a transferred momentum from a distinguishable recoil record. It did not measure this two-observer difference. Storage of distinct conserved quantities has precedents in [quantum thermodynamics](https://arxiv.org/abs/1512.01190). The use of a shift register and the need to examine repeated use have parallels in [catalytic coherence](https://arxiv.org/abs/1304.1060) and its [critique](https://arxiv.org/abs/1603.00003).

The question is now sharper. If the extra difference can always flow into an unobserved continuum, an inference from the reaction alone is incomplete. Can observers use agreements about **where pulses meet**, without inferring what the apparatus absorbed, to test a common signal law? This requires physical identification of the same events and a resolution analysis. A count of internal memory symbols alone cannot supply either one.
