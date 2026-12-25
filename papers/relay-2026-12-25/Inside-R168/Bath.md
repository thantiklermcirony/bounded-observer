# A signal can arrive almost surely and still be almost unreadable

**R168 · One encoded qubit in a filled, unmarked bath**

[Overview](README.md) · [Checks](Checks.md) · [Replay](bath.py) · [Results](bath.txt)

Put one fair bit, encoded by two orthogonal states, into a background of independent completely mixed qubits. Random swaps deliver the encoded carrier to one of 100 positions, uniformly, with certainty. Give the reader all 100 qubits and any joint measurement. The best success probability is **53.9795%**. An accurate record of the position raises it to **100%**.

The effect also occurs in a local walk. At distance $d$, even collecting every first-arrival candidate for a time much longer than $d^2$ leaves optimal success

```math
\tfrac12+\frac{1+o(1)}{\sqrt2\,\pi d}.
```

Interception probability tends to one. Recording enough about the route to keep a fixed reading advantage takes order $d^2$ distinguishable memory levels. For a specified mixed memory we also derive the sharp leading cost in preparation relative to a uniform memory.

## 1. The experiment

Use finite, identically calibrated qubit sites. A fair bit selects a sender state $\rho_+$ or $\rho_-$. Every other site is prepared independently in the same state $\tau$. The schedule consists of full SWAPs and idles, chosen independently of the bit. The choices may be independent between ticks, as in the walk below. There are no coherent superpositions of schedules. The reader has no bath purification, initial bath readings, shared encoding resource or schedule record unless explicitly supplied.

A full SWAP permutes complete carriers. Every permutation leaves $\tau^{\otimes n}$ invariant. Conditional on the schedule there is exactly one exceptional input location to follow, even when no local test can tell which carrier it is. Consider either experiment.

* **Snapshot.** Keep all sites in a chosen region at a fixed time. The probabilities $p_j$ are the probabilities that the exceptional input occupies those sites.
* **Collection.** At scheduled inspections remove the carriers in a receiver region into separate storage slots and replace them with fresh independent $\tau$. Keep every removed carrier, even when no signal has arrived. Then $p_j$ is the probability that the exceptional input is first collected at slot $j$, indexed by time and position. The removed carriers never re-enter the walk.

The inspections and replacements are fixed in advance. A time series that repeatedly probes the same carrier without removing it is a different experiment. Reading and processing all stored slots at the end includes arbitrary joint measurements and any earlier processing of the stored data without feedback to the dynamics.

Write $m$ for the number of slots, $q=\sum_j p_j\le1$ for interception probability, and $\Omega=\tau^{\otimes m}$. The two states available for reading are exactly

```math
\sigma_\pm=(1-q)\Omega+\sum_j p_j\,\rho_{\pm,j}\otimes\tau^{\otimes(m-1)}_{-j}.
\tag{1}
```

The notation places each factor in its own slot. Equation (1) follows by conditioning on the permutation of the initial and injected carriers. All other slots are independent at their common reference on every branch. No rebuilding of the evolving network is used.

For equal priors define the **bias** $D=2P_{\rm success}^{\rm opt}-1$. With $\Delta=(\sigma_+-\sigma_-)/2$ we have $`D=\|\Delta\|_1`$ by the binary detection rule of [Helstrom](https://doi.org/10.1016/S0019-9958(67)90302-6). Indeed a binary decision observable $-I\le A\le I$ gives bias $\mathrm{Tr}(A\Delta)$, maximized by the spectral sign of $\Delta$. Write

```math
(\rho_+-\rho_-)/2=r\,\mathbf n\cdot\boldsymbol\sigma/2,\qquad
r=\|\rho_+-\rho_-\|_1/2\le1,\qquad |\mathbf n|=1 .
```

Here $\boldsymbol\sigma$ is the Pauli triple. All biases scale linearly with $r$. Orthogonal pure inputs attain $r=1$. If the sender is a single initially mixed qubit of fixed spectrum and the two encodings are unitaries on it, the largest $r$ is its eigenvalue gap. Two opposite polarizations attain that value. A completely mixed sender cannot encode this way.

Knowing the correct slot would give bias $rq$, including misses. The triangle inequality gives the same upper bound without slot information. It can be very loose.

## 2. Exact readout in the uniform bath

Let $\tau=I/2$. In the eigenbasis of $\mathbf n\cdot\boldsymbol\sigma$ each slot gives a sign. Write $\varepsilon_j$ for independent fair signs under the **reference** distribution. The diagonal entries of $\Delta$ are $2^{-m}r\sum_j p_j\varepsilon_j$. Therefore

```math
\boxed{D=r\,\mathbb E\left|\sum_j p_j\varepsilon_j\right|.}
\tag{2}
```

Reading each qubit along the input difference and deciding by the sign of the weighted sum is optimal among all quantum measurements. Ties can be settled arbitrarily. The signs need only be independent and fair in the reference expectation in (2).

Let $L=(\sum_j p_j^2)^{1/2}$. Then

$$
\frac{rL}{\sqrt3}\le D\le rL.
$$

For the upper bound take the root mean square. For the lower, $S=\sum_j p_j\varepsilon_j$ has $\mathbb ES^4=3L^4-2\sum_jp_j^4\le3L^4$. Hölder gives $\mathbb E|S|\ge(\mathbb E S^2)^{3/2}/(\mathbb E S^4)^{1/2}$ when $L>0$. This elementary constant suffices. For equal $p_j=q/m$, summing the binomial distribution gives

```math
D=rq\,\frac{\binom{2l}{l}}{4^l},\qquad l=\lfloor m/2\rfloor .
\tag{3}
```

For example, sum the positive deviations using $(2k-m)\binom{m}{k}=m[\binom{m-1}{k-1}-\binom{m-1}{k}]$, then double by symmetry. The factor is asymptotic to $\sqrt{2/(\pi m)}$. Thus it is the concentration of arrival probabilities, measured here by $L$, that controls visibility.

**A decision pointer and a route record are different resources.** With arbitrary reversible processing of the data a binary pointer initially at $I/2$ can hold the optimal decision destructively. Assign opposite tie decisions to complementary strings. The decision then partitions the strings into equal halves. A permutation of strings can put this decision in the first bit, which may be swapped into the pointer. No extra clean bit is needed, but the initial data need not survive.

If every data basis string must instead survive unchanged and the only other register is a pointer of eigenvalue gap $\kappa$, conditional unitaries on that pointer give at most $\kappa D$. To see this, write its input as $(1-\kappa)I/2+\kappa|\psi\rangle\langle\psi|$. The common uniform term cancels between messages. The pure term cannot increase the data bias. Rotating its state according to the optimal decision attains the bound. Both protocols assume control of the required gates and a final pointer measurement. Neither provides information about the route.

## 3. A biased stationary bath

Let $\tau$ have eigenvalues $\lambda,1-\lambda$ with $0<\lambda<1$. Set $Z=+1$ on the first eigenspace and $Z=-1$ on the second. For unit input contrast $r=1$, write $D_z$ for opposite $Z$ inputs. If $B_j$ are independent Bernoulli variables with mean $\lambda$ under the reference and $v=\lambda(1-\lambda)$, then

$$
D_z=\frac{\mathbb E|\sum_j p_j(B_j-\lambda)|}{2v}.
\tag{4}
$$

This follows by dividing each diagonal entry of $\Delta$ by the corresponding reference probability. The decision uses the sign of this centered weighted sum. For equal slots the ratio $D_z/q$ when $q>0$ is

```math
\Pr\{\mathrm{Bin}(m-1,\lambda)=\lfloor m\lambda\rfloor\}.
```

Indeed for $K=\sum B_j$ the positive expectation of $K-m\lambda$ above the threshold equals $m\lambda(1-\lambda)$ times that probability, by conditioning on one bit and summing the resulting difference of tail probabilities.

**A factor-two guarantee.** The best contrast-one input axis with arbitrary collective detection has bias in $[D_z,\min(q,2D_z)]$. The factor applies to the advantage above chance. First let $D_x$ denote the transverse bias. By axial symmetry it is the same for every transverse direction. Put $F=\sum_jp_jX_j$. Since $(\tau X+X\tau)/2=X/2$, the transverse half-difference is $(\Omega F+F\Omega)/2$. For a Hermitian contraction $A$ its expectation is $`\mathrm{Re}\,\mathrm{Tr}(\Omega A F)`$, bounded by

$$
\sqrt{\mathrm{Tr}(\Omega A^2)\mathrm{Tr}(\Omega F^2)}\le L .
$$

The cross terms vanish since $`\mathrm{Tr}\,\tau X=0`$. Now $D_z\ge\max_j p_j$ by reading one slot. In fact $D_z\ge L/\sqrt3$. For $L>0$ put $Q=\sum_jp_j^4/L^4$. If $Q\ge1/3$, the one-slot bound suffices because $Q\le\max_j p_j^2/L^2$. Otherwise the centered sum in (4) has variance $vL^2$ and fourth moment $vL^4[3v+(1-6v)Q]$ by independence. The bracket is at most $3/4$ for $0\le v\le1/4$ and $0\le Q\le1/3$, as checked at the rectangle's corners. The same Hölder inequality used in Section 2 gives the claim. An arbitrary angle $\theta$ to the axis therefore gives

$$
D(\theta)\le |\cos\theta|D_z+|\sin\theta|L
\le\sqrt{D_z^2+L^2}\le2D_z .
$$

**Sharper finite bracket if needed.** It suffices by rotations around $Z$ and interchange of messages to use $0\le\theta\le\pi/2$. Evaluate the trace norm of $`\cos\theta\,\Delta_z+\sin\theta\,\Delta_x`$ on a grid including the endpoints with maximum angular spacing $h$. If the largest grid value is $M$, the true maximum lies in $[M,M/\cos(h/2)]$. A unit vector between neighboring grid directions is their positive linear combination with coefficient sum at most $1/\cos(h/2)$, by intersecting its ray with the chord. Apply the triangle inequality. This is an exact bracket for exact evaluations. Matrix roundoff is separate.

The energy basis, when this bath has a specified thermal Hamiltonian, need not be optimal. Take $p=(3/4,1/4)$ and $\lambda=1/4$. Then $D_z=3/4$ while $D_x=\sqrt{37}/8=0.760345\ldots$. In even and odd parity blocks $\Delta_x$ has zero diagonal blocks and off-diagonal block

```math
\tfrac12
\begin{pmatrix}
\lambda p_2&\lambda p_1\\
(1-\lambda)p_1&(1-\lambda)p_2
\end{pmatrix}.
```

Double its sum of singular values to get $D_x$. Its square is $p_1^2+(1-2\lambda)^2p_2^2$ for $p_1\ge p_2$. The example compares two achievable inputs. The replay also checks the bracket at intermediate directions.

When the bath is pure, using the bath state and its orthogonal state as the code gives bias $q$. The orthogonal state is then a visible marker. The full-rank estimates should not be interpreted as uniform in the approach to this endpoint.

## 4. How much can a record of the route restore?

Return to the completely mixed bath and take $rq>0$. Write $\pi_j=p_j/q$ for the conditional hit probabilities. Supply a $K$-dimensional register in state $\gamma_j$ conditional on hit slot $j$. It must be independent of the message and of the remaining bath given $j$. The miss branch may contain an arbitrary message-independent tag. This model grants external knowledge of the route at the writer. Without that resource the experiment in Section 2 is unchanged.

The normalized bias $u=D/(rq)$ now satisfies

```math
\boxed{
u=\mathbb E_\varepsilon\left\|\sum_j\pi_j\varepsilon_j\gamma_j\right\|_1
\le\min\left(1,\sqrt{K\sum_j\pi_j^2\mathrm{Tr}\,\gamma_j^2}\right).}
\tag{5}
```

The equality comes from taking the trace norm block by block in the data sign basis. For the bound use $`\|H\|_1\le\sqrt K\|H\|_F`$, take root mean square and cancel cross terms by sign independence. With orthogonal tags for different groups, (5) reduces to summing the absolute weighted sign averages separately over the groups. The reader can first read the group, then use its weighted majority.

There is also a converse in operational terms. Let $g$ be the optimal probability of guessing $j$ from the register alone, on the conditional hit ensemble. Then

$$
g\le u\le\sqrt g .
\tag{6}
$$

For the first inequality guess the slot then read it. Wrong guesses see an independent fair sign. For the second take $A_\varepsilon$ to be the optimal Hermitian sign observable for the block in (5), and set $`L_j=\mathbb E_\varepsilon\,\varepsilon_j A_\varepsilon`$. For every vector $v_0$, the functions $\varepsilon_j$ are orthonormal and hence

```math
\sum_j\|L_jv_0\|^2\le\mathbb E\|A_\varepsilon v_0\|^2\le\|v_0\|^2 .
```

This is Bessel's inequality applied to each component. Thus $L_j^2$ form measurement effects summing to at most identity. Assign the leftover effect to any index. Their guessing probability is at least

```math
\sum_j\pi_j\mathrm{Tr}\,\gamma_j L_j^2
\ge\left(\sum_j\pi_j\mathrm{Tr}\,\gamma_j L_j\right)^2=u^2 .
```

Perfect restoration $u=1$ is possible exactly when the positive-probability tag states have mutually orthogonal supports. Indeed a perfect guessing effect is identity on the corresponding support and zero on every competing support. Conversely such supports can be read perfectly. The dimension alone does not guarantee this property.

**Mixed preparation.** Suppose the writer has one register initially in $\gamma$ and may only apply a unitary selected by the route. Each $\gamma_j$ is then a unitary image of $\gamma$, or a mixture of such images if several routes end at that slot. Define the input preparation cost

$$
b=\log K-S(\gamma)=D_{\rm rel}(\gamma\Vert I/K)
$$

in nats. This counts only the departure of the register from its uniform reference. The writer, its route input and its gates are supplied. This is not a work cost. A uniform register gives no route information this way. A register uniform on an $l$-dimensional subspace can label $\lfloor K/l\rfloor$ mutually orthogonal groups by rotations. The purity bound (5) uses $K/l$ in place of $K$ in this case.

For any $t>0$ let $a$ be the total weight of eigenvalues of $\gamma$ strictly exceeding $e^t/K$. Write $h_2(a)=-a\log a-(1-a)\log(1-a)$ with the continuous endpoints. Then

```math
u\le a+e^{t/2}\|\pi\|_2,\qquad b\ge a t-h_2(a).
\tag{7}
```

Split the register at this threshold. The high part contributes at most its trace $a$. Every rotated low part, including a mixture, has operator norm at most $e^t/K$ and trace at most one. Its squared Frobenius norm is at most $e^t/K$. The proof of (5) gives the remaining term. The high subspace has uniform reference probability $z\le e^{-t}$. Grouping the eigenvalues into the two sets bounds $b$ below by $a\log(a/z)+(1-a)\log((1-a)/(1-z))\ge at-h_2(a)$ by the log-sum inequality. If the high set is empty this last bound holds directly.

## 5. A recurrent walk with a finite receiver

On a line choose by an independent fair coin at each tick either all disjoint swaps $(2j,2j+1)$ or all disjoint swaps $(2j-1,2j)$. Each tick is a parallel matching. For any finite horizon $T$ a finite interval containing the starting point $d>0$ and every point reachable in $T$ ticks with a spare neighbor suffices. Collect at site zero after each tick and replace its carrier by a fresh independent bath qubit. The exceptional carrier, until collected, moves one step in either direction with equal conditional probability.

Write $p_t$ for its first-hit probability. For $t\ge d$ with $t-d$ even,

```math
p_t=\frac d t\,2^{-t}\binom{t}{(t-d)/2},
\qquad
\frac{p_{t+2}}{p_t}=\frac{t(t+1)}{(t+2)^2-d^2}.
\tag{8}
```

All other times have zero weight. To count first hits, take paths from $d$ to 1 in $t-1$ steps and append a left step. Reflect the prefix ending at the first zero for paths that already reached zero. This subtracts the count of paths from $-d$ to 1. With $k=(t-d)/2$ the difference is $\binom{t-1}{k}-\binom{t-1}{k-1}=(d/t)\binom{t}{k}$, taking negative lower indices as zero. The ratio follows by cancellation. For fixed $d$ the eventual hitting probability is one. On the interval $[0,R]$ the probability of hitting zero before $R$ is $1-d/R$ by the linear difference equation with boundary values 1 and 0. Absorption occurs almost surely there since successive blocks of $R$ steps each have a fixed positive chance to terminate the walk. Let $R$ increase.

Now take $d\to\infty$ with $T/d^2\to c\in(0,\infty]$ and keep only $t\le T$. Put $1/c=0$ for $c=\infty$. We obtain

```math
\begin{aligned}
q&\longrightarrow q_c=\mathrm{erfc}(1/\sqrt{2c}),\\
d^2\sum_{t\le T}p_t^2&\longrightarrow V_c=(1+1/c)e^{-1/c}/\pi,\\
dD/r&\longrightarrow \sqrt{2V_c/\pi}
\quad\text{in the unmarked uniform bath.}
\end{aligned}
\tag{9}
```

The third limit is for $r>0$. At $c=\infty$ it gives the success probability at the start of this note for $r=1$.

**Proof.** On each fixed compact interval inside $`0<x<\infty`$, Stirling's formula in (8) yields uniformly for $x=t/d^2$ on the allowed parity

```math
p_t=\frac{2}{d^2}\left[f(x)+o(1)\right],
\qquad f(x)=\frac{e^{-1/(2x)}}{\sqrt{2\pi}\,x^{3/2}} .
```

Indeed the binomial probability has prefactor $\sqrt{2/(\pi t)}(1+O(d^2/t^2+1/t))$ and log exponential term $-d^2/(2t)+O(d^4/t^3)$. The mesh is $2/d^2$. By (8) the full distribution peaks at $t=d^2/3+O(1)$, so $\max_t p_t=O(d^{-2})$. Riemann sums give the integrals of $f$ and $2 f^2$ on compact intervals. Since $\int_0^\infty f=1$, omitted probability outside such intervals can be made arbitrarily small in the limit. For the squared sum times $d^2$ use $d^2\max_t p_t=O(1)$ times that same omitted probability. Integration to $c$ gives the first two limits in (9).

For (2) the largest coefficient divided by $L$ tends to zero. The normalized sum of signs tends to a standard normal. Explicitly its characteristic function is a product of cosines whose logarithm at each fixed argument $z$ equals $-z^2/2+O(z^4\max_t p_t^2/L^2)$ by Taylor expansion. Bounded second moments give convergence of the first absolute moment by truncation. The normal absolute mean is $\sqrt{2/\pi}$. This proves (9). The same argument with independent centered Bernoulli variables of fixed variance $v>0$ in (4) gives $dD_z\to\sqrt{V_c/(2\pi v)}$ since the normalized third-order remainder is $O(\max_t p_t/L)$.

**Finite checks.** The [replay](bath.txt) sums exact integer first-hit counts and computes (2) by splitting the signs into two lists and sorting one list. The two last columns use $r=1$. The tag in the last column identifies each possible hit slot.

| Distance | Ticks | Possible slots | Interception | Best success without tag | With exact tag |
|---:|---:|---:|---:|---:|---:|
| 3 | 9 | 4 | 34.3750% | 57.4219% | 67.1875% |
| 6 | 36 | 16 | 32.4009% | 53.3307% | 66.2004% |
| 9 | 81 | 37 | 32.0293% | 52.1765% | 66.0147% |

## 6. Sharp leading memory cost on the walk

Keep the regime of (9), the uniform bath, and the route writer of Section 4. All statements concern the normalized bias $u$, with the actual success probability $(1+rqu)/2$.

**Dimension.** With arbitrary initial preparation, the best $K$-level tag has

```math
u_{\rm opt}=\Theta_c\!\left(\min(1,\sqrt K/d)\right).
```

The upper bound is (5) and (9). For the lower, choose a compact interval strictly inside $(0,c)$, also possible at $c=\infty$. There are order $d^2$ admissible times in this interval, each of probability at least a positive constant times $d^{-2}$ by the uniform estimate above. Partition these times as evenly as possible into $G$ groups, where $G$ is the smaller of their count and $K$. Give each group an orthogonal tag. Sum the Section 2 lower bound over the groups to get at least a constant times $\sqrt G/d$. Additional times may be assigned to any group because adding independent zero-mean signs cannot decrease an expected absolute value.

**Preparation with the dimension available.** Let $U_d(b_d)$ be the supremum of $u$ over all finite $K$, input registers of cost at most $b_d$, and the specified controlled unitaries. Then

```math
\boxed{
\begin{aligned}
b_d/(2\log d)\to a_0\in[0,\infty]
&\ \Longrightarrow\ U_d(b_d)\to\min(1,a_0),\\
\text{fixed }b>0
&\ \Longrightarrow\ U_d(b)\sim b/(2\log d).
\end{aligned}}
\tag{10}
```

For the converse use $t=2\log d-4\log\log d$ in (7) for sufficiently large $d$. Since $`\|\pi\|_2=O_c(1/d)`$, the low part contributes $O_c((\log d)^{-2})$. The high weight satisfies $a\le(b_d+\log2)/t$, giving the first upper limit. For fixed $b$ this forces $a\to0$ uniformly, hence $h_2(a)=o(1)$ and $a\le(b+o(1))/t$. This gives the second upper limit.

For achievability, assign distinct labels to each admissible slot up to $\min(T,\lfloor d^2\log d\rfloor)$, using their count as $K$. This covers a fraction $1-o(1)$ of hits by (9), and $\log K\sim2\log d$. Assign later slots arbitrarily. With $\alpha=\min(1,b_d/\log K)$ prepare

$$
\gamma=(1-\alpha)I/K+\alpha|1\rangle\langle1|.
$$

Its cost is at most $\alpha\log K$ by entropy concavity. The writer permutes level 1 to the designated slot label. Read the label and read that slot. On the pure component this works for every covered hit. The uniform component gives nonnegative bias and so do unassigned hits, since reading an incorrect slot yields a fair sign. Thus $u\ge\alpha(1-o(1))$, proving both lower limits. At exactly zero budget, all tags are uniform and (2) applies.

The costs in (10) count the initial departure of one register from its uniform reference for **one trial**. They exclude the size of the collected data, the supply of independent bath replacements, the collection clock, and the cost of acquiring the route in the first place. No reset protocol is assumed.

## 7. Scope and related arguments

The hidden-position mixture in (1) is closely related to convex splitting in quantum information theory. Trace-distance bounds for that setting are developed by [Cheng and Gao](https://arxiv.org/abs/2304.12055). Predicting a random binary function of a hidden index in the presence of quantum side information is also a standard question, as in [Tomamichel, Schaffner, Smith and Renner](https://arxiv.org/abs/1002.2436). Here the random signs arise directly from the reference bath. Equations (2), (5) and (6) are derived explicitly for this receiver.

The experiment concerns one encoded carrier in a product background and classical random permutations. Correlated or externally purified baths, coherent partial swaps, repeated encodings, active marking of passing carriers and adaptive changes to the dynamics can alter the answer. The mathematical walks and matrices in [bath.py](bath.py) are synthetic checks. No physical measurements or Lean verification of this note are claimed.
