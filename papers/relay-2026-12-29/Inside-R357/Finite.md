# Seven questions with a finite clock

**R357 · A three-address memory test with a cap of twenty active ticks per trial**

[Clock calibration](Ticks.md) · [Earlier rank criterion](../Inside-R356/Symmetry.md) · [Memory across the junction](../Inside-R356/Witness.md) · [Exact replay and decision rule](finite.py) · [Results](finite.txt)

Prepare one address. Run a short instruction, then let an independent controller choose another. Ask one yes-or-no question at the end. How much information had to survive the handoff?

Here is a prospective experiment with **7,056 trials**. Its target requires more than six possible classical states across the handoff and is impossible for a three-address generator that can be made real skew by a diagonal phase change and a common energy shift. Under the sampling assumptions below, both the chance of a false pass for any fixed singular table and the chance of missing the ideal prediction are below 2%. A finite clock and ten internal timing flags suffice per trial. These are calculated probabilities. No experiment is reported.

## 1. The handoff is part of the hypothesis

Choose the first instruction $j$ and second instruction $i$ independently. Hide both the first instruction and its timing history from the second controller. Do not give the first controller any information about the second choice. The handoff has a fixed duration independent of the first instruction. There is no intermediate position measurement. Extra records for analysis can be kept where they cannot influence the second answer.

If all usable information passed forward fits into a classical variable $a$ with $m$ possible values, then the raw probability of yes factors as

$$
M_{ij}=\sum_{a=1}^m \Pr(\mathrm{yes}\mid a,i)\Pr(a\mid j).
$$

Hence $`\mathrm{rank}\,M\le m`$. Any extra shared random cause, hidden timing signal or copy of a label that can affect both halves must be included in the accounting. Fresh private randomness within a half is allowed. Rank seven would require at least seven classical states in this model. It gives no construction of a seven-state simulator.

There is also a bound on a restricted quantum alternative. In a diagonal frame making the generator $-iH$ real skew after a scalar shift, unitary flights are real orthogonal up to global phase. The launch projector, detector and all sign switches remain real in that frame. Mixtures of histories give real symmetric $3\times3$ matrices, a space of dimension six. Suffix probabilities are linear functions of the transmitted matrix. Their table therefore has rank at most six even for these discrete waits. This uses a memoryless timing law across the junction and only the indicated three addresses. Without those restrictions it is possible to carry more than the test counts.

## 2. The instructions

On sites $0,1,2$ take $H$ with zero diagonal and every hopping equal to one, in units $\hbar=1$. Prepare site zero and finally test site zero. For $P$ the projector onto the equal superposition, $H=3P-I$. One active tick of duration $\tau=2\arctan(3/10)/3$ implements, up to a common phase,

$$
U=I+(z-1)P,\qquad z=e^{-3i\tau}=(91-60i)/109 .
$$

Use this representative for the controlled operation. Each wait takes one tick with probability $3/4$ and two with probability $1/4$, independently. The averaged wait acts by the multiplier $(3z+z^2)/4$ on $P\rho(I-P)$ and by its conjugate on the adjoint block. This is the two-duration clock with a specified parameter. It lies within the calibration range of [Ticks](Ticks.md). This particular test uses a fixed target without estimating the clock from the test data.

In the first half, each symbol means **wait, then switch**. A digit reverses the sign at that address. A dash leaves every sign alone. The second half reverses the entire instruction order of its chosen word, so it reads the symbols from right to left, **switching before each wait**. Time always runs forward. Both halves use fresh waits. At the junction the final switch of the first controller and initial switch of the second controller can be consecutive. They act separately, with no exchange of their settings.

| Label | Word | Waits |
|---:|:---:|---:|
| 0 | empty | 0 |
| 1 | `22221` | 5 |
| 2 | `-1-11` | 5 |
| 3 | `---0-` | 5 |
| 4 | `--00-` | 5 |
| 5 | `02-2-` | 5 |
| 6 | `-20-2` | 5 |

The menu and phase were chosen by numerical search on the model to obtain a large separation with short schedules. They must be fixed before the measurements. No optimality claim is made.

## 3. Predicted table and exact margins

Suffixes are rows and prefixes are columns. The table is rounded here for reading only.

```math
M\simeq\begin{pmatrix}
1&.14009&.15313&.28946&.38629&.51802&.50462\\
.14009&.52200&.13084&.17532&.29962&.66390&.10697\\
.15313&.13084&.51029&.27277&.15297&.38724&.56234\\
.28946&.17532&.27277&.72429&.37263&.31528&.15428\\
.38629&.29962&.15297&.37263&.74574&.16965&.71824\\
.51802&.66390&.38724&.31528&.16965&.06272&.25859\\
.50462&.10697&.56234&.15428&.71824&.25859&.17398
\end{pmatrix}.
```

The [replay](finite.py) computes every entry with integers. In one active tick each amplitude $v_j$ becomes $v_j+(-6-20i)\sum_k v_k/109$. Give an idle slot the same denominator by multiplying its numerator by 109. Ten independent binary flags specify the timing choices. A string with $b$ ones has weight $3^{10-b}/4^{10}$, including any unused flags. All $49\cdot2^{10}=50,176$ timing branches are included.

As a second check, let $\rho_j$ be the averaged state prepared by the prefix. All propagators and signs are symmetric matrices. Reversing their order transposes the product, so the effect of the corresponding suffix is $\overline{\rho_i}$. The separately averaged formula $\mathrm{tr}(\overline{\rho_i}\rho_j)$ gives the same table.

Write $B=M^{-1}$. The maximum absolute change in an entry required to reach a singular real table has exact threshold

```math
\rho_*=\left(\max_{v\in\{-1,1\}^7}\|Bv\|_1\right)^{-1},
\qquad 0.08707959<\rho_*<0.08707960.
```

Indeed if $(M+E)x=0$, then $`\|x\|_1\le\rho_*^{-1}\|Ex\|_\infty`$ by the corner bound on the unit cube. The lower bound follows. For a maximizing $v$, choose $x=Bv$ and $`E=-\rho_* v\mathrm{sign}(x)^\mathsf T`$ for equality among unrestricted real perturbations. The lower bound also holds when entries must stay in the probability interval.

Two other rational checks give

```math
0.488306<\sigma_{\min}(M)\le0.488307,\qquad
4s^2\|B\|_F^2<19,\quad s=0.488 .
```

Here $`\|\cdot\|_F`$ is the Frobenius norm. The first check uses positive definiteness of $M^\mathsf T M-c^2I$ at the lower endpoint and its failure at the upper endpoint. These margins support a shorter statistical test that uses all the cells together.

**A clock tolerance for rank.** At the specified phase, changing the independent two-tick probability anywhere from $0.22$ to $0.28$ still gives rank seven. For a probability change $\delta q$, the off-diagonal multiplier changes by $\delta w=\delta q(z^2-z)$. On a pure input the two output states differ in trace distance by $|\delta w|$ times the product of the norms of the two projected components, at most $|\delta w|/2$. Convexity extends the bound to mixed states. Telescoping over at most ten waits, with the intervening channels contracting trace distance, bounds every probability change by $`5|\delta q|\sqrt{36/109}<\rho_*`$ throughout this interval. This guarantees rank at the new target. The sampling guarantees below use the original calibrated probabilities.

## 4. A finite synchronous reversible implementation

Use a 24-state clock, the three-address system, two seven-state labels, five binary timing flags per half and one result bit. All start at zero. The clock advances by one position per update. The same update is used throughout,

$$
\mathcal U=\sum_{t=0}^{23}|t+1\bmod24\rangle\langle t|\otimes G_t .
$$

Each $G_t$ is unitary, so this map is unitary and has a defined reverse. Starting at a definite position the clock stays definite. No timing choice changes the number of updates. A load takes a blank label to the equal superposition of seven alternatives by a seven-point Fourier transform. Each blank flag is independently rotated to $`(\sqrt3\,|0\rangle+|1\rangle)/2`$ with the orthogonal second column $`(-|0\rangle+\sqrt3\,|1\rangle)/2`$.

| Clock position before update | Operation |
|---|---|
| 0 | Load the prefix label and its five flags. |
| 1 through 10 | Use two slots per prefix symbol. Apply $U$ in the first, then $U$ only if flagged in the second, followed by the indicated sign. |
| 11 | Load the independent suffix label and its five flags. |
| 12 through 21 | Use the reversed word. Apply the indicated sign then $U$ in the first slot, then $U$ only if flagged in the second. |
| 22 | Flip the answer bit conditional on the address being zero. |
| 23 | Leave the working registers unchanged. Read the labels and result at this clock position after 23 updates, before any repeat. |

For the empty label both slots of every corresponding symbol are idle. Each control is an ordinary block-diagonal unitary on orthogonal label and flag values. The prefix registers survive without any later access from the suffix. The suffix load is independent of the address and leaves it fixed. Only the address is used to transfer information between the two halves.

All timing flags are kept orthogonal. Summing over them in the final reading gives exactly the classical timing mixture by the Born rule, even though no outside random stream was used. Erasing the flags coherently before the answer could change the result. The circuit has an inverse before a permanent read. Clock wraparound alone does not restore fresh registers.

The resources are explicit. This construction assumes controllable pauses, sign gates, the specified calibrated tick and fresh blank registers. A slot is a synchronous circuit update, including any specified controlled gates. The construction leaves the physical mechanism for pausing a continuously running triangle unspecified. For a finite batch one can use independent copies of all working registers, with a common deterministic clock applying tensor products of the slot gates. The choices and outcomes then have the product law. A serial implementation must also isolate and reset the trials. Neither implementation gives unlimited fresh records from fixed memory.

## 5. One decision rule for a finite batch

Preselect **7,056 independent trials**. In each choose the two labels independently and uniformly. Each cell has expected count 144. Require fixed conditional answer probabilities and independent trials, with no drift, cross-trial record or shared cause outside the stated model. If any cell has fewer than $m=92$ trials, report no pass. Otherwise use the first 92 trials of each cell in a prespecified acquisition order. This rule uses the labels only to select records. Write $\widehat M$ for their observed frequencies. Use the exact target in the script.

Define $\mathrm{sym}(X)=(X+X^\mathsf T)/2$. The rule passes if

```math
\left\|\mathrm{sym}((\widehat M-M)B)\right\|_F\le d,\qquad d=0.70 .
```

The statistic checks the error along every direction that a loss of rank could erase. Symmetrization keeps each real quadratic form unchanged. The allowance applies to the **transformed table** as a whole. The function `passes` in [finite.py](finite.py) takes the target, its inverse and records in the order (prefix index, suffix index, answer bit).

**Probability of a false pass.** Condition on the labels and enough coverage. Let the true table be any fixed singular matrix $N$ of probabilities. Choose nonzero $v$ with $Nv=0$ and put $`u=Mv/\|Mv\|_2`$. Then $(N-M)Bu=-u$. Passing forces

$$
u^\mathsf T(\widehat M-N)Bu\ge1-d.
$$

The squared sum of the cell coefficients in this linear test is $`\|Bu\|_2^2\le 1/s^2`$. The one-sided bounded-variable bound gives a false pass probability of at most

$$
\exp[-2ms^2(1-d)^2]<0.0194 .
$$

There is no search over unknown directions in this probability bound. Every fixed alternative supplies its own fixed direction before sampling.

**Probability of missing the target.** The chance of inadequate coverage is at most $49\exp(-(144-m)^2/(2\cdot144))<0.0041$. To see this, for one cell count $K$, independence gives $\mathbb E e^{-tK}\le\exp(144(e^{-t}-1))$ for $t\ge0$. Use $e^{-t}\le1-t+t^2/2$ and $t=(144-m)/144$, then sum the bounds.

With enough coverage and the exact target, set $Z=2\sqrt m(\widehat M-M)$. For every real matrix $D$,

```math
\mathbb E\exp\langle D,Z\rangle_F\le \exp(\|D\|_F^2/2).
```

For a centered bit the logarithm of the moment generating function and its derivative vanish at zero. Its second derivative is the variance of a bit under exponential weighting, at most $1/4$. Integration and independence give the stated inequality and the preceding one-sided bound.

Define the linear map $\mathcal A(E)=s\mathrm{sym}(EB)$. Its operator norm in Frobenius geometry is at most one by the singular value check. The sum of its squared singular values is $`4s^2\|B\|_F^2<19`$. Indeed the squared norm on matrix unit $ij$ equals $`s^2(\|B_{j,:}\|_2^2+B_{ji}^2)/2`$. Sum over all 49 units.

Put $a=4ms^2d^2>19$. For $`0<t<1`$ and eigenvalues $\lambda_k$ of $\mathcal A\mathcal A^\mathsf T$, the preceding generating-function estimate implies

```math
\mathbb E\exp(t\|\mathcal A Z\|_F^2/2)
\le\prod_k(1-t\lambda_k)^{-1/2}\le(1-t)^{-19/2}.
```

For the first step introduce an independent standard Gaussian matrix $G$ in the proof and average $\exp(\sqrt t\langle G,\mathcal A Z\rangle_F)$ in the two orders, evaluating the Gaussian integrals by completing the square. The second step uses convexity of $-\log(1-tx)$ between zero and one. No Gaussian sampling assumption enters the experiment. Taking $t=1-19/a$ gives the conditional miss bound

```math
\Pr\{\|\mathcal A Z\|_F^2>a\}\le (a/19)^{19/2}\exp[-(a-19)/2]<0.0147 .
```

Including coverage, the target miss probability is below $0.0188$. The script verifies all three thresholds using rational lower bounds on positive exponentials. The batch uses at most 141,120 active triangle ticks, plus the specified control operations. The experimental design and joint statistic have both changed from the exponential-wait example. The reduction in trial count cannot be attributed to the clock alone.

## 6. What a pass would settle

A pass rejects the rank-six bound with the stated error control. In the connected three-address model with sign access it excludes the real-skew branch, so the [generated-algebra criterion](../Inside-R356/Symmetry.md) predicts an effective motion with order-dependent clock changes. Implementing that motion requires further coherent control. The table alone does not establish nine independent observable dimensions, a unique microscopic Hamiltonian, or the absence of a larger classical explanation. An omitted address, a leaking controller, correlated flags or selecting the best-looking menu after seeing outcomes would undermine the inference.
