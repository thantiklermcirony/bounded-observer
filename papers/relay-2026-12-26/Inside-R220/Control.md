# What changes if the observer keeps the launch mode?

**Daniel John Murray · The Bounded Observer · R220 · Analytical draft for review**

[Guide](README.md) · [Emitted light](Return.md)

A recorder releases a signal and waits for it to return from an unknown link. Must it spend as many excitations if it can keep the launch mode? Can it do even better by holding a second excitation pattern nearly out of reach of the hidden system? The answer depends sharply on how quickly the accessible couplings can vary.

Here we change two physical conditions together. We close the output lead during the trial, and grant final access to the retained launch mode and the local auxiliary modes. The comparison with [Return](Return.md) therefore concerns different experiments. Opening the lead and discarding its radiation can add a loss which matters in this problem.

## 1 · Main result

Use the same resonant passive hopping chain $0,\ldots,n$, with fixed real links $g_1,\ldots,g_n$ of nonzero magnitude. The last link is either present or absent with equal prior probability. The only site under local control is site zero. Hidden sites start in vacuum. We count the **total initial mean excitation number** in all prepared modes, including auxiliaries. The required success probability is any fixed number strictly between $1/2$ and $1$. At each deadline $N_{\rm req}$ is the infimum of this cost over all preparations, controllers and measurements allowed in the specified row that achieve the target. These choices can depend on $T$ and the pair of proposed laws, with no knowledge of which law holds. Use fixed units throughout the short-time limit $T\downarrow0$.

| Accessible hardware during the trial | Required mean excitation number, up to constant factors |
|---|---|
| Launch mode with no controls, any inert reference | $T^{-(4n-2)}$ |
| Optimized time-independent passive local Hamiltonian, fixed nonzero norm ceiling | $T^{-(2n+\lfloor 2n/3\rfloor)}$ |
| Optimized passive local Hamiltonian with fixed nonzero norm ceiling, no slew limit | $T^{-(2n+1)}$ for $n\ge2$ |
| Arbitrarily rapid passive control, or local Hamiltonian norm ceiling proportional to $1/T$ | $T^{-2n}$ |

All four exponents are two when $n=1$. For $n=3$ the four exponents are $10,8,7,6$ in table order. A bounded instantaneous generator does not limit how rapidly its coefficients can change. Conversely a fixed, autonomous network can exploit specially prepared input modes without any switching during the trial. Section 8 shows that one fixed static generator suffices for every sufficiently short deadline at fixed strength ceiling, with preparation and readout adjusted to the deadline.

The estimates are for an ideal network of noninteracting bosons. Final decoding can be arbitrary. The attainable powers use fixed-number states and counting, without a phase relative to vacuum. Relative mode alignment, terminal access and accurately timed operations are supplied. With fixed positive carrier energy per prepared excitation the excitation cost translates into an incident energy cost. When the interaction norm grows as $1/T$, restoring a positive free Hamiltonian may require a growing carrier frequency. Neither control work nor energy needed to implement timing, preparation and detection is included in the table.

## 2 · The general control law

Let $\mathcal A$ be the accessible one-particle space of arbitrary finite dimension. Remove the known accessible evolution by going into its interaction picture. Up to phases the one-particle equations are

$$
 \dot x=-g_1 b(t)y_1,\qquad
 \dot y=S y+g_1 e_1 b(t)^\dagger x,\qquad y(0)=0.                 \tag{1}
$$

Here $x\in\mathcal A$, $y$ is the hidden vector, $S$ is the skew-symmetric hopping matrix on the hidden chain with lower off-diagonal entries $g_2,\ldots,g_n$, and $b(t)=V(t)^\dagger e_0$ for the accessible passive evolution $V$. The absent case omits the last site. When $n=1$ its right side is just $\dot x=0$. These equations follow by site-dependent phases on the open chain. In particular the propagators are unitary. All known controls are identical under the two hypotheses. They can include coherent mixing and loops but must be linear on the mode operators. Active drives, intermediate measurement feedback, photon interactions and private links to hidden sites are excluded.

For an integer $0\le p\le n-1$ allow controls satisfying

```math
 \|b^{(j)}(t)\|\le B^j,\qquad 1\le j\le p.
```

For $p=0$ there is no restriction beyond unitarity. For $p=1$ the condition can be taken as a Lipschitz bound. A local Hamiltonian with operator norm at most $B$ in angular frequency units suffices. A constant Hamiltonian of that norm obeys every derivative bound. These are smoothness conditions on the rotating port. They are not a frequency cutoff on the memory lead. Let

```math
 \sigma=\min(1,BT),\qquad
 R_p=\min_{0\le m\le p}\max\{\sigma^m,T^{2n-2m}\},\qquad \sigma^0=1.
```

**Theorem.** Uniformly in $B$ which may depend on $T$, the required mean excitation number is

$$
 \boxed{\qquad N_{\rm req}\asymp \frac{1}{T^{2n} R_p}.\qquad}       \tag{2}
$$

For $p=n-1$ the upper estimate on required resources is achieved using time-independent controls of norm at most $B$. The condition $B=0$ with $p\ge1$ gives the no-control result. The table follows by maximizing $\min(m,2n-2m)$ over the allowed integers when $B$ is positive and fixed.

## 3 · Comparing passive quantum channels

Write $A_i$ for the map from the initial accessible amplitudes to the accessible amplitudes at time $T$, with $i=0$ the cut chain and $i=1$ the complete chain. Both maps are contractions. A passive channel with vacuum hidden modes depends only on its contraction $A$. Indeed all loss columns $L$ satisfy $L^\dagger L=I-A^\dagger A$. Choices differ only by embedding the lost outputs isometrically into a larger space. We may thus choose the most convenient loss coordinates for the proof.

If isometries $U_i$ realizing these contractions satisfy $`\|I-U_0^\dagger U_1\|\le d`$, any initial state of mean number $N$ has output trace distance at most $\sqrt{2Nd}$, with distance defined as half the trace norm. Purify the state and keep the purification unchanged. In the sector with $j$ excitations the overlap operator is the symmetric tensor power of $U_0^\dagger U_1$. Subtracting the identity one factor at a time bounds the norm difference by $jd$. Thus the overlap has real part at least $1-Nd$. For two unit vectors with overlap $z$, the trace distance is $\sqrt{1-|z|^2}$ by diagonalizing their two-dimensional span. Dropping lost outputs cannot increase distinguishability. These arguments even permit superpositions of different excitation counts. With equal priors the best success probability is one half plus half the trace distance, by projecting on the positive part of the difference of output states.

We will use two consequences.

**Crude comparison.** If $`\|A_1-A_0\|\le d`$, the distance is at most $\sqrt{10Nd}$. To see this let $P=I-A_0^\dagger A_0$, $Q=I-A_1^\dagger A_1$. Then $`\|P-Q\|\le 2d`$. For $d>0$ set

$$
 C=P^{1/2}(P+2d I)^{-1}Q^{1/2}.
$$

This is a contraction by $P,Q\le P+2dI$ and factoring the inverse into two inverse square roots. Take the loss columns to be $(P^{1/2},0)^T$ and $(CQ^{1/2},(I-C^\dagger C)^{1/2}Q^{1/2})^T$. Their cross product $P(P+2dI)^{-1}Q$ differs from $P$ by at most $4d$ in norm, by subtracting $P(P+2dI)^{-1}(P+2dI)$. The accessible cross product differs from $A_0^\dagger A_0$ by at most $d$. The case $d=0$ is immediate.

**Cancellation by hidden outputs.** Let $L$ be the actual loss column in the cut network, and set $D=A_1-A_0$. Suppose a linear map $Z$ into that loss space satisfies

```math
 \|A_0^\dagger D+L^\dagger Z\|\le d,\qquad
 \|D\|^2+\|Z\|^2\le d .
```

Then the output distance is $O(\sqrt{Nd})$ with an absolute constant. In fact $U=(A_0,L)^T$ is an isometry and $W=(A_1,L+Z)^T$ obeys $`\|I-U^\dagger W\|\le d`$, $`\|I-W^\dagger W\|\le3d`$. For $d<1/6$, right multiplication by $(W^\dagger W)^{-1/2}$ changes $W$ by $O(d)$ by diagonalizing its Gram matrix. Compare $U$ with this new isometry by the overlap bound, then its accessible contraction with $A_1$ by the crude bound. The triangle inequality proves the claim in this range. For $d\ge1/6$ choose any two isometric realizations in a common space. Their overlap operator differs from the identity by norm at most two, so the output distance is at most $2\sqrt N\le 2\sqrt{6Nd}$. The modification of loss coordinates is a proof device. The observer never operates on those outputs.


## 4 · A bound valid for all allowed controls

Write $K=\prod_{j=1}^n g_j^2$. The first path that can distinguish the laws on returning to the accessible system makes exactly $2n$ hops. Expanding (1) in time-ordered integrals, and integrating the intermediate $2n-2$ times on this path, gives

```math
 D=(-1)^n K T^{2n}
 \int_{0<u<v<1} b(Tv)b(Tu)^\dagger
 \frac{(v-u)^{2n-2}}{(2n-2)!}\,du\,dv + O(T^{2n+2}).             \tag{3}
```

All longer return paths have even length. Each term in the expansion, including the remainder, has $b$ on the left at the final return and $b^\dagger$ on the right at the first departure. Any intermediate accessible excursions contribute inner products of unit vectors. With $G=2\max_j |g_j|$ the integrated absolute weights for length $\ell$ are bounded by $2(GT)^\ell/\ell!$ using at most two choices per hop for either law. These estimates are uniform in the number, speed and dimension of local control operations. They also apply to $A_i-I$ starting at length two. Thus both $D$ and $A_0^\dagger D$ have exact representations of the form

```math
 \int_0^1 b(Ts)w(s)^\dagger ds,\qquad
 \int_0^1\|w(s)\|ds\le C T^{2n}.                                     \tag{4}
```

For the second representation expand $A_0^\dagger=I+(A_0-I)^\dagger$. Below, $C$ may change between bounds and depends only on the fixed chain and derivative order. If $\sup_s|b(Ts)^\dagger h|\le\delta$, then multiplying (3) on the right by $h$ or on the left by $h^\dagger$ gains a factor $\delta$ in the bounds on both the leading term and the remainder. The same improvement holds for $A_i-I$.

For $m=0$ the crude comparison already gives distance $O(\sqrt{NT^{2n}})$. For $1\le m\le p$ we can use the first $m$ hidden sites as loss coordinates. Denote the full cut propagator of (1) between two times by $U_0(T,t)$. Resolving the first departure from the accessible system gives, for $1\le j\le n-1$,

```math
 \begin{aligned}
 L^\dagger e_j
 &=g_1\int_0^T b(t)\overline{(U_0(T,t))_{j1}}\,dt\\
 &=c_j T^j\int_0^1 b(Tu)\,h_j(u)\,du,\qquad
 c_j=\frac{g_1\cdots g_j}{(j-1)!},\qquad
 h_j(u)=(1-u)^{j-1}+O(T^2).
 \end{aligned}                                                     \tag{5}
```

The asymptotic for the exact weights $h_j$ uses the shortest hidden path of length $j-1$. Longer paths add at least two hops. For $j\le m$, the matrix with rows $\int_0^1 h_j(u)u^\ell du$, $`0\le\ell<m`$, has a uniformly bounded inverse for small $T$. Its limiting matrix pairs two bases for the same polynomial space under integration. Thus a bounded combination of these $m$ weighted integrals reproduces evaluation at any $s\in[0,1]$ on every polynomial of degree below $m$.

For $BT\le1$, approximating the vector $b(Tu)$ by its degree $m-1$ Taylor polynomial incurs uniform error at most $(BT)^m/m!$. Applying the same bounded combination to its exact integrals in (5), dividing by $c_j T^j$, yields vectors $z(s)$ in the cut loss space with

```math
 \|z(s)\|\le C T^{-m},\qquad
 \|b(Ts)-L^\dagger z(s)\|\le C\sigma^m .
```

When $BT>1$ take $z=0$. Use (4) for $A_0^\dagger D$ and put $Z=-\int_0^1 z(s)w(s)^\dagger ds$. Section 3 now applies with

$$
 d=C\left(T^{2n}\sigma^m+T^{4n-2m}\right).
$$

Choosing the best $m$ proves the uniform bound

$$
 P_{\rm success}\le \frac12+C\sqrt{NT^{2n}R_p}.                       \tag{6}
$$

In words, the hidden sites absorb successive time moments of the port. A slowly moving port has little remaining motion outside the directions already represented in those lost modes. A sequence of local echoes obeys the same bound.

## 5 · Two baselines and a way to reach the other powers

For an immobile port the accessible amplitude is real in our phase convention. The probability $\ell_i$ that one excitation is missing at the deadline satisfies

$$
 |\ell_1-\ell_0|\sim \frac{2K}{(2n)!}T^{2n}.
$$

For $n\ge2$ both losses are asymptotic to $g_1^2T^2$. For $n=1$ the cut loss is zero and the full loss is asymptotic to $g_1^2 T^2$. Launching $M$ excitations in a number state makes the missing count binomial. A threshold halfway between the two means has error at most $4\max_i\ell_i/(M|\ell_1-\ell_0|^2)$ by the variance bound. Taking $M$ a sufficiently large constant times $T^{-(4n-2)}$ suffices. The necessity follows from (6) with $B=0,p=n-1$ for $n\ge2$ and $p=0$ for $n=1$.

**Keeping the same open lead as in [Return](Return.md).** Here the autonomous observer can instead collect the launch site at the deadline while retaining all previously emitted radiation. The accessible one-particle column is $(v_{i,0}(T),f_i)$ in that paper's notation. The real columns differ by $O(T^{2n})$ and the loss probabilities have exactly the leading behavior above. Indeed the squared terminal site-zero amplitudes differ in magnitude by $2KT^{2n}/(2n)!+O(T^{2n+1})$ and the emitted powers differ only at order $T^{2n+1}$. The leading hidden amplitude is still $g_1 T$ up to phase when the first link is present. Count the total accessible number for the same binomial upper estimate on cost. Conversely represent the two losses as positive scalars $\sqrt{\ell_i}$ in a common environment. Their difference is $O(T^{2n-1})$, including $n=1$. The two unit columns have real overlap differing from one by half their squared separation, hence by $O(T^{4n-2})$. Section 3 gives the matching necessity, even with inert references.

If the lead stays open and all radiation is discarded, the terminal site alone has loss $\ell_i\sim\kappa T$ under both laws. The loss difference still has order $T^{2n}$, so the square roots differ by $O(T^{2n-1/2})$. The same argument gives cost $\asymp T^{-(4n-1)}$. Together with the [emission-only result](Return.md), the three autonomous readouts give the following comparison at fixed $\kappa>0$.

| Readout with open lead | Excitation cost |
|---|---|
| Radiation alone | $T^{-(4n+1)}$ |
| Retained launch site alone | $T^{-(4n-1)}$ |
| Both together | $T^{-(4n-2)}$ |

**Returning to the closed lead for local controls.** For $n\ge2$ write

```math
 d_r=\min\{\sigma^r,T^{2n-2r-2}\}\quad(0\le r<p),\qquad
 d_p=\sigma^p .
```

Then $R_p=\max_{0\le r\le p}d_r$. To check this identity compare the decreasing sequence $\sigma^r$ with the increasing sequence $T^{2n-2r}$. At the last index $r$ where the first sequence is at least the second, the minimum of the two adjacent maxima is $d_r$ (or $d_p$ at the endpoint). All earlier and later $d_j$ are no larger.

Choose a maximizing index. When $`r=0<p`$, the immobile port already has the desired cost. Otherwise set $\delta=\epsilon d_r$ with a sufficiently small constant $\epsilon>0$. We will produce modes with the following choices of polynomial degree $k$.

| Case | Degree | How to realize the control |
|---|---|---|
| $`1\le r<p`$ or $1\le r=p=n-1$ | $k=r$ | A time-independent accessible coupling |
| $`r=p<n-1`$, including $p=0$ | $k=n-1$ | A programmed accessible coupling |

For every such choice

$$
 1\le k\le n-1,\qquad \delta T^{2k+2-2n}\le\epsilon.                   \tag{7}
$$

These inequalities will keep the loss from overwhelming a small coherent rotation.


## 6 · A nearly lossless mode that measures a rotation

Let $P_k$ be a fixed nonzero multiple of the degree-$`k`$ shifted Legendre polynomial on $[0,1]$. One choice is the $`k`$th derivative of $s^k(s-1)^k$. Integrating by parts $k$ times shows orthogonality to all polynomials of degree below $k$, while

```math
 \int_0^1 s^{2n-1}P_k(s)\,ds\ne0
```

because the remaining integrand has constant sign and is nonzero in the interior.

Suppose there are orthonormal accessible input modes $h,a$ satisfying

```math
 \begin{aligned}
 b(Ts)^\dagger h&=\delta\big(P_k(s)+o(1)\big),\\
 b(Ts)^\dagger a&=1+o(1),\\
 \|Lh\|&\le C\delta T^{k+1}.
 \end{aligned}                                                     \tag{8}
```

Throughout Sections 6–9 the errors in (8) and (9) denoted $o(1)$ tend to zero jointly as $(\epsilon,T)\to(0,0)$, uniformly in the allowed control scales and $s$. An error may stay small and nonzero as $T$ decreases at fixed $\epsilon$. Call $h$ the protected mode and $a$ the launch mode. Detect the normalized mode

```math
 w=\frac{(A_0^\dagger)^{-1}h}{\|(A_0^\dagger)^{-1}h\|}.
```

The inverse exists since $A_0-I=O(T^2)$. By the endpoint factor in Section 4, $`\|w-h\|=O(\delta T^2)`$. The cut hypothesis gives $w^\dagger A_0a=0$ exactly. Under the full hypothesis, integrating over $u$ in (3) gives

```math
 w^\dagger A_1a
 =\frac{(-1)^n K\delta T^{2n}}{(2n-1)!}
 \left(\int_0^1 s^{2n-1}\overline{P_k(s)}\,ds+o(1)\right).              \tag{9}
```

Choose $\epsilon$ and $T$ small enough that the error inside the parentheses in (9) has magnitude below half the absolute value of the displayed moment. This is possible uniformly because there are only finitely many choices of $k$ and the normalizations of their nonzero polynomials are fixed. The resulting lower and upper constant bounds on the rotation stay valid as either parameter is decreased further.

For both laws we also have

$$
 1-|w^\dagger A_i h|^2\le C\delta^2 T^{2k+2}.                         \tag{10}
$$

Indeed $A_0^\dagger A_0h=h-L^\dagger Lh$, so the component of $A_0h$ perpendicular to $w$ has norm at most $`C\|L\|\|Lh\|`$. Also $`\|L\|=O(T)`$, and $`\|Dh\|=O(\delta T^{2n})`$. In the hidden outputs the full and cut columns on $h$ differ by $O(\delta T^n)$ after padding the cut output by zero. Every differing path must reach site $n$, and its first departure carries the factor $b^\dagger h$. Since $k+1\le n$, both hidden amplitudes are $O(\delta T^{k+1})$. The sum of the squared perpendicular and hidden norms gives (10).

## 7 · Fixed-number readout of the small rotation

Put $M$ excitations in each of $h,a$, with all other modes in vacuum. In the single measured mode $w$ this is equivalent to mixing the two inputs by an angle $\theta_i$ and then attenuating by a transmission probability $q_i$, where

$$
 q_i=|w^\dagger A_i h|^2+|w^\dagger A_i a|^2,\qquad
 \tan\theta_i=\frac{|w^\dagger A_i a|}{|w^\dagger A_i h|}.
$$

To verify the equivalence, normalize the row of the measured annihilation operator on the two populated inputs. The residual row acts on a vacuum mode. The two input phases leave the number states unchanged up to a global phase. Thus $\theta_0=0$, $\theta_1\asymp\delta T^{2n}$ and $1-q_i\le C\delta^2 T^{2k+2}$.

In the absence of attenuation, the cut hypothesis gives exactly $M$ counts. Under the other hypothesis the probability of that same count is

$$
 \left|\sum_{j=0}^M(-1)^j\binom Mj^2
       \sin^{2j}(\theta_1)\cos^{2(M-j)}(\theta_1)\right|^2.
$$

This is the coefficient squared of the balanced occupation after expanding the two rotated creation-operator powers. Use the actual $\theta_1$ calculated from the exact proposed evolution and measurement row at that deadline. The order estimate alone need not give the desired angle to sufficient accuracy. Take $M$ nearest to $`c_*/\theta_1`$ where $`c_*`$ is a positive zero of

$$
 F(c)=\sum_{j\ge0}\frac{(-1)^j c^{2j}}{(j!)^2}.
$$

Such a zero lies in $(0,2)$ since $F(0)=1$ and the terms at $2$ through $j=4$ sum to $-1/3$ with an alternating, decreasing tail starting negative. The probability tends to zero by termwise convergence, bounded by the summable majorant $`(c_*+1)^{2j}/(j!)^2`$ for the amplitude terms.

Attenuation changes this test's decision probability by at most the chance of losing any of the at most $2M$ photons. That chance is bounded by

$$
 2M(1-q_i)\le C\delta T^{2k+2-2n}\le C\epsilon.
$$

Consequently choose $\epsilon$ small enough for both the moment bound and the loss budget for the desired success. Hold it fixed and take $T$ sufficiently small for the ideal rotation test at the actual $\theta_1$ to meet the remaining error budget. The total number $2M$ has the order in (2). A second populated mode helps here because a small rotation of two highly occupied modes can change a count by order one. The proof requires the observed output to reject the launch mode precisely under the cut law.


## 8 · Building the protected mode with static controls

In the first case of the construction table, take $k+1$ accessible modes $e_0,\ldots,e_k$ indexed separately from the hidden sites, with $e_0$ the port. Choose a fixed real skew-symmetric tridiagonal matrix $J$ with nonzero subdiagonals and $`\|J\|\le1`$. Let $\lambda=\delta^{1/k}$. Since $\delta\le\sigma^k$ the accessible generator $(\lambda/T)J$ has norm at most $B$. Its rotating port satisfies

```math
 b(Ts)=\exp(-\lambda sJ)e_0,\qquad
 b_j(Ts)=\lambda^j\left(c'_j s^j+O(\lambda)\right),\qquad c'_j\ne0.
```

Each leading coefficient follows from the unique shortest walk to the accessible site $j$. Before normalization seek

$$
 h=\sum_{j=0}^k x_j\lambda^{k-j}e_j,\qquad x_k=1.
$$

Impose zero terminal amplitude at the first $k$ hidden sites under the cut law. Substitute (5) and divide each equation by its factor $c_j T^j\delta$. The matrix for $x_0,\ldots,x_{k-1}$ tends as $\lambda,T\to0$ to the moment pairing of $1,(1-s),\ldots,(1-s)^{k-1}$ with $1,s,\ldots,s^{k-1}$ times nonzero column coefficients. It is invertible with bounded inverse in a whole neighborhood of the origin. The exact equations have bounded solutions, and $b(Ts)^\dagger h/\delta$ tends uniformly to the unique polynomial with leading coefficient $`c'_k`$ orthogonal to degrees below $k$. This is a choice of $P_k$ in (8).

Normalize $h$ by its norm $1+O(\lambda^2)$ and take $a$ to be the normalized projection of the port onto $h^\perp$. Then $b(Ts)^\dagger a$ tends uniformly to one. The remaining rows of (5) are each $O(\delta T^{k+1})$ on $h$. This establishes (8). In this construction the static Hamiltonian can depend on the deadline.

**One generator for every short deadline at fixed $B>0$.** Take $p=n-1$ and $n\ge2$. For all sufficiently small $T$, choose a single maximizing $r=k\ge1$ in Section 5. Indeed every $d_r$ is eventually a fixed monomial times a positive constant, and $d_1\sim BT$ dominates $d_0=T^{2n-2}$. Use the fixed generator $BJ$ and add one uncoupled accessible mode $f$. With $\lambda=BT$ the preceding construction on the active subspace gives modes $`h_*,a`$ satisfying (8) with scale $\lambda^k$. This step only needs $\lambda,T$ small and uses no loss-budget condition (7). Put

```math
 \alpha=\frac{\delta}{(BT)^k},\qquad
 h=\alpha h_*+\sqrt{1-\alpha^2}\,f,\qquad
 \delta=\epsilon d_k.
```

Since $d_k\le (BT)^k$ we have $0<\alpha\le\epsilon\le1$. The mode $a$ remains orthogonal to $h$. Both $b(Ts)^\dagger f$ and $Lf$ vanish, so mixing scales the first and third lines of (8) by $\alpha$ and leaves the second unchanged. This restores (8) at the required scale $\delta$ satisfying (7). Choose the readout from the resulting $h$ as in Section 6. The same fixed generator now attains the static power for every sufficiently short deadline. The case $n=1$ uses the immobile port.

## 9 · Building the protected mode with programmed controls

For $`r=p<n-1`$ use just the launch port and one auxiliary. Put $k=n-1$ and prescribe the laboratory port amplitude $q(t)=\delta P_k(t/T)$, with a real polynomial, under the cut law on the protected input. Solve

```math
 \dot y=S_0 y+g_1 e_1 q,\qquad y(0)=0,\qquad
 z(t)=\sqrt{1-q(t)^2-\|y(t)\|^2},\qquad
 u(t)=\frac{\dot q(t)+g_1y_1(t)}{z(t)} .
```

Here $S_0$ is the hidden cut generator. The square root stays positive for small $\epsilon$. The real skew coupling $u$ realizes $\dot q=uz-g_1y_1$, $\dot z=-uq$, the latter by differentiating the norm identity. Use this identical precomputed control under both laws. The protected input is $h=(q(0),z(0))$ and $a=(z(0),-q(0))$.

In scaled time $s$ the hidden solution is

```math
 y(Ts)=g_1\delta T\int_0^s \exp\big(T(s-v)S_0\big)e_1 P_k(v)\,dv.
```

At $s=1$ every term through degree $k-1$ in the exponential vanishes by orthogonality, giving $`\|Lh\|\le C\delta T^{k+1}`$. On the entire interval $y=O(\delta T)$. Omitting the hidden coupling from the port equation changes the local solution by $O(\delta T^2)$ by variation of constants for the orthogonal accessible propagator. Thus $b(Ts)^\dagger h=q(Ts)+O(\delta T^2)$.

The scaled control $T u(Ts)$ and its derivatives of any fixed order are $O(\delta)$ by the displayed construction. Consequently the accessible propagator differs from the identity by $O(\delta)$, giving the other approximation in (8). The derivatives of $b(Ts)$ of orders $1$ through $p$ are bounded by $C\delta$ in scaled time, by differentiating its propagator equation. For $p\ge1$ our choice $\delta=\epsilon\sigma^p$ ensures $C\delta\le (BT)^j$ for all $1\le j\le p$ and $|u(t)|\le B$, after reducing $\epsilon$ by a fixed factor. For $p=0$ no derivative bound is required. This finishes the proof of (2).


## 10 · A direct check at three hidden links

Take three accessible sites followed by three hidden ones. In laboratory order the links are $(1/2,1/2,1,1,b)$ for $b=0,1$, with the third accessible site serving as port. In the cut case choose $h$ orthogonal to both nonzero loss rows, so the measured mode in the laboratory is exactly $w=A_0 h$ for the laboratory accessible block. In this check take $\delta=T^2$. The limiting port polynomial is $(s^2-s+1/6)/8$. Equation (9) gives the absolute rotation coefficient $1/96768$ at order $T^8$. The newly connected hidden endpoint receives amplitude of absolute size $T^5/2880$ to leading order, from integrating this polynomial against $(1-s)^2/2$. The other changes to $h$ require at least one additional hop. Thus the leading loss in (10) under the full law is $T^{10}/8294400$.

The following ratios were evaluated directly with 80-digit decimal arithmetic. The cut amplitude from $a$ to $w$ stayed below $10^{-79}$.

| $T$ | Rotation divided by $T^8/96768$ | Loss divided by $T^{10}/8294400$ |
|---|---:|---:|
| 0.2 | 0.99888571 | 1.00250737 |
| 0.1 | 0.99972098 | 1.00062546 |
| 0.05 | 0.99993022 | 1.00015628 |
| 0.01 | 0.99999721 | 1.00000625 |
| 0.001 | 0.99999997 | 1.00000006 |

Run `python -B control.py` to reproduce the table. The [script](control.py) also checks the rotation and loss when the active part of the protected mode has amplitude $T$ and the rest occupies an idle mode as in Section 8. The computation uses only the Python standard library. The exponential sums stop at order 79. The generator has norm at most two, so the first omitted term in norm at the largest deadline is bounded by $0.4^{80}/80!$ and subsequent terms decrease by a factor below $0.005$. This is a numerical check of the construction, with no claim of interval certification.

## 11 · What the bound leaves open

The advantage depends on the record that survives until the readout. The first return always takes $2n$ hops in the expansion. Its effect can be a change of loss, a rotation into an occupied protected mode, or a small difference between two emitted waveforms. Those lead to different resource laws even though the hidden equations agree.

The controlled strategies require fine resolution. For example, a sufficient tolerance for the unwanted cut rotation is $o(1/M)$ and for the extra loss probability is $o(1/M)$, by the counting argument in Section 7. A fixed imperfection need not satisfy either condition as $T$ falls. The time-dependent construction can need changes of control on the scale $T$ even when its instantaneous norm stays bounded. A bound on control strength alone leaves this resource uncharged. These results count excitation budgets for a specified observer and dynamics. They do not select that dynamics, establish a universal speed limit for arbitrary matter, or account for the cost of building the observer.