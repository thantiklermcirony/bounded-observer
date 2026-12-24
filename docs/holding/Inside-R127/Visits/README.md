[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R127/Visits/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# What a first record costs when the signal can return

**Daniel John Murray · Bounded Observer R127 · 25 December 2026 · Research draft**

[Lean steps](../../../../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean) · [Dependency reports](../../../../papers/records-2026-12-25/Inside-R127/Visits/Visits-log.txt) · [Reproduction](../../../../papers/records-2026-12-25/Inside-R127/Visits/check.py) · [Results](../../../../papers/records-2026-12-25/Inside-R127/Visits/check.txt)

A recorder starts blank. A passing signal gives it one of seventeen answers. Later signals may carry different answers. Whenever someone checks, the recorder must still display the **first** one. Can a reversible recorder do this without knowing in advance when to stop?

With a pure blank, exact retention through 1,000 visits needs **17,001 distinguishable levels**. That is fifteen binary storage units if a larger power-of-two space is available. An open device can do it forever with eighteen levels if its environment takes over part of the task. Weak violations of reversibility need not save even one level. The criterion below says exactly how large an opening the local dynamics needs in this model.

## 1. Specify the system boundary

There are $K\ge1$ possible letters and $d$ internal Hilbert dimensions. The initial state has support $B$ of rank $r\ge1$. Each visit with letter $a$ applies one fixed completely positive trace-preserving channel $\Gamma_a$ to the register. The same map applies regardless of age. No visits means no update. The input sequence is classical. A fixed measurement distinguishes blank and the $K$ possible first letters. It is performed once at a chosen stopping point with no access to elapsed time, the other signals or the environment. Exact performance means correct on **every** word of length 0 through $N$, with $N\ge1$.

Count all persistent degrees of freedom that influence the next step. A finite controller that secretly remembers whether this is the first visit belongs inside the register. Fresh discarded systems are permitted in the open case. If they return carrying information, the memoryless channel assumption needs a new check. An indefinitely reversible closed update is a unitary on the counted system. A readout that resets the register between trials is separate from the update.

Define a dimensionless quantity for each channel,

```math
 \delta_a=\mathrm{Tr}(\Gamma_a(I)-I)_+
         =\tfrac12\|\Gamma_a(I)-I\|_1 .
```

Here the positive part keeps only positive eigenvalues. The equality follows from trace preservation. This is $d$ times the trace distance between the maximally mixed input and its image. Every unitary has $\delta_a=0$. So does any unital channel, including mixtures of unitaries. The number measures failure to preserve the maximally mixed state. It does not directly measure heat, entropy production, energy or the size of a reservoir.

## 2. Sharp dimension theorem

Give letter $a$ a nonnegative allowance $D_a$ and require $\delta_a\le D_a$. Over all such channels and fixed decoders, the **minimum** dimension is

```math
 \boxed{d_{\min}=r+\sum_{a=1}^K\max\{1,\,N(r-\lfloor D_a\rfloor)\}.}\tag{1}
```

At zero allowance the minimum $r(1+KN)$ is achieved by reversible permutations. Even if arbitrary open dynamics is allowed, preserving the identity to within an allowance strictly below one for each letter cannot lower this exact cost. A finite apparatus that works through arbitrarily many visits with perfect discrimination needs $\delta_a\ge r$ for **each** letter. The threshold is attainable.

### Proof of necessity

A fixed effect $0\le E\le I$ scoring one on a density matrix acts as the identity on its support, since the expectation of $I-E$ is zero. Scoring zero forces that support into its kernel. Thus the blank support and the cumulative supports associated with different first letters are mutually orthogonal.

For one letter $a$ let $S_n$ be the span of the supports after the constant words $a,a^2,\ldots,a^n$, with $`S_0=\{0\}`$. Write $s_n=\dim S_n$ and $P_n$ for the projection on $B\oplus S_n$. For $`n<N`$, the support of $\Gamma_a(P_n)$ lies in $S_{n+1}$. Indeed the sum of the input density matrices for visits 0 through $n$ is strictly positive on the range of $P_n$, so $P_n$ is bounded above by a finite multiple of that sum. Apply the positive map.

With $Q$ the projection on $S_{n+1}$,

```math
 r+s_n=\mathrm{Tr}\,\Gamma_a(P_n)
 \le\mathrm{Tr}\, Q\Gamma_a(I)
 \le s_{n+1}+\delta_a.
```

The final inequality follows by projecting the positive part. Since dimensions are integers and $s_n$ is nondecreasing, $s_{n+1}-s_n\ge\max(0,r-\lfloor D_a\rfloor)$. Also $s_N\ge1$. Sum over mutually orthogonal supports to obtain (1). Only constant words were used for this lower bound.

For a unitary $U_a$ there is a direct interpretation. If $`i<j\le N`$ and $b,b'\in B$, then
$$
 \langle U_a^i b,U_a^j b'\rangle=\langle b,U_a^{j-i}b'\rangle=0 .
$$
The readable answer can remain unchanged while the full physical state visits a fresh orthogonal subspace on each pass. Exact absorption into the very same physical state after a transition would violate injectivity.

### Proof of attainability for arbitrary later letters

Choose $r$ blank basis states. Put $c_a=\max(0,r-\lfloor D_a\rfloor)$. For $c_a>0$ allocate $N$ successive groups of $c_a$ basis states bearing answer $a$. For $c_a=0$ allocate one permanent state bearing that answer.

On an input $x$ with $c_x>0$ apply these rules.

1. Send the $r$ blanks onto the $c_x$ first positions for answer $x$, using all of them.
2. Advance every nonterminal group by one, preserving its answer and its slot within the group.
3. Return the terminal $x$ group injectively to $c_x$ blank positions. Rotate every other positive-width terminal group to its own first positions. Leave permanent states fixed.

The first positions for $x$ take a total of $r$ inputs. Every other occupied output has one preimage. Hence the sum of positive excess multiplicities is $r-c_x\le D_x$. For $c_x=0$, send every blank to the permanent $x$ state, leave all permanent states fixed and rotate all finite groups. The positive excess is $r$. These classical maps define channels by measuring the basis and preparing the prescribed successor. When all widths equal $r$ the maps are permutations and can instead be implemented coherently on that basis.

Later inputs cannot dislodge the first answer before the end of visit $N$. For a finite $x$ chain a further $x$ at its terminal step returns it to blank. The construction counts that failure beyond its design horizon. The decoder simply reads the answer on the groups and treats the initial subspace as blank. This proves sharpness.

**Example.** For $r=3$, four answers, $N=5$ and allowances $0,1,2,3$, the four required contributions are $15,10,5,1$. Three blank levels bring the total to 34. With zero allowances throughout the requirement would be 63.

## 3. Allowing the recorder to say nothing

A restricted but useful robustness statement holds for unitary updates. Suppose $K\ge2$, the initial blank is a unit vector $b$ and the only inconclusive space is the line through $b$. Use an orthogonal decomposition into that line and the distinct answer spaces. On any nonempty word through $N$ forbid a wrong answer and require just a **positive** probability of the right one. It may otherwise return blank. Then $1+KN$ dimensions are still necessary.

Write $\lambda(w)=|\langle b,\psi_w\rangle|<1$. For a word $w$ starting with $a$ and an appended different letter $c$, unitarity gives
$$
 \lambda(w)=|\langle U_c b,U_c\psi_w\rangle|=\lambda(c)\lambda(wc).
$$
Only the blank components contribute to the last overlap. If $N\ge2$, exchanging $a,c$ in the length-one case shows $\lambda(a)=\lambda(c)=0$ since both length-two factors are strictly below one. Hence all words of length less than $N$ have zero blank amplitude, except the empty word. For each constant input the visits 1 through $N$ are pairwise orthogonal by the difference-of-visits argument above. Projecting their last vector off the blank line keeps a nonzero orthogonal last direction. Each answer thus requires $N$ dimensions. For $N=1$ the result follows from nonempty answer spaces alone. This argument requires the stated one-dimensional erasure space.


## 4. When even wrong answers are allowed

Let $K\ge2$. Start in the maximally mixed state $P_B/r$ on the blank space, as also permitted if accuracy must hold for every initial state there. Keep perfect recognition of blank at age zero. After any positive number of visits, replace a blank output by a uniformly random guess. This can only increase the success probability over treating erasures as failures.

Take independent uniform letters. Let $p_n$ be the probability of correctly guessing the **first** letter at length $n$. Set $c_n=(Kp_n-1)/(K-1)$, so chance scores zero and perfection scores one. Write $\Phi=K^{-1}\sum_a\Gamma_a$ and $`\bar\delta=\mathrm{Tr}(\Phi(I)-I)_+`$. This is the defect of the **mean channel**, bounded by $K^{-1}\sum_a\delta_a$ by the trace norm triangle inequality. Then
$$
 \boxed{r\sum_{n=1}^N c_n^2\le d-r+N\bar\delta.}\tag{2}
$$
This is a necessary bound. Equation (1) is stronger in the perfect case. For the mean score $\bar c$ across lengths 1 through $N$, Cauchy–Schwarz gives $N(r\bar c^2-\bar\delta)\le d-r$. Thus 90% mean success on two equally likely letters across 1,000 equally likely stopping lengths needs at least 641 levels with a pure blank and unital updates. A guarantee for every word implies the same lower bound.

For a fixed finite device with unital mean channel, the squared scores are summable. Hence **first-letter performance converges to chance** under these inputs, even if the device may occasionally lie or abstain. For persistent mean advantage $\bar c\ge c>0$ through arbitrarily large horizons, the necessary allowance is $\bar\delta\ge r c^2$.

### Proof

Let $E_j$ be the $K$ read effects after the uniform guess rule, and evolve them backwards with $`\Phi^*=K^{-1}\sum_a\Gamma_a^*`$, the mean adjoint. Put $`E_{t,j}=(\Phi^*)^t E_j`$ and $F_{t,j}=E_{t,j}-I/K$. Work with tuples of Hermitian matrices, with real inner product $\langle X,Y\rangle=\sum_j\mathrm{Tr}(X_jY_j)$. The $E_{t,j}$ always form a measurement, so
$$
 0\le H_t=\sum_j F_{t,j}^2
 =\sum_j E_{t,j}^2-I/K\le (K-1)I/K.
$$
At zero each $F_{0,j}$ vanishes on $B$. Thus $`K\|F_0\|^2\le(K-1)(d-r)`$.

Fix $t$ and let $`X_a=\Gamma_a^* F_t`$ componentwise. Its mean over letters is $F_{t+1}$. For Hermitian $Y$, $`(\Gamma_a^*Y)^2\le\Gamma_a^*(Y^2)`$. Indeed, stacking the channel's Kraus operators gives an isometry $V$ and writing $Z=Y\otimes I$ in the corresponding tensor order gives difference $V^\dagger Z(I-VV^\dagger)ZV\ge0$. Consequently

```math
 \frac1K\sum_a\|X_a\|^2\le\mathrm{Tr}\,H_t\Phi(I)
 \le\|F_t\|^2+\frac{K-1}{K}\bar\delta .
```

Subtracting the mean in the sum of squares yields

```math
 \sum_a\|X_a-F_{t+1}\|^2
 \le K(\|F_t\|^2-\|F_{t+1}\|^2)+(K-1)\bar\delta .
```

To identify the signal, use the tuples $`B_{a,j}=(\mathbf{1}_{a=j}-1/K)P_B`$. Their sum over $a$ vanishes and $`\sum_a\|B_a\|^2=(K-1)r`$. Because the last $t$ letters are independent and uniform,

```math
 p_{t+1}=\frac1{Kr}\sum_a\mathrm{Tr}(P_B\,\Gamma_a^* E_{t,a}).
```

It follows that $\sum_a\langle B_a,X_a-F_{t+1}\rangle=(K-1)r c_{t+1}$. By Cauchy–Schwarz the sum of squares on the left of the preceding variance bound is at least $(K-1)r c_{t+1}^2$. Sum over $t=0,\ldots,N-1$ and cancel successive terms to obtain (2).

### Even a reader who knows the age loses the signal

Suppose $\Phi$ is unital, allowing individual channels to be nonunital. For any common initial density matrix $\rho$, put $\rho_{n,a}=\Phi^{n-1}\Gamma_a(\rho)$ and $\rho_n=\Phi^n(\rho)$. In particular, assume no blank measurement condition. Choose any Hermitian $Y$ with Hilbert–Schmidt norm one. For $`Y_t=(\Phi^*)^tY`$, the same variance argument gives

```math
 \sum_a\|\Gamma_a^*Y_t-Y_{t+1}\|^2\le K(\|Y_t\|^2-\|Y_{t+1}\|^2).
```

Taking the inner product with $\rho$, squaring and summing over times gives

```math
 \sum_{n\ge1}\sum_a|\mathrm{Tr}\, Y(\rho_{n,a}-\rho_n)|^2
 \le K\mathrm{Tr}(\rho^2).
```

Sum over an orthonormal basis of $d^2-1$ traceless Hermitian matrices. The resulting sum of squared Hilbert–Schmidt distances is finite, bounded by $(d^2-1)K\mathrm{Tr}(\rho^2)$. Each distance therefore tends to zero, as does the trace norm distance since it is at most $\sqrt d$ times as large. For **any age-dependent** measurement with effects $L_{n,a}$ the absolute success advantage is at most

```math
 \frac1{2K}\sum_a \|\rho_{n,a}-\rho_n\|_1\longrightarrow0 .
```

This follows by subtracting the common state in the success probability and bounding each traceless difference by its positive or negative part. The age can inform the readout here. Allowing it to change the update rule is a different model.

For example, if the first letter resets the entire $K$-dimensional register to its own basis state, so does each subsequent letter. Each map has defect $K-1$, but the mean channel is unital. Already at two visits the full register contains zero information about the first letter. This example illustrates the last result, which does not require an extra initial blank space.

## 5. The exception that explains the distinction

If there is only one possible mark, the device need only distinguish **ever visited** from blank. Approximate retention can then be exponentially longer at a given dimension. Related unitary automata appear in [Brodsky and Pippenger](https://arxiv.org/abs/quant-ph/9903014) and short modular counters in [Ambainis and Nahimovs](https://arxiv.org/abs/0805.1686). The following finite example illustrates why one repeated event is insufficient to test the first-letter bound.

Choose $M=N+1$ and $d$ independent uniform integers $k_j$ modulo $M$. Use a uniform superposition as blank $b$ and the diagonal unitary with entries $\exp(-2\pi i k_j/M)$. Read blank by projecting onto $b$. After $t$ visits the false blank probability is
$$
 q_t=\left|\frac1d\sum_j \exp(-2\pi i t k_j/M)\right|^2.
$$
For $`1\le t<M`$, each summand has zero mean. For any centered real variable $X$ in $[-1,1]$, convexity gives $\mathbb E e^{sX}\le\cosh s\le e^{s^2/2}$. Apply the exponential Markov bound to both signs of the real and imaginary means at threshold $\sqrt{\epsilon/2}$, optimizing at $s=\sqrt{\epsilon/2}$. A union bound gives $\Pr[\max_{1\le t\le N}q_t\ge\epsilon]\le4N e^{-d\epsilon/4}$. Thus $d>4\log(4N)/\epsilon$ suffices for existence. The device returns to blank with certainty at $M$.

Our seeded numerical example uses 1,024 levels with 1,016 distinct phases. Its largest false blank probability through 65,536 visits is 0.0110456, followed by a certain return on visit 65,537. This is a finite calculation, with no claim of optimal dimension.

For any finite unitary with distinct occupied eigenphases carrying blank weights $w_j$, the long-run mean of $q_t$ is $\sum_j w_j^2\ge1/d$. Cross terms average to zero by summing geometric series. Returns arbitrarily close to one also follow by partitioning the phase torus into tiny boxes and taking differences of two times in one box. If these differences stay bounded as the boxes shrink, some positive time is an exact period. A fixed nonzero error tolerance below one cannot last forever either.

## 6. What would distinguish the mechanisms

Make short pulse sequences with the first label chosen uniformly, randomize all later labels independently, and stop at hidden random lengths. Read a single time on each trial. Compare with the same protocol using only one repeated label and scoring blank versus marked. A recorder can succeed at the second task for many more visits. An apparent violation of (2) would call for checking the counted dimension, initial state, preparation of independent inputs, access to a timing signal, calibration of the channels, unobserved memory and sampling uncertainty. For a calibrated finite channel the allowance can be measured from the output on $I/d$.

This result limits the storage required by a particular record. A separate clock, a signal that still carries the original answer or a reservoir accepting information changes the physical account. The proof assumes finite quantum dynamics and the Born rule. It derives neither those laws nor the presence of such a recorder in nature.

## Reproduction and proof boundary

Run `python -B check.py` in this directory with NumPy. The saved run used Python 3.12.14 and NumPy 2.3.5. It checks 45,122 reversible histories and their wraparounds, six absorbing channels, three unital means of individually nonunital channels, 48,026 prefix checks for mixed allowances, 120 random channel families with independent direct three-visit comparisons, and the one-input Fourier example. These are synthetic tests.

In the project's mathlib environment (Lean 4.37.0-rc2) run `lake env lean -DwarningAsError=true /path/to/Visits.lean`. The log reports axioms for 33 theorems. The exact unitary argument takes readout orthogonality as input (`register_bound`). The permutation construction checks arbitrary suffixes for one blank (`records_first`), with extra blank slots obtained by independent copies. The channel dimension arithmetic (`growth`, `total_memory`) starts at the trace inequalities. The Hilbert space estimates (`series_bound`, `reversible`, `threshold`) take the stated signal, norm and budget hypotheses. Additional lemmas cover the erasure contraction, scalar positive part and collision bound. The reductions from physical measurements and channels, the mixed-allowance construction, the full erasure argument, the age-dependent measurement extension and the probability calculations are written proofs. There is no claim of end-to-end formalization of the channel model.
