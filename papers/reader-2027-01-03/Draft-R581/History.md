# Comparing two local clocks at one meeting

**R581 · Daniel John Murray · Research draft**  
[Finite checks](history.py) · [Recorded output](history.txt) · [R580 label theorem](../Draft-R580/Labels.md) · [Two-speed control](../Draft-R580/Web.md)

Two benches prepare the same label. One carries a signal through its own sequence of operations. The other carries a physical sample of what that label looks like after its own sequence. At their meeting, compare the samples first and reveal the independent counters afterwards. Which pairs of counts can give *perfect* agreement?

We construct a finite joint state in which the comparison takes place at every possible pair of counts. There is no global tick and no preset ratio of the two counts. A sufficiently mixing run with an exact match on a short arithmetic sequence identifies **all perfectly matching count pairs** in the model. They form a subgroup when extended to signed counts. Only relative counts appear. A finite example with different individual generators shows how much can remain hidden.

These are conditional statements in finite complex quantum theory. They require a way to hold, move and compare the systems. This construction supplies a physical comparison for R580 and asks less of the clock calibration. It leaves the existence of reliable clock operations as a premise.

## 1. Carry the receiver's basis to the meeting

Use the two $n$-dimensional spaces, common label names, projectors $P_x,Q_x$ and local unitary updates $S,W$ of R580. Choose a sender basis vector $e$ under $P_x$. In the receiver's block of rank $r$ prepare the normalized antisymmetric state

$$
 w_x=f_1\wedge\cdots\wedge f_r,
$$

using any orthonormal basis of $Q_x$. This requires a common classical instruction for $x$ and independent preparation. No unknown signal is copied. The receiver advances each of its $r$ systems through $k$ applications of $W$. The sender applies $S$ locally $j$ times. A fixed, nonzero, completely positive trace-nonincreasing converter $\Phi$ accepts or rejects the signal before access to the probe, counter records or label. Its initial state and any side information must be independent of the settings. It can act on the signal itself.

On acceptance, test the converted signal together with the probe for **total antisymmetry**. The test is a fixed projector, realizable using the permutations of the $r+1$ systems. For one-dimensional labels it is the odd outcome of a swap test. There is no reversal of $W$ at the detector. Let $c_e(j,k)$ be the probability of an accepted click per attempt at this pair. Count rejected attempts separately. Write $\sigma=\Phi(S^j |e\rangle\langle e| S^{-j})$. Then

```math
 (r+1)c_e(j,k)
 =\mathrm{tr}\left[(I-W^kQ_xW^{-k})\,\sigma\right].
 \tag{1}
```

To see this, let $J$ include $\wedge^{r+1}\mathcal H$ isometrically in $\mathcal H\otimes\wedge^r\mathcal H$. It expands a determinant along its first slot with coefficient $1/\sqrt{r+1}$. On a signal vector $v$ and normalized probe $w$, $J^\dagger(v\otimes w)=v\wedge w/\sqrt{r+1}$. The squared wedge norm is exactly the part of $v$ outside the probe plane. Sum over the accepted branches. Changing basis within a block changes $w$ only by a phase. A click witnesses a mismatch. A single quiet trial is inconclusive.

**Optimality for this probe.** Allow one copy of this probe and a fixed effect $0\le D\le I$ on the signal and probe. Give the detector no other information about the plane. Require zero error on every in-plane signal for every possible $r$-plane. Positivity makes $D$ vanish on their span. A vector $y$ orthogonal to this span has multilinear form

$$
 \langle y, v_0\otimes(v_1\wedge\cdots\wedge v_r)\rangle
$$

vanishing whenever two arguments agree. If the last $r$ vectors are dependent the wedge is zero. Otherwise the wedge is proportional to the normalized plane probe. Polarizing a repeated argument gives antisymmetry in each pair. Thus the orthogonal complement is precisely the totally antisymmetric subspace, and $D\le JJ^\dagger$. Equation (1) attains the largest possible one-sided click effect under these restrictions. More probes, known planes or a calibrated inverse are different resources.

## 2. A finite static implementation

Let each local counter range from $0$ to $L-1$ with $L\ge2$. Make one working sector and one terminal sector for each pair $(j,k)$. These are tensor factors recording local counts and a contact bit. The square array below is an index set for joint records. It gives no distances or geometry to the physical lab.

* On a working edge incrementing $j$, apply $A=S\otimes I$.
* On a working edge incrementing $k$, apply $B=I\otimes\wedge^r W$.
* At **every** pair, attach a terminal sector by the same operation $C$. First dilate the converter to a unitary with an acceptance flag, environment and rejected branch. Then, only upon acceptance, flip a clean pointer controlled by $JJ^\dagger$. Retain the environment. Identity factors on unused registers are implicit throughout.

There are no further edges out of a terminal sector. For an oriented edge from $u$ to $v$ with operation $G_e$, impose the positive constraint

$$
 D_e=\langle v|\otimes I-\langle u|\otimes G_e,\qquad
 H=\sum_e w_eD_e^\dagger D_e,\qquad w_e>0.
$$

Write $|\psi\rangle$ for the chosen product preparation, including the clean flags. Since $AB=BA$, a normalized zero-energy state is

$$
 |\Psi\rangle=\frac1{L\sqrt2}\sum_{j,k=0}^{L-1}
 \left(|j,k,0\rangle\otimes A^jB^k|\psi\rangle+
 |j,k,1\rangle\otimes CA^jB^k|\psi\rangle\right).
 \tag{2}
$$

Each edge annihilates it separately. The two working paths around each elementary square agree. Working edges are independent of the remote count, and the contact operation ignores both counts. Connectivity makes the root vector determine every other component. The kernel contains one copy of the whole data space. **Input preparation is extra** and is not selected by $H$.

A terminal record has probability $1/2$. Conditional on terminal, every pair occurs with probability $1/L^2$ and the click frequency at each pair is (1). Varying all positive weights independently leaves these ideal predictions fixed. There is no synchronized advance hidden in (2). The state weights sectors equally, irrespective of how many paths lead to them.

A preparation procedure is to make two independent uniform count registers and apply the respective local controlled powers, using at most $L-1$ controlled updates on each bench. Store the earlier result, bring the systems together and apply $C$ controlled by a fresh equal-superposition bit. This needs local sequencing, a stable hold, a common contact and coherent access to the two receiver systems or sets of systems. A laboratory can instead draw classical independent counts and always perform the contact to reproduce the *conditional* statistics. Those statistics alone could never establish coherence of (2). A static constraint does not explain how a universe prepares its ground state.

**Cost of the constraint.** There are $2L^2$ sectors and $\binom nr$ probe dimensions in addition to the signal and ancillas. For unit weights, conjugate by the block diagonal unitary with blocks $A^j B^k$ and $CA^j B^k$. This gives the ordinary graph Laplacian tensored with the data identity. In a mode with eigenvalue $\lambda$ of the Cartesian product of two path Laplacians the remaining matrix is

```math
 \begin{pmatrix}\lambda+1&-1\\-1&1\end{pmatrix}.
```

Its two eigenvalues are $(\lambda+2\pm\sqrt{\lambda^2+4})/2$. The lower one increases with $\lambda$. The nonzero gap is therefore

$$
 \gamma=\frac{\lambda_1+2-\sqrt{\lambda_1^2+4}}{2},
 \qquad \lambda_1=4\sin^2\left(\frac{\pi}{2L}\right).
$$

General weights give a lower bound $(\min_e w_e)\gamma$ by positivity and the common kernel. Divide the expected constraint energy by this bound to bound weight outside the kernel. This check cannot certify the chosen input. Doubling the count range asymptotically quarters the unit-weight gap.

## 3. Recovering all exact matching counts

Call a pair *quiet* if $c_e(j,k)=0$ for every tested sender basis vector, across all labels. This refers to exact probabilities. Let $\mathcal A$ be the receiver block-diagonal algebra. Inspect any positive integer pair $(a,b)$ for which the following conditions hold.

1. The points $(ma,mb)$ for $0\le m\le h+1$ fit in the counters and are quiet.
2. The receiver independently satisfies $\bigcap_{m=0}^{h}W^{bm}\mathcal A W^{-bm}=\mathbb C I$.

**Theorem.** There is a label-preserving unitary $U$, a number $`0<p\le1`$ and a phase $z$ such that

$$
 \Phi(\rho)=pU\rho U^\dagger,\qquad US^aU^\dagger=zW^b.
$$

Moreover, at any counts $(j,k)$ the exact quiet condition is

$$
  US^jU^\dagger\ \sim\ W^k,
  \tag{3}
$$

where $\sim$ means equality up to phase. Extending the criterion to integer counts gives a subgroup of $\mathbb Z^2$. The finite apparatus samples its intersection with the counter ranges.

**Proof.** By (1) the hypotheses give exactly the [R580 tests](../Draft-R580/Labels.md) for the updates $S^a,W^b$. In brief, each accepted Kraus matrix $K$ gives $K_m=W^{-bm}KS^{am}$ mapping each sender block into the corresponding receiver block. For any two such matrices the products $K_mR_m^\dagger$ stay in $\mathcal A$. Mixing makes $KR^\dagger$ scalar, so a nonzero $R$ is proportional to a unitary in equal dimensions. All $K$ are proportional to it. Applying mixing to $R_{m+1}R_m^\dagger$ gives the displayed step relation. Now a quiet pair is equivalent to $W^{-k}US^jU^\dagger\in\mathcal A$. This product commutes with $W^b$ by the step relation, so it belongs to every algebra in the intersection and must be scalar. The converse follows directly. Equalities up to phase in (3) multiply and invert, proving the subgroup assertion. This argument requires no commutation of the two individual one-step updates.

Let $T$ be the least positive integer such that $W^T$ is scalar, or infinity if none exists. In row $j=ma$, the quiet counts are exactly $k\equiv mb\bmod T$, interpreted as equality for infinite $T$. Any other quiet pair $(a',b')$ obeys $W^{ba'-b'a}\sim I$. With infinite $T$ the ratio of counts is unique. With finite $T$ there can be aliases. The proof predicts rows beyond the observed window **under the same stationary update model**. A finite sample cannot rule out arbitrarily long periods or future changes of law.

## 4. How much timing must actually be communicated?

Reading both counters afterwards is one task. Choosing a matching receiver count before seeing the sender counter is another. Consider sender counts $j=ma$ with target $Z=mb\bmod T$ and prior $\pi$ on the distinct target values. Retain only targets reachable by the receiver. Suppose the only information about $Z$ available for selecting $k$ is a $d$-dimensional message, with no prior entanglement or correlated side information. In particular, the selector has no access to the payload. Then

```math
 \Pr(\text{quiet pair selected})\le\sum_{i=1}^{\min(d,|\mathrm{supp}\,\pi|)}\pi_i^\downarrow .
```

Indeed, group the measurement outcomes by their output residue and let $M_z$ be the effect for guessing $z$. The correct-guess probabilities $\mathrm{tr}(\rho_z M_z)$ are at most one and at most $`\mathrm{tr}\,M_z`$. Their sum is thus at most $d$. Allocate this budget first to the most probable targets. Orthogonal encodings of those targets attain the bound. For $R$ equiprobable targets an independent clock hits at most $1/R$, and perfect timely selection costs $R$ distinguishable message states. Reading both counters after contact and selecting rows in a table uses extra information. The bound concerns the selected *setting*, not the chance of silence in one noisy trial.

## 5. Tests that separate the possibilities

For two one-dimensional labels take $W$ to be a real rotation by $\pi/5$, $S=W^2$, $\Phi$ the identity and $L=5$. All entries of $W^2$ are nonzero, so $h=1$ suffices. For either input,

$$
 c_e(j,k)=\tfrac12\sin^2((2j-k)\pi/5).
$$

The quiet receiver counts are $0,2,4,1,3$ in order of sender count. The first three supply the arithmetic progression and the next two are predictions. Every wrong count gives at least $\tfrac12\sin^2(\pi/5)\approx0.172746$ click probability. Under this ideal wrong-setting alternative, 25 independent attempts at a fixed wrong pair all staying quiet have probability below 0.009. A physical trial would need a characterized false-click rate, a nonzero transfer check and a fresh test set after selecting candidate counts. No experimental runs are reported here.

Three limitations have different causes.

* **Aliasing.** Replacing $S$ by $W^7$ leaves the table identical. For a stronger example with three labels take $v=(1,1,1)/\sqrt3$, $w=(1,-1,0)/\sqrt2$, $S=I+(i-1)vv^\dagger$ and $W=S-2ww^\dagger$. Their common square $I-2vv^\dagger$ mixes in one sampled step. Yet $`|\mathrm{tr}\,S|=\sqrt5`$ and $`|\mathrm{tr}\,W|=1`$, so the individual steps have genuinely different spectra even up to phase. Agreement at every second event cannot certify equality of individual events.
* **Information leaking to the converter.** Given both counts, a converter in matching coordinates can use $K_{jk}=W^kS^{-j}$ and pass every pair for arbitrary steps. A meeting protocol needs isolation of the converter from the counters, probe, input settings and timing side channels. In the qubit negative control $S=HZ,\ W=H$ with the Hadamard $H$ and Pauli $Z$, direct conversion gives diagonal click rates $0,0,1/2$. The leaking strategy erases the discrepancy.
* **Time units.** Independent scalar phases of the two updates, local changes of coordinates with matching changes of preparations and converter, and positive constraint weights all preserve the count statistics. The table supplies no duration in seconds, no common energy scale and no comparison of the physical waiting times. Stable storage suppresses any influence of the earlier arm's waiting time by assumption. If it drifts, a different model is needed.

The [R580 two-speed observer](../Draft-R580/Web.md) can exchange records without this stronger test. Here the extra resources buy a comparison of sampled dynamics. They do not force every successful observer, interaction or carrier to share a common speed.

## 6. Reproduce

Run `python -B history.py` with Python 3 and NumPy. [The script](history.py) tests the projector on complex inputs with three accepted branches, constructs the 400-dimensional qubit constraint directly from its edges, checks the predicted gap and pointer probabilities, and tests the aliasing and information controls. The exhaustive timing search checks all 4,425 deterministic encoders of five targets into one through five code letters. See [recorded results](history.txt). Floating-point checks support the written arguments. This note has no separate Lean proof.

For related methods, [Breuckmann and Terhal](https://arxiv.org/abs/1311.6101) use local clocks in a circuit Hamiltonian. [Chefles, Andersson and Jex](https://arxiv.org/abs/quant-ph/0402125) study unambiguous quantum state comparison. The specific comparison here uses one supplied determinant state of a label plane.

