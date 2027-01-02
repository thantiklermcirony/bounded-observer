# A speed limit for a necessary record

**Bounded Observer R588 · Joint result connecting [Memory](Memory.md) and [Metric](Metric.md)**  
[Independent channel and propagation checks](horizon.py) · [Transcript](horizon.txt)

A fast mathematical wave is different from a usable record. Suppose a machine must answer a fresh test using information it received earlier at another location. It either continues or is cut off. We can give the **exact greatest possible continuation probability** in the following model. It uses the same one-particle motion that enters the cone calculation. The answer counts the runs in which the particle never arrives.

## 1. The model and the experiment

A fair binary cue $a=\pm1$ leaves a single memory qubit in one of two states $\mu_a$ of trace distance $`d=\tfrac12\|\mu_+-\mu_-\|_1`$. No other input available to the sender or receiver carries the cue. They have no shared ancillary correlations or side channel. A comparator stores the answer in isolation. Only after the receiver has irrevocably produced a bit does the comparator test it. The apparatus is enabled for one further operation precisely on agreement. If this gate is absent the result describes a communication experiment alone.

The experimenter can operate locally on the qubit before dispatch. The same trace-preserving channel must be used for both cues, with no output leaked into the trip other than the resulting qubit. Require the residual distance to be at most $\eta$. The sender encodes in exactly one excitation supported on a specified subspace $S$, with $\dim S\ge2$, and no input-dependent environment elsewhere. Allow arbitrary isometric encoding of the qubit into $S$. The one-particle evolution $U(t)$ is fixed. The receiver controls the modes $R$, can distinguish their vacuum, and must always return an answer. All other modes are inaccessible. Let

```math
 T=P_R U(t)|_S,\qquad p=\|T\|_{\rm op}^2 .
```

**Theorem.** The optimum over the allowed operations, senders and receivers is

```math
 \boxed{Q_\eta=\tfrac12(1+p\,\min(d,\eta)),\qquad
 Q_{\rm live}=\tfrac12(1+p d).}
```

The same calibrated encoding and receiver achieve both maxima. Thus exact erasure forces the score to $1/2$. At a required score $\tau>1/2$ the smallest possible residual distinguishability is $(2\tau-1)/p$, provided $p d\ge2\tau-1$. Otherwise the task is impossible even with the record intact. Here $Q_{\rm live}$ refers to the optimal intact design. A fixed suboptimal apparatus can always do worse. Unlike the general correlated apparatus in [Memory](Memory.md), the conditional remainder of the **transmission** is independent of the cue. The later comparator retains its own copy for scoring alone.

### Proof

For one excitation the reduced channel on accessible modes is

```math
 \Phi(\rho)=T\rho T^\dagger\oplus \mathrm{Tr}[(I-T^\dagger T)\rho]\,|\emptyset\rangle\langle\emptyset|.
```

The two outcomes occupy different excitation sectors in the environment, so the coherence between the accessible branch and the lost branch vanishes on restriction. For $p>0$ write this as $p$ times the same channel with $T/\sqrt p$ plus $1-p$ times a fixed vacuum output. By trace-distance contraction, accessible distinguishability is at most $p\min(d,\eta)$. If $p=0$ both outputs coincide. For a fair bit, the maximum success is one half plus half the accessible trace distance. This follows by projecting onto the positive part of the state difference.

For attainment, encode the positive and negative eigenvectors of the input state difference into the first two right singular vectors of $T$. The outputs on arrival are orthogonal, allowing the second to vanish. Answer plus only on the first left singular vector and minus otherwise, **including on vacuum**. The difference of the two probabilities of plus is exactly $pd$. If $d>\eta$, mixing the identity with a fixed replacement in proportion $\eta/d$ for the identity scales the difference by $\eta/d$. This proves all statements, including attainability with a single receiver. The lower singular value need not equal the upper. Postselection would have changed the question.

### An adaptive machine with more than one checkpoint

At successive checkpoints allow a fresh isometric encoding of the current two-state distinction, with no other cue-bearing route. A lost excitation still generates a binary answer. Record the optimal binary result in a fresh qubit for the next stage. The output distinction at each stage is bounded by the incoming distance times $p_j$ and the procedure above reaches it. After $m$ stages the distinction can equal $d\prod_j p_j$. At a specified intermediate stop the necessary residual distance is at least $(2\tau-1)/\prod_{\rm remaining}p_j$. No earlier transcript may reach a later receiver except through that stop. These are sustained performance constraints in a stipulated apparatus. They do not derive the appearance of self-maintaining life.

## 2. Turning the threshold into a cone

Assume the translation-invariant staggered model certified under the hypotheses of [Metric, sections 1–4](Metric.md). Use the infinite lattice, a nonzero real direction covector $u$, and a source restricted to $u\cdot x\le0$. The receiver has $u\cdot x\ge vt$. Finite subregions may be used. The exponential estimate there bounds $p$ **uniformly over all encodings**. For $g=2\tau-1>0$ and $d'=\min(d,\eta)>0$, a necessary condition is

$$
 v\le\frac{1}{\theta}\sqrt{\sum_i c_i^2 \sinh^2(\theta h u_i)/h^2}
       +\frac{\log(d'/g)}{2\theta t}
 \qquad(\theta>0).
$$

If $`d'<g`$ the task has already failed. For any fixed $v>\sqrt{\sum_i c_i^2u_i^2}$ choose sufficiently small $\theta>0$ at fixed spacing $h$. The success advantage over a coin toss vanishes exponentially with $t$. This is an outer bound. At finite spacing a massive particle can have lower limiting speed.

**Converse for the scaling limit.** For any $1/2<\tau<(1+d')/2$, the supremum of sustainable normal speeds approaches

$$
 c(u)=\sqrt{\sum_i c_i^2 u_i^2}
$$

as $h\to0$ at bounded mass and positive limiting speeds. Here sustainability at a given spacing means achieving the target at arbitrarily large times with allowed source and receiver regions. Take time large at each fixed spacing. No assertion about fixed microscopic windows or a single compact sample is needed.

For $`v<c(u)`$ choose a fixed large momentum $P u$ and then a small enough $h$ that the positive band in Metric has a smooth patch with normal group velocity greater than $v+\epsilon$ for some $\epsilon>0$. This follows by differentiating the displayed dispersion there. Choose a normalized smooth momentum packet inside that patch in a smooth positive-energy eigenvector. In the folded lattice Fourier basis, position divided by time converges on that packet in mean square to group velocity in the following sense. Acting by the position derivative on $e^{-itE(k)}f(k)$ gives $t\nabla E(k)$ times the evolved packet plus a term of norm bounded independently of $t$. For a direct tail proof choose the patch so the normal velocities differ from their central value $`v_*`$ by less than $\delta$, with $`v_*>v+2\epsilon`$. Chebyshev bounds the mass below $vt$ by $`(\delta+O(1/t))^2/(v_*-v)^2`$. The folded basis can contribute bounded cell offsets, harmless here. Make $\delta$ small. By norm approximation truncate the initial packet to finite support and translate it by whole parity cells into the sending half-space. This changes the tail by an arbitrarily small error and a fixed displacement. At each time the target can likewise be truncated to a sufficiently large finite region. Thus $p$ can approach one as closely as needed, even though the threshold is defined on the complete record, including loss. The upper and lower bounds prove the stated limiting speed. The same argument at fixed spacing gives the lower bound for any occupied smooth band patch.

Equivalently, the null cone in the conditional continuum model is also the limiting boundary for keeping any fixed nontrivial advantage from this specific memory. This identifies a meaning of the cone from **performance**. The graph, finite quantum dynamics, one-excitation restriction, controllability of the windows, repeatability, comparison protocol and the metric model's premises are indispensable. A transmitted signal, an observer and the surrounding world have not all been derived from a single axiom.

## 3. A finite test using only arrival counts

No inverse time or measurement of complex probability amplitudes is needed to calibrate $p$. For each normalized launch $\psi$ the probability of any arrival is $\langle\psi,G\psi\rangle$ with $G=T^\dagger T$. On a sending space of dimension $s$, using the basis vectors and their balanced pair superpositions with relative phases 0 and $\pi/2$ gives all of $G$ by $s^2$ probabilities. Its top eigenvalue is $p$. The [direct check](horizon.txt) used 160 different unitaries, including cases with only one receiving mode, 640 optimal comparisons and 2,560 alternative encoders.

Often a yes or no is enough. For **any** chosen launch $\psi$ and a second experiment selecting a uniformly random basis launch,

```math
 P_{\psi}\ \le\ p\ \le\mathrm{Tr}\,G=s P_{\rm random}.
```

The first inequality can certify that some encoding exists. It need not exhibit the optimal decoder. The second can rule out **all** allowed encodings even when one has tried very few.

### A fixed design

Take 176 sites numbered $-64$ through $111$, open ends, $H_{x+1,x}=i/2$, reverse adjoint, onsite $(-1)^x m$. Send from the 16 sites $-15$ through $0$, wait 45, and collect anywhere from site 34 through 111. Use $d=0.8$ and require $\tau=0.75$, so $p\ge5/8$ is necessary and sufficient. Compare $m=0$ with $m=0.35$ without changing the graph, the hopping probabilities at second order or the interventions.

| Mass parameter | Best arrival $p$ | Optimal intact score | Residual distinction required |
|---:|---:|---:|---|
| 0 | 0.995945 | 0.898378 | 0.50204 |
| 0.35 | 0.032016 | 0.512806 | Impossible even with intact cue |

The rounded optima come from direct singular values. The following acceptance rules are independently supported by [integer arithmetic](arrival.py) and [exact binomial checks](arrival.txt).

* For the lower bound, launch an equal coherent superposition of the ten sites $-9,\ldots,0$ with all coefficients positive. Certify feasibility on **at least 51 arrivals in 64 trials**.
* For the upper bound, choose one of all sixteen sites uniformly and independently on each trial. Certify impossibility on **at most 3 arrivals in 300 trials**.
* If both tests fire, treat the results as conflicting and withhold a conclusion. If neither fires, leave the result unresolved. Run both tests with independently prepared trials under a fixed drift. Do not force every outcome to have a verdict.

For any such one-particle channel, under $p\le5/8$ the lower test has false-positive probability at most 0.002444. Under $p\ge5/8$ the upper test has false-negative probability at most 0.002488. The sum is below 0.00494. In particular the test allows unanticipated generators, provided the channel and window assumptions hold. This error guarantee concerns the calibration question. It does not independently verify $d$, the isolation of the cue, the ability to synthesize arbitrary encoders or the comparator's physical function.

At zero mass the coherent launch succeeds with probability above 0.894. At mass 0.35 the randomized launch succeeds with probability below 0.00234. The corresponding chance that the procedure fails to issue the correct certificate, including conflicts, is at most 0.008904 for either named model. The probability bounds use integer columns of the degree-256 exponential polynomial. The norm of $45H$ is below 61 by the row and column sums. The integral Taylor remainder for unitary motion has norm at most $61^{257}/257!$, so the probability truncation error is below $10^{-49}$. All counts in this plan are **proposed decision thresholds**, with no hardware trials implied.
