# Clean memory in one site of a single wedge

**Bounded Observer R570 · Conditional written proof for review**  
[Midpoint](../Draft-R569/Cut.md) · [Finite comparison](Hand.md) · [Layer energy](../Draft-R566/Fock.md) · [Preparation protocol](../Draft-R569/Blank.md) · [Checks](purity.py) · [Transcript](purity.txt)

One site of the open midpoint has an extensive supply of low-entropy degrees of freedom. **With calibrated, arbitrary number-preserving unitaries on that site, the sharp yield is about 0.945 clean logical qubits per site mode** in the specified limit. The integral below is the exact answer. The number is quadrature. Passive rotations of the single-particle modes give zero asymptotic rate for a pure block of designated modes, although even they can expose a growing supply. Preparing any positive fraction of the modes as a pure block costs extensive energy in the transfer Hamiltonian.

These are three different restrictions on the same state. No fresh pure register, extra draw of the doors, bath or measurement with selection of favorable outcomes enters the compression. Calibration, control and the ability to use the resulting code are substantive extra inputs.

## 1. State and limiting occupation law

Use [Cut §§1–2](../Draft-R569/Cut.md) and its ensemble hypotheses, with unmarked five-door tables, the whole open determinant, $b=3/4$, $\beta=q^{96}$ and $L=\lfloor(3/16)\log_{1/b}\beta\rfloor$. Work conditionally on the actual tuple. Write $N=4q^2$ for the number of modes **on one site** in this note. The global input is the pure $N$-fermion midpoint wedge on $2N$ modes, with occupied projector $Q$. Let $H$ select site A. In the eigenbasis of $`C_A=HQH|_A`$ with eigenvalues $p_i$, the local state is diagonal with weights

```math
 w(x)=\prod_{i:x_i=1}p_i\prod_{i:x_i=0}(1-p_i),
 \qquad x\in\{0,1\}^N .
```

This product follows from the Schmidt expansion of that one wedge. The site B partner is retained throughout. Averaging over unknown tuples before selecting the controls would change the problem.

Let $P(\theta)=1_{(1,\infty)}(T(\theta))$ be the eight-dimensional growing-band projector on a commuting phase pair and $C(\theta)$ its four-dimensional restriction to A. Define the probability law $\mu$ by

```math
 \int f\,d\mu=\frac14\int_{\mathbb T^4}
       \mathrm{Tr}_4 f(C(\theta))\,d\theta_{\rm norm}.
```

For every continuous $f$ on $[0,1]$, $`N^{-1}\sum_i f(p_i)\to\int f\,d\mu`$ in probability over the doors. For polynomials this follows by telescoping with the normalized Frobenius comparison in Cut and averaging phase differences. Uniform polynomial approximation suffices for the rest.

Two additional facts matter here.

* [Hand §§2–3](Hand.md) pairs the eigenvalues of each commuting block as $p,1-p$, both at finite height and in the growing band. The hand interchange takes one spin projector to the complement of the other while preserving the site. The actual finite midpoint is within $q^{-3+o(1)}$ in operator norm of its finite commuting approximation with high probability. Consequently $\sum_i p_i=N/2+o(1)$, including the unnormalized error.
* There is **no atom at either endpoint**. The gap makes $P(\theta)$ real analytic by a contour integral of the resolvent. At coincidence $C(0)=I_4/2$, so $\det(C(\theta)(I-C(\theta)))$ is analytic and nonzero there. Its zero set has Haar measure zero. To see this, fix the last coordinate at a point with a nontrivial slice and induct on dimension. Outside the zero set of that slice, each one-dimensional restriction has only isolated zeros. Fubini gives the assertion.

Write $h(p)=-p\log_2 p-(1-p)\log_2(1-p)$, using continuous endpoint values here and below. Set

```math
 s=\int h(p)\,d\mu,\qquad
 v=\int p(1-p)\log_2^2\!\frac{1-p}{p}\,d\mu,\qquad
 \boxed{\mathcal R=1-s}.
```

Both $`0<s<1`$ and $v>0$. Positivity of $s$ follows at coincidence by continuity. At phases $(-1,1,1,1,1)$ the upper hand of $T$ is $B^{-1}$ with norm $4/11$. Since $P\le T$, at least one eigenvalue of the site compression is below $1/2$ in a neighborhood of this point. The endpoint result then gives strictness. A uniform side-20 grid gives $\mathcal R\simeq0.94463166$ and $v\simeq0.29480515$ bits squared per mode. The [script](purity.py) also checks $`4\int p(1-p)\,d\mu`$ against the Cut quadrature for $\gamma$.

## 2. Exact finite question

Only A may be operated on. Use arbitrary unitaries commuting with its total occupation. The code may be chosen in advance. A clean $m$-qubit register in charge $k$ means a factor $\mathbb C^{2^m}\otimes\mathbb C^{a_k}$ inside that sector with a specified logical zero. Leftover dimensions count as failure. One can act on the code by the same logical gates in all sectors without mixing charges. The observable success probability is the weight of logical zero, including arbitrary spectator state.

Let $d_k=\binom Nk$ and let $w_{k,j}^{\downarrow}$ be the weights in charge $k$ sorted in decreasing order. The best success is exactly

$$
 P_{\rm opt}(m)=\sum_{k=0}^N
       \sum_{j=1}^{\lfloor d_k/2^m\rfloor} w_{k,j}^{\downarrow}.
$$

Indeed $2^m a_k\le d_k$. A projector of rank $a_k$ places diagonal weights in $[0,1]$ summing to $a_k$ on the eigenvectors, which gives the upper bound. Sorting within each sector attains it. This is a reversible permutation once the natural modes have been identified. No physical measurement of $k$ is required.

For a stronger, spatially specified output take an even number $r$ of designated site modes. Use the charge-$`r/2`$ subspace of this block as a code and choose a single fixed occupation pattern in it as the blank. It contains $m$ logical qubits if $\binom r{r/2}\ge 2^m$. Now the **exact** best success $P_{\rm block}(r)$ uses the same sum with upper index

$$
 a_k=\binom{N-r}{k-r/2}
$$

and out-of-range binomials zero. Only the other $N-r$ modes are spectators. The target blank itself is fixed independently of the realized tuple. Success $1-\eta$ means the final global state is within trace distance $\sqrt\eta$ of a state with the blank pure and uncorrelated even with the inaccessible partner. This follows by comparing the final vector to its normalized projection, without actually postselecting. This comparison includes the whole reference.

## 3. Sharp rate and fluctuations

Let $X$ have weights $w$, $K=|X|$, and $I_X=-\log_2 w(X)$ on its support. Two useful finite bounds for $t>0$ are

```math
 \Pr\{a_K>0,\ I_X\le\log_2 a_K\}
 \ \le\ P_{\rm block}(r)\ \le\ P_{\rm opt}(m)\
 \le\ \Pr\{I_X\le N-m+t\}+2^{-t}.
```

For the left bound each eligible sector has at most $a_k$ strings of weight at least $1/a_k$. For the right bound all success dimensions together number at most $2^{N-m}$. The lighter weights each cost at most $2^{-(N-m+t)}$.

Define the actual, tuple-dependent totals

```math
 S_N=\sum_i h(p_i),\qquad V_N=\sum_i p_i(1-p_i)
               \log_2^2\!\frac{1-p_i}{p_i}.
```

They are the mean and variance of $I_X$, with $S_N/N\to s$ and $V_N/N\to v$. Charge has mean $N/2+o(1)$ and variance at most $N/4$. For $m/N$ near $\mathcal R$ or smaller choose the least even $r\ge m+\log_2(N+1)$. This ensures the code fits by the largest binomial term and leaves $N-r$ proportional to $N$. Put $u=(K-r/2)/(N-r)$. When $|K-N/2|\le\sqrt{N\log N}$, for large $N$,

$$
 \log_2 a_K\ge (N-r)h(u)-\log_2(N-r+1)
              \ge N-m-O(\log N).
$$

The first inequality uses the maximal term of the binomial distribution of parameter $u$. The second uses $h(1/2+y)=1-O(y^2)$. The charge event has probability tending to one, and the right bound above can use $t=\log_2 N$.

**Conclusion.** Every fixed rate below $\mathcal R$ succeeds with probability tending to one, even for the fixed block. Above $\mathcal R$ success tends to zero even for the more flexible sector code. These are conditional probabilities converging in probability over the tuple. At a fixed positive rate margin the conditional error on the favorable side, or success on the unfavorable side, is exponentially small on sets of tuples of probability tending to one. Indeed one may use a small linear tolerance instead of $\sqrt{N\log N}$ for charge and a smaller linear tolerance for the information bounds. The charge log moment generating function has second derivative at most $N/4$. For the information in natural units each summand has log moment generating function $\log(p^{1-z}+(1-p)^{1-z})$. Its second derivative is uniformly bounded for $|z|\le1/2$ by boundedness of $x^{1/2}\log^2 x$ and a positive lower bound for the denominator. Centering, Taylor expansion and the exponential Markov inequality give both tails.

There is also a conditional second-order result. Let $m_\eta$ denote the largest size with success at least $1-\eta$, for fixed $0<\eta<1$. For either code convention,

```math
 m_\eta=N-S_N+\sqrt{V_N}\,\Phi^{-1}(\eta)+o_{\Pr}(\sqrt N),
```

where $\Phi$ is the standard normal distribution function. The centered information summands have uniformly bounded absolute third moments by boundedness of $x|\log x|^3$. At fixed Fourier argument, expanding the characteristic functions after division by $\sqrt{V_N}$ gives the normal limit since the summed third-order error is $O(N/V_N^{3/2})$. Thus $m=N-S_N+z\sqrt{V_N}+O(1)$ gives limiting success $\Phi(-z)$ by the finite bounds. Bracketing the desired quantile proves the formula. Replacing $S_N$ by $Ns$ at this precision would require a separate convergence rate.

## 4. The passive restriction

Suppose the only operation is a number-preserving one-particle rotation lifted to the exterior algebra. No extra modes or conditioning on measurement outcomes are supplied. For $r$ output modes and any pure target of fixed charge $j$, the largest possible success, optimizing also the target, is

$$
 \prod_{i=1}^j p_i^\downarrow
 \prod_{i=1}^{r-j}(1-p_i^\uparrow).
$$

If the target is a prescribed occupation pattern the same optimum holds. Indeed the block is again a restriction of a Slater wedge. Its most likely charge-$`j`$ eigenvector fills the $j$ largest eigenmodes of the block and empties the rest. By the minimum-maximum principle its largest eigenvalues are bounded above by the corresponding site eigenvalues and the smallest are bounded below. Selecting and routing those extreme modes attains both bounds.

For a useful common bound write $D_r(C)$ for the sum of the $r$ **smallest** eigenvalues of $C(I-C)$. Success is at most $\exp(-D_r(C_A))$ since both $p$ and $1-p$ are at most $e^{-p(1-p)}$. If $r/N\to\alpha>0$, then

```math
 \frac{D_r(C_A)}N\to
 \kappa(\alpha)=\max_{0\le t\le1/4}
    \left\{\alpha t-\int (t-p(1-p))_+\,d\mu\right\}>0.
```

The finite variational identity follows by sorting and taking the threshold at the $`r`$th entry. Convergence is uniform in $t$ by a finite mesh and a common Lipschitz bound. For small enough $t>0$ the measure below $t$ is less than $\alpha/2$ by absence of endpoint atoms. This proves the strict inequality. Passive success therefore vanishes exponentially for any positive fraction of designated modes.

**A growing exception at zero rate.** In the finite commuting approximation each of the $q$ diagonal color pairs has all phases equal, $C=0$ in the transfer of [Fock §1](../Draft-R566/Fock.md), and the original lower hand remains exactly full. On A this gives $2q$ occupied and $2q$ empty modes. The projection onto the growing band would give the wrong answer for these exceptional modes. For the actual tuple put $`\delta=\|Q-Q^0\|_{\rm op}`$ relative to the finite commuting midpoint. Every one of those modes has wrong-occupation probability at most $\delta^2$, by applying $Q$ or $I-Q$ to a unit mode. Joint failure is at most $4q\delta^2\le q^{-5+o(1)}$ by [Hand §3](Hand.md). A calibrated passive change of basis thus exposes $2q$ near-clean pairs with one fermion per pair, enough in dimension for the logarithmic controls in [Blank](../Draft-R569/Blank.md). Independent rotations on each pair are passive. Controlled interactions with other systems and the calibration protocol remain separate requirements. No optimal sublinear order is asserted.

The passive limitation concerns an actual block of output modes. An arbitrary choice of many-body logical coordinates could hide the entire sorting operation in the definition of a readout. Charging for that operation is essential to the comparison.

## 5. An energy obstruction for a physical block

Use the layer generator $\mathcal H=-\log\det B+d\Gamma(-\log T)$ of [Fock §1](../Draft-R566/Fock.md). Let $`P_*=1_{(1,\infty)}(T)`$ on the **actual** tuple, $`C_*=HP_*H|_A`$, and $`g=\min|\mathrm{spec}\,\log T|`$. The commuting gap, bounded spectral interval and small operator perturbation give $g\ge-\log b-o(1)$ and $`\|P_*-P_0\|_{\rm op}=o(1)`$ by the resolvent, where $P_0$ is the commuting growing band. The initial excess above the filled-band ground energy is

```math
 E_{\rm in}=\mathrm{Tr}((P_*-Q)\log T)=o_{\Pr}(N)
```

by Cut and Frobenius Cauchy–Schwarz. The law of $`C_*`$ also tends to $\mu$.

Consider any output state with one-particle matrix $G$ and excess $E_{\rm out}$. Even without assuming a final wedge, $0\le G\le I$ by fermionic occupations, so

```math
 E_{\rm out}\ge g\,\mathrm{Tr}\big(P_*(I-G)+(I-P_*)G\big)
                 \ge g\|P_*-G\|_F^2 .
```

Let $R\le H$ select $r$ designated modes. Success $1-\eta$ for a pure fixed-charge target on them implies $`\|RG(I-H)\|_F\le\sqrt{r\eta}`$. Indeed in the normalized successful projection the block factors off and all its one-particle cross correlations vanish. The original state is within trace distance $\sqrt\eta$ by projection of a purification. Every unit-mode occupation is a projection, hence the corresponding one-particle matrices differ by at most $\sqrt\eta$ in operator norm. Meanwhile $`\|RP_*(I-H)\|_F^2=\mathrm{Tr}(R C_*(I-C_*))\ge D_r(C_*)`$. Counting the two adjoint cross blocks yields

```math
 \boxed{E_{\rm out}\ge
  2g\left(\sqrt{D_r(C_*)}-\sqrt{r\eta}\right)_+^2 .}
```

For $r/N\to\alpha>0$ and vanishing failure, the required rise in mean layer energy per site mode is at least $2(-\log b)\kappa(\alpha)-o_{\Pr}(1)>0$. Exact conservation of this Hamiltonian on the given closed system forbids that preparation. At $\alpha\simeq\mathcal R$ the side-20 grid estimates the lower bound at about $0.00295$ layer units per site mode. This is a bound on changing the state in a particular transfer representation. It neither fixes a physical energy scale nor establishes a heat cost or a cyclic erasure process.

## 6. What the checks cover

[The program](purity.py) compares the two finite optima, passive formula and information bounds by enumerating $2^{16}$ occupations of a constructed noncommuting tuple. It tests near-coincident modes, checks passive bounds on rotated subspaces and evaluates the energy inequality using explicit wedge minors and a local permutation for two prescribed phase symbols. The grid numbers are deterministic estimates without certified quadrature errors. These checks do not sample the equilibrium ensemble. The extensive yield assumes access to a prepared cut and arbitrary coherent control within charge sectors. No efficient compilation, repeatable fuel supply, physical clock or empirical realization follows from this calculation.
