# When does a random phase give an exponential clock?

**R573 · Companion to [the matched-bit argument](Record.md).** Exposure $t$ is a nonnegative control. The test here asks whether two exposures have the same average multiplier as two separate multipliers applied in succession. The answer depends on how the ensemble was prepared. [Numerical checks](stress.txt).

## 1. One fixed shape

Use a capital $X$ for the log scale of the main note, with density $w(X)/\pi$ where $w=\mathrm{sech}$. Add an independent fair orientation $\sigma=\pm1$. Fix a finite nonzero phase coefficient $A$ and take $k>0$. Put

$$
 Z=\sigma e^X,\qquad Z_k=\mathrm{sgn}(Z)|Z|^k,\qquad
 m_k(t)=\mathbb E\exp(itA Z_k).
$$

The orientation makes the multiplier real. Its value is also the mean of the cosine readout in [Record §4](Record.md), with $t=e^u$. A change of variable gives the standard Cauchy density $1/[\pi(1+z^2)]$ for $Z$. In particular

$$
 \Pr(|Z_k|\le s)=\frac2\pi\arctan(s^{1/k}),\qquad s>0 .
$$

**Claim.** The continuous multiplier law $m_k(t+s)=m_k(t)m_k(s)$ for all $t,s\ge0$ holds exactly at $k=1$. There $m_1(t)=e^{-|A|t}$.

Indeed a real continuous multiplier starting at one is positive. It is a square by halving the argument, and any zero would give zeros tending to zero. Its logarithm is continuous additive, so $m_k(t)=e^{-ct}$ with $c\ge0$. The case $c=0$ would concentrate $AZ_k$ at zero. By symmetry the characteristic function on the full line is $e^{-c|t|}$. The Fourier pair follows by integrating two exponentials,

```math
 \frac1{2\pi}\int_{\mathbb R} e^{-ity-c|t|}\,dt
     =\frac{c}{\pi(c^2+y^2)} .
```

Thus $AZ_k$ must be Cauchy with scale $c>0$. Its probability in $[-s,s]$ is asymptotically linear in $s$ near zero. The displayed small-interval law has power $1/k$, forcing $k=1$. Conversely the same Fourier pair then gives $c=|A|$. The Cauchy mechanism and its uniqueness for time-independent exponential dephasing are discussed by [Kropf, Gneiting and Buchleitner, equations 37–38](https://arxiv.org/pdf/1511.08764#page=8).

Only **if** the meter counts $d$-volume, the scale follows the prescribed Fisher law independently of shape, and the phase is proportional to the pure Regge action with fixed conversion, does $k=2(d-2)/d$ select $d=4$. The power ratio, competing preparations and calibration failures are detailed in [Record §§4–6](Record.md). A flat mesh with $A=0$ supplies the constant multiplier at every exponent. Bounded observation alone specifies no dimension or physical time.

## 2. A sign and an echo

At $k=1$ write $x=t|A|$, $m=e^{-x}$ and $S=1-2B$ for the comparison sign. Keep the comparison and phase signs paired as in the main note. The identity $D=-dF/du$ for $u=\log t$ yields

$$
 \mathbb E Y=m,\qquad \mathbb E[SY]=x e^{-x},
 \qquad \mathbb E[Y\mid S=\pm1]=(1\pm x)e^{-x}.
$$

The last equality uses $\Pr(S=\pm1)=1/2$. The minus fringe crosses zero at $x=1$ and reaches its minimum $-e^{-2}$ at $x=2$. These formulas extend continuously to zero exposure. The derivative is taken after averaging, which avoids differentiating an oscillatory integrand against the Cauchy tail.

An ideal reversal distinguishes two histories with identical single-exposure means. Keep the same signed frequency for exposure $t$ and a second exposure of opposite sign and equal duration. The phases cancel trial by trial, giving echo multiplier one. Redraw the signed frequency independently between the two halves at fixed $A$ and the echo becomes $m^2=e^{-2x}$. Both give $e^{-2x}$ for two forward halves. A single-exposure semigroup therefore does not determine what persists between interventions.

## 3. Mixing shapes leaves a measurable gap

Now allow $A$ to vary independently of $X$, with the same law across exposures. At each $t$ put

$$
 M(t)=\mathbb E m,\qquad D(t)=\mathbb E[-m\log m],\qquad
 V(t)=M(2t)-M(t)^2=\mathrm{Var}(m).
$$

These expectations only average over shape. For finite $A$, $M>0$. At $t>0$ a nonconstant $|A|$ gives $V>0$, excluding a multiplier semigroup for the mixture even at $k=1$. With fresh scale and orientation in the reversed half, holding the shape gives $M(2t)$ and redrawing the shape too gives $M(t)^2$.

There is a second test using the matched bit. Write $M,D,V$ at the same exposure. Then

$$
 \boxed{\qquad V/2\ \le\ -M\log M-D\ \le\ V/M .\qquad}
$$

The lower bound follows from convexity of $z\log z-z^2/2$ on $(0,1]$. For the upper bound write the gap as $\mathbb E[m\log(m/M)]$ and use $\log y\le y-1$. No moment of $|A|$ is needed. These comparisons assume the same preparation and response model in each group.

## 4. An exact counterfeit from random amplitudes

The fixed-shape condition in §1 is essential. Suppose the orientation is fair and independent of both $A$ and $X$, with $|A|$ independent of $X$. For a desired decay $e^{-ct}$ with $c>0$, the signed frequency must be Cauchy of scale $c$. Hence $|A|>0$ almost surely, and $U=\log(|A|/c)$ must satisfy $U+kX\stackrel{\rm law}=X$. With the convention $`\widehat f(s)=\int e^{isv}f(v)\,dv`$, the density $f(v)=\mathrm{sech}(v)/\pi$ has transform $1/\cosh(\pi s/2)$. Indeed $y=e^{2v}$ gives the beta integral $`\pi^{-1}\int_0^\infty y^{(1+is)/2-1}/(1+y)\,dy`$. Independence therefore requires

$$
 \mathbb E e^{isU}=\frac{\cosh(\pi k s/2)}{\cosh(\pi s/2)} .
$$

For $k>1$ the right side exceeds one at nonzero $s$, which is impossible. For $k=1$ it forces $U=0$. For $`0<k<1`$ put $\alpha=\pi k/2$. A density realizing the required ratio is

```math
 g(v)=\frac{f(v+i\alpha)+f(v-i\alpha)}2
     =\frac{\cos\alpha\,\cosh v}{\pi(\sinh^2v+\cos^2\alpha)} .
```

It is strictly positive and integrates to one by $y=\sinh v/\cos\alpha$, which gives the standard Cauchy density in $y$. To verify its transform, shift the integration lines back to the real line. There are no poles in $`|\mathrm{Im}\,v|\le\alpha<\pi/2`$ and the vertical sides vanish by exponential decay at fixed $s$. The two transforms are $e^{\pm s\alpha}\widehat f(s)$, giving precisely the required ratio. This is an instance of [Jurek and Yor's selfdecomposability of hyperbolic laws](https://arxiv.org/abs/1009.3542).

Thus even $k=2/3$ admits the exact exponential in the random-amplitude model. The matched mean is still $`D(t)=kct\,e^{-ct}`$ by [the endpoint identity](Record.md), separating the two exponents. The counterfeit requires unbounded amplitudes with infinite first absolute moment since $g(v)$ decays as a positive constant times $e^{-v}$ at $+\infty$. A finite mean for $|A|$ rules it out. No particular Regge shape ensemble is claimed to supply this distribution.

## 5. Two finite grids and their errors

**Scale grid.** Take $n$ equally likely midpoints $a_j=(j+1/2)/n$, $`0\le j<n`$, and $z_j=\tan(\pi a_j/2)$. Each sign orientation gives a finite phase law. The averaged cosine has derivative zero at $t=0$, so at fixed nonzero $A$ it cannot give the exact decaying exponential. It can approximate a finite interval.

For $0\le t|A|\le T$, both the ordinary and matched means at $k=1$ have uniform midpoint error bounded, for any $R>0$, by

$$
 \delta_n(R)=\frac{TR}{2n}+\frac8{\pi R}+\frac1n .
$$

For $T>0$ set $R=4\sqrt{n/(\pi T)}$ to obtain $4\sqrt{T/(\pi n)}+1/n$. To verify this, use uniform $a\in(0,1)$ and $z=\tan(\pi a/2)$. The integrand is $h(a)f(a)$ with $f=\cos(xz)$ and $h=1$ or $\cos(\pi a)$, the conditional mean of $S$. Replace $f$ by its midpoint value on each cell, initially keeping $h$ continuous.

The tail $z>R$ has length $P=2\arctan(1/R)/\pi$. The set where either $a$ or its midpoint lies in that tail has length at most $2P$. Indeed any extension past the cutoff is at most half a cell and can occur only if $P\ge1/(2n)$. Its error is at most $4P$. Elsewhere use the clipped function $\cos(x\min(z,R))$, whose total variation is at most $TR$. Integrating the deviation from a midpoint on each half-cell costs at most its length times the variation there. Summing gives $TR/(2n)$. Finally the cell average of $\cos(\pi a)$ is its midpoint value times $\sin(\pi/(2n))/(\pi/(2n))$. Replacing this factor by one costs at most $\pi^2/(24n^2)\le1/n$. This proves the bound. For a signed power $k>0$ the same argument replaces $TR$ by $TR^k$.

**Log-control grid.** For the continuous scale law the main note gives $`D(u)=\pi^{-1}\int w'(v)f(u+kv)\,dv`$ with $|f|\le1$ after averaging the shapes. Moving the derivative onto the translated kernel gives

```math
 D'(u)=-\frac1{\pi k}\int_{\mathbb R} w''(v) f(u+kv)\,dv,\qquad
 |D'(u)|\le 1/k .
```

For smooth responses this is integration by parts. For bounded continuous responses change variables first and differentiate the translated kernel in $L^1$. This is valid because $w''=w(1-2w^2)$ has absolute integral at most $\pi$. For $J$ equal midpoint cells on a log-control interval of length $L$, integrating this Lipschitz bound gives

```math
 \left|\int_a^{a+L}D(u)\,du-\frac LJ\sum_{j=0}^{J-1}
 D\big(a+(j+1/2)L/J\big)\right|\le \frac{L^2}{4kJ}.
```

When both grids are used, a uniform scale error $\delta$ over the tested exposures adds at most $L\delta$ on the integrated side and $2k\delta$ on the endpoint side of the matched identity. These deterministic errors are separate from trial noise. A bound uniform over shapes requires a common exposure bound or a separate allowance for the excluded tail.
