# Can a shared irregular bell reveal its own time law?

**Daniel John Murray · Bounded Observer · R389 · Written mathematical argument**

[Earlier comparison with a calibrated clock](../Draft-R388/Motion.md) · [Waiting for bells](../Draft-R376/Same.md) · [Calculations](noise.py) · [Output](noise.txt)

A bell rings without giving the elapsed time. Every instrument in the experiment hears the same bell. On the next interval the delay is drawn anew, with no known distribution and no known upper bound. Could this clock conceal a different law of motion?

**For nonperiodic observable motion, the ideal data below determine both the motion and the probability law of the gaps, up to a common choice of time unit and the previously identified hidden motions.** It is enough that some positive fraction of the gap law be nonatomic. Even a clock that mostly takes one fixed step can meet this condition. A periodic response loses the winding count. A clock supported on a time lattice can conceal different motions altogether.

There is a sharp resource limit. With just two kinds of four-level carrier there are examples in which *every* experiment with fewer than $2k$ carriers agrees for any number of bells, yet a single shared interval on $2k$ carriers separates the laws in probability. The integer $k$ can be arbitrarily large.

## 1. A finite observation before the general theorem

Use the [exchange readings of R388](../Draft-R388/Three.md). An exchange is a comparison of corresponding parts on two carriers. Its sign gives the symmetric or antisymmetric sector. Prepare two independent pairs of maximally mixed carriers, each pair of the same chosen design. Read the exchange sign at the start and again at the bell. Let $C_1,C_2$ be the products of the two signs on their respective pairs. Assume independent instruments and carriers, with no coupling to the bell except that it schedules the reading.

At a fixed delay $t$, with exchange operator $F$ and free evolution $U(t)$ on one pair, the conditional mean is

```math
q(t)=\mathrm{tr}_{\rm norm}\big(FU(t)^\dagger F U(t)\big).
```

The common random delay $T$ gives

$$
\mathbb E(C_1 C_2)-\mathbb E(C_1)\mathbb E(C_2)=\mathrm{Var}(q(T)).
$$

The covariance is zero if each pair receives an independently redrawn delay. Under fixed finite Hamiltonians, $q$ is real analytic. If the exchange changes at all, $q$ is nonconstant because $q(0)=1$ and $2-2q(t)$ is the squared normalized Hilbert–Schmidt distance from the initial exchange to the evolved one. Every level set is then countable. Any nonatomic component of the delay law gives a **strictly positive** covariance. A nonzero result tests against independent timing and independent errors. Other shared causes can imitate it.

For example use qubits with one generator $Z$ (the Pauli matrix) and the other zero. Then $q(t)=\cos^2 t$. For an exponential gap of rate one in these illustrative units, $\mathbb E C_1=3/5$, $\mathbb E C_1 C_2=41/85$ and the covariance is $52/425$. These numbers follow by integrating $\cos(\omega t)$ against $e^{-t}$ to give $1/(1+\omega^2)$. In groups of two fresh repeats, form $`(C_1-C'_1)(C_2-C'_2)/2`$. It lies in $[-2,2]$ and its mean is the covariance. Hoeffding's inequality gives 6,404 independent groups as a sufficient count for each one-sided error at most 5% at the midpoint between these two specified predictions. There is no uniform sample guarantee for arbitrarily small covariance.

## 2. Exact classification with unlabelled durations

Use the [full comparison model](../Draft-R388/Motion.md) on finite independent carriers, with a finite list of kinds. There is a fixed identification of parts across kinds. Between bells each kind evolves with a constant traceless Hermitian generator $H_\alpha$. Scalar energy offsets drop out. The observer has fresh independent maximally mixed carriers, coherent comparisons of paths using calibrated permutations of corresponding parts, and can measure the complex normalized overlap. This is more access than the sign test in section 1.

Replace every calibrated waiting time by the following rule. The gaps $T_1,T_2,\ldots$ are independent draws from an unknown law $\mu$ on strictly positive finite times. They are independent of the experiment. The same gap applies across all slots and both branches. All controls take place at the start or at numbered bells. A fresh trial starts a fresh sequence. The comparison device receives no elapsed time or hidden phase from the bell. Access means **all finite** numbers of slots and bells with exact outcome laws.

For each part $i$ and pair of kinds $\alpha,\beta$, define the Heisenberg exchange

$$
F_i^{\alpha\beta}(t)=e^{itJ_{\alpha\beta}(H)}F_i e^{-itJ_{\alpha\beta}(H)},\qquad
J_{\alpha\beta}(H)=H_\alpha\otimes1+1\otimes H_\beta .
$$

Write $X_H(t)$ for the tuple of all these matrices and $o=X_H(0)$. Distances use the sum of squared normalized Hilbert–Schmidt norms, followed by the square root. The curve is real analytic with constant speed because advancing time acts by a fixed unitary conjugation on each component. Its period group $`\Pi_H=\{t:X_H(t)=o\}`$ is closed and additive. Every such return is a period for the whole curve. A nonconstant curve has either $`\Pi_H=\{0\}`$ or $\Pi_H=p\mathbb Z$ with a least positive period $p$.

**Theorem.** Compare $(H,\mu)$ with $(G,\nu)$ under these assumptions. Suppose each gap law has a nonatomic component of positive mass. If $X_H$ is constant, equality of records is exactly constancy of $X_G$ as well. The gap laws are then unconstrained. Otherwise all comparison laws agree exactly when, after one common product change of internal bases, there is a real $a\ne0$ such that

$$
X_H(t)=X_G(a t)\quad\text{for every real }t,\qquad
\mathcal L(aT\bmod\Pi_G)=\mathcal L(T'\bmod\Pi_G),
\tag{1}
$$

where $T\sim\mu$, $T'\sim\nu$. For the trivial period group the equality is of ordinary real random variables in distribution. Positivity of gaps then forces $a>0$. For periodic motion (1) also permits a reversed orientation with the reflected wrapped law. The positive integer number of extra whole turns is invisible, as is the distinction between no extra turn and one or more.

The [generator theorem of R388](../Draft-R388/Motion.md#5-from-aligned-exchanges-to-the-generator) converts the first equality to $aG=H+D$ in the aligned basis. The tuple $D$ is a common one-body field whose repeated Lie brackets with $H$ remain common one-body fields. Thus the previously proved classification extends to irregular hidden gaps without a timestamp or a parametric noise model. There is still an underlying continuous duration in the hypotheses.

### Observe a sequence up to one common frame

Set $S_n=T_1+\cdots+T_n$ and $S_0=0$. For any finite list of indices, including repetitions, the observer can measure the expectation of

```math
\mathrm{tr}_{\rm norm}\left[\left(\bigotimes_j F_{i_j}^{\alpha_j\beta_j}(S_{n_j})\right)P\right]
```

using separate pairs, where $P$ independently permutes the copies of each part. Perform $P$ at the start in one branch, apply each chosen exchange at its bell and finish both branches at the same last bell. The interaction-picture derivation is [given in R388](../Draft-R388/Motion.md#4-necessity-beginning-with-the-actual-readout). These contractions span the invariant polynomials of a finite sequence of tuples under the simultaneous product basis change. Repetitions probe the **same** latent sequence in every factor. With fresh gaps for different factors, this step would fail.

The expected values determine the probability distribution of the sequence up to that one frame. Indeed, on any finite prefix the matrices lie in a compact set. Continuous invariant functions are uniformly approximated by ordinary polynomials in the real and imaginary entries averaged over the compact group. Hence their expectations are determined. For the infinite sequence use the compact product space of tuples of norm-bounded matrices. Continuous functions there are uniformly approximable by continuous functions of finite prefixes. Averaging these approximants over the same group gives the invariant version. Equality of expectations of continuous functions on the compact orbit space gives equality of orbit laws. This is an inference from all finite tests, with no requirement to observe an infinite run in the laboratory.

### Recover one step in the frame of the whole path

One random frame per trial might appear to erase the timing law. The following return argument fixes this. Along the model path put $X_n=X_H(S_n)$. Select successive, strictly increasing indices $n_j$ by taking the first next visit with $`\|X_{n_j}-o\|<1/j`$. Almost surely all these indices exist.

To prove this, take the compact closure of the semigroup of advance operators generated by times in the support of $\mu$, including the identity. This is a group. For any of its elements compactness gives positive powers tending to the identity, by taking differences of two increasingly close powers. The inverse is a limit of nonnegative powers. From any point of the group a finite product of supported advances therefore brings it arbitrarily close to the identity. Even when already close, one can require at least one step by first appending any supported step. Continuity gives an open neighbourhood of starting points and positive probability for the corresponding block of random gaps. At fixed tolerance a finite subcover gives a common maximum block length and a positive minimum probability of a visit **within** a block. Iterating this lower bound makes an infinite avoidance probability zero. Repeat at the countably many tolerances.

The gaps $T_{n_j+1}$ are independent with law $\mu$. Each index uses only past gaps, and earlier selected gaps have been observed by that index. Conditioning on the possible integer values of the stopping index proves independence of its next gap from its past. Moreover

```math
\|X_{n_j+1}-X_H(T_{n_j+1})\|=\|X_{n_j}-o\|<1/j .
```

Consequently the empirical law of the observed successors $X_{n_j+1}$ converges weakly almost surely to the law of $X_H(T)$. Apply the strong law to a countable dense family of continuous test functions on the compact set, using uniform continuity to remove the errors. The selection rule is invariant under common product changes of basis since they fix $o$. The successor law transforms by that same change of basis.

Take typical paths of both models in one and the same orbit. Such a pair exists. In each model choose a compact subset of the probability-one set just constructed with probability greater than one half, using regularity on compact metric sequence space. Their compact images in the common orbit space have overlapping probability. Aligned by a single product unitary, the two paths have identical selected successors. Thus the laws of $X_H(T)$ and $X_G(T')$ in that frame agree. This use of the infinite-path law avoids any assumption of a repeatable realization of the same random gap.

### Why two analytic motions must coincide up to scale

A nonconstant analytic curve here has nonzero constant speed, so a point has at most countably many preimages. Its one-step law has a nonatomic part and cannot equal the law of a constant curve. In the nonconstant case the common law is supported with probability one on the intersection of the two images, since each image is a countable union of compact arcs. That intersection contains uncountably many points. Some bounded closed pair of time intervals already contains infinitely many distinct coincidences. Take a sequence of coincidences with times converging to $`t_*,u_*`$.

Choose a real linear functional with nonzero derivative on both curves at these times. Such a choice avoids two proper hyperplanes. Each projected curve has a local analytic inverse. Equating the projections gives a local analytic function $u=f(t)$. All coordinates of $X_H(t)-X_G(f(t))$ vanish on the accumulating sequence and hence on an interval. Constant positive speeds imply $|f'|$ is constant there. On a connected neighbourhood its sign is fixed, so $f(t)=a t+b$ with $a\ne0$. Analytic continuation on the real line extends the identity everywhere. At $t=0$ both curves start at $o$, forcing $b\in\Pi_G$. This gives the first half of (1).

The induced map from time modulo $\Pi_G$ into the image is injective. In the periodic case it has continuous inverse on that image by compactness. In the nonperiodic case restrict to successive compact intervals to get a measurable inverse, even if the image is dense in a larger set. Equality of the one-step image laws therefore gives the second half of (1).

Conversely independent increments with the same projected law in (1) yield the same joint trajectories at all numbered bells. Every allowed permutation factors into exchanges. In the interaction picture every word is a product of the corresponding evolved exchanges. Thus the full comparison statistics agree, including conditional probabilities in finite adaptive trials. This proves the theorem.

## 3. A sharp ceiling for an observer with limited copies

No fixed bound on the number of carriers suffices for all these systems, even if there are two kinds, both four-dimensional, the delay is continuously distributed on a bounded interval, and both observable motions are nonperiodic.

Fix an integer $k\ge2$. One kind is idle. The other has generator

$$
H_b=\mathrm{diag}(0,1,b,\sqrt2),\qquad b=k\ \text{or}\ k+1 .
$$

Scalar offsets may be subtracted. Each carrier is one exchangeable part. Comparing the moving and idle kinds sees relative phases at both 1 and $\sqrt2$, so there is no nonzero period. The candidates have different ratios of adjacent spectral gaps.

Use the **same** waiting law for both. Take a sum of independent positive uniform variables, one on $(0,2\pi)$ and one on $(0,2\pi/|q+d\sqrt2|)$ for every integer $|q|\le2k(k+1)$ and $1\le d\le2k$. This is a single random gap, redrawn independently at each bell. Its characteristic function vanishes at every nonzero frequency $q+d\sqrt2$ in these bounds, also for negative $d$ by symmetry of the zero set. At least one summand averages a whole turn.

Use at most $2k-1$ carrier slots in total, with fixed kinds. Start maximally mixed and permit the exchange controls, path memories, projective exchange readings and classical feedback. No store of carrier labels outside the counted slots is available. Every populated matrix element between basis words has the same overall multiplicity of each of the four letters on its two sides. This holds initially and survives permutations, measurement and all diagonal evolution. A common waiting interval on the moving slots acts on that element by a random phase of frequency $x+b y+z\sqrt2$, where $x,y,z$ are the differences of counts of the three nonzero letters on those slots. The idle slots must supply exactly the opposite count differences.

Averaging at a bell therefore gives zero unless $z=0$ and $x+b y=0$. The bounds used to define the waiting law cover all these frequencies for up to $2k$ carriers. A difference between the candidates requires $y\ne0$ and hence $|x|\ge k$. This needs at least $k$ moving slots and at least $k$ idle slots. With fewer, the averaged evolution agrees on every accessible matrix element. Fresh independent gaps allow this average at every step, so no number of bells helps.

At $2k$ carriers, arrange $k$ moving-idle pairs. At the start and first bell record the exchange signs on every pair. The mean of the product of the $k$ sign comparisons is

$$
\mathbb E\left|\frac{1+e^{iT}+e^{ibT}+e^{i\sqrt2 T}}4\right|^{2k}.
$$

Expand into pairs of length-$`k`$ words. Only equal total energies survive. The extra coincidences at $b=k$ consist of $k$ copies of the unit letter on one side versus a single letter of energy $k$ and $k-1$ zeros on the other. Either side can come first, with $k$ choices for the single letter. The mean difference is exactly $2k/16^k$. For $k=2$ it is $1/64$. This proves the sharp threshold for this family. At threshold the gap can be very small. Identifiability is a different question from affordable precision. The example also leaves room for stronger results with a specified time-bandwidth promise.

## 4. What remains hidden

* **Lattice bells.** With gaps taking integer values, replacing the energy 2 by $2+2\pi$ in $\mathrm{diag}(0,1,2,\sqrt2)$ leaves every sampled unitary unchanged, even with unlimited copies. Both underlying observable motions against the idle kind are nonperiodic. This shows the need for a sampling hypothesis in a uniform result.
* **Whole turns.** In a periodic system the same rule applies after arbitrary positive whole periods are added independently to the gaps. Reversing the generator and reflecting each gap modulo the period also gives the same exchange trajectory at the bells. The fully unobserved case is more severe. If every exchange is constant, all the allowed experiments are independent of the gaps.
* **Physical source of randomness.** A fixed unit interval with all generators multiplied by the same fresh positive random number at each step reproduces the random-gap model exactly. The theorem presupposes time-independent generators. Exchange data alone cannot tell these two descriptions apart if common fluctuations in the matter dynamics are also allowed.
* **Access.** Perfect sharing of the random time, identifiable copies, a working comparison device and unrestricted finite repetition all enter the argument. Recovering a law in the model says nothing about the cost of supplying those resources. No single trial recovers an absolute time or the unobserved duration that actually elapsed.

The [calculation](noise.py) checks the rational example, the integer-gap alternative and the exact carrier thresholds and moment differences for $2\le k\le9$. It also illustrates the return argument on a two-frequency orbit. The last illustration uses simulated latent phases directly at a fixed tolerance. It keeps the first 50,000 steps and the extension to 200,000, with fluctuations in the selected sample. It is neither a measured trajectory nor a test of the general theorem.

For related questions see [irregular sampling and higher-order spectral information](https://www.sciencedirect.com/science/article/abs/pii/S016516849700220X) and [quantum synchronization without a shared phase reference](https://www.nature.com/articles/s41534-018-0090-2). The timing and access models differ. This argument builds on the [finite exchange invariants](../Draft-R388/Motion.md) and [earlier event-clock comparisons](../Draft-R376/Same.md). The classification is a written proof for review. No priority claim, formal verification or laboratory result is asserted.
