# What can a single qubit tell us about the rest?

**Bounded Observer R583 · Local theory and proposed experiment**  
[Earlier transfer problem](../Draft-R582/Transfer.md) · [Numerical and exact checks](edge.py) · [Transcript](edge.txt)

Imagine a box with one accessible switch. Load the switch, wait, and see whether it empties into the box. In a particular quantum model the largest possible emptying probability is a **first-passage probability**. The hidden switches behave in the counting argument like steps up and down. A high success rate certifies a minimum number of hidden switches. A second setting tests whether the box could be passive on a specified number of copies, without knowing its size or total energy span.

Three results have different input requirements.

* **Size.** One binary outcome probability supplies a sharp lower bound on the number of qubits. The cutoff involves the Catalan numbers.
* **Energy.** Given the local mean energy increment, there is an exact tradeoff with that probability and passivity depth. The construction attaining it has tilted two-level rotations.
* **Time.** Without an energy measurement, an ideal 291-trial design at the same switch tests three-copy passivity. It needs a continuous distribution of delays. A fixed finite clock grid can conceal arbitrarily much energy.

## 1. Scope

Assume a closed block of $n\ge2$ qubits with total occupation $N$. During each delay its evolution is $U(t)=e^{-itH}$ with fixed Hermitian $H$ in angular-frequency units, so physical energy is $\hbar H$. The reference is $\rho=\tau^{\otimes n}$ for $\tau=\mathrm{diag}(1-q,q)$, $`0<q<1/2`$. Each trial starts afresh. The observer controls just one site. Write $P,Q$ for the occupied and empty projections there. No graph, spatial distance or route is given.

Ordinary $m$-copy passivity means no unitary on $m$ copies of the reference state decreases their total mean energy for the additive Hamiltonian. The tests of this property need not be accessible to the observer. The reset and readout are interventions with separate costs. This state is a Gibbs state of the count $N$ and need not be a Gibbs state of $H$.

Passivity implies $[H,N]=0$. In sector $N=j$ denote the spectrum's ends by $l_j,h_j$, its width by $W_j$ and the largest width by $W$. As in [R582](../Draft-R582/Transfer.md), comparing two adjacent charges and putting the other $m-1$ copies at opposite ends of a widest sector gives

$$
 g_j=l_{j+1}-h_j\ge (m-1)W .
$$

The size bound needs only count conservation and the reference product law. The energy and time statements use this stronger ordering. All are conditional on these assumptions. A departure at the switch need not be delivery to a designated receiver.

## 2. A first-passage limit on how often the switch can empty

Load the switch to one, leave the rest in $\tau^{\otimes(n-1)}$, wait $t$, then read the switch. Equivalently, condition on finding it occupied in the reference preparation. Denote the empty probability by $p(t)$. In sector $j$ the occupied and empty dimensions are respectively

$$
 d_j=\binom{n-1}{j-1},\qquad e_j=\binom{n-1}{j},
$$

with a binomial coefficient outside its range set to zero. Each initially occupied basis vector there has conditional weight $v_j=q^{j-1}(1-q)^{n-j}$. Suppressing restrictions of $P,Q$ to the sector, the squared Frobenius norm $`\|Q U_j(t)P\|_2^2`$ is at most $\min(d_j,e_j)$, by rank and contractivity. Hence

```math
 p(t)=\sum_{j=1}^{n} v_j\|Q U_j(t) P\|_2^2 \le K_n
 =\sum_{j=1}^{n}v_j\min(d_j,e_j).
```

**Exact value and matching.** For $r\ge1$,

$$
 \boxed{K_{2r}=K_{2r+1}
 =(1-q)\sum_{a=0}^{r-1}\frac{\binom{2a}{a}}{a+1}[q(1-q)]^a .}
$$

Order the $n-1$ hidden bits arbitrarily. Interpret a one as a step up and a zero as a step down. Starting at height zero, look for the **first** visit to $-1$. If it occurs, flip the bits up through that step. The new hidden string has one extra excitation, paid for by emptying the switch. Recover the old string by the same prescription up to the first visit to $+1$.

For $k=j-1$ ones in the original hidden string, if $`2k<n-1`$ every such walk reaches $-1$. Otherwise every walk with $k+1$ ones reaches $+1$ and can be reversed. This gives exactly $\min(d_j,e_j)$ disjoint occupied-to-empty pairs in each sector. Exchanging these pairs saturates the bound. The matching defines a possible global interaction, with no requirement that an actual physical message travels along this arbitrary ordering.

A first visit to $-1$ at step $2a+1$ needs a nonnegative walk returning to zero after $2a$ steps, followed by a down step. Of the $\binom{2a}{a}$ return walks, $\binom{2a}{a+1}$ visit $-1$, by the same reflection. Their difference gives the displayed Catalan coefficient. The unconstrained suffix has total probability one. This proves the formula and explains why adding one more hidden bit sometimes has no effect.

At $q=1/3$ the successive cutoffs for $n=2,4,6,8$ are 0.66667, 0.81481, 0.88066 and 0.91724. An empty probability above 0.90 therefore requires at least eight sites. A one-sided lower confidence bound can replace the true probability, with uncertainty in $q$ also accounted for. For finite $n$ even just the all-ones string prevents probability one. As $n$ increases, $K_n\to1$ since a negatively biased walk eventually falls below zero with probability one. This also follows by bounding the probability of no visit by the probability the final height is nonnegative and applying the law of large numbers.

A directed energy-conserving transition with a finite bath is a familiar constraint in thermal operations. See [Scharlau and Müller, Lemma 8 and its proof](https://arxiv.org/pdf/1605.06092). Here the conserved count plays the role of the equally spaced bare energy. The time generator is constrained by passivity separately.

## 3. What the local energy increment costs

Suppress $t>0$ in $p=p(t)$. Write $K=K_n$ and let

$$
 \mu=\mathrm{tr}\left[H\left((|1\rangle\langle1|-|0\rangle\langle0|)
                  \otimes\tau^{\otimes(n-1)}\right)\right].
$$

This difference of mean energies divided by $\hbar$ includes the interaction energy. It can also be read from the initial phase derivative in section 6. It is generally different from the energy assigned to the bare switch. A finite difference at just one time cannot give this derivative without a further regularity scale.

**Sharp tradeoff.** For $`0<p\le K`$ put $\theta=2\arcsin\sqrt{p/K}$. Then

$$
 \boxed{
 \mu t\ \ge\ \min_{\theta\le y\le\pi}
 y\left[m-1+\frac{K}{2(1-q)}
 \left(1-\sqrt{1-\frac{p}{K\sin^2(y/2)}}\right)\right].}
$$

Equality is attainable at each such $p$ and $m\ge1$. For unknown $n$, replace $K$ by 1. This is the infimum over sizes. Increasing $K$ enlarges the allowed interval and decreases the second term at fixed $y$, as seen by rationalizing the square root. For $`0<p<1`$ one can approximate the $K=1$ optimum with $K_n$ by taking $n$ large and increasing $y$ slightly if needed. No finite size has $K=1$.

For instance, with $q=1/3$, $p=1/2$ and $m=3$, even the unknown-size lower bound gives $\mu t\ge4.19190$. Section 6 gives a two-passive control with the same $q,p$ and $\mu t=\pi$.

### A bounded spectral interval

Consider any probability measure on $[0,u]$ whose mean of $e^{-ix}$ has modulus at most $\sqrt{1-z}$, with $`0<z\le1`$. Its mean of $x$ is at least

$$
 C(z,u)=\min_{2\arcsin\sqrt z\le y\le\min(u,\pi)}
 \frac y2\left(1-\sqrt{1-z/\sin^2(y/2)}\right).
$$

The interval must be nonempty. If $u<\pi$, centering the phase arc gives real part at least $\cos(u/2)$ and forces $z\le\sin^2(u/2)$. Equality forces equal weights at 0 and $u$.

Here is a proof of the minimum. Minimize the mean of $x$ over the compact convex hull of $(x,\cos x,\sin x)$ subject to the last two coordinates lying in the closed disk of radius $\sqrt{1-z}$. Start with $z<1$ and $u>2\arcsin\sqrt z$. The disk has a strictly feasible point by taking equal endpoint weights on $[0,\min(u,\pi)]$. Separate the hull from the open product of the half-line below the optimal mean and the open disk. The separating normal's first component is nonnegative by unboundedness of the half-line and strictly positive by strict feasibility. The optimizer touches this plane, so its measure is supported on global minima of

$$
 g(x)=x+A\cos x+B\sin x
$$

for suitable $A,B$. Zero belongs to its support, since shifting left would otherwise preserve the modulus and reduce cost. No minimizing point reaches $2\pi$, since $g(x+2\pi)=g(x)+2\pi$. There is at most one other minimum. Indeed $g'(0)\ge0$ and in one period the strict negative set of $g'$ is at most a single interval, with the preceding and following parts nondecreasing. The only possible second minimum is the end of its descent, truncated at $u$ if necessary. A second point $y>\pi$ could be reflected to $2\pi-y$ to reduce cost at fixed modulus. Thus the optimizer uses 0 and $y\le\min(u,\pi)$. Putting mass $a$ at $y$ gives modulus squared $1-4a(1-a)\sin^2(y/2)$, minimized in cost at the smaller feasible $a$. This yields $C$. For $z=1$ pass to the limit from below. The minimizing $y$ must tend to $\pi$ and $a$ to $1/2$.

This is related to the arbitrary-fidelity mean-energy bound of [Hörnedal and Sönnerborn](https://arxiv.org/abs/2301.10063). The explicit upper cap $u$ keeps the mean-energy and width costs tied to the same block.

## 4. Proof and attainment of the energy tradeoff

Put $X_j=P(H_j-l_j I)P$ on the occupied subspace and $Y_j=Q(h_j I-H_j)Q$ on the empty one. Both are positive semidefinite. Write $\alpha=q/(1-q)$. Splitting the mean difference at the intervening gaps gives

```math
 \mu=\sum_{j=1}^n v_j d_j g_{j-1}
       +\sum_{j=1}^{n-1}v_j(\mathrm{tr} X_j+\alpha\,\mathrm{tr} Y_j).
```

Indeed $d_j=e_{j-1}$ and $v_{j+1}=\alpha v_j$, with $X_n=0$, $Y_0=0$. The first sum is at least $(m-1)W$, since its weights sum to one.

In each sector choose $r_j=\min(d_j,e_j)$ orthonormal occupied vectors whose span contains the support of $P U_j^\dagger Q U_j P$. Their leakage probabilities to the empty subspace sum to the full transition trace. For each vector $v$ use its spectral measure of $t(H_j-l_j I)$. The squared modulus of its mean phase is the survival probability, at most one minus the leakage. Average these measures with weight $v_j/K$ per vector. The squared modulus of the mean of the combined phases is at most the mean squared modulus, hence at most $1-p/K$. The mean spectral value of the mixture is at most $`t\sum_j v_j\,\mathrm{tr} X_j/K`$. The spectral interval is $[0,Wt]$.

Repeat on the empty subspace with $t(h_j I-H_j)$. The reverse leakage trace is the same by unitarity, since each transition trace equals $`d_j-\|P U_j P\|_2^2`$. These reversed phases conjugate the survival amplitudes up to sector phases and have the same moduli. The same lower bound therefore applies to both contributions. Setting $u=Wt$ yields

$$
 \mu t\ge (m-1)u+(1+\alpha)K C(p/K,u).
$$

Every allowed $y$ in $C$ is at most $u$, proving section 3.

**Attainment.** Choose a minimizing $y$, set $W=y/t$ and take

$$
 a=\tfrac12\left(1-\sqrt{1-p/(K\sin^2(y/2))}\right).
$$

Set the vacuum energy to zero and the full energy to $(mn-1)W$. For $`1\le j<n`$ use $l_j=(mj-1)W$ and $h_j=mjW$. Pair the occupied and empty vectors as in section 2. On each pair in this order use

```math
 H_j=l_j I+W
 \begin{pmatrix}
 a & \sqrt{a(1-a)}\\
 \sqrt{a(1-a)} & 1-a
 \end{pmatrix}.
```

Assign the bottom to each unpaired occupied vector and the top to each unpaired empty one. The displayed matrix after the plus sign, apart from $W$, is a rank-one projection. Each pair contributes leakage $4a(1-a)\sin^2(y/2)$, and occupied and empty mean costs are both $aW$. This gives the requested $p$ and equality for $\mu$. Across $m$ copies at total count $s$, energy lies in $[ms-m,ms]W$. These intervals are ordered, so the reference is $m$-copy passive. At $m+1$ copies the gap bound would require $g_j\ge mW$, impossible since the gaps are $(m-1)W$. This construction includes the sharp size bound at $y=\pi$, $a=1/2$.

For the one-variable numerical minimization, when $`0<p<K`$ write $s=\sqrt{1-p/(K\sin^2(y/2))}$. The cost is $y[m-1+c(1-s)]$ for $c=K/(2(1-q))$. Its second derivative is $-c(2s'+ys'')>0$ on $(\theta,\pi)$ because

$$
 -ys''/s'=y[(1+s^{-2})\cot(y/2)/2+1/\sin y]\ge y(2+\cos y)/\sin y>2 .
$$

The last inequality follows since the derivative of $y(2+\cos y)-2\sin y$ is minimized at $\pi/2$ with value $2-\pi/2>0$. The derivative of the cost goes from negative to positive, so bisection suffices.

## 5. A closed expression for short delays

Let $S=\lim_{t\to0}p(t)/t^2$. For $m>1$,

$$
 \boxed{\mu^2\ge 4(m-1)\left(\frac{m-1}{K}+\frac1{1-q}\right) S.}
$$

To see the precise constant, return to the bound involving $C$ at $u=Wt$. For each allowed $y\le Wt$ use $\sin^2(y/2)\le y^2/4$. Rationalization gives

$$
 \frac{y}{2t}\left(1-\sqrt{1-\frac{p(t)}{K\sin^2(y/2)}}\right)
 \ \ge\ \frac12\left(W-\sqrt{W^2-\frac{4p(t)}{Kt^2}}\right),
$$

since the expression $v-\sqrt{v^2-b}$ decreases with $v$ for $v\ge\sqrt b$. Let $t$ tend to zero. Minimizing $(m-1)W+c(W-\sqrt{W^2-4S/K})$ over $W\ge2\sqrt{S/K}$ gives the claim. The matching in section 4 with $a=(m-1)/(2(m-1)+K/(1-q))$ attains it for any positive $W$. The bound for $m=1$ is trivial. These are initial derivatives, which require bandwidth or regularity control to estimate at finite resolution.

## 6. A finite experiment without measuring energy

The following test uses the same site in two settings. It requires calibrated phase preparation and readout, and an ideal continuous delay law. It imposes no upper bound on the unknown frequencies.

**Why phase is informative.** Prepare the switch in $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$ while leaving the hidden product unchanged. Write $R=|1\rangle\langle0|$ on the switch with identity on the rest. The complex transverse response is

```math
 f(t)=2\,\mathrm{tr}\!\left[R^\dagger U(t)
 (|+\rangle\langle+|\otimes\tau^{\otimes(n-1)})U(t)^\dagger\right]
 =\sum_{a,b}v_{j(a)}|\langle a|R|b\rangle|^2 e^{-i(E_a-E_b)t},
```

where $a,b$ refer to joint energy and count eigenvectors with $j(a)=j(b)+1$. Only the raising part of the initial coherence contributes, since $H$ conserves count. The coefficients are nonnegative and sum to one. The first frequency moment is $i f'(0)=\mu$, by $RR^\dagger=P$ and $R^\dagger R=Q$.

If $`p(t_*)\ge p_0`$ for a fixed delay $`t_*>0`$, then $`Wt_*\ge2\arcsin\sqrt{p_0}`$ by the survival arc argument even without knowing $n$. Every harmonic in $f$ must satisfy

```math
 E_a-E_b \ge (m-1)\,\frac{2\arcsin\sqrt{p_0}}{t_*}.
```

Draw $t$ independently with density $2(1-t/L)/L$ on $[0,L]$. Read the switch in the basis containing $(|0\rangle+e^{-i\omega_0t}|1\rangle)/\sqrt2$, recording a hit for that vector. Conditional on $t$, the hit probability is $(1+\mathrm{Re}(e^{i\omega_0t} f(t)))/2$. Averaging over delays gives

```math
 P_{\rm hit}=\tfrac12\left[1+\mathbb E_Y\,\mathrm{sinc}^2((Y-\omega_0)L/2)\right],
```

with $Y$ distributed by the spectral weights above and $\mathrm{sinc}(x)=\sin(x)/x$ extended at zero. This follows by direct integration of the cosine. If all lines lie at least $\Delta>0$ above the target, $P_{\rm hit}\le(1+4/(\Delta L)^2)/2$.

**Prespecified test of $m\ge3$.** Fix a time unit $T_0$, set $`t_*=2T_0/3`$, $\omega_0=\pi/T_0$, $L=16T_0$ and $p_0=\sin^2(3\pi/16)$. Use independent preparations on one fixed device.

1. Load one, wait $`t_*`$ and count empties. Require at least **62 of 155**.
2. Run the randomized phase experiment. Require at least **89 of 136** hits.

Reject only if both thresholds are reached. If $`p(t_*)\le p_0`$, the first binomial upper tail is below 0.009852. Otherwise, under three-copy passivity every spectral line is at least $9\pi/(8T_0)$, giving $\Delta L=2\pi$. The second hit probability is at most $(1+\pi^{-2})/2$, with upper tail below 0.008981. This is a union of two null cases, each of which needs a specific hurdle crossed. The larger tail bounds the overall false rejection probability.

**Alternative with power 0.990266.** Let $q=1/3$ and set $n=m=2$, $W=\pi/T_0$, $a=1/2$ in section 4. This is the direct transfer model of [R582](../Draft-R582/Transfer.md) up to a choice of phase. The loss is $(2/3)\sin^2(Wt/2)$ and $f(t)=(e^{-iWt}+e^{-2iWt})/2$. The probabilities of the two desired outcomes are therefore $1/2$ and $3/4$. Multiplying their independent binomial tails gives the stated power. The [script](edge.py) checks the matrix predictions and delay integral, and evaluates the tail bounds with rational numbers. A rejection challenges the conjunction of passivity and the model assumptions. The witness does not implement a work-extraction cycle or identify where the lost excitation went.

## 7. Why a fixed clock grid changes the answer

Consider replacing $H$ by $H+cN$ for $c>0$. Any fixed count-preserving $H$ becomes passive at any prescribed finite depth $m$ if $c$ exceeds $m$ times the original spectral span. All occupation histories using only count-diagonal interventions are unchanged for all times. At delays on a grid $h\mathbb Z$ even the full unitaries coincide for $c=2\pi k/h$, $k$ a positive integer. The [example](edge.txt) gives identical gates on 121 tested times for passivity depths 2 and 122.

For any finite list of incommensurate delays, arbitrarily large shifts give arbitrarily close unitaries. Fix a frequency unit and consider the sequence of phase vectors at integer multiples of that unit in a product of circles. A convergent subsequence exists by compactness. Differences of widely separated subsequence indices give arbitrarily large shifts whose phase vectors approach the identity. Count eigenvalues are finite, so the resulting unitaries converge in norm on the entire list. Every fixed finite decision tree with finitely many such delays has converging outcome laws as well. Exact algebraic identification in the absence of noise is a separate question.

The randomized experiment uses **continuously distributed physical delays** even though it has finitely many trials. It can be implemented mathematically without logging an infinitely precise reading, for example by taking the absolute difference of two independent uniform times and rotating the readout phase with a continuous reference. A finite menu of digital delays does not have the uniform guarantee against an unbounded spectrum. A bound $\epsilon$ on total variation of the actual delay law from the ideal one raises the phase probability ceiling by at most $\epsilon$ under exact phase tracking. For a discrete grid this bound is vacuous. Errors in the occupation probe or phase operations need their own calibration and revised decision thresholds.

Thus the test trades a global energy assumption for a timing and phase assumption that must itself be justified in an observer-based theory. No laboratory or hardware data are claimed.
