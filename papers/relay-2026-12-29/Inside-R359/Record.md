# A hidden record of who sent the signal

**R359 · Working theorem on a shared physical observer**

[Four-link question](../Inside-R358/Square.md) · [Enlarged receivers](../Inside-R358/Sector.md) · [Common supply](Supply.md) · [Lean components](Record.lean) · [Log](Record-log.txt) · [Calculation](record.py) · [Output](record.txt)

Imagine two laboratories sending the **same maximally mixed qubit** to a reader. Can anything remaining in the reader tell us which route it took? For one set of visible answers there is a sharp answer. At least one of two readers must carry the sender's identity in its internal orientation sectors. It can do so even though the three visible questions all give fair answers on that mixed input in the attaining example.

The conclusion is about the state of a physical receiver at a specified time. It presumes that two different routes can interact with the receiver differently. It does not infer a message carried by the maximally mixed qubit itself, a conscious experience, an irreversible memory or action at a distance.

## 1. Hypotheses

Use the four-link example of R358, with three ordinary links and one with the first answer reversed. Four unknown fixed qubit preparations at each sender are observed by three fixed, sharp, pairwise anticommuting binary questions at each reader. Each link is now any trace-preserving quantum channel from the qubit into the full finite-dimensional reader. It is the same channel for every input on that link, independent of the question. There is no selection on success. The receiver can be larger than a qubit. It can have arbitrarily many copies of either orientation. No external record modifies its three fixed questions.

Let $\eta$ be the largest absolute probability error among the 48 prescribed cells. For the diagnostic probe put $\rho_{ij}=\Phi_{ij}(I/2)$, for sender $i$ and reader $j$. Use equal prior odds for the sender. Write $`D_j=\|\rho_{1j}-\rho_{2j}\|_1/2`$ for trace distance. These are before the final read and include all the degrees of freedom of the reader on which the questions act.

## 2. Exact lower bound and equality

For $0\le\eta\le1/(6\sqrt3)$, every such realization has

```math
\max_j D_j\ \ge\ 1-6\sqrt3\,\eta .
```

At one reader even the fixed binary test of the central orientation $J=-i\gamma_1\gamma_2\gamma_3$ suffices to guess the sender with probability at least

```math
a=1-3\sqrt3\,\eta.
```

One might have to exchange the two label names. A practical readout of $J$ requires an extra operation, for instance a controlled product with an appropriate reference. Having the state available in principle and having the means to read it are different physical requirements.

**Proof.** The lower singular-value estimate in [Square](../Inside-R358/Square.md) uses no assumption on the sign of a channel determinant. With $`\epsilon=2\sqrt3\,\eta`$, the corrected contrast has positive determinant and $Q^2\ge9(1-\epsilon)$. Undo each sender's fixed state orientation. Receiver conventions are chosen once at each vertex. The four effective linear maps still have an odd number of negative determinant signs because every endpoint enters twice. Consequently at one reader the two incoming maps have opposite signs.

For the positive sign the favourable copies are those agreeing with the reference orientation at that reader. For the negative sign the favourable copies are the complementary ones. If the favourable copies have mass $p$ at the output for $I/2$, the two signed Bell bounds of [Sector](../Inside-R358/Sector.md) give the same inequality in either case,

$$
3(1-\epsilon)\le\sum_i s_i(T)\le1+2p.
$$

Thus each of the two incoming maps puts at least $a$ on **opposite** sectors of the same receiver. The success probability of the orientation test is at least $a$. Its event probability changes by at least $2a-1$ between the two inputs. Trace distance dominates the difference of any event probability.

**Any input at all.** Pull the favourable-sector projector back through each channel. The qubit effect has eigenvalues at most one and mean at least $a$, so its smaller eigenvalue is at least $2a-1$. For any two input states the same orientation test therefore guesses the sender with probability at least $2a-1$, or one can always guess randomly. At zero error the sectors distinguish the two routes perfectly for all inputs. This last statement removes the need to supply the diagnostic mixed state in the ideal case.

**Attainment.** Give each receiver two copies of the qubit, one in each convention. Use identical tetrahedral preparations. On every link put mass $a$ in the favourable sector, applying the exact proper rotation there. Put $1-a$ in the other sector with the approximation of visibility $1/3$ from R358. Both operations can be unital on the signal within each copy. The combined visibility is $a+(1-a)/3=1-\epsilon$. At $I/2$ each sector contains only a maximally mixed qubit. The reader with opposite incoming signs has trace distance exactly $2a-1$. The other has two identical states. There is no other distinguishing mark. At larger tolerances one can retain the boundary realization with both distances zero.

The bound is on the **best possible maximum over the two readers**. It is not required that each reader detect the sender. Without a shared operator triple at each reader, a route-dependent relabelling can fake it. Without the qubit preparation restriction the four input buttons can carry a larger message.

## 3. An information price and a calibration

For the mixed probe and a fair choice of sender, the guaranteed information available at one reader is at least $1-h_2(a)$ bits, where $h_2$ is binary Shannon entropy. Given the guessed bit, the remaining uncertainty is at most the entropy of the error indicator, by reconstructing the original bit from these two bits. The symmetric construction above attains the bound. In it any other measurement just processes a sector label and an independent maximally mixed qubit. Thus the lower bound is exact for the least possible largest accessible information across the two readers.

| Maximal probability error | Mixed probe, guaranteed accuracy at one reader | Any input, guaranteed accuracy there |
|---|---:|---:|
| 0 | 100% | 100% |
| 0.01 | 94.80% | 89.60% |
| 0.02 | 89.60% | 79.21% |
| 0.05 | 74.01% | 50% by random guessing |
| $1/(6\sqrt3)$ | 50% | 50% |

Displayed lower bounds round down. Population requirements must be inferred with error allowances. A measured frequency by itself cannot justify a claimed $\eta$.

A direct study could estimate the four tables on a training sample, freeze a reader and the two sign labels, then compare new probe arrivals against a sender record hidden from the decoder. The two routes must present identical diagnostic inputs to study the marker created by the route. A source-side tag or route-specific readout makes a successful decoding ambiguous. Failing to detect the bit with an arbitrary detector does not establish its absence. This procedure remains a proposal.

## 4. When equilibrium forbids the answers

Suppose each receiver has one fixed Hamiltonian and, for the mixed probe, starts with its equipment and environment at the same Gibbs temperature. The qubit levels are degenerate and the initial bare Hamiltonian is additive across the subsystems. Thus the initial product is the Gibbs state of the total bare Hamiltonian. On either incoming route permit an arbitrary unitary commuting with that total bare Hamiltonian. It fixes the Gibbs state since it commutes with its exponential. Taking the reduced state gives the same receiver equilibrium state on either route. Discarding a thermal environment, even a different one per route, cannot change that conclusion under these conditions.

It follows that the largest visible probability error must be at least

$$
\eta_{\rm eq}=\frac{1}{6\sqrt3}=0.096225\ldots .
$$

This is sharp over such devices. In a fully degenerate example, the incoming two-level register becomes the qubit part of the reader. A uniform two-valued copy label gives equal sector masses. Apply the two conditional rotations and Pauli mixtures above with $a=1/2$ using only uniform controls, as in [Supply](Supply.md). These couplings conserve the degenerate energy and leave the mixed-probe state uniform. The visible response has visibility $2/3$.

A stronger version fixes the reader's initial sector probabilities. Let $u_j$ be the smaller equilibrium sector probability at reader $j$. In this paragraph use the sign and sector estimates throughout $\eta<1/(3\sqrt3)$ as proved in [R358](../Inside-R358/Sector.md), even when $a<1/2$ and the guessing bound becomes vacuous. The mismatched incoming edge relative to thermal majorities needs $u_j\ge a$. If all $u_j=u$, then $\eta\ge(1-u)/(3\sqrt3)$. It is attained when the copy label has thermal probabilities $u,1-u$, each copy has the same two degenerate sublevels, and one is free to condition the signal rotations on that label. At finite positive temperature and finite energies $u=0$ requires that the second sector be absent. This endpoint is attained by R358's single orientation construction. If the target requires lower visibility on a matched link, add isotropic noise using uniform controls.

This is one precise way in which a route record requires departure from a common equilibrium response. A time-dependent drive, nonthermal program, selective measurement, correlated reference, interaction energy at preparation, or extra carrier can all change the verdict. This calculation does not derive the origin of time or prove that the universe has a preferred state.

[Lean](Record.lean) checks the negative-square parity step and the scalar inequalities after the R358 channel reduction. The operator identities, information bound, equilibrium statement and constructions are written arguments. The numerical study uses simulated channels.

### How far from equilibrium?

Allow a prepared ancillary state $\tau_i$ on each incoming route. Take product inputs, no additional source of work or clean memories, additive bare Hamiltonians and energy-conserving delivery as above. Replacing the ancilla with its Gibbs state $\Gamma_i$ would give the same equilibrium reader state $\gamma$ on both routes for the mixed probe. For the reader forced by the square, in the range $a\ge 1/2$, the average prepared excess free energy obeys

```math
\frac12\sum_{i=1}^2 \left[F_T(\tau_i)-F_T(\Gamma_i)\right]
\ \ge\ k_B T\ln 2\,[1-h_2(a)] .
```

To prove it, write $F_T(\rho)=\mathrm{Tr}(\rho H)-k_BT S(\rho)$ using natural logarithms. Substitution gives $F_T(\tau_i)-F_T(\Gamma_i)=k_BT D(\tau_i\Vert\Gamma_i)$. Follow each route all the way to the mathematical sector test. The relative entropy cannot increase under this channel. [Data processing proof](https://arxiv.org/abs/1512.06117) Let $p_i$ be the sector distribution on the prepared input and $b$ the common distribution at equilibrium. With $\bar p=(p_1+p_2)/2$, expanding the logs gives

$$
\frac12\sum_i D(p_i\Vert b) =
\frac12\sum_i D(p_i\Vert\bar p)+D(\bar p\Vert b).
$$

The first term is the information about the fair sender in this binary statistic, in nats. Section 3 bounds it from below. The second term is nonnegative. This argument also applies when the sector projector fails to commute with the receiver Hamiltonian. It needs no physical free implementation of the diagnostic test.

The same two-level supply $(a,1-a)$ on each route attains the bound. Use degenerate levels, route-controlled reversal of the copy label and the unital mixtures from Section 2. Swap into the reader if needed. At two percentage points of error the least common supply has excess free energy about $`0.51869\,k_BT\ln 2`$. This is the resource available before delivery on the mixed probe. Whether it is spent depends on what happens to the reader after the measurement. The proof assigns no cost to choosing a route or recording an answer.

## 5. A prospective test of the no-record class

There is also a test using only the original visible answers. It tests the conjunction of the enlarged-reader assumptions and equal mixed-input outputs across the two routes into each reader. The target is attained by the two-sector construction with a route-dependent sector, which explicitly violates that equality.

Predeclare the same signs as in [the square](../Inside-R358/Square.md). Use 1,200 launches in each of the 48 cells. Require **every** number of answers matching its preassigned sign to lie between 882 and 1,010 inclusive to reject that conjunction. Keep every outcome. Any missing cell, unaccounted loss or incomplete schedule is inconclusive. Do not switch between this and the smaller R358 test on the basis of the observed results.

For each scheduled event after any prior trial history require its success chance to lie within 0.005 of one fixed nominal table. The nominal no-record class has one cell at distance at least $1/(6\sqrt3)>0.0962$ from $`p_*=(1+1/\sqrt3)/2`$. With drift its matching probability is at most 0.698 or at least 0.877 in that cell. Use $B(n,k,p)=\Pr(\mathrm{Bin}(n,p)\ge k)$. By the conditional coupling in [R358](../Inside-R358/Quarter.md), false rejection has probability at most the larger of $B(1200,882,.698)$ and $B(1200,190,.123)$. Under the ideal target, failure is at most $48[B(1200,319,.217)+B(1200,1011,.794)]$ by a union bound, with complete sampling.

[Exact binomial arithmetic](record.py) gives false rejection below 0.264% and ideal target failure below 0.221% under those assumptions. These 57,600 launches are a design calculation. No data were collected. A successful rejection does not demonstrate a particular thermal mechanism. The force of the inference depends on the physical exclusion of extra signalling, variable settings, losses and higher-dimensional sources.

