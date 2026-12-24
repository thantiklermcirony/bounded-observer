[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Storage.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The same clock can make a record last or make it unreadable

[First witness](Pointer.md) · [Sharp equal-bin result](Threshold.md) · [Abstract memory theorem](Memory.md) · [Test](../../../../papers/records-2026-12-25/Inside-R123/Crossing/storage.py) · [Output](../../../../papers/records-2026-12-25/Inside-R123/Crossing/storage.txt) · [Formal estimates](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean)

The first witness starts in a balanced superposition. An energy difference writes the sign into its **relative phase**. If the same energy axis continues to act, a late reader can lose precisely that phase. A change of axis can instead preserve it. The clock carrying away the phase information is already present in the gravity calculation. We can solve for this storage process without attaching an independent bath or prescribing a noise channel.

## 1. One additional term in the material density

Use the single-witness [writing model](Pointer.md) unchanged through cosmic scale $a=2$. Keep $P_0=2^{40}$, $\delta=2^{20}$, $r=1+P/P_0$, $\kappa=3/P_0$. The two source preparations $j=\pm1$ have equal priors. At fixed kinetic momentum $P$ the witness has Bloch vector
$$
 (\cos D(P),-j\sin D(P),0)
$$
at the end of writing. Write $y(P)=\sin D(P)$, $w(P)=|f(P)|^2$, $`Y_*=\int w(P)y(P)dP`$. The earlier bound gives $`Y_*>1-7.2\times10^{-13}`$. The clock distribution is common and the relative phase depends weakly on its momentum. Replacing the clock by one independent random draw at every later step would change the physics.

For $a\ge2$ continue the same material law $\rho=P_0\nu^{4/3}M$ with

```math
 M(a)=I+b h(a) S,\quad b=1/256,\quad S=\mathbf n\cdot\boldsymbol\sigma ,
 \qquad \|\mathbf n\|=1 .
```

Here $S$ acts only on the witness. For $2\le a\le4$ set $t=(a-2)/2$ and $h=10t^3-15t^4+6t^5$. Take $h=1$ thereafter. This prescribes a density-dependent splitting. Its axis is an engineering input. The old splitting and its first two derivatives vanish when this one begins. The two parts can use incompatible spin axes without simultaneous noncommuting controls.

Each new eigenvalue $M_\pm=1\pm b h$ satisfies the same pressure restrictions as the original matter. On the ramp, $0\le h\le1$, $a|h'|\le4$, $a^2|h''|\le24$ by differentiation. For example $|60t(1-t)(1-2t)|\le10/\sqrt3$ on the unit interval. Consequently $J=4M-aM'$ differs from 4 by at most $8b$ and $B=J-aJ'=4M-4aM'+a^2 M''$ by at most $44b$. Thus $`0<B<3J`$ and $`0<M-aM'<3M`$. The plateau is radiation-like. This includes the extra splitting in the same stress and the same gravitational root.

At fixed $P$ the Bloch vector rotates about $\mathbf n$ through
$$
 \omega(P,A)=2P_0\int_2^A
 \left(\sqrt{r+bh(a)}-\sqrt{r-bh(a)}\right) da .
$$
After tracing the clock and the common material dressing, the sign-dependent difference of the two spin density matrices, in the order minus then plus, is $\mathbf v(A)\cdot\boldsymbol\sigma$ with

```math
 \mathbf v(A)=\int w(P)y(P)\,\mathcal R_{\mathbf n}(\omega(P,A))\,\mathbf e_y\,dP .
```

The optimum spin-only decision at a known scale has success $`(1+\|\mathbf v(A)\|)/2`$. These are one-query comparisons on independently prepared alternatives.

## 2. Exact optimum if nobody tells the reader when it arrived

For $A>4$ the derivative in momentum satisfies
$$
 m=\frac{b(A-4)}6\le -\partial_P\omega(P,A)\le b(A-2).
$$
Indeed the difference of inverse roots at $r-z,r+z$ is $2z$ divided by the product of the two roots and their sum. With both arguments in $[1,3]$ this lies between $z/6$ and $z$. Use $z=bh(a)$ and the whole plateau. The magnitude decreases with momentum, so the reciprocal derivative has variation at most $1/m$.

The component along $\mathbf n$ stays exactly $`n_yY_*\mathbf n`$. Its orthogonal part has norm

```math
 \sqrt{1-n_y^2}\left|\int w(P)y(P)e^{i\omega(P,A)}dP\right|
 \le\sqrt{1-n_y^2}\,\frac{5}{\delta m}.
```

To see this, $w$ vanishes at the band edges, has supremum $1/\delta$ and total variation $2/\delta$. By the strictly decreasing phase difference in [Transit](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean) and the small angular band about $\pi/2$, $y$ has variation at most 2. Thus $wy$ has variation at most $4/\delta$. Integrate by parts once using $d(e^{i\omega})=i\omega'e^{i\omega}dP$. The derivative of the reciprocal costs one more $1/(\delta m)$. No rapid-oscillation cutoff enters this bound.

A single fixed reader that works at every unknown scale $A\ge2$ has exact optimal guaranteed success

```math
 \boxed{\displaystyle p_{\rm late}(\mathbf n)=\tfrac12(1+|n_y|Y_*).}
```

The limit above bounds any reader, even one told the final time. Measuring $S$ with the appropriate labeling achieves the bound at **every** time. Its projections commute with the entire later generator, including the clock. A projective reading repeated after any delay returns the same answer. For $n_y\ne0$ the limiting binary difference is invertible and its optimal projection is unique. Thus any optimal common spin-only effect must equal that projection.

The only maximizing storage axes are the two orientations of $Y$. Keeping the original $Z$ axis gives chance in the worst case. The sign is in a relative phase during writing, so the best storage splitting does not commute with the original writing operator. No universal preferred direction is assumed. In this particular phase convention the signal selects the required alignment if the goal is to preserve the sign optimally. The matter dynamics has not been shown to choose that goal.

More generally, for a product input with this clock spectrum, the limiting reduced spin channel removes off-diagonal entries in the $S$ basis by the same integral estimate with $y=1$. The actual written state is initially correlated with the clock. Its result above was proved directly. The finite-time reduced maps do not have to form a Markov semigroup.

## 3. What must a more capable observer resolve?

Take $S=Z$. Let a reader know the final scale and also use a binary observable diagonal in the dressed kinetic momentum. It can measure momentum first and choose a different spin axis on each part of the band. Let $g(P)$ be the complex response of the observable on the rotating plane, with sign conventions chosen so the contrast is the real part of $\int w y g e^{i\omega}dP$. A binary answer observable has operator norm at most one, hence $|g|\le1$. Write $V$ for its total variation over the ordered band. Then

```math
 |2p-1|\le\min\left(Y_*,\frac{5+V}{\delta m}\right).
```

The preceding integration by parts holds with the extra variation, including jumps by Stieltjes integration. The cost is unchanged by monotone recalibration of the momentum axis. A two-outcome answer by itself imposes no limit on this cost. A rapidly winding binary response can have arbitrarily large variation.

For $K$ contiguous bins and a constant response per bin, $V\le2(K-1)$. A target success $p>1/2$ requires
$$
 K\ge\frac{(2p-1)\delta b(A-4)/6-3}{2}.
$$
For example, at $A=25$ a spin alone gives success less than 50.018%, and a 90% target requires at least 5,733 bins. The constants are conservative. The [sharper calculation](Threshold.md) uses equal widths and puts the exact first successful count at 28,167. This conclusion is restricted to a single interval per bin. A device that joins many disjoint intervals into one outcome can conceal substantial variation in a short answer.

Conversely divide the band into equal bins and undo the rotation evaluated at each midpoint. The maximum angular error is $\delta b(A-2)/K$. Choosing
$$
 K\ge\delta b(A-2)/\varepsilon,\qquad 0<\varepsilon<\pi/2
$$
gives success at least $`(1+Y_*\cos\varepsilon)/2`$. Thus for any fixed target strictly between chance and $`(1+Y_*)/2`$, the necessary and sufficient growth order in this bin model is **linear in the final scale**. It costs only logarithmically many binary digits to label the bins. The response design and phase calibration still grow more demanding. A coherent joint recovery or access to the source itself lies outside the bound.

## 4. Scope

The continuous positive clock spectrum matters. With finitely many kinetic lines and a plateau, the late rotations are quasiperiodic and recur arbitrarily close to their plateau-start values by simultaneous phase approximation. A finite-dimensional substitute does not justify an irreversible limit. The result concerns restricted access to an evolving pure system. The initial phase reference, the density law, the physical split into subsystems, the continuous lifted clock, the reader and the Born rule are supplied. The full unitary has erased no information.

[Reproduction](../../../../papers/records-2026-12-25/Inside-R123/Crossing/storage.txt) · [Formal estimates](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Storage-log.txt) · [Return to the map](../README.md)
