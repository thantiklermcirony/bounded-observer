# What can a local observer certify without seeing the hidden memory?

**Daniel John Murray · Bounded Observer R404 · 30 December 2026 · Working mathematical result**

[Four visits](Four.md) · [Hidden ambiguity](Filter.md) · [Synthetic tests](port.py) · [Output](port.txt) · [Formal arithmetic](Port.lean)

The calculation in [Four](Four.md) needs a comparison of entire systems. Here the observer has a different capability. At a randomly chosen visit the observer can **replace just the accessible two-level system**, leave all the hidden memory in place and check one more successful response. Three choices of input suffice. The accessible part can be certified to rotate even when a hidden clock changes the probability of continuation. A test with errors also gives sharp limits for prediction.

## 1. Experiment and assumptions

Take a visible qubit $A$ and arbitrary finite hidden system $H$. A single completely positive trace-nonincreasing map $\mathcal T$ describes each successful continuation. Write it as a contraction $V:A\otimes H\to A\otimes H\otimes E$ followed by discarding $E$. Retain all memory of controllers that can influence later responses in $H$. Fresh environments never return. Let $U$ be the proposed real rotation on $A$, for example the rotation by $\theta/2$ with $\cos\theta=-1/3$ from [R403](../Draft-R403/Mode.md). Launch in a real pure state $v$ times a hidden density matrix. Define

```math
 X_t=\mathcal T^t(X_0),\quad \tau_t=\mathrm{Tr}_A X_t,\qquad
 v_t=U^t v .
```

The surviving density matrices are unnormalized. The inputs are three calibrated real directions $x_j=(\cos(j\pi/3),\sin(j\pi/3))$, $j=0,1,2$. Their projectors are equally spaced on a great circle. Use a new launch for each attempt.

1. Choose age $t$ independently with probabilities $w_t$. Allow $t$ uninterrupted successful continuations. An early termination is counted, with zero wrong-output indicator.
2. Discard $A$ and insert $x_j$ chosen uniformly and independently. This must leave the hidden marginal exactly $\tau_t$. For instance an independent preparation and a trusted exchange of **only** $A$ would suffice. Neither the choice nor a flag announcing the test may reach the device by another route.
3. Attempt one continuation. On success measure the visible projector onto $Ux_j$. Score one for its orthogonal outcome. Score zero for the expected outcome or termination. Record survival separately, since a device that always stops can have zero discrepancy.

Let $p_t$ denote the mean wrong-output indicator at fixed requested age $t$, including all losses. Write $p=\sum_t w_t p_t$. A constant independent stopping chance $1-r$ at each boundary implements $w_t=(1-r)r^t$ without counting elapsed turns, for $`0<r<1`$. The expected number of ordinary continuations requested is $r/(1-r)$ before accounting for early exits. There is no uniform maximum. This introduces an independent choice and a calibrated operation. Deriving them inside a closed world is a separate question.

## 2. Exact conclusion

**If $w_t>0$ at every age and $p=0$, there is one contraction $B:K\to K\otimes E$ with**

```math
 V|_{A\otimes K}=U\otimes B,\qquad
 K=\mathrm{span}_{t\ge0}\mathrm{supp}\,\tau_t .
```

The statement covers all inputs in this product space, including states entangled with a reference. It identifies an autonomous visible rotation on successful continuation for product launches. For entangled inputs a hidden filter can still select a different visible ensemble. There is no claim that $B^\dagger B$ equals a scalar. For example a hidden shift with a different attenuation at each site passes the visible test.

**Proof.** Write, in the visible basis,

```math
 (U^\dagger\otimes I)V =
 \begin{pmatrix}B+C&D-F\\D+F&B-C\end{pmatrix}.
```

Here $B$ is the average of two diagonal contractions and is contractive. For a real direction at angle $\alpha$ the block taking the input to its perpendicular after undoing the rotation is
$$
 R_\alpha=F+\cos(2\alpha)D-\sin(2\alpha)C .
$$
Use $`\|M\|_t^2=\mathrm{Tr}(M\tau_t M^\dagger)`$. Averaging the three tests cancels every cross term and gives

```math
 p_t=\|F\|_t^2+\tfrac12(\|D\|_t^2+\|C\|_t^2). \tag{1}
```

Zero discrepancy therefore makes $F,D,C$ vanish on every tested hidden support. The visible factorization follows on their span. For full age support the actual recursion from the product launch gives $X_t=|v_t\rangle\langle v_t|\otimes\tau_t$ and $`\tau_{t+1}=\mathrm{Tr}_E B\tau_t B^\dagger`$. Each environment component of $B$ maps the support at age $t$ into the next support. Thus $B$ stays in $K\otimes E$ as claimed.

**Sharp finite age cutoff.** If $\dim H\le d$ and $`\mathrm{rank}\,\tau_0=k`$, it suffices to sample ages $0,\ldots,d-k$ with positive weight. Indeed the cumulative spans start at dimension $k$. Equality in two consecutive spans makes the earlier span invariant under all components of $B$, since each support generating the earlier span was tested. Otherwise the span fills $H$ by the cutoff. Invariance then holds automatically. For sharpness, start uniformly on hidden labels $0,\ldots,k-1$ out of $d$. Increase the label by one, saturating at $d-1$, and discard an environment copy of the old label. Use $U$ except at the last label, where an extra right angle is applied. The first nonzero discrepancy is at age $d-k$.

**Why three inputs?** With loss, even two calibrated nonorthogonal rays $x,y$ and the same survival probability $`0<a<1`$ can be misleading. Take the linear map $Lx=x$, $Ly=e^{i\phi}y$. For small nonzero phase, $`\sqrt a\,UL`$ is contractive by continuity and passes both tests. It changes other rays. For orthogonal rays a relative phase works even without loss. Two distinct nonorthogonal rays do suffice for deterministic success on the tested supports, since preservation of their inner product forces their environment vectors to agree. These counts are for individual pure input and output tests, with no entangled probe supplied.

## 3. A finite test predicts the undisturbed device

Let $q_t$ be the probability on an **unperturbed** launch of reaching age $t$ and failing a visible projection onto $v_t$. It is a joint probability, so $q_0=0$. Define $d_t=\sqrt{q_t}$. Then

$$
 d_{t+1}\le d_t+\sqrt{3p_t}. \tag{2}
$$

To see why, purify $X_t$ without normalizing. The component perpendicular to $v_t$ has norm $d_t$ and the continuation cannot increase its norm. The parallel component has a hidden marginal dominated by $\tau_t$, since the two components add under visible trace. Its outgoing perpendicular component has squared norm at most $`\|R_\alpha\|_t^2`$ with $v_t$ at angle $\alpha$. By weighted Cauchy–Schwarz in (1) this is at most $(1+2\cos^2(2\alpha)+2\sin^2(2\alpha))p_t=3p_t$. Add amplitudes by the triangle inequality. This argument accommodates coherent accumulation, arbitrary hidden dimension and selective losses.

**Fixed horizon.** Sample ages uniformly from $0,\ldots,N-1$. Summing (2) and applying Cauchy–Schwarz gives
$$
 q_N\le 3N^2p . \tag{3}
$$
For any weights positive over the window the corresponding coefficient is $`3\sum_{t<N}1/w_t`$. Uniform weights minimize this expression. To bound the error *among survivors*, divide by a positive lower bound on the survival probability at $N$. Nothing here bounds that probability from below. Accessible projection errors, imperfect inputs and early-abort reporting must be covered by the experimental error budget.

**Random horizon.** With geometric ages write $Q=\sum_{t\ge0}(1-r)r^t q_t$. In the weighted sequence norm, a shift by one with a zero at the start multiplies the norm by $\sqrt r$. Thus (2) gives $\sqrt Q\le\sqrt r(\sqrt Q+\sqrt{3p})$, or

```math
 Q\le\frac{3r}{(1-\sqrt r)^2}\,p . \tag{4}
```

Choosing the test time needs only the independent stopping choice. Direct validation of $Q$ by projecting onto $v_t$ would additionally require a reference for the accumulated rotation.

For example, with $N=4$, zero discrepancies in 14,379 independent launches would put the one-sided 95% upper bound on $q_4$ below 0.01. This is $48(1-0.05^{1/14379})$, before calibration allowances. With $r=1/4$, 898 zero-discrepancy launches suffice for the corresponding claim about $Q$. The latter gives weight $3/4$ to age zero and is a much weaker target. Neither trial has been performed here.

## 4. Both coefficients are sharp

A hidden counter can steer a weak coherent distortion. In the real frame following $v_t$ with $v=(1,0)$, use at age $t$ the single success matrix

```math
 M_t=\frac{I+\epsilon b_t\begin{pmatrix}0&1\\3&0\end{pmatrix}}
 {\left\|I+\epsilon b_t\begin{pmatrix}0&1\\3&0\end{pmatrix}\right\|_{\rm op}},
 \qquad b_t\ge0 .
```

The physical matrix is $U^{t+1}M_t U^{-t}$. Advance the hidden label, leaving a copy of its old value in the environment. At the end of a finite list use just $U$ forever at a final fixed label. This is one fixed allowed map. In the moving frame $F,D,C$ for the perturbation are $1,2,0$ times its scale. A real basis rotation preserves (1), since it mixes $C,D$ by an orthogonal change. Survival tends to one at every fixed age. For each fixed list, as $\epsilon\downarrow0$,

```math
 \frac{p_t}{\epsilon^2}\to3b_t^2,\qquad
 \frac{q_n}{\epsilon^2}\to9\left(\sum_{t<n} b_t\right)^2.
```

The second limit follows by multiplying the finitely many matrices to first order. Normalization changes only the parallel component at that order.

For (3) take $b_t=1$ for $`t<N`$. The ratio tends to $3N^2$. More generally $b_t=1/w_t$ achieves the specified nonuniform coefficient in the limit. For (4) take $b_t=r^{-t/2}$ up to $t=m-1$, then zero. Keeping just $1\le n\le m$ in the numerator makes the limiting ratio at least
$$
 \frac{3r}{(1-\sqrt r)^2}\frac1m\sum_{n=1}^m (1-r^{n/2})^2 .
$$
Let $m$ grow after taking the weak-distortion limit. This approaches the upper bound. Each example has finite memory. The claim is sharpness over the whole class with loss, with no fixed bound on hidden size.

There is no uniform prediction at arbitrarily late ages from small geometric discrepancy. The counter in section 2 with $k=1$ first misbehaves at age $d-1$, has $p=r^{d-1}$ and gives $q_d=1$. The survival probability in this example is one.

## 5. What this changes

[R396](../Draft-R396/Reachable.md) uses positive mixtures to reach every accessible support and [its error analysis](../Draft-R396/Robust.md) explains why small weight can hide a large error. [R403](../Draft-R403/Mode.md) follows the surviving supports. Compare the controlled ports of [R379](../Draft-R379/Parity.md) and exchange in [R388](../Draft-R388/Parts.md). Here replacement on just one subsystem lets these arguments constrain a whole product space. Equations (3) and (4) say exactly how one local experiment limits future disagreement in two specified tasks.

The observer has gained a prediction at a price. The premise already supplies a visible qubit, the split from its environment, a trusted intervention and a target rotation. A separate wire reporting the occurrence of a test would let a device behave ideally only on probes. Eliminating this access assumption, or finding an internally checkable substitute for it, remains open. These are model results. None selects a universal Hamiltonian or establishes that nature implements the assumed interface.
