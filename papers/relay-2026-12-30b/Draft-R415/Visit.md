# How much of the time can a finite machine be ready?

**Daniel John Murray · Bounded Observer R415 · 30 December 2026 · Mathematical draft for review**

[Guide](README.md) · [The programmed clock](Apparatus.md) · [Two-way inference](Record.md) · [Code](visit.py) · [Output](visit.txt)

With three places to hold the answer, a four-instruction clock can come as close as desired to being ready three quarters of the time. At a fixed energy range the closer it comes, the longer the first reliable reading takes. The price grows **inversely with the remaining deficit**, with matching upper and lower orders. A perfectly timed visit and a uniform visit over a very long interval are different experiments.

## 1. A sharp bound for one launch

Fix a unit launch vector $x$ in a finite complex Hilbert space, a time-independent Hermitian $H$ and a ready projection $R$ of rank $r\ge1$ with $Rx=0$. Set $\hbar=1$. Let $`P(t)=\|R e^{-itH}x\|^2`$, and use the Cesàro mean $\bar P$ over $[0,T]$ as $T\to\infty$. There is a single inspection per launch.

For each distinct occupied energy $E_i$ let $\sqrt{p_i}v_i$ be the projection of $x$ into that energy, with $v_i$ unit. These vectors are orthonormal. Write

```math
 b_i=1-\|Rv_i\|^2,\qquad L=1-\bar P,\qquad d=r+1,\qquad \delta=r/d-\bar P.
```

The launch belongs to the busy space $I-R$, so $`0<p_i\le b_i\le1`$. Bessel gives $\sum(1-b_i)\le r$. Averaging removes distinct-energy cross terms, giving $L=\sum p_i b_i$. The following nonnegative remainder retains what is lost in the rank bound.
$$
 d^2\delta=d^2 L-d\ \ge\
 \sum_i\frac{p_i(db_i-1)^2+(b_i-p_i)(1-b_i)}{b_i}. \tag{1}
$$
Expand each summand to $d^2p_i b_i-2dp_i+1-b_i+p_i$ and sum. Thus $\bar P\le r/(r+1)$. Equality forces $p_i=b_i=1/d$ on exactly $d$ energies. Their span contains the whole ready space by the trace equality and is the direct sum of that space with the launch line. A uniform spectral launch and a ready space equal to its orthogonal complement in that span attain equality.

[Visit.lean](Visit.lean) checks the scalar identity, inequality and finite sum under the stated numerical bounds, with [transcript](Visit-log.txt). The spectral reduction, rigidity, speed limit and sharp path construction are written arguments.

For the [machine](Apparatus.md) with fixed launch and label, the span of $|j,V_jx\rangle$ is invariant. Readiness preserves that span, with rank exactly the number of ready positions. This is why the many work degrees of freedom are not charged as extra ready positions here. For other devices use the actual projection or justify its reduction. In a stationary normalized trace on that span, [Record](Record.md) also recovers the rank bound by conditioning on the rank-one launch.

## 2. A delay that must cost time

Suppose $RHx=0$ as well, so even the first infinitesimal hop has not reached the output. This holds with at least two instructions before readiness. Let $m$ denote the dimension of the busy space in the chosen finite model. Write $\mu=\langle x,Hx\rangle$, $`\sigma=\|(H-\mu)x\|`$, $W=\max E_i-\min E_i$. If $\sigma=0$, readiness stays zero. Otherwise put
$$
 t_i=(E_i-\mu)^2/\sigma^2,\qquad X=\max_i t_i\ge1.
$$
The two orthonormal busy vectors $x$ and $(H-\mu)x/\sigma$ give $b_i\ge p_i(1+t_i)$ and $\sum p_i t_i=1$. Substitute in (1). For $t\ge0$ the minimum of $((db-1)^2+t(1-b))/b$ over $`0<b\le1`$ is

```math
 F(t)=\begin{cases}
 2d(\sqrt{1+t}-1)-t & t\le d^2-1,\\
 (d-1)^2 & t\ge d^2-1 .
 \end{cases}
```

Indeed the minimizing $b$ is $\min(1,\sqrt{1+t}/d)$. The function is increasing in the weak sense and concave, with $F(0)=0$. The chord on $[0,X]$ therefore gives
$$
 d^2\delta\ge\sum_i p_i F(t_i)\ge F(X)/X\ge F(1)\sigma^2/W^2>0 . \tag{2}
$$
This already excludes exact equality. To bound **when a reading is possible**, subtract the phase $e^{-i\mu t}x$ before applying $R$. Use $|e^{-ia}-1|\le |a|$ and Cauchy–Schwarz to obtain

```math
 \sqrt{P(t)}\le |t|\sigma\sum_i\sqrt{p_i t_i(1-b_i)}
 \le |t|\sigma\sqrt{\sum_i b_i}\sqrt{\sum_i p_i t_i(1-b_i)/b_i}
 \le |t|\sigma\sqrt m\,d\sqrt\delta .
```

The last two sums are bounded by the busy rank and (1). Combining with (2), for any $\eta>0$,

```math
 \boxed{\quad P(t)\ge\eta\quad\Longrightarrow\quad
 W |t|\ge \frac{\sqrt{\eta F(1)}}{d^2\sqrt m\,\delta}.\quad} \tag{3}
```

This constant need not be optimal. We can remove the dependence on the busy dimension. Write $\kappa=\sigma|t|$. Subtract the launch phase again, now discarding the final projection by contraction. Orthogonality and $|e^{-ia}-1|\le\min(2,|a|)$ give
$
 P(t)\le\sum_i p_i\min(4,\kappa^2t_i)
 \le \max(4,\kappa^2)\,d^2\delta/F(1).
$
Here $F(u)\ge F(1)\min(1,u)$, and (2) bounds its average. Also $P(t)\le\min(1,\kappa^2)$ by normalization and $\sum p_i t_i=1$. Multiplying the two bounds, $\min(1,\kappa^2)\max(4,\kappa^2)\le4\kappa^2$. Taking square roots and using (2) once more yields
$
 \boxed{\quad P(t)\le\frac{2d^2\delta W |t|}{F(1)}.\quad} \tag{4}
$
Even arbitrarily many extra busy states cannot keep the waiting time bounded as the mean approaches its maximum at fixed bandwidth and ready rank. A direct launch-to-record coupling, open-system resetting or timed intervention changes the problem.

## 3. A path achieving the time order

For fixed $m\ge2,r\ge1$, take $m+r$ spectral coordinates. Give energies $0,1,\ldots,r$ equal launch weights $(1-\epsilon)/d$. Give $h/\epsilon$, $h=1,\ldots,m-1$, weights $\epsilon/(m-1)$ for small positive $\epsilon$. Start the path basis with the vector $\sqrt p$ of positive square roots. Orthogonalize the successive powers of the energy variable times that vector, with positive leading coefficients. Distinct energies and positive weights make this basis complete by interpolation. Multiplication by energy has zero matrix entries more than one place off the diagonal by degree and symmetry, with positive nearest-neighbor entries by the leading coefficients. This is the elementary Jacobi matrix construction. Use the first $m$ positions as busy and the final $r$ as ready.

The busy projection tends to the projection onto the uniform low-energy direction and all the high-energy axes. To see the rate, let $l_h$ be the Lagrange polynomial of degree at most $m-1$ equal to one at $h$ and zero at the other integers among $0,\ldots,m-1$. The vectors

```math
 l_h(\epsilon E)\sqrt p\,/\,\sqrt{\epsilon/(m-1)}
```

lie in the busy space. Each has exactly one high coordinate equal to one and low coordinates $O(\sqrt\epsilon)$ because $l_h(0)=0$. Along with the launch vector they approach an orthonormal basis of the limiting busy space. More precisely, subtract the high components of the launch using these vectors. The resulting purely low vector is uniform up to normalization and $O(\epsilon)$. Project this low direction out of the other vectors. Their low parts remain $O(\sqrt\epsilon)$ and their Gram matrix is $I+O(\epsilon)$. Thus each **low diagonal** of the busy projection is $1/d+O(\epsilon)$, and the high launch mass is only $\epsilon$. It follows that $\delta=O(\epsilon)$.

At time $2\pi/d$ the limiting low vector has turned orthogonal to the uniform direction by the sum of roots of unity. The high part has norm $\sqrt\epsilon$ at all times. Consequently $P(2\pi/d)\to1$ while $W=(m-1)/\epsilon$. Equations (2)–(3) imply $\delta$ is also bounded below by a positive multiple of $\epsilon$ for small enough $\epsilon$. Rescale the bandwidth to one and the first time reaching any fixed $0<\eta<1$ is of order $1/\delta$ along this family. The same finite tridiagonal clock can carry the four gates of [Apparatus](Apparatus.md) by dressing the links.

The [numerical example](visit.txt) uses four busy positions and three ready ones. At $\epsilon=10^{-6}$ it gives mean readiness 0.74998860. Its low-frequency spacing at unit bandwidth is just one part in three million. All examples are simulated and the limit takes the long-time average separately for every finite machine.
