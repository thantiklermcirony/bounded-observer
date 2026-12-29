# What a particle carries across the boundary

**R375 · Physical instrument by Codex research agent clock364 · Written proof and synthetic checks**

[Python](contact.py) · [Results](contact.txt) · [Earlier spare-site test](../Draft-R374/Port.md) · [Two-count relay](../Draft-R374/Relay.md)

A particle entering the device can turn the hidden apparatus. We can test whether a successful transfer applies a single unitary turn, then measure the geometry **including the turn**. A short-contact experiment works in the presence of other unknown couplings, though the trial counts can be prohibitive. An isolated resonant contact can remove the rare-transfer cost.

## 1. Fix the reference before measuring a Gram matrix

Let $H_k$ act on the matter configurations of count $k$ and the same finite hidden space throughout. Hopping inside each count is allowed. Select two configurations $0_k,1_k$ and write $`D_k=(H_k)_{00}-(H_k)_{11}`$. Multiple contrasts per count work by repeating with other pairs. Use a spare initially occupied, coupled to a vacant designated site. In the sectors with the spare full and empty the contact generator has the form

```math
K_k=\begin{pmatrix}H_k&J^\dagger\otimes T^\dagger\\
J\otimes T&H_{k+1}\end{pmatrix}.
```

Known or unknown offsets during contact can be included in the diagonal blocks. The injection $J$ adds the particle at the designated site if vacant, with known unit matrix element on our chosen configurations. The same $T$ on every link is an architectural assumption. The total particle count includes the spare and its supply.

For $T=gV$, $g>0$, $V$ unitary, the target is

```math
Y_k=V^{-k}D_kV^k,\quad G_{kl}=\mathrm{Re}\,\mathrm{Tr}(\sigma Y_kY_l),
\qquad 1\le k\le l\le4.
```

The $G_{kl}$ are a real Gram matrix under the weighted real inner product for faithful $\sigma$. Use a launch at count zero with state $\sigma$ and include a $0\to1$ transfer. If only $1\to2\to3\to4$ is accessible, starting with state $\sigma_1$ gives powers $k-1$ and weight $\sigma_1$. This is the displayed Gram with $\sigma=V^\dagger\sigma_1 V$. For a tracial state the distinction vanishes. A claimed nontracial weight at count zero needs the extra reference step or an independently matched state at count one.

In each launch for $(k,l)$, move up to $k$, probe, move up to $l$, and probe again. If $k=l$, probe twice. Each transfer is heralded by the exact desired final configuration and spare occupancy. Between steps use trusted within-count operations to take the known resulting configuration to the next input. Refill the spare by swapping with a filled isolated supply site. Four particles suffice for the longest forward route, counting the loaded spare. Reverse the move by starting from the occupied receiver with an empty spare. This uses the adjoint coupling and positive elapsed time. A forward route alone suffices for the Gram.

We require independent matter preparation, control and readout acting trivially on the hidden system, negligible or compensated hidden motion between operations, and the same launch state for different trials unless stated otherwise. A measured configuration can be restored by a conditional permutation. Its record must be stored or erased. Record every herald failure separately, stop that branch and assign it zero in the relevant joint score. Do not divide by an observed subset of arrivals.

## 2. Is the turn unitary?

Let $A(t),B(t)$ be the successful forward and reverse matrix elements of the contact propagator on matched configurations, with hidden indices left open. Then $A(t)=-itT+O(t^2)$ and $B(t)=-itT^\dagger+O(t^2)$. Write $E=T^\dagger T$. The **unconditional** probabilities $p$ for forward and $q$ for forward immediately followed by reverse satisfy

$$\mu=\lim_{t\to0}p(t)/t^2=\mathrm{Tr}(\sigma E),\qquad
\nu=\lim_{t\to0}q(t)/t^4=\mathrm{Tr}(\sigma E^2).$$

The same hidden apparatus must survive both legs. Its reset would replace the second moment with a different statistic. Now $`\nu-\mu^2=\mathrm{Tr}\,\sigma(E-\mu I)^2`$. For faithful $\sigma$, zero variance and $\mu>0$ force $T=\sqrt\mu V$ by polar decomposition. A test on an unsupported hidden direction can miss a different singular value.

If $`\|K_k\|\le L`$, then $`\|A(t)/t+iT\|,\|B(t)/t+iT^\dagger\|\le L^2 t/2`$ and each scaled amplitude has norm at most $L$. Telescoping the two or four factors bounds the biases by $L^3t$ and $2L^5t$. Frequency errors add $\epsilon_p/t^2$ and $\epsilon_q/t^4$. For $n$ fresh trials of each kind, both frequency errors are at most $\sqrt{\log(4/\alpha)/(2n)}$ with probability at least $1-\alpha$ by the bounded Bernoulli tail.

Given intervals $[\mu_-,\mu_+]$ and $[\nu_-,\nu_+]$ clipped to nonnegative values, and $\sigma\succeq\lambda I$ with known $\lambda>0$, set

$$r=\sqrt{\max(0,\nu_+-\mu_-^2)/\lambda}
       +\max_{\pm}|\mu_\pm-\widehat g^2|.$$

On the covered event $`\|E-\widehat g^2 I\|\le r`$ since the weighted second moment bounds $\lambda$ times the squared operator norm. For $\widehat g>0$ some unitary polar extension satisfies $`\|T/\widehat g-V\|\le r/\widehat g^2=\eta`$. If $s$ transfers occur, using $\widehat g$ for normalization instead of ideal scalar transport changes the leading signed Gram coefficient by at most $4h^2[(1+\eta)^{2s}-1]$ when $`\|H_k\|\le h`$. Expand the $2s$ transport factors and bound every term with at least one error. An empty or inconsistent confidence set is a failed calibration.

### An isolated contact admits a finite test without a bandwidth promise

If the diagonal blocks can be turned off during contact, the exact forward amplitude is $-iV\sin(t\sqrt E)$ and the reverse is $-i\sin(t\sqrt E)V^\dagger$. Thus the two probabilities measure the first and second moments of $F_t=\sin^2(t\sqrt E)$ without extrapolation. One zero-variance result suffices when $`t\|T\|\le\pi/2`$. Without this bound the singular values 1 and 3 both pass perfectly at $t=\pi/2$.

**Three positive durations with pairwise irrational ratios suffice without a norm bound for exact data.** Try $t,\sqrt2t,\sqrt3t$. For any two singular values $x,y$ giving the same transfer probabilities at all three durations, each duration $u$ has either $u(x-y)\in\pi\mathbb Z$ or $u(x+y)\in\pi\mathbb Z$. Two durations share a sign. Their irrational ratio forces the corresponding sum or difference to vanish, so $x=y$ by nonnegativity. Conversely any two durations permit an unequal pair by imposing one difference and one sufficiently large sum. Finite precision still needs a bandwidth bound or another stability premise because arbitrarily close aliases occur. The finite test does not establish that an unknown unitary is identical across counts.

## 3. Two ways to take the comparison

### Signed Ramsey, with arbitrary hopping

Prepare the logical $X$ eigenstate of independent uniform sign $x$, wait $t$ under $H_k$, read the usual $Y$ with eigenvalue $y$ and score $xy$. Leakage outside the two configurations scores zero. For a hidden input matrix $Z$ the signed output is

```math
S_k(t)Z=\mathrm{Tr}_{M}\!\left[(Y\otimes I)e^{-itH_k}
            (X/2\otimes Z)e^{itH_k}\right].
```

Here $X,Y$ vanish outside the logical pair. At zero $S_k=0$. Differentiating gives $`S'_k(0)Z=(D_kZ+ZD_k)/2`$ because only the diagonal difference contributes to the $X$ to $Y$ coefficient of the commutator. The signed mean of the product of the two readings is the trace of the composed maps, with successful transfers inserted as $Z\mapsto A(t)ZA(t)^\dagger$ and every failure retained at zero. For $s=l$ contacts from count zero and common duration $t$,

$$\lim_{t\to0}\frac{\mathbb E[x_1y_1x_2y_2]}{g^{2s}t^{2s+2}}=G_{kl}.$$

Indeed, in the transported coordinates the leading maps become anticommutators with $Y_k,Y_l$. Their composed trace is the real product above. This derivation does not assume that $D_k$ commutes with the hidden state.

### One extra qubit removes the zero-time background

Prepare a path qubit in $|+\rangle$. At the first probe, branch zero prepares configuration $0_k$ and branch one prepares $1_k$ by controlled permutations from a common base configuration. Wait, undo the permutations and project onto the common base. On success the hidden amplitudes are the diagonal blocks $P_0,P_1$ of $e^{-itH_k}$. The herald must reveal no branch information. Use identical contacts and refills on both arms. Repeat at $l$ with blocks $Q_0,Q_1$, choosing either the same assignment ($\xi=+1$) or the opposite assignment ($\xi=-1$). Read the path qubit in $X$ and count the negative output as dark. This needs a coherent control qubit and conditional matter permutations. It requires no controlled version of the unknown dynamics.

Write $A$ for the successful transfer product to $k$, $B$ for that between probes, and $c=(1-\xi)/2$. The total dark amplitude and probability are

$$W_\xi=(Q_c B P_0-Q_{1-c} B P_1)A/2,\qquad
 p_\xi=\mathrm{Tr}(\sigma W_\xi^\dagger W_\xi).$$

After removing $(-it)^{s+1}g^s$, the amplitude tends to $V^l(Y_k+\xi Y_l)/2$. Therefore $(p_+-p_-)/(g^{2s}t^{2s+2})\to G_{kl}$. With uniform $\xi$, the raw score $`2\xi\,{\bf1}_{\rm dark}`$ estimates the numerator. Splitting the difference into one difference of $P$ blocks and one of $Q$ blocks gives $`\|W_\xi\|\le 2ht(Lt)^s`$. Its squared norm suppresses the readout noise at zero time. In contrast a signed Ramsey shot has random signs even at zero probe time when transfers succeed. Loss of path coherence can create a spurious dark count and needs separate calibration.

## 4. Error, timing and the price of short contacts

Put $p=2s+2$, $R=2sL+4h$ and let $f(t)$ be either mean score divided by $g^{2s}t^p$ with its continuous value at zero. For every integer $n\ge0$,

$$|f^{(n)}(t)|\le C R^n,\quad
 C=4h^2(L/g)^{2s}\ \text{for signed readings},\qquad
 C=8h^2(L/g)^{2s}\ \text{for the dark difference}.$$

To see this, write each divided transfer as the integral of its derivative at $ut$ over $0\le u\le1$. Its $`n`$th derivative has norm at most $L^{n+1}$. The divided signed map similarly has induced trace norm at most $(2h)^{n+1}$ by iterating commutators. For the dark amplitude use one divided diagonal-block difference with derivative norm at most $2h^{n+1}$ and one undivided propagator block with derivative norm at most $h^n$. The product rule on each amplitude and its adjoint gives the stated bounds. The one-time bias is consequently at most $CRt$.

For an extrapolation using only positive durations, choose $m$ nodes $t_i=b\sin^2 a_i$, $a_i=(2i+1)\pi/(4m)$ for $`0\le i<m`$. Interpolation to zero has weights $w_i=(-1)^i\cot(a_i)/m$, obtained by differentiating the shifted Chebyshev polynomial at its roots. The remainder is bounded by

$$\left|\sum_i w_i f(t_i)-G_{kl}\right|
       \le 2 C (Rb/4)^m/m!$$

since $\prod_i t_i=2(b/4)^m$. If all durations in a shot suffer the same timing shift $\delta_i$, $`|\delta_i|\le e_i<t_i`$, using the nominal normalization costs at most an additional $\sum_i |w_i| C[(1+e_i/t_i)^p-1+Re_i]$ by separating the power from $f$. This timing bound assumes a common shift, with other control errors excluded.

For the dark score choose a node at random with probability proportional to $|w_i|/t_i^{s+1}$. Let $`B_*=\sum_i|w_i|/t_i^{s+1}`$. Multiply the raw score by $w_i$ divided by that node probability and by $g^{2s}t_i^p$. The resulting estimator has second moment at most

```math
M=16h^2L^{2s}B_*^2/g^{4s}.
```

This follows directly from the dark amplitude bound. Each group of $\lceil4M/\epsilon^2\rceil$ fresh trials has mean error exceeding $\epsilon$ around the interpolated value with probability at most $1/4$ by Chebyshev. The median of an odd number $a$ of independent groups has failure probability at most $e^{-a/8}$. For signed readings the corresponding choice uses $|w_i|/t_i^{s+2}$ and $M=L^{2s}(\sum_i|w_i|/t_i^{s+2})^2/g^{4s}$ since all transfers must succeed. These are sufficient costs, not lower bounds.

**Numerical warning.** The five-site simulation uses a three-level hidden state with eigenvalues $.55,.30,.15$, arbitrary complex hopping, $g=.9,h=.8,L=1.7$ and 16 nodes up to $b=.5$. Both methods recover all ten entries from exact model probabilities to within $5\times10^{-10}$ numerically. The worst four-contact analytic interpolation bound is below $1.2\times10^{-5}$. Yet the earliest dark probabilities for the $(1,4)$ comparison are near $10^{-31}$ and the conservative group size at radius $.05$ exceeds $10^{36}$. Numerical reconstruction of probabilities is a poor guide to experimental feasibility here.

## 5. The practical alternative under stronger control

When the contact can be isolated and the modulus is scalar, a pulse of duration $\pi/(2g)$ transfers the particle with certainty and applies $-iV$. The reverse implements $-iV^\dagger$. For weaker pulses of success probability $u=\sin^2(g\tau)$, every failed transfer acts on the unchanged matter configuration as $\cos(g\tau)I$. Up to $b_0$ attempts per step therefore yield route success $[1-(1-u)^{b_0}]^s$, independent of the hidden state. Record each failure. A branch exhausting its budget contributes zero. Only in this scalar isolated model is division by the known route probability justified without further analysis.

With deterministic transfers the extrapolation and sampling bounds above apply with $s=0$ wherever it counts **short contacts**, keeping the actual turns between probes. Even with background of norm $h_0$ during a pulse, an independently amplifiable link of strength $\beta\widehat g$ and relative modulus error $\eta$ gives successful amplitude within $\zeta=\pi(h_0/(\beta\widehat g)+\eta)/2$ of $-iV$ by Duhamel at time $\pi/(2\beta\widehat g)$. The signed two-probe score divided by $t^2$ then differs from the perfect-contact value by at most $8h^2s\zeta$ by telescoping the two amplitude factors per contact. Here $s$ counts actual contacts. This comparison retains every failed pulse at zero.

**A finite-duration example.** Suppose each chosen pair has diagonal generator blocks $+J_k,-J_k$ with $J_k^2=I$ and no coupling out of either configuration. Define $A_k=V^{-k}J_k V^k$. With isolated full transfers and both probe waits $\pi/4$ the dark probability is exactly

```math
p_\xi=\big[1+\xi\mathrm{Re}\,\mathrm{Tr}(\sigma A_kA_l)\big]/2.
```

Expand the two rotations $(I\mp iJ_k)/\sqrt2$ in the arm difference. The contrast Gram is four times the normalized product in this formula. In the script every $J_k=Z$ and $V$ rotates the Bloch sphere by a quarter turn about $Y$. The transported directions alternate between two axes and their negatives. The normalized products form the matrix

```math
\begin{pmatrix}1&0&-1&0\\0&1&0&-1\\-1&0&1&0\\0&-1&0&1\end{pmatrix}.
```

Holding $\xi=+1$ and scoring twice the dark indicator minus one gives those products for **any** hidden input in this example. A bounded-score tail and a union bound over ten entries give simultaneous radius $.1$ and confidence at least $.95$ with 1,199 trials per entry, 11,990 launches and 35,970 forward pulses from count zero. This cost excludes calibration, preparation, storage and readout errors. Fresh tracial preparations are unnecessary in this special case because the conditional means are state independent.

This instrument assumes timed external contacts, an isolated supply, faithful calibration and suitable within-count control. It conserves matter count, with no further bare-energy conservation asserted. A different unitary on every edge could pass every scalar-modulus test and transport the contrasts by a different path. The data alone do not identify a common microscopic turn or an untransported Gram matrix. Run **python -B contact.py** with NumPy to reproduce the synthetic checks. No hardware observations or Lean certificates are claimed here.
