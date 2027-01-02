# When the travelling reader needs its own memory

**Bounded Observer R589 · From a free motion to a necessary record in one finite Hamiltonian**  
[Travelling detector](Travel.md) · [Earlier memory test](../Draft-R588/Memory.md) · [Rational checks](window.py) · [Transcript](window.txt) · [Lean implications](Witness.lean) · [Axioms](Witness-log.txt)

Suppose a machine must choose which of two channels will keep it running. The correct choice depends on whether two inaccessible motions agree. The machine can use its interactions with the moving systems to write a record, then it has one opportunity to choose. Does the record itself matter, or is it merely a convenient duplicate of information recoverable elsewhere?

In the finite experiment below the machine reaches at least **98.04%** with the record. After **any local processing that eliminates the distinction from the record**, even an optimal decision using the entire processed device reaches at most **78%**. A 90% requirement therefore forces a nonzero trace in the record. The bounds hold throughout a time interval, without selecting on arrival. A survival interpretation requires the specified continuation rule. The proof concerns the existence of an engineered task with necessary memory. It says nothing about the inevitability of life or subjective experience.

## 1. Set the test

Use the [256-edge path](Travel.md). Choose fair hidden alternatives $s_A=+1$, $s_B=\pm1$. The two target spins start maximally mixed and independent of the rest, with no access to a purification. All settings and the launch are independent of the alternative. A separate grader stores it and accepts one answer. The grader and the field selector cannot be read by the decoder. Equivalently, ask for the generator label at a fixed decision time, without further uses of the unknown dynamics. This last restriction is important. Waiting to repeat the experiment would be another resource.

Add one stationary qubit $M$ at the receiver, initially Z-up with no internal field. On hopping across edge 254 insert a SWAP of the travelling pointer and $M$, in both directions. The last spin contact is on 253. The register write runs under the same static Hamiltonian as everything else. In the sector $k\ge254$ conjugate by SWAP, leaving other positions alone. The SWAP disappears from the hopping and nothing else changes. In this frame the register is an unused blank, exactly. Thus in the physical frame it holds the pointer wherever the reader has crossed into the output region. There is no irreversible one-way write. A backwards crossing reverses it.

Read $-X_M$ at time $T+u$, where $T=7\pi/3$ and $|u|\le1/20$ in target units. Reporting the corresponding bit is the intact decision. At $u=0$, its score is exactly the [certified endpoint score](certify.txt) for the specified input, in the sense of the same score operator. The reference branch is supported only at $D=256$. Only overlap there can contribute to X on the output region. Elsewhere the blank has zero X mean, or only one travelling branch has support. The worst-state enclosure from Travel therefore applies as a lower bound on the mixed-input score.

## 2. Why an entire interval works

First stay in the frame removing only the SWAP. Compare the exact state at $T$ to a reader at the endpoint with X sign $\sigma=-s_A s_B$ and freely evolved targets. Include the known path phase. For every input spin vector the **real part** of the overlap with this ideal vector equals the score $Q$ from Travel. This follows by adding the two pointer branches. Thus the vector norm difference is at most $\sqrt{2(1-Q)}<0.135$. One may purify the mixture for this estimate and then discard the mathematical purification.

From $T$ evolve the ideal vector for offset $u$ using plain path hopping and free targets. To bound the error incurred by ignoring the six marks, remove their marked hopping by a position-dependent target gauge anchored at the **last** position. It is the identity at all $k\ge253$. In the transformed evolution the field differs from the free field by norm at most 4 and only where $k\le252$. This estimate applies in either time direction. The comparison path starting at $D$ has number of backward steps in position distributed as a binomial with 256 trials and success parameter $\sin^2(g u)\le p=(3/280)^2$.

For at least $m$ steps away from the end the probability is at most $\binom{256}m p^m$ by a union bound. Duhamel's integral therefore adds at most $4|u|\sqrt{\binom{256}4p^4}<0.001$ to the vector error in the gauged frame. Undo both gauges on the comparison vector. For $k\ge254$ it has the correct stored sign and the travelling pointer is blank. At all other positions replace it for the purpose of comparison by the same perfectly written product. The unwanted gauge acts only in the tail. On the tail the actual comparison component has travelling sign superposition and a blank stationary register, with a possible target unitary conditional on branch one.

The inner product between the two normalized internal vectors at each such position is exactly $1/2$. Only the zero travelling branch contributes, and its target evolution is unchanged. The vector distance is one. This last replacement costs at most $\sqrt{\binom{256}3p^3}<0.004$.

The total vector error is below $\delta=0.14$. The probability of a wrong sign is at most $\delta^2$ since the ideal vector has no projection onto the wrong subspace. The [integer inequalities](window.txt) yield $1-\delta^2=0.9804$. The ideal reduced state at each time has a particularly important property. For the chosen mixed input it is

```math
 \omega_s=|\sigma_X\rangle\langle\sigma_X|_M\otimes\omega_{\rm rest}
```

with **the same remainder for both alternatives**. This holds because a free unitary leaves the fully mixed target invariant. Tracing out the purification and using the pure-state trace distance bound by vector distance gives $D(\rho_s,\omega_s)\le\delta$ for the actual joint states. We use $`D(\rho,\nu)=\|\rho-\nu\|_1/2`$. The bounds also hold for a common distribution of timing offsets supported on the interval, by convexity.

## 3. Test all local erasures with all final decoders

Allow an arbitrary common trace-preserving quantum channel on $M$ with initially independent ancillary resources. Count every retained output of that channel as part of the new memory. Let $\eta$ be the trace distance between its two actual local output states. We impose no restriction on the subsequent measurement of the whole accessible result, including target spins, clock position and all apparatus correlations. It must be a single common decision rule.

On the ideal inputs the processed global distance equals the processed local distance, because the remainder is a common product factor. The latter is at most $\eta+2\delta$ by contraction and triangle inequalities from the actual inputs. Returning to actual global inputs costs at most another $2\delta$. Thus

$$
 \Pr(\mathrm{best\ decision})\le\min(1,(1+\eta+4\delta)/2).
$$

The decision inequality follows directly from the positive part of the difference of the two equally weighted density matrices. A local erase with $\eta=0$ leaves at most 78% success even with optimal use of any residual correlations. A 90% requirement forces $\eta\ge0.24$. The bound is conservative. The [six Lean checks](Witness.lean) establish the metric implication and numerical implications given their premises. The physical hypotheses, trace-distance facts and propagation estimate are written arguments.

## 4. What this adds and what it costs

The decisive distinction is encoded in a generator, with no initial record of its value in the spin states. A finite, time-independent interaction converts it into a locally necessary recorded distinction. A reader can be part of the dynamics it infers.

The link weights, programmed contacts, prepared pointer, uncorrelated initial mixture, terminal access interval and continuation criterion remain explicit inputs. A laboratory able to read the selector, exploit a preparation correlated with it, keep an uncounted copy or re-query the fields has changed the task. The result does not establish an observer-independent purpose for this bit. The bit matters to this physical decision.
