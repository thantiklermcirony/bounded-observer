# How to read a moving tally without knowing the phase basis

**R566 · Coherent reader · Written proof for review**  
[Propagation theorem](Front.md) · [Checks](packets.py) · [Output](packets.txt)

The [finite tally test](../Draft-R560/Finite.md) assumed coherent access to its word vectors. The [paired walk](../Draft-R561/Walk.md) related its return amplitude to a short-wave operator. The [distribution theorem](../Draft-R565/Geometry.md) bounds low-frequency overlaps. Joining these gives a moving, coherently decodable record on a growing range of tallies. It does not transport a phase eigenlabel to another eigenlabel.

## 1. The finite embedding

Gauge-fix the fifth door to the identity at home. Assume the four relative unitaries $U_i$ commute, write $Q_i=U_i\otimes\bar U_i$, $Q_5=I$, and use the empirical phase distribution $\mu$ of the $q$ jointly diagonal entries of the fundamental doors. Use the convention $`\widehat\mu(n)=\int e^{in\cdot x}\,d\mu(x)`$. The fifth tally component is minus the sum of the first four. Let $B_m=[-m,m]^4\cap\mathbb Z^4$, $D=(2m+1)^4$, $J=(4m+1)^4-1$, and

```math
\eta_m=\sum_{0<\|n\|_\infty\le 2m}|\widehat\mu(n)|^2.
```

For one unit seed $w$ shared by all words, allowing an untouched reference, set $V|n\rangle=Q^n w$ with $Q^n=\prod_{i=1}^4 Q_i^{n_i}$ acting on the traveling pair. Let $`\delta=\|V^\dagger V-I\|`$. The following choices work without knowledge of the joint phase basis.

* A maximally entangled seed between the entire pair and a protected $q^2$-dimensional reference gives Gram entries $|\widehat\mu(n'-n)|^2$ and $\delta\le\eta_m$ by row sums.
* A single maximally entangled state between the **first** moving factor and a protected $q$-dimensional reference, times any fixed pure state on the second moving factor, gives Gram entries bounded in modulus by $|\widehat\mu(n'-n)|$. Then $\delta\le\sqrt{J\eta_m}$ by Cauchy–Schwarz.
* Two independently randomized pure factors also suffice for a fixed device with high probability, as proved in section 4. One must reproduce the same seed throughout decoding. The invariant vector $|I\rangle/\sqrt q$ by itself never moves in tally space.

On maximizing lists in R565 take $\ell=\lfloor q^{1/4}\rfloor$ and $m=\lfloor\ell/4096\rfloor$. Then $\eta_{2m}$ decreases exponentially in $\ell$, by the previous theorem, and $D$ grows proportionally to $q$. These constants are asymptotic and make no practical finite-size promise. Alternatively the measured Fourier overlaps suffice for an individual device.

**The protected dimension is necessary in order for a fixed pure seed to give uniform near-isometry over all eigenbases.** Suppose its Schmidt rank against the reference is $r$. Its leading Schmidt weight is at least $1/r$. Reshape that paired Schmidt vector as a matrix $A$ of Frobenius norm one. The squared norms of its Hermitian and anti-Hermitian parts sum to one. Choose the common door eigenbasis to diagonalize the larger part. The sum of squared diagonal entries of $A$ in this basis is at least $1/2$, because the two parts have respectively real and imaginary diagonals. This subspace of diagonal matrices is fixed by all conjugations. The stationary component of the full seed therefore has weight at least $1/(2r)$. The normalized uniform sum of the $D$ input tallies has squared output norm at least $D/(2r)$ by projection. Consequently $r\ge D/[2(1+\delta)]$. The adverse eigenbasis leaves the entire phase list and energy unchanged. This is a bound for fixed, simultaneous coherent encoding with this orbit of a pure seed, not for every possible identification experiment.

## 2. No stepwise error accumulation on the commuting model

In the ideal tally walk let $T_i|n\rangle=|n+e_i\rangle$, $e_5=0$ in the four free coordinates. Replace $Q_i$ by $T_i$ in the paired port walk. At a round trip the outward port $j$ and incoming port $i$ shift a tally by $e_i-e_j$. Because $Q_iQ_j^\dagger Q^n w=Q^{n+e_i-e_j}w$, every round trip intertwines **exactly** with $I_{\rm port}\otimes V$ on all trajectories staying in the box at successive returns. A launch at zero stays there up through $m$ round trips. Superpositions initially supported in $B_b$ stay there for $t\le m-b$. The intermediate site need not be identified with a tally at home.

If $\delta<1$, write $W=V(V^\dagger V)^{-1/2}$. This is an isometry and $`\|V-W\|\le\delta`$. For any normalized ideal amplitude, the physical process launched through $W$ differs in vector norm from the ideal final state encoded by $W$ by at most $2\delta$, using unitarity and intertwining with $V$ at the two ends. From a single known tally launched as $Q^n w$ the discrepancy is at most $\delta$. The bound is independent of time inside the window. Single-word preparations, moment bounds and propagation do not require diagonalizing the doors.

## 3. A coherent decoder using only words and the seed

Supply an initially blank $D$-state label register and an auxiliary two-state flag, selective coherent forward and reverse routing, and reflections about known preparations. These are explicit resources beyond the unmonitored walk. Starting with the unknown input on the traveling pair and its reference, prepare the uniform label sum and apply $Q^{-n}$ controlled by $n$. Give the flag a success amplitude $\gamma$. Projecting the pair and reference onto $w$ and the flag onto success leaves the unnormalized label vector $\gamma V^\dagger x/\sqrt D$ on input $x$. Each such trial or its inverse uses at most $4m$ controlled round trips, with idle fifth-door round trips as necessary.

Here is a deterministic, approximate decoding unitary that needs no spectrum estimate beyond the Gram bound. For $m\ge1$ choose the least integer $k\ge0$ with $\alpha=\pi/(4k+2)\le\arcsin(1/\sqrt D)$ and set $\gamma=\sqrt D\sin\alpha$. After the trial, reflect in the successful output and the image of the blank-input subspace, in that order, $k$ times. The first reflection changes sign on success and the second is positive on the image. The second uses the trial inverse and forward around the blank-space reflection.

Indeed write $Vh_j=s_j W h_j$ in an orthonormal eigenbasis of $V^\dagger V$. The trial maps the orthogonal inputs $Wh_j$ to vectors with orthogonal success parts $`\sin\alpha\,s_j h_j`$ and mutually orthogonal failure parts. Thus the two reflections act separately in the corresponding real planes. The final success amplitude in each is $\sin((2k+1)\arcsin(s_j\sin\alpha))$ with the complementary cosine on the failure vector. For $\delta\le1/2$ we have $|s_j-1|\le\delta$ and the derivative of this **angle** in $s_j$ is at most $(\pi/2)/\sqrt{1-1.5/D}<2$. At $s_j=1$ the angle is $\pi/2$. Hence the unitary on image $W$ differs from clean decoding by at most $2\delta$ in operator norm, including any spectator entanglement. See [Brassard et al.](https://arxiv.org/abs/quant-ph/0005055) for amplitude amplification.

From a single tally the total decoded distribution differs from the ideal by at most $3\delta$ in total variation, counting the failure flag as a separate result. This follows by combining the state norm bounds with measurement contractivity. The readout costs at most $4m(2k+1)$ controlled round trips. The ideal propagation time excludes this overhead. In particular this observer has **not** been shown to be a spatially local detector on the effective tally lattice.

If each actual fundamental door in the chosen frame differs from its commuting counterpart by at most $\xi$ in operator norm, the paired error per crossing is at most $2\xi$. With exact auxiliary gates and inverses, a zero launch, $t$ round trips and decoding change the final state by at most $4\xi[t+4m(2k+1)]$ by telescoping controlled unitaries. A sufficient uniform condition here is $\xi=o(q^{-3/4})$. That rate does not follow from the fixed-size limit.

## 4. A product seed for an unknown fixed device

For every fixed commuting configuration in the above growing window, draw independent Haar unit vectors $u,v$ in dimension $q$ and set $w=u\otimes\bar v$ with no protected factor. Then with probability tending to one,

```math
\delta=O\!\left((\log q)^{3/2}/\sqrt q\right).
```

This order of quantifiers matters. It does not contradict the worst-case eigenbasis bound. The decoder still requires the label register, flag and a reflection about the chosen seed.

**Proof.** In the common basis let $\nu_u(n)=\sum_j |u_j|^2e^{in\cdot x_j}$ and likewise for $v$. The weights are independent mean-one exponential variables $Z_j$ divided by their sum, by normalizing independent circular complex Gaussians. For any fixed complex array $a$ with maximum modulus $L$ and mean square at most $F$, outside probability $4e^{-h}$,

$$
\left|q^{-1}\sum_j (Z_j-1)a_j\right|
\le 2\sqrt{2Fh/q}+2Lh/q .
$$

For real coefficients the logarithm of the moment generating function of the sum is at most $qFt^2/[2(1-tL)]$ for $`0<t<1/L`$ by expanding $-s-\log(1-s)$ at $s=ta_j$. Exponential Markov with $t=\sqrt{2h}/(\sqrt{qF}+L\sqrt{2h})$ gives the one-sided threshold $\sqrt{2qFh}+Lh$. Treat both signs and both components, taking zero arrays separately.

Use $h=40\log q$. Both normalization averages exceed $1/2$ except with vanishing probability by the same estimate. Let $`N=B_{2m}\setminus\{0\}`$. A union bound on $v$ gives $b=\max_{n\in N}|\nu_v(n)|=O(\sqrt{\log q/q})$ since the unweighted averages are exponentially small. Conditional on $v$ form the real polynomial

$$
P(y)=\sum_{n\in N}\nu_u(n)\overline{\nu_v(n)} e^{-in\cdot y}.
$$

It is a $\nu_u$-weighted average of the array $a_j(y)=\sum_{n\in N}\overline{\nu_v(n)}e^{in\cdot(x_j-y)}$. The unweighted mean has modulus at most $b\sqrt{J\eta_m}$, the maximum modulus is at most $Jb$, and the mean square is at most $(1+\sqrt{(8m+1)^4\eta_{2m}})Jb^2$ by the fundamental word Gram bound on $B_{2m}$. Thus $L=O(\sqrt{q\log q})$, $F=O(\log q)$. Apply the estimate to $u$ on a uniform grid of $\lceil32\pi m J\rceil$ points per coordinate. The union has $O(q^5)$ points. This gives the asserted order for the grid maximum with probability tending to one.

Each Fourier coefficient of $P$ is bounded by its supremum, so each partial derivative is at most $`2mJ\|P\|_\infty`$. Comparison to a nearest grid point in each coordinate therefore bounds its supremum by twice the grid maximum. Finally $V^\dagger V-I$ is the finite compression of multiplication by $P$ to the characters $e^{in\cdot y}$ for $n\in B_m$, using normalized Haar measure. Its norm is at most $`\|P\|_\infty`$. This completes the proof.
