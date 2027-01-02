# A clock built from the same moving pairs

**Daniel John Murray · R557 · Local mathematical draft**  
[Reference calculation](reference.py) · [Rational checks](reference.txt) · [Contact certificate](contact.py) · [Recorded values](contact.txt) · [Which changes leave a trace?](Echo.md)

A previous calculation supplied the reading time from outside. Here the apparatus runs under one fixed finite Hamiltonian. All freely moving parts use the same two-gap rule and the same two amplitudes. A separate reversible interaction writes the record. This distinction is important. A tensor product of free systems alone would never write anything into an initially independent memory.

## 1. Claim and physical inputs

Prepare the measured pair adjacent at initial circumference 35 or 36. Use a finite cap of 840, hop strength $h=1$, making strength $0.45\le m\le0.55$, zero potential and zero price per place. Give each run its own reference pairs and a blank memory bit. At **any one terminal time in $[15,25]$**, without earlier measurement or selecting favourable clock outcomes, the probability of reading a one obeys

$$
p_{35}^{\rm bit}<0.20,\qquad p_{36}^{\rm bit}>0.30 .
$$

A decision on 600 independent preparations of one unknown size, choosing 36 at 150 or more ones, has probability of error below 5% for either size. Indeed the one-sided [Hoeffding bound](https://doi.org/10.1080/01621459.1963.10500830) is $e^{-2\cdot600\cdot0.05^2}=e^{-3}$. All 600 may be launched in parallel. This is a sufficient construction. It does not estimate the minimum resources or give 600 samples from one pair.

The cost per preparation is **1,440,000 reference rings**, each starting with equal gaps 420 and 420, plus a bit. The clock need not know the measured pair's initial size. We require distinguishable subsystems, a common preparation, an initially clean register, the particular comparison of reference gaps, a many-body conditional update, and a terminal read opportunity. The constants are in inverse hopping units. Scaling all rates together and time inversely changes no probability. The time 10 below belongs to a comparison proof. No control pulse occurs at 10 in the apparatus.

This is a paper proof with exact-arithmetic auxiliary checks. The [Lean file](Latch.lean) verifies the discrete update and return arguments separately. There has been no physical trial or simulation of the full array.

## 2. One fixed operator

An oriented state is a pair of positive gaps $(x,y)$ with $x+y\le840$. Transfer one unit from either gap to the other with weight 2 whenever the donor stays positive. Either gap can toggle $1\leftrightarrow2$ with weight $m$ when legal. Restrict to exchange-even states using normalized orbit sums. Equivalently weight a link by the geometric mean of its forward and reverse multiplicities times the elementary weight. The operator $H$ is real symmetric with $`\|H\|\le4+2m\le5.1`$ by the ordered row bound. Write $P$ for adjacency, $\min(x,y)=1$.

Let $K$ be the sum of the same $H$ over the $N=1200^2$ reference copies. Mark a reference as advanced if its shorter gap is at most 382. Let $R$ be the diagonal projector where at least $\lceil9N/46\rceil=281740$ of them have advanced. Write $L=I-R$ for the complementary projector. Let $G=(I-P)\otimes I+P\otimes X$ on measured pair and bit. The full system is

$$
\mathcal H=I\otimes H\otimes I+
(LKL+RKR)\otimes I+(LKR+RKL)\otimes G .
$$

The only change to the free moves is their destination bit at crossings. Motion weights stay exactly the same. The move is its own inverse on the memory. The test uses a collective predicate, so unchanged weights do not imply a free or spatially local coupling. The physical Hamiltonian is time independent. Its total energy is conserved. The separate free energies can be exchanged.

The integer distance of the initial reference configuration to $R$ is $38\cdot281740$. The shorter gap changes by at most one per move. Each required reference can make 38 successive transfers, so the bound is attained. The shortest path and a single contact-changing move furnish the two parallel paths in [the return theorem](Echo.md).

## 3. How the uncoupled references tell time

Initially each reference is at equal gaps. Up to 410 steps its dynamics agrees with an infinite line with offset $j$, gaps $(420+j,420-j)$ and hop amplitude 2 to either side. No gap can approach 2 in that many steps. The equal-gap initial vector is exchange-even, and the event of interest is $|j|\ge38$. Compare the two Taylor polynomials of the evolutions through degree 410. They agree in a common space on the initial vector. For $0\le s\le25$, by the spectral theorem and the integral remainder for the exponential on the imaginary axis the probability error is at most

```math
4\,128^{411}/411!<10^{-30}
```

because $25\cdot5.1<128$. The line is only a finite-time computational comparison.

Write $J_j$ for the Bessel function of the first kind. Expanding the two commuting shifts of the line gives amplitude $(-i)^j J_j(4s)$ at $j\ge0$ with the same value at $-j$. Its advanced probability is

$$
q(s)=1-J_0(4s)^2-2\sum_{j=1}^{37}J_j(4s)^2,\qquad q'(s)=8J_{37}(4s)J_{38}(4s).
$$

The derivative follows by telescoping the nearest-neighbour probability current. Put $c=9/46$. The [integer certificate](reference.py) gives the following bounds.

- Up through $9.875$, $`q<c-0.03`$. From $10.125$ through 25, $q>c+0.03$.
- Between those two endpoints $q'>1/4$. At 10, $|q-c|<19\cdot10^{-6}$.

Thus the line probability crosses $c$ at a unique $s_0$ in this window with $|s_0-10|<76\cdot10^{-6}$.

**How to check the continuum of times.** Through 2 the amplitude in the advanced set is at most $8^{38}/38!$, by the same travel argument. From 2 to 25 use all 1,473 grid points spaced $1/64$ apart. Compute the first 192 terms for orders zero and one using $J_k(4s)=\sum_{\ell\ge0}(-1)^\ell(2s)^{2\ell+k}/(\ell!(\ell+k)!)$. The tails decrease from the first omitted term and are bounded by $50^{384}/(192!)^2$. Apply $J_{k+1}=kJ_k/(2s)-J_{k-1}$ with directed integer division at scale $10^{72}$. Propagating absolute errors by a factor 11 plus one rounding unit gives error below $10^{-20}$ per amplitude. The script allows $10^{-16}$ on either grid quantity. Repeated commutators with the line Hamiltonian of norm 4 bound $|q''|$ by 64 and $|q'''|$ by 512. The linear interpolation error for each quantity is at most the corresponding bound divided by $8\cdot64^2$. The grid comparisons have room for these errors.

## 4. Controlling a coherent measurement

Conjugate by $W=L\otimes I+R\otimes G$. The clock hops become free. In the plus eigenstate of $X$ the pair evolves freely as well. In the minus sector put $Z=I-2P$ and $D=ZHZ-H$. The transformed Hamiltonian there is

```math
K\otimes I+I\otimes H+R\otimes D,\qquad \|D\|\le d=10.2 .
```

The free clock probabilities are used only for comparison. Replacing the interacting clock by a classical random time would drop part of the disturbance.

For analysis let the minus sector instead switch once from $H$ to $ZHZ$ at $s_0$. Denote its pair propagator by $S(s)$. At terminal time $T\in[15,25]$, undoing this comparison with a full $Z$ gives $Z S(T)=e^{-i(T-s_0)H}Z e^{-is_0H}$. The initial memory is the equal superposition of the two $X$ sectors. The probability of a one is half of one minus the real overlap of the final plus and minus vectors. With this ideal switch and full undo, it is exactly the contact probability at $s_0$.

Let $f(s)$ be the right-side probability of the **free** reference bank. Put $b(s)=f(s)-1_{s\ge s_0}$, $w=|b|$ and

```math
A=\int_0^T\sqrt{w}\,ds,\qquad
M=\int_0^T |s-s_0|w\,ds,\qquad
B=\left|\int_0^T b\,ds\right|.
```

We claim the probability error compared with contact at time 10 is at most

```math
5.1|s_0-10|+\frac d2 B+5.1d\,M+\frac{d^2}4 A^2+\sqrt{w(T)}. \tag{1}
```

The first term follows from the commutator with $P-I/2$. The last term pays for undoing the gauge only on the right. In the overlap the plus bra is free, and its left norm is $\sqrt{w(T)}$. The undo operators differ by at most two and the probability includes a half.

For the remaining terms go to the comparison interaction picture. Its perturbation is

```math
V_s=e^{isK}(R-1_{s\ge s_0}I)e^{-isK}\otimes S(s)^*D S(s).
```

On the initial reference ray the clock factor has expectation $b(s)$ and maps a unit vector on that ray to norm $\sqrt{w(s)}$. For the interaction propagator $U$ use the exact identity

```math
U(T,0)-I=-i\int_0^T V_s\,ds
-\int_{0<u<s<T} V_s U(s,u)V_u\,du\,ds .
```

In the desired overlap both external clock vectors are the initial ray. The second integral costs at most $d^2 A^2/2$ before the factor one half, by unitarity of the middle propagator. In the first integral subtract and add $`S(s_0)^*D S(s_0)`$. Variation of that operator is at most $2\cdot5.1d|s-s_0|$ since $[H+D,D]=[H,D]$. The constant piece costs $d B$. This proves (1), including back-action.

## 5. Signed cancellation without assuming a symmetric clock

The finite free clock uses independent copies. Replacing its cell probabilities by $q$ changes the binomial tail pointwise by at most $\delta=N10^{-30}$ by coupling the trials. For the line comparison Hoeffding gives square-root wrong-side probability at most $\exp[-N(s-s_0)^2/16]$ in the central interval and at most $\exp[-N(0.03)^2]$ outside it. Write $\epsilon=2^{-200}$, larger than $\exp[-N(0.02)^2]$. Integrating the Gaussian on the full line gives

$$
A\le 8/\sqrt N+25(\epsilon+\sqrt\delta),\qquad
M\le8/N+625(\epsilon+\delta),\qquad \sqrt{w(T)}\le\epsilon+\sqrt\delta .
$$

The signed integral needs more. Let $Y$ be the order statistic of rank $k=\lceil Nc\rceil$ from $N$ independent uniform draws. Then $\Pr(Y\le q)$ equals the right binomial tail. Integration of its density $N\binom{N-1}{k-1}y^{k-1}(1-y)^{N-k}$ gives mean $k/(N+1)$ within $1/N$ of $c$, variance at most $1/[4(N+2)]$. These uniforms evaluate a polynomial. We do not assume independently sampled positions along a quantum trajectory.

For $|Y-c|\le0.02$ the indicator $1_{Y\le q(s)}$ switches exactly once on the interval. Its threshold time $\sigma(Y)$ is the inverse of the central branch. Here $|\sigma'|\le4$ and $|\sigma''|\le64\cdot4^3=4096$. The time integral of the indicator minus the switch at $s_0$ is $s_0-\sigma(Y)$. Its deviation from $-\sigma'(c)(Y-c)$ is at most $2048(Y-c)^2$. On the exceptional set, of probability at most $2\epsilon$ by the binomial bound, the integral and linear term differ by at most $25+4$. Taking expectations yields

$$
B\le4/N+2048\left(\frac1{4(N+2)}+\frac1{N^2}\right)+58\epsilon+25\delta .
$$

With the stated $N$, substitution in (1) gives an error **below 0.0037**. The free contact probabilities at 10 are below 0.19435 and above 0.30682, respectively. Hence the advertised inequalities hold without conditioning on clock readiness.

**Independent contact input.** The [R556 calculation](contact.py) is included unchanged. At $m=j/80$ for $36\le j\le44$ it accumulates the degree-164 Taylor state exactly. Those words cannot reach cap 840. With $\eta=51^{165}/165!$ the probability error is at most $(2+\eta)\eta<10^{-12}$. For intermediate $m$ the making operator has norm at most two. One and two differentiated propagator integrals bound state derivatives at age 10 by 20 and 400. Centering the contact projection gives $|p''|\le800$, so interpolating between the nine points costs at most $800/(8\cdot80^2)$. The [transcript](contact.txt) includes those bounds.

## 6. Where the record goes

A reversible count register can track the 600 bits without changing the above law. Use a counter modulo 601, initially zero. On a flip of bit $b$ add $1-2b$. On the reverse move the opposite change is applied. A separate answer bit toggles on crossing between 149 and 150 in either direction. Equivalently on the entire counter alphabet use the change in the predicate $1_{\mathrm{count}\ge150}$ before and after every modular move, including the wrap. On the initialized subspace there is no wrap. The table of count and answer as functions of the 600 present bits is preserved by every edge. Thus this extra register embeds the original evolution isometrically, even for coherent superpositions. It can also be read from the actual 600 bits at the end. This passive record differs from the path-dependent contact writes in [Echo](Echo.md).

Likewise the collective clock comparison can be expressed using a count of references meeting the gap condition. Update it on changes in that condition before testing whether the threshold was crossed. This uses a shared register and a conditional permutation at the relevant links. It does not produce a local interaction between separated rings. Those extra registers could be encoded in 21 and 10 bits for the two counts, respectively, with unused states. There is no erasure or reuse in the construction.

This calculation grants one read in a finite interval. The [repeat test](Repeat.md) adds a specified copying model. There is a precise reason to avoid claiming eternal retention. For a finite time-independent Hamiltonian any expectation is a finite exponential sum. If it were exactly constant on an open time interval it would be constant from the start by analyticity. Simultaneous recurrence of its finitely many phases also brings an isolated finite apparatus arbitrarily close to its initial state. A useful finite record, a stable record under repeated monitoring and a thermodynamically reusable observer are different requirements.
