[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R120/Record/Sweep.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# One scan tied to volume can reveal what every fixed detector misses

[Readout model](README.md) · [Inverting a two-variable response](Inverse.md) · [Numerics](../../../../papers/records-2026-12-25/Inside-R120/Record/sweep.py) · [Results](../../../../papers/records-2026-12-25/Inside-R120/Record/sweep.txt)

**A fixed detector can miss orthogonal mixed states even with exact probabilities throughout expansion. So can every finite collection of straight tracks, even accelerated polynomial tracks in log-volume. A single scan affine in physical volume suffices in the ideal compact-band model.**

The word *scan* matters. On each independent repetition prepare the same unknown incident state, apply a prescribed relative translation, and ask for its double-flag probability once at the designated volume. This is a family of experiments. Repeatedly measuring one evolving system would change it. The well can be left fixed. The known phase ramp $f(p)\mapsto e^{ipR}f(p)$ translates the input and reproduces the setting $R$ of the [inverse paper](Inverse.md) by a change of integration variable. Implementing that ramp and reading at the indicated volume are operational assumptions.

Use calibrated $b,\lambda$ and a compact band $`0<p_-<p_+<\infty`$ of positive momenta. Let $P(x,R)$ denote the response in the exact, uncut well. Keep the preparation phase reproducible across trials. The two claims below concern exact functions, including arbitrarily close settings.

## 1. A volume scan determines the complete state

For $a>0$, $c\ne0$ take

```math
 R(x)=R_0+c\,e^{a x}.
```

In the homogeneous universe, choosing $a=\sqrt{3\kappa/2}$ gives $`R_0+cV/V_*`$. Equality of two responses on this curve over any open interval, or even a sequence of distinct settings with a finite accumulation point, forces the incident density operators to be equal.

### Why it works

Let $F$ be the difference of the responses. For fixed real $R$ every derivative $f_j(x)=\partial_R^j F(x,R)$ is entire in $x$, with
$$
 |f_j(x+iy)|\le C_j e^{\Omega |y|},\quad
 \Omega=\omega(p_+)-\omega(p_-) .
$$
To see this, compress the bounded multiplication effect $h(r-R)^2$ to the incident band through the Fourier transform and the bounded filter. Real $R$ derivatives of every fixed order are uniformly bounded, and this dependence is analytic in a complex strip since $\tanh$ has no poles there. Conjugate the compressed effect by $e^{i\omega x}$ and $e^{-i\omega x}$. In the analytic continuation take the same complex $x$ on both sides. The norm bound follows using the extreme frequencies. Pair with the trace-class difference. Thus the restriction to the real analytic curve is real analytic, so equality extends to the entire real curve.

**One-sided decay lemma.** An entire function with the displayed bound that is $O(e^{a x})$ as real $x\to-\infty$ must vanish. Here is a proof. Multiply by $(\sin x/x)^2$ with its removable value at zero. This gives a real-line integrable function $g$ of exponential type at most $\Omega+2$. For real $\xi>\Omega+2$, shift the Fourier contour for $\int g(x)e^{-i\xi x}dx$ downward to imaginary part $-Y$. The side terms vanish for each fixed $Y$ as the real endpoints grow. The shifted integral is bounded by a constant times $e^{-(\xi-\Omega-2)Y}\pi/Y$ from the quadratic denominator. Hence the transform vanishes on that real half-line. The one-sided decay also makes this transform analytic for $`-a<\mathrm{Im}\,\xi<0`$, continuous at the real edge. Across any open zero segment the Schwarz reflection principle extends it by conjugate reflection. The identity theorem kills it on the strip, hence on the real axis by continuity. Fourier uniqueness now gives the lemma.

Apply the lemma at $R_0$. Since $F(x,R(x))=0$, the bounded first derivative gives $F(x,R_0)=O(e^{a x})$ at the negative end. So this entire slice vanishes. Suppose all derivatives below order $j$ there vanish identically. Taylor expansion to order $j$ with the uniform order-$`(j+1)`$ remainder gives
$$
 0=\frac{(c e^{ax})^j}{j!}\partial_R^j F(x,R_0)+O(e^{(j+1)ax}).
$$
Division and the lemma give the next zero slice. Analyticity in $R$ now kills $F$ everywhere. The [two-variable inversion](Inverse.md) recovers equality of the states. More generally the proof works if a nonconstant real analytic setting curve approaches a finite limit exponentially fast at one infinite end, with nonzero difference from the limit there. Volume is a physically available example. It has no unique mathematical privilege.

## 2. An exact obstruction for algebraic tracks

Let $Q(x,R)$ be **any** nonzero real polynomial. On the set $Q=0$ there are two density operators of orthogonal support whose entire record probabilities agree. Products include any finite collection of tracks $R=P_j(x)$ with polynomial $P_j$. Each might be observed for all $x$.

Here is the construction. Work away from $p=q$ in the interior of the incident band. Use
$$
 s=p-q,\qquad \xi=\omega(p)-\omega(q),\qquad J=|v(p)-v(q)|>0 .
$$
This is a smooth invertible chart on each ordered half by the [dispersion argument](Inverse.md). Choose a nonzero smooth compactly supported function in a small open patch of the positive-$`s`$ image. Add its conjugate reflected through the origin. Its inverse Fourier integral in the convention $e^{isR-i\xi x}$ is a real function $G(x,R)$. Set the desired difference to $QG$. Its Fourier coefficient $A(s,\xi)$ in the same convention with no prefactor is again smooth and supported on the two patches. Multiplication by $Q$ differentiates the frequency function by $Q(-i\partial_\xi,i\partial_s)$ and preserves conjugate symmetry. The product is not identically zero.

Use the nonvanishing $K(s)$ and $m$ from the inverse calculation. Define the kernel

```math
 D(p,q)=\frac{-2\pi i s\,J\,A(s,\xi)}
                 {K(s)m(p)\overline{m(q)}}
```

on the patches and zero elsewhere. This is Hermitian. It is trace class since a smooth kernel compactly supported inside a finite square has absolutely summable double Fourier coefficients after periodic extension, by repeated integration by parts. The diagonal vanishes, so the trace is zero. Substitution into the Fourier identity for $-\partial_R P$ gives exactly $-\partial_R(QG)$. The integration constant is zero because both responses vanish as $R\to+\infty$ at fixed $x$. The finite-rank case follows by dominated convergence, and the trace-class case follows by trace-norm approximation.

Split $D=D_+-D_-$ into its positive and negative parts. They have equal nonzero trace and orthogonal ranges up to closure. Normalizing them gives two states with identical probabilities on the proposed tracks and different probabilities elsewhere. This uses only mixed-state freedom. It does not prove the same assertion for pure states on an entire track.

There is an experimental distinction between this exact failure of uniqueness and poor precision. The [calculation](../../../../papers/records-2026-12-25/Inside-R120/Record/sweep.py) constructs a discretized pair for $Q=R-0.33x$ using a differentiable bump with ten vanishing powers at the edge. In three discretizations all 41 tested on-line differences were below $2\times10^{-11}$. The difference near $(x,R)=(0,3)$ was 0.00975127. The continuum proof uses smooth bumps, independently of these finite examples.

## 3. What a bounded observer can finish

An exact continuum of probabilities is a strong assumption. For the unrestricted band, [every finite list of settings](Inverse.md) leaves even orthogonal pure alternatives. Analytic continuation makes the one-curve inversion especially vulnerable to noise.

**If preparations are known to lie in a fixed $d$-dimensional subspace, exactly $d^2-1$ suitably chosen binary settings suffice for arbitrary mixed states.** They can all be chosen on the exponential curve within any prescribed open interval of $x$. In fact almost every such ordered list works in exact arithmetic.

The trace-one Hermitian matrices have $d^2-1$ real directions. Fewer linear probabilities annihilate a nonzero traceless Hermitian direction, which can be added in small multiples of either sign to the maximally mixed state. Conversely if the curve effects failed to span the dual of these directions, that same construction would contradict section 1 on the interval. Choose a basis of effects. Its evaluation determinant as a function of the selected settings is real analytic and nonzero at that basis. Its zero set has measure zero. This follows by induction and Fubini, freezing the last coordinate at one witnessed nonzero point to bound the exceptional slices, then using isolated zeros on each nonexceptional slice. Conditioning can still be poor.

**Two-mode example.** Set $\lambda=1,b=2$. Use two disjoint, normalized cosine envelopes with centers 0.45, 1.25 and half-widths 0.35, 0.4. Each equals $\cos(\pi(p-p_0)/(2d))/\sqrt d$ inside its half-width $d$, and zero outside. Take $R(x)=(e^{0.1x}-1)/2$ and $x=-5,0,12$. For a Bloch vector $\mathbf z$ of this two-mode state the three measured probabilities are approximately

```math
 \begin{pmatrix}0.238592\\0.315986\\0.447505\end{pmatrix}
 +\begin{pmatrix}
 -0.053393&-0.028356&0.135742\\
 0.005697&-0.065963&0.122473\\
 0.029987&0.030606&0.091309
 \end{pmatrix}\mathbf z.
```

The [three-grid calculation](../../../../papers/records-2026-12-25/Inside-R120/Record/sweep.txt) gives smallest singular value approximately 0.04988. For this numerical matrix, absolute errors of at most 0.001 per probability give Euclidean vector error below 0.036 by $\sqrt3(0.001)/0.049$. This propagates probability error through a calibrated inverse. It omits uncertainty about the two-mode prior, hardware, interpolation and calibration. The numerical values lack a rigorous quadrature enclosure. Each setting generally requires many trials.

The shape of an observation schedule can therefore matter even before counting samples. The exact one-curve result and the finite-dimensional result have different assumptions. Neither licenses reconstructing an unrestricted world from a finite history.
