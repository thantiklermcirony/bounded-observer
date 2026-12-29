# A readable bit costs twice the distance

**Daniel John Murray · Bounded Observer R399 · 30 December 2026 · Written proof**

[Local influence](Reach.md) · [Local clock](Common.md) · [Two-way messages](Relay.md) · [Support proof in Lean](Twice.lean) · [Matrix calculation](message.py) · [Results](message.txt)

An experimenter at one end of a device measures how often a sign agrees with its earlier reading. How far away could a second experimenter decode a bit carried by that same sign? A disturbance may touch the receiver while the relevant information is still spread over the device. Reading the bit locally imposes a stricter condition. The factor two below concerns orders of the generator, not a universal ratio of travel times.

## 1. Result

Assume the finite tensor system and specified interaction graph of [Reach](Reach.md). Sites in a common term are adjacent, allowing many-body terms. Use graph distance to a launch region. Assume the graph is connected or restrict to the launch component. Take a traceless Hermitian sign $S$ supported there. The two equiprobable messages are $(I\pm S)/D$ on the entire system of dimension $D$. A receiver at distance at least $d\ge1$ can measure its whole region after a free wait. There is no initial background polarization, side information, relay intervention or other signal.

Write $C(t)=\tau(S e^{-itH} S e^{itH})$, $\tau=\mathrm{Tr}/D$. Let $\mu$ be its frequency measure as defined in [Reach](Reach.md). For the optimum single-shot success $P(t)$,

```math
 \boxed{2P(t)-1\ \le\
 \min_{\deg p<2d}\left(\int |e^{-it\omega}-p(\omega)|^2\,d\mu\right)^{1/2}
 = R_{2d}(t).}
```

* If $C$ has at most $2d$ distinct frequencies, including both signs and any constant, **no wait can give better than a guess**. At least $d$ distinct positive frequencies are necessary. With exactly $d$ positives the constant must also occur.
* For any finite spectrum the bias is $O(|t|^{2d})$ near zero.
* For perfect recovery at $T$, the full width $W$ of the frequencies actually present in this one autocorrelation satisfies $WT\ge 2\pi d$. At equality $C(t)=\cos^{2d}(\pi t/(2T))$ and **the entire best decoding curve** is fixed,
$$
                  P(t)=\frac{1+\sin^{2d}(\pi t/(2T))}{2}.
$$
* All three bounds are attained together by a chain with two-body terms. The frequency count is a lower bound for readable communication, with no need to know the full energy range.

The same local return can also occur without delivering any bit. In particular the formula for the whole curve uses the promise of perfect recovery at one time and width equality. Equality of the local signal alone is insufficient.

## 2. Why the factor two appears

Expand operators in orthonormal product words with identity and traceless letters on each site. Let $\ell,u$ be the smallest and largest occupied distance layers of a nonidentity word. Grade the word by $\ell+u$. Words in the launch sign start at zero. The traceless words accessible entirely to the receiver have grade at least $2d$.

For a nonzero transition between two words under $\mathcal L=[H,\cdot]$, choose a term of $H$ contributing to it. All changed letters lie in that term, whose occupied layers lie in some $[j,j+1]$. At least one site of the term must be occupied by both input and output words. To see this expand the term in products. If no such site existed, at each site of the term either the input or the test output letter would be identity. Cyclicity would then give equal local traces in both orders of multiplication. Their products cancel in the commutator.

Let $k$ be that common layer and $L,U$ the new extremes. If the minimum rises, the removed minimum lies in the term and $L\le k\le j+1$, so the rise is at most one. If the maximum rises, $U\le j+1$ and $u\ge k\ge j$, again at most one. Both cannot rise together, as the former requires $k\ge j+1$ and the latter requires $k\le j$. Thus the grade increases by at most one. [Twice.lean](Twice.lean) formalizes this integer argument and its matrix-power consequence. It does not formalize the preceding trace calculation.

Let $\mathcal E$ be the trace-preserving conditional expectation onto receiver operators, given by the normalized partial trace over the remaining factors tensored with identity. It is orthogonal projection in the normalized Hilbert–Schmidt norm. The support count gives $\mathcal E\mathcal L^r S=0$ for $r<2d$ since all commutators are traceless.

The optimal read separates positive and negative parts of the reduced state difference. Its bias equals $\tau|\mathcal E S(t)|$, bounded by $`\|\mathcal E S(t)\|_2`$. Subtract $p(\mathcal L)S$ before applying $\mathcal E$, use contraction and minimize as in [Reach](Reach.md). This proves the bound. Interpolation on at most $2d$ atoms proves silence, and Taylor approximation proves the short-time power.

## 3. If the receiver ever reads perfectly

Perfect recovery implies $`\|\mathcal E S(T)\|_2=1=\|S(T)\|_2`$. Thus $S(T)$ itself is a receiver operator. In the cyclic operator space generated by $S$ the spectrum of the self-adjoint $\mathcal L$ is exactly the support of $\mu$. Use [the single-arrival theorem of R398](../Draft-R398/Copies.md) on this space with launch vector $S$, arrival line $S(T)$, distance $2d$ and two times including launch. The required orthogonality to lower powers follows from Section 2. This gives the width assertion and forces the binomial measure at equality. Its center is zero by symmetry.

More generally, if there are exactly $2d+1$ distinct atoms and perfect recovery occurs, the orthogonal complement of the first $2d$ powers in the cyclic space is exactly the line spanned by $S(T)$. Everything else in that space is killed by $\mathcal E$. Thus
$$
 \mathcal E S(t)=C(t-T) S(T),\qquad 2P(t)-1=|C(t-T)|.
$$
Since $S(T)$ is still a sign, this is an exact readout. Substitution of the forced spectrum proves the displayed curve in Section 1. In particular the first positive zero of the measured return and the width test can predict a target inspection time. The perfect message at that time is an additional, independently testable premise.

## 4. A chain meeting all bounds

Take $d+1$ qubits numbered $0,\ldots,d$,
$$
 H=\tfrac12\sum_{j=1}^d b\sqrt{j(d+1-j)}
           (X_{j-1}X_j+Y_{j-1}Y_j),\qquad S=Z_0,\quad b>0.
$$
The one-excitation matrix $J$ has the displayed couplings without the factor $1/2$. As in [Reach](Reach.md), it is the restriction of $b\sum_{i=1}^d X_i$ to uniform weight states. Its endpoint amplitudes from zero are $\cos^d(bt)$ and $(-i\sin bt)^d$.

The tracial statement also needs the other excitation sectors. Define $a_j=Z_0\cdots Z_{j-1}(X_j+iY_j)/2$. The strings give $`\{a_j,a_k^\dagger\}=\delta_{jk}`$ and $`\{a_j,a_k\}=0`$ by Pauli multiplication. Then $Z_j=I-2a_j^\dagger a_j$ and $H=\sum_{jk}J_{jk}a_j^\dagger a_k$. Since $[a_j^\dagger a_k,a_l^\dagger]=\delta_{kl}a_j^\dagger$, evolution takes the initial creation operator to a linear combination with coefficients $v=e^{-itJ}e_0$. The off-diagonal bilinears have traceless endpoint letters, hence vanish on projection to any one site. The diagonal terms give exactly $|v_j|^2Z_j$ at that site using $\sum |v_j|^2=1$.

Consequently $C(t)=\cos^{2d}(bt)$, the endpoint bias is $\sin^{2d}(bt)$, and $T=\pi/(2b)$ attains $WT=2\pi d$ since $W=4db$. This realizes the bound for **every** time by the binomial tail formula in [Reach](Reach.md). Couplings grow with $d$ at fixed $b$. A fixed per-bond cap requires rescaling time as the distance grows. The same polynomial return with the Majorana chain in [Reach](Reach.md) gives zero tracial signal outside the first site. The two devices may differ in size. One can make their sizes equal by appending unused qubits to the shorter one.

## 5. A finite test using a single calibrated receiver

There is a practical consequence even without a reliable count of frequencies. Lock a binary read $B$ on the receiver and its sign convention before the test. Its operator norm is at most one. Let $z(t)=\tau(B S(t))$ be the observed signed success bias, $y=z(T)$ a calibration and $x=C(t-T)$ a sender-only comparison. In the same stationary tracial model,
$$
                |z(t)-xy|\le\sqrt{(1-x^2)(1-y^2)}.
$$
Indeed $S(t)-xS(T)$ and $B-yS(T)$ are orthogonal to $S(T)$ in the real trace inner product on Hermitian operators. Their inner product is $z(t)-xy$, and their lengths are $\sqrt{1-x^2}$ and at most $\sqrt{1-y^2}$. This is the elementary Gram matrix bound. Perfect calibration fixes the **same read** at all times, even without knowing the graph. The separate minimal frequency result above controls the **best possible** read.

For a held-out test choose the times and read in advance, calibrate in separate trials and bound each of the three means by a simultaneous interval. For instance $N$ independent $\pm1$ scores per mean have variance of the mean at most $1/N$. Intervals of half-width $\sqrt{3/(N\alpha)}$ cover all three means with probability at least $1-\alpha$ by Chebyshev and the union bound. Clip to $[-1,1]$. If $x$ and $y$ have positive lower bounds $x_0,y_0$, a conservative lower bound on $z(t)$ is
$$
 x_0 y_0-\sqrt{(1-x_0^2)(1-y_0^2)}.
$$
For example $x_0=0.90$ and $y_0=0.98$ give a lower bound above $0.795$ for the signed bias, hence above $`89.75\%`$ for fixed-read success. This is an illustration, with no measured trials. A held-out upper bound below that prediction rejects at least one of the shared assumptions at the specified error level. Selecting the best read again on the test trials invalidates this interpretation. This check on joint records cannot distinguish the Bounded Observer programme from ordinary quantum mechanics under the same premises.

## 6. Physical and historical scope

The construction builds on known engineered spin transfer and mixed-state polarization transport. See [Christandl and colleagues](https://arxiv.org/abs/quant-ph/0309131) and [Cappellaro, Viola and Ramanathan](https://arxiv.org/abs/1011.0736). Short-time infinite-temperature spin correlations also have a long history, for example [this Heisenberg-chain expansion](https://doi.org/10.1088/0305-4470/25/5/013). See [Reach](Reach.md) for the operator recursion background. No priority claim is made.

The count and curve give specific exclusion tests in a defined model. A failure could reflect missing interactions, a polarized background, additional preparation, uncontrolled intervention, an incorrect clock or a mistaken identification of which observable carried the bit. The result supplies no direct cosmic speed or physical dimension.
