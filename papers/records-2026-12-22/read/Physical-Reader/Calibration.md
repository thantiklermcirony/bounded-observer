[All studies](../../ORDER.md) · [Original source](../../collection/Physical-Reader/Calibration.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Exact calibration in a small interval still has a global cost

[Guide](README.md) · [Energy cap](Budget.md) · [Numerical example](../../collection/Physical-Reader/bias.py) · [Log](../../collection/Physical-Reader/bias.txt) · [Background](Context.md)

**Question.** A fixed finite device cannot return a field reading proportional to an arbitrarily large constant offset if that offset cannot power it. Could it be exactly right *on average* for small offsets and simply saturate outside them?

**Answer under the hypotheses below.** Even that is impossible for a fixed quantum reader on a line of coherent inputs. The mean response has an analytic continuation. An exact straight segment determines it everywhere. The obstruction concerns a continuum of input amplitudes. Finite calibration points and high precision over a practical range remain possible.

## 1. Statement and physical assumptions

Let $f$ be a fixed one-particle packet with $`0<\kappa=\|f\|^2<\infty`$. Feed the coherent state $|xf\rangle$ to one fixed apparatus for each real $x$. Purify its independent initial state and include any unused outputs. The resulting vector is $v(x)=V|xf\rangle$ for a **single isometry** $V$. Feedback and noisy channels with a fixed implementation are allowed. Let $M$ be a fixed self-adjoint output with

```math
 v(x)\in D(M),\qquad \sup_{x\in\mathbb R}\|Mv(x)\|\le b<\infty,\qquad
 |m(x)|=|\langle v(x),Mv(x)\rangle|\le L.
```

One can always take $L=b$. Then $m$ cannot equal any affine function with nonzero slope on a nonempty real open interval. In fact any set with a finite accumulation point suffices.

For the physical application take the [smooth plateau](Budget.md) as the position displacement and zero initial velocity, normalized to unit target mean per $x$. This is a finite-norm coherent direction in three spatial dimensions. A remote cutoff can be chosen once for all $x$. Assume the device always ends with decoupled free fields within the same fixed spacetime support, uses the same available incoming resources, and obeys the endpoint inequality for all amplitudes. The free outgoing probe energy then has a uniform upper bound $E$.

For either linear massive output let $z_h$ be its one-particle vector including gain and free propagation. Put $`k_h=\|\omega^{-1/2}z_h\|^2=B^2K/2`$ with [the Yukawa norm](Budget.md), $`s_h^2=\|z_h\|^2`$. The free-energy inequality $`\|a(z_h)v\|^2\le k_h E`$ follows by weighted Cauchy–Schwarz on the annihilation amplitudes. The creation commutator adds $s_h^2$ for the creation norm squared. Hence
$$
 L=2\sqrt{k_h E},\qquad b=\sqrt{k_h E}+\sqrt{k_h E+s_h^2}
$$
suffice. This step supplies a **second moment** bound even for an unbounded linear field pointer. A bare first-moment bound alone would not justify the domain argument.

## 2. Analyticity without applying an unbounded pointer to complex inputs

Using normalized number states in the $f$ direction, extend the *vector* to

```math
 v(z)=e^{-\kappa z^2/2}\sum_{n\ge0}\frac{(\sqrt\kappa z)^n}{\sqrt{n!}}V|n\rangle,\qquad
 \|v(z)\|=e^{\kappa(\mathrm{Im}\,z)^2}.
```

For real $s,t$ set $F(s,t)=\langle v(s),Mv(t)\rangle$. At fixed real $t$ extend the first coordinate by putting $v(\bar s)$ in the bra. At fixed real $s$ move $M$ to the bra, then extend the ket to complex $t$. Each slice is entire, with bound $b e^{\kappa y^2}$ at imaginary part $y$. This avoids assuming $Mv(z)$ even exists for complex $z$.

To see joint continuation directly, substitute $s=s_0+\cos u$, $t=t_0+\cos w$ with real centres and take a double Fourier series. Separate continuity and the uniform real bound permit the integrations. Shifting the contour in just the larger-index variable by distance $h>0$ gives the coefficient estimate
$$
 |c_{jk}|\le b\exp(\kappa\sinh^2 h-h\max(|j|,|k|)).
$$
Evenness in each angle turns the series into a series of products of Chebyshev polynomials. Each polynomial grows at most exponentially in its degree on a fixed compact set. Since $h$ is arbitrary, the series converges normally on every complex compact set. On the real square it recovers the kernel by Fourier uniqueness and separate continuity. The continuations agree by applying one-variable uniqueness twice. Bounds on fixed complex neighbourhoods are uniform in the real centres. In particular $F$ is bounded when both imaginary parts are bounded. For continuation alone, locally bounded real second moments would suffice.

The diagonal $m(z)=F(z,z)$ is entire. Equality with a line on an interval extends to the whole real axis by the identity theorem, contradicting boundedness. This proof does not linearize the device dynamics.

## 3. A quantitative bound on the remaining bias

With global $b$, apply the three-lines theorem on $`0\le\mathrm{Re}\,w\le1`$ to $F(x+2iyw,x+2iy(1-w))$. It is bounded on the strip by the uniform tube estimate. On each boundary one argument is real. Evaluating at $w=1/2$ gives $|m(x+iy)|\le b e^{4\kappa y^2}$. The Cauchy estimate on the circle of radius $\sqrt{N/(8\kappa)}$ then gives
$$
 \frac{|m^{(N)}(x)|}{N!}\le b(8e\kappa/N)^{N/2}.
$$
Let $\epsilon=\max_{|x|\le a}|m(x)-x|$, $a>0$. Take any $X>\max(L,a)$, integer $N\ge2$, and nodes $t_j=a\cos(j\pi/(N-1))$ for $j=0,\ldots,N-1$. At $X$ the Lagrange weights have alternating signs. Their absolute sum equals $T_{N-1}(X/a)$ since that polynomial interpolates the alternating values. Interpolating $m(x)-x$ and bounding the ordinary real remainder yields

```math
 \boxed{\epsilon\ge
 \frac{\left[X-L-b(8e\kappa/N)^{N/2}\prod_j(X-t_j)\right]_+}{T_{N-1}(X/a)}.}
```

The numerator is positive for sufficiently large $N$ because the product is at most $(X+a)^N$. A positive bound can still be extremely small.

Take one oscillator with $\kappa=1/2$, $L=b=\sqrt\pi/2$ and $a=0.75$. Choosing $X=0.94$, $N=11$ forces at least $4.86\times10^{-5}$ maximum bias. The bounded pointer $(\sqrt\pi/2)\mathrm{sign}(Q)$ on a coherent state with position mean $x$ and variance $1/2$ has response $(\sqrt\pi/2)\mathrm{erf}(x)$. It has exactly unit slope at zero yet maximum bias 0.11975 on that interval. [The calculation](../../collection/Physical-Reader/bias.txt) uses three intervals. These are oscillator examples. No experimentally significant minimum bias for the cosmic clock has been inferred.

## 4. Which assumption can fail?

The [prescribed collector](Receiver.md) works at arbitrary amplitude because the prescribed controls are free to do input-dependent work. A [material switch](Switch.md) can fail to finish as specified. A device that postselects successes reports a conditional ratio, outside the fixed unconditional mean. A different input family or input-dependent initial reservoir also changes the theorem. The argument covers a quantized coherent signal and a common measurement map. A classical saturating function can agree with a straight line on an interval. The result restricts which ideal measurements can be implemented under the stated energy and timing hypotheses. It does not select a unique quantum dynamics.
