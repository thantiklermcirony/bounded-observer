# One mixed register, two lists of phase instructions

**Daniel John Murray · Bounded Observer R445 · Written theorem for review**

[Study guide](README.md) · [Main result](Main.md) · [Marker identity and the laboratory bound](Laboratory.md)

At a sparse set of visits the apparatus records a basis bit. Between these visits it must preserve some of the input coherence. We use the recorded bits to decide when to change lists. The proof also counts unobserved alternatives to bound the size of each list. Those alternatives are never consulted by the apparatus.

## 1 · A fixed interval of thresholds

Use the following closed experiment through $N$ visits. The examiner has working dimension at most $D_N$ including the port qubit, clock and all workspace. Before each active visit it applies a fixed unitary. Its initial working state is arbitrary. A visible time flag starts at zero. On the first warning the port is replaced by zero, its time is flagged and the examiner freezes. Any effect on the visible state at any terminal tick is allowed. The $J_N$ examiners are specified at design time, with $\ln J_N$ polynomially bounded and $\log_2 D_N=O(N)$. The simulator acts only on the port, flag and its own private registers. There is no intermediate disposal or outside storage.

Let $p_i=2^{-d_i/N}$, $d_i\ge0$, $i=0,1$. After removing a known diagonal phase, the overlap is $c_N\ge0$ with $c_N\to c<1$. Set

```math
f=N^{-1/4},\qquad q_i=1-\frac{1-p_i}{f},\qquad
c'_N=\frac{c_N\sqrt{p_0p_1}}{1-f}.
```

For sufficiently large $N$, $`0<q_i\le1`$ and $`0\le c'_N<1`$. Mark visits independently with probability $f$. On a mark record the port basis bit $i$ privately. At threshold $u$ stay quiet while the product of the $q_i$ for the recorded bits is at least $u$. Otherwise warn immediately. Unmarked visits apply a trace-preserving dephaser of overlap $`c'_N`$ with the original phase restored. The [marker identity](Laboratory.md) gives the original filtered channel upon averaging over a uniform threshold. Here we approximate the experiment at **each** specified threshold.

Choose two real unit vectors $e_0=(1,0)$ and $e_1=(c,\sqrt{1-c^2})$. With entropy in bits, define
$$
H(z)=S((1-z)e_0e_0^\top+ze_1e_1^\top),\qquad
d(z)=(1-z)d_0+zd_1 .
$$
Fix $`0<u_0<1`$, put $B=-\log_2 u_0$ and let
$$
R=R_{u_0}=\max_{0\le x,z\le1,\ xd(z)\le B}xH(z).
$$

**Claim.** For $0\le v\le R$ the threshold experiments throughout $[u_0,1]$ admit a single repeated device with a preserved threshold label, a private launch flat on $r$ coordinates and otherwise pure, and total private dimension $m_N$ satisfying
$$
\frac{\log_2 r}{N}=v+o(1),\qquad
\frac{\log_2 m_N}{N}\le\max(v,R-v)+o(1).
$$
The error tends to zero uniformly in threshold, design, initial state, terminal visit and effect. The construction also works for a chosen sequence $v=v_N$ in the indicated range. The private entropy for a fixed threshold is $\log_2 r$. Only polynomially many distinct threshold decisions occur, since a product is $q_0^a q_1^b$ with $a+b\le N$.

## 2 · A length budget measured by time and marks

There are finite $\alpha,\beta\ge0$ such that
$$
\alpha=\max(0,\max_z[H(z)-\beta d(z)]),\qquad
\alpha+\beta B=R .
$$
Indeed the optimal value as a function of the cost budget is nondecreasing, bounded and concave. For convex weights $w_i$ combine feasible pairs by $x=\sum_i w_i x_i$ and $z=\sum_i w_i x_i z_i/x$ for $x>0$. Cost is linear and concavity of entropy preserves at least the weighted reward. At $x=0$ both vanish. At the interior budget $B>0$ choose a finite supporting slope $\beta\ge0$ between the right and left secant slopes. Thus $x(H(z)-\beta d(z))\le R-\beta B$ everywhere. A maximizing feasible pair gives the reverse inequality on taking the maximum. Maximizing in $x$ gives the claimed $\alpha$.

Let $`z_*`$ maximize $H(z)-\beta d(z)$ and diagonalize its environment mixture $\tau$ in a real orthonormal basis $b_j$ with eigenvalues $\tau_j$. Both eigenvalues are positive. The determinant of the mixture is $z(1-z)(1-c^2)$, so moving a small distance $y$ from either endpoint gains entropy of order $y\log(1/y)$ at only linear cost. Set $\ell_j=-\log_2\tau_j$. Differentiating the entropy toward either endpoint gives
$$
\sum_j |\langle b_j,e_i\rangle|^2\ell_j\le\alpha+\beta d_i .
$$
In fact the left side minus $`H(z_*)`$ is the entropy derivative in that direction, by differentiating the trace of $-\tau\log_2\tau$ along a trace-zero perturbation. The cost derivative is $`d_i-d(z_*)`$.

Represent the unmarked dephaser by real diagonal Kraus matrices $A_j$ with entries $`(A_j)_{ii}=\langle b_j,e'_{i,N}\rangle`$, where $`e'_{0,N}=(1,0)`$ and $`e'_{1,N}=(c'_N,\sqrt{1-(c'_N)^2})`$. The known correcting port phase is understood after each unmarked operation. The same length inequality for $`(A_j)_{ii}`$ holds up to $o(1)$. Define

```math
d'_i=-N\log_2 q_i=O(1/f),\qquad
f d'_i=d_i+O(1/(Nf)).
```

These estimates follow by expanding the logarithm with $(1-p_i)/f=O(1/(Nf))$.

On a surviving prefix of length $n$ use the quantity

```math
P_n=\alpha n+\beta\sum_{\text{marks so far}}d'_i .
```

It is nondecreasing and $P_n\le N(\alpha+\beta B)=NR$, since survival at $u\ge u_0$ bounds the sum by $NB$. The first segment ends after the first surviving tick with $P_n\ge Nv$. Switch at launch for $v=0$. With no crossing before stopping, the second segment is empty. The crossing overshoot is $O(1/f)$. Time and the marker record alone determine this decision.

## 3 · A tail bound for either segment

During the segment being analyzed, expand each ideal unmarked operation in its two Kraus alternatives. The calculation sums over these alternatives with their Born weights. A mark always gives the basis outcome with its Born weight and then determines survival. The other segment may be ideal or may use a fixed sequence of phase instructions independent of future marks.

On each active visit of the selected segment set $Y_t=\ell_j$ for unmarked Kraus outcome $j$ and $`Y_t=-\beta d'_i`$ for marker bit $i$, including the first warning. Set it to zero outside the segment and after stopping. Segment membership for this visit is known from the past. Given that past, the marker coin is fresh. With input diagonal $z_i$ the conditional mean on an active visit is

```math
\sum_i z_i\left[(1-f)\sum_j |(A_j)_{ii}|^2\ell_j-\beta f d'_i\right]
\le\alpha+\zeta_N ,
```

where $\zeta_N\ge0$ is the largest positive excess of a bracket over $\alpha$ and tends to zero. This uses only the reduced port state. It does not require a basis measurement on unmarked visits.

Put $\xi_N=\zeta_N+N^{-1/8}$. The centered increments have absolute value at most $C/f$ for a constant $C$ depending on the fixed interval and model. The bounded-difference martingale estimate and a union bound over prefixes give probability at most

```math
\eta_N=N\exp\!\left[-N^{3/4} f^2/(2C^2)\right]
```

that the centered sum ever exceeds $N^{7/8}$. This follows by bounding each conditional exponential moment at parameter $t>0$ by $\exp(t^2 C^2/(2f^2))$ and optimizing $t$. Off this event the sum of the segment's unmarked lengths on any surviving prefix is at most the increase of $P_n$ during that segment plus $N\xi_N$. At a first warning use the preceding quiet prefix, since the warning visit adds no unmarked letter.

The first segment's increase in $P_n$ is at most $Nv+O(1/f)$, and the second's is at most $N(R-v)$. Consequently, for $s=v$ in the first segment and $s=R-v$ in the second, the probability of total length above $N(s+2\xi_N)$ at any terminal visit is at most $\eta_N$ for sufficiently large $N$.

Keep only plans of at most $M=\lceil2Nf\rceil$ marks. The omitted probability $\pi_N$ is at most $e^{-Nf/3}$ by the binomial bound. Conditioning on retained plans changes trace distance by at most $\pi_N$. The length tail for this conditional experiment is at most $\eta_N/(1-\pi_N)$. **The drift estimate was made before conditioning.** An individual plan known in advance need not satisfy it. The lists below are shared across the plans.

## 4 · Approximate a whole segment by a finite list

For every calendar tick draw an independent uniform sign $\omega_t$. The instruction on an unmarked visit in this segment is
$$
A_0+\mathrm i\omega_t A_1
$$
followed by the known phase. This is a unitary because its diagonal entries have squared modulus one. Averaging it as a channel gives the ideal unmarked operation. Fresh signs give that operation even after arbitrary earlier controls.

First approximate the first segment with the second still ideal. Next hold the selected first list fixed and approximate the second with a **common** second list for every first script. We prove the single-segment estimate for both comparisons.

Fix a design, terminal visit, threshold cell and, if applicable, earlier script. For a single sign vector $\omega$ write the isometry from the working input to the visible output and auxiliary labels as

```math
V_\omega=\sum_g |g\rangle\otimes\sum_w\chi_{g,w}(\omega)B_{g,w},\qquad
\chi_{g,w}(\omega)=\mathrm i^{|w|_1}\prod_{t:w_t=1}\omega_t .
```

The label $g$ retains the plan, recorded outcomes, first warning and split data, and Kraus indices in any other ideal segment. The maps $B_{g,w}$ include the square roots of the plan probabilities. At fixed $g$ the sampled positions are fixed and $w$ gives the binary Kraus choices at those positions. Expanding the product of instructions gives this formula. Neither the cutoff on marks nor the split consults $w$. The characters for different words at fixed $g$ are orthonormal under uniform signs. No relation between different groups is needed since their labels are traced separately. These labels specify a dilation for the estimate. The actual sampled apparatus will store no unmarked Kraus indices.

Write $K=2^{N(s+2\xi_N)}$. Within each group keep words whose length is at most $\log_2 K$, giving $V_\omega^{\rm good}$. Put $T_\omega=V_\omega-V_\omega^{\rm good}$. Each retained word has product of $\tau_j$ at least $1/K$, and these products sum to at most one in its group. Hence there are at most $K$ retained words per group. Averaging $V_\omega^\dagger V_\omega=I$ gives $\sum_{g,w}B_{g,w}^\dagger B_{g,w}=I$. Cauchy–Schwarz within each group and orthogonality of the characters give

```math
\begin{aligned}
\|V_\omega^{\rm good}\|&\le\sqrt K,\qquad
\|T_\omega\|\le1+\sqrt K,\\
\mathbb E_\omega T_\omega^\dagger T_\omega
&=\sum_{g,w\ \mathrm{dropped}}B_{g,w}^\dagger B_{g,w}
\preceq\frac{\eta_N}{1-\pi_N}I .
\end{aligned}
```

All operator norms here are spectral norms. The last inequality evaluates the tail probability on every possible input, summed over the retained plan distribution.

Take $L$ independent scripts. With $\delta=N^{-2}$ require two simultaneous estimates.

1. In each nonempty retained group the empirical mean of $\chi\chi^\dagger$ on the kept characters lies between $(1-\delta)I$ and $(1+\delta)I$. One summand has mean $I$ and norm at most $K$.
2. For each experiment the empirical mean of $T_\omega^\dagger T_\omega$ is at most $\delta^2 I$. These positive summands have norm at most $4K$ and mean at most $\eta_N I/(1-\pi_N)$.

The [matrix estimate below](#matrix-estimate) gives failure probabilities at most $2K\exp(-L\delta^2/(3K))$ per group and $D_N\exp(-L\delta^2/(8K))$ per experiment for large $N$. The number of groups per experiment is at most exponential in $N$ since all labels use $O(N)$ bits. The logarithm of the number of designs is polynomial. Visits and threshold cells add polynomial factors. In the second comparison the earlier list also has at most exponential size. Thus $`L=\lceil K\,\mathrm{poly}(N)\rceil`$ with a sufficiently large polynomial permits a single successful list for all these tests. This needs no net of input states or terminal effects.

To see why both estimates matter, fix an input density matrix. The first bound places the empirical kept output between $1\pm\delta$ times the ideal kept output in positive order, by congruence with the word amplitudes in each group and summing. Its trace-norm error is at most $\delta$, as seen by testing the positive and negative spectral projections of the difference. For ideal averaging, the omitted output is positive with trace at most $\eta_N/(1-\pi_N)$. In the empirical list the omitted terms can interfere with the kept terms. Stack the $L$ full isometries with coefficients $1/\sqrt L$ on orthogonal script labels. The stack has norm one and its omitted stack has norm at most $\delta$ by the second estimate. Expanding the difference between the full and kept outputs gives two cross terms of trace norm at most $\delta$ each and a quadratic term of norm at most $\delta^2$, by trace-norm Cauchy–Schwarz. Tracing the auxiliary labels preserves the bound.

The error per comparison in trace norm is consequently at most $3\delta+\delta^2+\eta_N/(1-\pi_N)$. Apply the second comparison to each first script and average. The two bounds add, and discarding the unlikely plans costs another $\pi_N$ in trace distance. This proves uniform convergence for the independent pair of finite uniform lists.

## 5 · One physical program register

Let the first list have size $r$ and the second size $m\ge r$. Choose the second sample size as the larger of $r$ and its sufficient size. Take the first register label uniformly mixed on the first $r$ coordinates of $\mathbb C^m$. The label controls the first script. At the switch apply the $m$-point Fourier transform once, then use the label for the second script. For $v=0$ the first segment is empty and $r=1$ suffices.

For a fixed initial label and a fixed surviving marker history at the switch, the Fourier column has squared moduli $1/m$. Subsequent instructions preserve the new label, so tracing it gives exactly the second uniform average. Distinct plans, marker records and warning times are stored orthogonally. At any terminal time the plan and recorded prefix determine whether and when the switch occurred. Thus paths with different switch decisions cannot interfere after the private trace. A branch stopping before the switch already has the correct first mixture. Averaging the initial labels gives exactly the independent-list prediction. A physical second program register is unnecessary.

Use a pure superposition of retained plans with amplitudes equal to the square roots of their conditional probabilities. Preserve the plan label. There are $P_N=\sum_{j\le\min(N,M)}\binom Nj=2^{o(N)}$ plans and $M$ three-state slots, initially blank, for their recorded bits. On a mark append the incoming bit coherently into the next blank slot. Keep that bit at the port on survival. On failure set the port to zero and save the time privately and visibly. Earlier warning branches remain frozen except for the private clock. Each map is isometric on the required columns, since earlier records remain distinct and the two marker bits occupy orthogonal states. No public measurement is needed to decide the switch. The potential is a function of the clock, plan and record, so the Fourier gate is controlled by those registers.

At each position complete the prescribed columns to a unitary. One fixed table controlled by an $(N+1)$-position clock, followed by a cyclic increment, realizes the whole device after the examiner's control at every tick. The unused final position may use identity. The table acts only on the port, flag and private registers. The number of private dimensions is at most

```math
m_N\le m\, C_N (N+1)^2 P_N 3^M ,
```

where $C_N=O(N^2)$ counts threshold cells. The two time factors cover the clock and private copy of the warning time. A chosen threshold label is pure. The first and second sampling bounds give $\log_2 r/N=v+o(1)$ and $\log_2 m/N=\max(v,R-v)+o(1)$. All other factors have zero rate. The slack depends on the fixed lower endpoint $u_0$. No uniform bound on supporting slopes as $u_0$ approaches one is needed.

## Matrix estimate

Here are details of the concentration step. For independent positive $d$-dimensional matrices $X_j\preceq kI$ with $\mathbb E X_j\preceq\mu I$, scalar interpolation gives $\mathbb E e^{\theta X_j/k}\preceq e^{\mu(e^\theta-1)/k}I$ for $\theta>0$. The trace inequality $`\mathrm{Tr}\,e^{A+B}\le\mathrm{Tr}\,e^Ae^B`$ for Hermitian matrices permits conditioning on the last summand and iterating. Markov's inequality yields

```math
\Pr\!\left[\lambda_{\max}\!\left(L^{-1}\sum_j X_j\right)\ge y\right]
\le d\exp\!\left[-\frac{L}{k}\bigl(\theta y-\mu(e^\theta-1)\bigr)\right].
```

For exact mean $I$, interpolation with $\theta<0$ gives the corresponding lower-tail estimate for the least eigenvalue. Use $\theta=\ln(1\pm\delta)$ at $y=1\pm\delta$ for the Gram estimates, giving exponent at least $L\delta^2/(3k)$ for $0<\delta<1$. For the omitted effect take $k=4K$, $y=\delta^2$, $\theta=1$ and use $\eta_N/(1-\pi_N)=o(\delta^2)$.

For completeness, pinch $e^A$ into the $l$ eigenspaces of $B$, writing the resulting block diagonal matrix as $P$. Blockwise Cauchy–Schwarz gives $e^A\preceq lP$. Taking the operator logarithm preserves order, by its integral formula using the order reversal of $(X+tI)^{-1}$. Eigenvalue monotonicity after adding $B$ then gives $`\mathrm{Tr}\,e^{A+B}\le l\mathrm{Tr}\,Pe^B=l\mathrm{Tr}\,e^Ae^B`$. Apply this to sums of $n$ copies acting on distinct tensor factors. Both traces become $`n`$th powers and the number of distinct eigenvalues of the sum of the copies of $B$ is at most $(n+1)^d$. Taking $`n`$th roots and sending $n$ to infinity removes the factor.
