# Why choosing times at random is insufficient by itself

**Daniel John Murray · Bounded Observer R409 · 30 December 2026 · Written proof for review**

[Calculation](pulse.py) · [Output](pulse.txt) · [A stronger return experiment](Random.md) · [Earlier fixed samples](../Draft-R408/Interval.md)

## 1. What is at stake

An observer may select real times continuously, keep an entangled reference, read a qubit, act on it and use the result to decide how long to wait. Does any finite protocol of this kind reliably certify the absence of a hidden reset and return anywhere inside an interval?

**No, without a uniform restriction on the unseen dynamics.** Let the baseline be any finite, closed, time-independent Hamiltonian model with a visible qubit and a common independent environment preparation. Fix an open interval of positive times. For any such observer protocol and any $\epsilon>0$ there is another finite, closed, time-independent model with the following properties.

1. The overall accessible records differ by less than $\epsilon$ in trace distance, including the full classical transcript and any retained quantum state.
2. Inside the interval the second device has two uninterrupted snapshots, a pure reset followed by a perfect identity channel. This pair rules out a classical memory explanation of the [specified kind](../Draft-R407/Hierarchy.md).
3. In the [R408 example](../Draft-R408/Reserve.md) the alternate device can agree **exactly** at all four designated times for every input, while hiding the pair between the first two. The first device admits a classical explanation for every pair and triple in its observation interval.

The protocol can vary the input, use any finite auxiliary system and arbitrary instruments on the visible system, and restart with fresh hidden preparations. Durations may depend on classical records and private randomness. The experiment has a finite number of contacts or terminates almost surely on the baseline. Waiting times can be arbitrarily long. There is no direct measurement or control of the hidden system. Section 5 includes continuous visible controls with a finite total interaction cost.

The alternative can depend on the protocol. This is a uniform impossibility result over a family of devices. Once the alternative is specified, the two special times are easy to query. The theorem does not give one pair of devices indistinguishable by all experiments.

## 2. Many possible hiding places

Take a period $P$ longer than the right endpoint, reducing to a finite subinterval if needed. For $N\ge2$, put
$$
 d(t)=N^{-1/2}\sum_{j=0}^{N-1}e^{-2\pi ijt/P}|j\rangle,
 \qquad c(t)=d(t)\otimes d(t),\qquad s_j=jP/N .
$$
The $d(s_j)$ are an orthonormal basis, and $c(s_j)$ are orthonormal. The useful identity holds at **every** time,
$$
 \sum_j|\langle c(s_j),c(t)\rangle|
 =\sum_j|\langle d(s_j),d(t)\rangle|^2=1.
$$
Two identical clocks convert a sum of squared overlaps into an absolute sum, needed for coherent interventions. They can occupy just $2N-1$ levels by grouping equal total energies and retaining the normalized projection of $c(0)$ in each sector. Their spectral width is $4\pi(N-1)/P$.

Take $M$ disjoint ordered pairs of grid positions $(a_j,b_j)$ strictly inside the desired interval. Here the letters denote times, each $`a_j<b_j`$. We can make $M$ arbitrarily large by increasing $N$. For the R408 knots choose $P=\pi$, $N$ divisible by 60, and take the pairs in the first gap, excluding the knots. Define
$$
 w_j(t)=|\langle c(a_j),c(t)\rangle|+|\langle c(b_j),c(t)\rangle| .
$$
Disjointness implies $\sum_j w_j(t)\le1$ pointwise, even at times outside the original interval.

## 3. One fixed Hamiltonian per alternative

Write $H$ for the baseline on the qubit and its original environment. Add the clock and an idle blank qubit in state zero. Call the total free generator $G$. On clock position $c(a_j)$ let $V_j$ swap the visible qubit with the blank. On $c(b_j)$ let it apply $e^{+iHb_j}$ to the original system. Use identity on the orthogonal complement. The fixed Hamiltonian of alternative $j$ is
$$
 H_j=V_j G V_j^\dagger .
$$
The launch clock is orthogonal to both control positions. Thus $V_j^\dagger$ fixes the launch. On an uninterrupted run at time $a_j$ the qubit is reset to zero. At $b_j$ the free evolution on the original system is exactly canceled. These are separate launches. Every other grid time modulo $P$ has the original channel. At a pure reset every branch of a classical instrument has the same output line. Only a label could transmit input dependence. Preparing from a label cannot restore a Bell pair with a retained reference.

## 4. Why feedback cannot force the hidden pair into view

Include the free extra registers in the baseline. At each absolute age $t$ in a launch, conditional on any baseline history, the clock is still a product factor $c(t)$ and the blank is untouched. Applying $V_j$ or $V_j^\dagger$ to such a baseline state changes it by trace distance at most $2w_j(t)$. Indeed purify the rest. The norm change is at most twice the norm in the two controlled sectors, bounded by twice the sum of their amplitudes. Discarding a purification cannot increase trace distance.

For a wait from age $s$ to $t$, compare the propagators on **the baseline state**. Insert the free evolution between the two conjugations and use the triangle inequality. The extra error is at most $2w_j(s)+2w_j(t)$. We do not need the modified clock to remain a product after intervention.

Use trace distance on the joint state of the classical transcript and the quantum systems, including hidden registers during the proof. At each step applying the alternative's controlled operation to the two incoming states cannot increase their existing distance. Comparing the operations on the baseline state alone therefore adds the preceding error averaged over **baseline** histories. A common instrument, including its label and any private randomness, is trace preserving on the sum of branches and is contractive. Thus by induction, writing $t_\ell$ for ages just before contacts including readout,

```math
 D_j\le4\,\mathbb E_0\sum_\ell w_j(t_\ell),
 \qquad \sum_{j=1}^M D_j\le4\,\mathbb E_0 K .
```

Here $K$ is the contact count. Each endpoint occurs at most twice, and $w_j(0)=0$ at every restart. The same argument integrates over continuous records since the observer applies the same kernel conditionally on each transcript. Keep all success and abort flags. The bound concerns unconditional experiments, with no free conditioning on rare events.

For at most $`K_*`$ contacts some $`D_j\le4K_*/M`$. For almost sure termination truncate after $`K_*`$ contacts with an unfinished flag of baseline probability $\delta$. The final distance is at most the truncated distance plus $\delta$. Indeed unfinished masses $p,q$ can contribute at most $p+q$ to the trace norm after continuation in place of the $|p-q|$ counted under truncation. The excess in half norm is at most $\min(p,q)\le p=\delta$. This permits nontermination on the alternative to be separately recorded. Choose the cutoff first and $M$ second. A finite mean permits the expected-cost bound by taking the cutoff to infinity.

If a protocol accepts the good baseline with probability $p$, a bad alternative is accepted with probability at least $p-\epsilon$. No uniform small false-certification probability can coexist with high power. Distinguishing **every** alternative with advantage at least $b$ in an acceptance probability requires expected baseline contact count at least $Mb/4$ for this family.

## 5. The sharper contact price and continuous probes

Transform the alternative state by $V_j^\dagger$ throughout each launch. The free evolution is now exactly the baseline. Realize every instrument by a visible isometry $A$ writing its results into a private memory, then read or discard the relevant registers. A final visible quantum state to be retained is swapped into private memory as one contact. The inaccessible device can be discarded at the end in either frame. $V_j$ never acts on the private memory between contacts.

In this frame the alternative uses $V_j^\dagger A V_j$. On the baseline input the difference from $A$ vanishes off the two clock positions, and on each selected position it is the difference of isometries, with norm at most two. The error at the contact is at most $2w_j(t)$, improving the bound in section 4. This works also for isometries into larger private registers, extending the frame by identities. Recording an outcome and conditioning on it uses a common operation on the private memory.

A continuous visible coupling $B(t)$ between device and observer can be included on a segment. In the same frame its difference is $V_j^\dagger B(t)V_j-B(t)$. Acting on the baseline state vector it has norm at most $`2\|B(t)\|w_j(t)`$ by the same two-sector calculation. The baseline clock remains a product even in the presence of this continuous coupling. Integrate the difference of the propagators by differentiating the product of the alternative evolution from $t$ to the end and the baseline evolution up to $t$. Unitarity bounds the error by the integral of this norm. Conditional controls chosen by completed classical records satisfy the same branchwise estimate. Thus for bounded piecewise continuous couplings with finite expected action, in units $\hbar=1$,

```math
 \boxed{\sum_j D_j\le 2\,\mathbb E_0\left(K+\int\|B(t)\|\,dt\right).}
```

A Hamiltonian solely on the private memory commutes with the frame and can be omitted from the price. An ideal contact counted in $K$ need not also be billed as continuous action. Continuous monitoring involving an unbounded field coupling would require its own analysis.

## 6. The linear scaling is attainable on this family

In R408, at any candidate return time $b_j$ in the first gap the Bell return probability on the baseline is below $0.51$. Indeed each active component is a measurement followed by preparation, hence gives at most $1/2$ on a Bell test. The idle weight is below $0.007$. On alternative $j$ the probability at $b_j$ is one.

For known candidate positions test each return time on new independent launches until the first failure, then move on. Declare the baseline only after seeing a failure at every position. An alternative can never receive this declaration. On the baseline each search has expected length at most $1/0.49$ by the geometric series. For any $0<\delta<1$ stop after $\lceil M/(0.49\delta)\rceil$ total trials and declare an alternative if unfinished. Markov's inequality bounds the baseline error by $\delta$. A fresh test costs a constant number of contacts. At fixed error, the worst-case number of contacts therefore scales linearly with the number of possible hiding places in this known family. This does not give a procedure for an unknown list without further restrictions.

The [numerical check](pulse.py) evolves the real and modified joint models on synthetic inputs, including intervening gates and a coherent meter. It checks the conservative endpoint estimate. The bounds for arbitrary feedback and continuous probes are written proofs. No physical experiment was run. See [prior work](Context.md).
