# The same tick error can erase a signal or leave it nearly intact

**Daniel John Murray · Bounded Observer R416 · 30 December 2026 · Written calculation for review**

[Guide](README.md) · [Independent checks](jitter.py) · [Output](jitter.txt)

At 32 nominal ticks, give every interval a duration error of plus or minus $1/32$ of a tick. Holding the same sign throughout a run erases the parity contrast. Drawing the sign afresh for each interval leaves contrast **0.925763**. Both clocks have exactly the same one-tick distribution. Under either clock even and odd sampling still agree on the first 31 moments of **actual elapsed time**. These are predictions of the model below. No hardware result or priority claim is made.

## 1. Assumptions and measurable score

Choose a nominal count $J$ by tossing $d\ge2$ fair coins and counting heads. Its parity is fair. Conditional on parity the two laws put weight $\binom dj/2^{d-1}$ at eligible counts. Prepare a two-state system with flip probability $(1-\cos\Phi_j)/2$ after accumulated phase $\Phi_j$. This assumes the stated phase response. An experimenter knows the selected parity. The detector only receives the physical evolution.

Let $B=1$ indicate a flip. Score $+1$ if $B$ agrees with the parity and $-1$ otherwise. Its expected value is the signed difference
$$
 A=\Pr(B=1\mid J\text{ odd})-\Pr(B=1\mid J\text{ even})
   =\mathbb E[(-1)^J\cos\Phi_J].
$$
The ideal phase is $\pi j$, giving $A=1$. Separate a rate error $R$ held fixed within a run from incremental errors $X_\ell$ drawn independently from a common distribution,
$$
 \Phi_j=\pi j+jR+\sum_{\ell=1}^j X_\ell .
$$
Here $J$, $R$ and the increment sequence are independent. Errors are in radians. A duration interpretation at angular rate $\omega>0$ requires each interval $(\pi+R+X_\ell)/\omega$ to be nonnegative. Write $a=\mathbb E e^{iX_1}$. Independence followed by the binomial theorem gives exactly

```math
 Z=\mathbb E_R\left(\frac{1+a e^{iR}}2\right)^d,\qquad A=\mathrm{Re}\,Z . \tag{1}
```

**Moment matching survives.** Assume finite moments through order $d$. Given $R$, the interval durations are independent and identically distributed. Expanding the $`k`$th power of their sum and grouping terms that involve $h$ distinct intervals produces a linear combination of $\binom jh$, $0\le h\le k$. The coefficients depend on $R$ and have finite averages. Thus the conditional moment of elapsed time given $J=j$ is a polynomial of degree at most $k$. Its alternating binomial sum vanishes for $`k<d`$ by the $`d`$th finite difference identity. This also covers fixed rate offsets. Count-dependent errors, drift within the run or count-dependent stopping need a fresh check.

## 2. Which timing tolerances suffice?

For a fixed offset $R=r$ alone, (1) gives $Z=e^{idr/2}\cos^d(r/2)$. For refreshed symmetric increments $X_\ell=\pm h$ alone it gives $Z=\cos^{2d}(h/2)$. At $r=h=\pi/d$ the first real part is zero while the second is at least $1-\pi^2/(4d)$ by $\sin x\le x$ and Bernoulli's inequality. A common offset of order $1/d$ can remove the contrast. Independent symmetric errors of order $1/\sqrt d$ can retain a fixed positive contrast for an appropriate constant.

A simple sufficient condition, also allowing asymmetric rate errors, follows from $\cos x\ge1-x^2/2$. If $\mathbb E X_1=0$, then

```math
 A\ge 1-\frac{d(d+1)}8\,\mathbb E R^2-\frac d4\,\mathbb E X_1^2 . \tag{2}
```

Indeed $\mathbb E J=d/2$ and $\mathbb E J^2=d(d+1)/4$. The mixed terms in the accumulated phase error vanish by independence and centering. The first term charges systematic offsets as well as random ones.

**Sharp bounded-error alternative.** Suppose $|R|\le r\le\pi/d$ and $X_\ell$ are symmetric with $|X_\ell|\le s\le\pi/2$. Put $q=\cos s$. The exact minimum over these laws is

```math
 \min_{b\in\{q,1\}}\mathrm{Re}\left(\frac{1+b e^{ir}}2\right)^d . \tag{3}
```

To prove it, symmetry gives real $a\in[q,1]$. At fixed $a$ the real part decreases weakly with $|R|$ on the allowed interval because each term in the binomial expansion has nonnegative coefficient multiplying $\cos(jR)$ and $j|R|\le\pi$. Set $R=r$. The derivative with respect to $a$ has the sign of

```math
 \cos\!\left(r+(d-1)\arg(1+a e^{ir})\right).
```

The argument of $1+a e^{ir}$ increases weakly from zero to $r/2$ as $a$ ranges from zero to one. The displayed angle stays in $[0,(d+1)\pi/(2d)]\subset[0,\pi]$. Any interior change of derivative sign is from positive to negative. Hence the minimum occurs at an endpoint. A fixed offset $r$ or symmetric choices $\pm r$, together with increments $\pm s$ or identically zero, attain the alternatives. At $r=\pi/d$ allowing zero incremental jitter is significant.

**Diagnostic for a fixed offset.** If a calibrated extra phase $\alpha$ is available, the new score is $\mathrm{Re}(e^{i\alpha}Z)$. Read at $0,\pi/2$ to recover both components. At fixed $r=\pi/d$ the second score is $-\cos^d(\pi/(2d))$. A rate sign chosen fairly afresh per run at $\pm\pi/d$ averages both scores to zero. This diagnostic consumes an extra phase control. It also requires the offset law to remain the same across settings.

## 3. A finite test of the timing model

Set $d=32$. Consider two hypotheses. Under the common-rate model each run draws a fair sign and keeps that duration error $\pm1/32$ throughout. Under the incremental model each interval draws its own fair sign at the same magnitude. Draw a new count for every run. Include count zero. The nominal match probabilities are $1/2$ and $(1+\cos^{64}(\pi/64))/2>0.96$. The latter bound follows already from $1-\pi^2/128>0.92$ for the contrast.

Allow up to 0.05 absolute shift in each **match probability**, including preparation or readout imperfections. Assume 48 independent runs with a fixed match probability in the corresponding range. Call the result incremental if at least 36 match and common otherwise. For $S$ the number of matches, monotonicity of binomial tails gives

| Mistaken conclusion | Worst permitted probability |
|---|---:|
| Incremental under common | $\Pr_{\mathrm{Bin}(48,0.55)}(S\ge36)<0.00345$ |
| Common under incremental | $\Pr_{\mathrm{Bin}(48,0.91)}(S\le35)<0.00024$ |

These are conditional error probabilities for two specified families. Other noise mechanisms can yield the same score. Run-to-run correlations require a different sampling argument. The [script](jitter.py) evaluates both tails as exact rationals, checks elapsed-time moments by enumerating integer durations and compares finite trigonometric sums with (1) and (3).
