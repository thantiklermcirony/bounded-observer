[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R118/Rates/Joint.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# When the best decision also returns the signal

[Overview](../README.md) · [Decision](Decision.md) · [Rotations](Frontier.md) · [Certificates](../../../../papers/records-2026-12-25/Inside-R118/Rates/joint.py) · [Output](../../../../papers/records-2026-12-25/Inside-R118/Rates/joint.txt) · [Scalar identities](../../../../papers/records-2026-12-25/Inside-R118/Rates/Retention.lean)

A clock with nine equally spaced energies offers a small but decisive test. One signal can be read as accurately as possible while returning the signal on **every correct answer**. Give the same reader two copies and optimize the clock again. Its answers become much more accurate, yet it now has to lose some of the correct answers to pass the return test.

## 1. Three meanings of success

A source prepares one of two pure signals with equal probabilities. Both have energy probabilities $P_i$ and can differ in phase. They need not be orthogonal. Their clock is independently prepared in a pure state with energy probabilities $r_e$. Include all timing resources. Use a conserving unitary, a fixed blank and two orthogonal labels of the same energy. Allow arbitrary control and sufficient degeneracy in each energy sector. Count every trial. All return tests compare with the freely evolved input, or equivalently work in the interaction picture.

* **Decision** checks the label alone.
* **Signal** checks the label and projects the physical signal onto the actual source state. The final clock and other unused degrees of freedom can change. A stationary energy offset and empty levels may accommodate every permitted output energy.
* **Full** checks the label, the signal and the initial pure clock state. Every other energy-bearing internal resource is restored. Discarded auxiliary degrees of freedom carry zero charge under the conserved internal energy. Allowing a new energy reservoir to change while testing the clock would define another problem.

These are probabilities of joint tests. A success rate for the second task does not say that an arbitrary unknown wave function survives, or that all wrong answers leave the input intact. Earlier work on information and disturbance includes [Buscemi and Sacchi](https://arxiv.org/abs/quant-ph/0610196). Here the correct label and the input projection must succeed together under a conservation constraint.

## 2. One calculation for all three

In total energy $n$, the two unnormalized inputs have the same squared norm $`w_n=(P*r)_n`$ and normalized absolute overlap $x_n$. Set
$$
 p_n=\frac{1+\sqrt{1-x_n^2}}2,\qquad q_n=w_np_n,\qquad D=\sum_n q_n .
$$
Use $q_n=0$ on empty sectors. The best decision succeeds with probability $D$ by the [binary sector test](Frontier.md). Define the squared overlap of two nonnegative arrays by
$$
 B(q,v)=\left(\sum_n\sqrt{q_n v_n}\right)^2 .
$$
For fixed input populations the other two optima are

```math
 \boxed{F_{\rm signal}=\max_{d} B(q,P*d),\qquad
        F_{\rm full}= B(q,P*r).}
```

Here $d$ is any probability distribution on allowed final residual energies. With unrestricted finite dilations it suffices to include shifts $n-i$ from occupied sectors $n$ and signal energies $i$. Moving mass from all other shifts to one that contributes cannot hurt. For a restricted residual space one must also provide enough room to complete the isometry.

**Proof of the upper bounds.** Write $Y_s$ for the output on sign $s$ and $T_s$ for its desired signal and correct label. Projecting onto $T_s$ leaves a residual vector $z_s$. The square root of the average success is the norm of the pair $(z_+,z_-)/\sqrt2$. By duality it is

```math
 \max_{\sum_s\|\eta_s\|^2=1}
 \frac1{\sqrt2}\mathrm{Re}\,
 \sum_s\langle T_s\otimes\eta_s\mid Y_s\rangle .
```

For the full test include the initial clock in $T_s$. In sector $n$ the sum of squared target norms over both signs is $`v_n=(P*d)_n`$ with $`d_e=\sum_s\|(\eta_s)_e\|^2`$, or $v_n=w_n$ for full return. Only the correct-label parts of $Y_s$ enter. Their summed squared norm in that sector is at most $2q_n$ by optimal discrimination. Cauchy–Schwarz on the pair bounds each sector's contribution by $\sqrt{q_n v_n}$. Sum before squaring. No assumption of identical final waste states was made.

**Attainment.** Choose both comparison vectors to have the same amplitudes $\sqrt{d_e/2}$, or the same zero-energy vector of norm $1/\sqrt2$ for full return. In each sector with $v_n>0$, normalize the two projected targets. Their labels make them orthogonal. Rephase the inputs to make their overlap real and nonnegative. Send the normalized pair to the two combinations of these targets with coefficients $(\sqrt{p_n},\sqrt{1-p_n})$ and $(\sqrt{1-p_n},\sqrt{p_n})$. Their overlap is $x_n$, as required. Apply the same phase convention to corresponding targets so that each correct component adds in phase across sectors. Undo the input rephasing. Complete the isometry on the unused subspace. Empty target sectors can be assigned any optimal binary readout. This construction attains the displayed amplitude and the best decision for that same clock. It also handles parallel inputs. For a given clock the reader need not trade one of these joint objectives against its decision score. Optimizing the clock itself can favor different populations.

## 3. The exact test for a free return

Let $u=q/D$ be the energy distribution conditional on a correct optimal decision. Then

```math
 \boxed{F_{\rm signal}=D\quad\Longleftrightarrow\quad u=P*d
               \text{ for some probability distribution }d.}
```

Indeed $B(q,v)\le D$ with equality exactly at $v=u$. The scalar identity is $D-J^2=\sum_n(\sqrt{q_n}-J\sqrt{v_n})^2$ for $J=\sum_n\sqrt{q_nv_n}$. Thus a mismatch at even one linear test of $u$ and $v$ excludes equality. In particular, for $|f_n|\le1$ with $\sum_n f_n v_n=0$, [Lean verifies](../../../../papers/records-2026-12-25/Inside-R118/Rates/Retention.lean)
$$
  D-J^2\ \ge\ \frac{|\sum_n f_n q_n|^2}{4D}.
$$
This turns a failed alternating moment test into a lower bound on the lost success probability at that clock preparation. Full return requires $`u=P*r`$ itself. Its extra failure probability is exactly the variance of $\sqrt{p_n}$ under $w$. A finite signal with a single bottom direction and a finite clock have an uninformative lowest sector, so any advantage over guessing gives a strictly positive full-return cost in that model.

For integer energies this becomes a polynomial test. The generating polynomial of $u$ must be divisible by that of $P$ and the quotient must have nonnegative coefficients after adjusting the energy origin. Vanishing at every root with its multiplicity alone does not check positivity. For $N$ repeated unit-gap signs, $P(z)=(1+z)^N/2^N$. Every derivative through order $N-1$ must vanish at $-1$. The same number of copies controlling the large-width power in [the accuracy theorem](Frontier.md) now counts the alternating moment tests for exact return.

### One copy, every width

Let $M=\lfloor W\rfloor$ in signal gaps. Optimizing over one ladder suffices. Distinct residue classes modulo one cannot share any total energy. In the signal test, if input and residual class masses are $a_j,b_j$, the amplitude is at most the best single-class amplitude times $\sum_j\sqrt{a_j b_j}\le1$. The same argument works for full return, where $b_j=a_j$. Use zero padding to reach the largest allowed ladder.

Take $K=M+2$, $\theta=\pi/K$ and $c=\cos\theta$. For $M\ge1$ the unique optimal population vector on that ladder is $r_j=2\sin^2((j+1)\theta)/K$, $0\le j\le M$. This follows from the simple top eigenvalue of the path matrix in [the decision proof](Decision.md). Direct substitution gives

```math
 q_n=(\sqrt{r_n}+\sqrt{r_{n-1}})^2/4,\quad D=(1+c)/2,\quad
 u_n=\frac{1-\cos((2n+1)\theta)}K,\quad 0\le n<K.
```

Out-of-range input probabilities vanish.

* **Odd $M$.** The alternating sum of $u$ is $(1-1/c)/K\ne0$. To see this, sum the geometric progression with ratio $-e^{2i\theta}$ starting at $e^{i\theta}$. Its real part is $1/c$ for odd $K$. Every convolution with $(1/2,1/2)$ has alternating sum zero. Exact equality is impossible and compactness of the finite optimization gives a strict loss.
* **Even $M\ge2$.** Put
$$
 d_j=\frac{1-\cos(2(j+1)\theta)/c+(1-1/c)(-1)^j}K,\qquad 0\le j\le M .
$$
The formula gives zero at $-1$ and $M+1$. Averaging neighbors yields $u_n$. For odd $j$ the numerator is $(1-\cos(2(j+1)\theta))/c$. For even $j$ it is at least $2-(1+\cos(2\theta))/c=2-2c>0$. Summing the convolution gives normalization. Thus the optimum decision also returns the signal whenever the answer is correct. At $M=0$ one can simply guess without disturbing the signal.

This is an even–odd effect in **whether return costs anything extra**. Additional available width never harms the optimum because a reader can ignore it.

## 4. Two copies at finite width

Write $a_n=(r_n+r_{n-2})/4$, $b_n=r_{n-1}/2$, and $P=(1/4,1/2,1/4)$. The accepted mass is $q_n=(\sqrt{a_n}+\sqrt{b_n})^2/2$. The amplitude to maximize is a sum over $n$ of
$$
       \sqrt{a_n v_n/2}+\sqrt{b_n v_n/2}.
$$
This is concave in the input and final probabilities. For each term $\sqrt{x y/2}$ at positive trial arguments $x_0,y_0$, a global linear upper bound has coefficients $\sqrt{y_0/(2x_0)}/2$ on $x$ and $\sqrt{x_0/(2y_0)}/2$ on $y$. Omit identically zero terms. Collect coefficients of all input columns and all permitted residual columns separately. The sum of the two column maxima bounds the amplitude. For full return, identify the two distributions first and take a single maximum of the combined columns. Evaluating the trial distributions gives the opposite bound.

The [calculation](../../../../papers/records-2026-12-25/Inside-R118/Rates/joint.py) uses rounded integer populations and outward rational square-root bounds for both steps. Newton's method only proposes populations. It tests every residual column from $-2$ to $M+2$, including those absent in the proposed solution. At width eight the three **minimum failure probabilities** obey

| Required on the same trial | Lower bound | Upper bound |
|---|---:|---:|
| [Correct decision](../../../../papers/records-2026-12-25/Inside-R118/Rates/Decision.lean) | 0.005402521174376 | 0.005402521174377 |
| Correct decision and both signals | 0.00540312059025 | 0.00540312059026 |
| Correct decision, both signals and initial clock | 0.00581439944528 | 0.00581439944529 |

The extra signal loss is about six chances in ten million. The intervals are separated mathematically. Distinguishing those rates in a laboratory would be a much harder task. The example [moving reader](../Gate/README.md) uses the decision-optimized clock, so its full error is slightly higher than the last row. The initial and final distributions can be chosen separately in the middle row. Interchanging those two physical tasks would change the answer.
