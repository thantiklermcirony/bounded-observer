# A finite settings test with no known pulse shape

[Guide](README.md) · [Nine directions](Alignment.md) · [Pulse theorem](Pulse.md)

The proof using an imaginary frequency rules out complete cancellation. Here is a different real-frequency bound. When we can choose the pulse strength, **one incident wavelength and two real input phases per ordered direction suffice to exclude a specified gap**. The observer need not know the speed difference to tune the incoming wave. Unknown speed determines the location of the outgoing wave. A search over a finite band is still needed.

## 1 · Which mode comes back?

Fix a nonzero spatial covector $k$ in the lab convention of [Alignment](Alignment.md). Use

$$
 x=r_X(k),\quad y=r_Y(k),\quad z=r_Y(-k),\quad
 \Delta=x-y,\quad D=y+z.
$$

Send the profile $X=F(p)$ with $p=x\tau+k$ and use the opposing incident wave of covector $s q_-$, where $s>0$ and $q_-=z\tau-k$. Write $q_+=y\tau+k$. If $\Delta>0$, then

$$
 p=a q_++b q_-,\qquad a=(x+z)/D,\qquad b=\Delta/D,\qquad
 d=g_Y(p,p)=\Delta(x+z)>0 .
$$

In the frame where $p$ is pure time the two null vectors $a q_+$ and $b q_-$ have equal frequency $\sqrt d/2$ and opposite spatial momenta. This follows by squaring their sum and using nullness. Our incident frequency there is $\nu=s\sqrt d/(2b)$. The companion positive-frequency covector is $s(a/b)q_+$. Thus the ratio of outgoing to incoming spatial wave numbers in original units is

$$
 r_{\rm out}=\frac{x+z}{x-y}=1+\frac{D}{\Delta}.
$$

For calibrated $y,z$ the position alone gives $\Delta=D/(r_{\rm out}-1)$. Unlike a copropagating probe, this incident wave crosses the pulse even in the matched case.

For a real incident wave with positive-frequency coefficient $A$ and its conjugate, the companion coefficient is proportional to $`\beta^* A^*`$ up to a fixed phase. The amplitude of the field itself is compared, before converting to particle flux. In the slower case ordinary reflection in a moving frame is possible but is linear in $A$. If the measured complex outgoing coefficient is $L A+C\bar A$, the two settings $A=1,i$ give $C=[O(1)+iO(i)]/2$. Subtract the no-input baseline and take the small-input response. This separates the two processes. It requires the ability to keep a phase reference between runs. A total power reading does not do that.

## 2 · A bound without cancellation

Assume $F$ supported on a phase interval of length $L$ with $I=\int F^2>0$. Use $T=L/\sqrt d$ and $M=\lambda I/\sqrt d$ in the pulse frame. For a real frequency $\nu$, the Volterra kernel of [Pulse](Pulse.md) has absolute value at most $T$. If $TM\le1/4$, then

```math
 \|f_\nu\|_\infty\le (1-TM)^{-1},\qquad
 \|f_\nu-e^{-i\nu t}\|_\infty\le TM/(1-TM)\le1/3
```

on the pulse. The first approximation to $B(\nu)$ is $`\int e^{-2i\nu t}V(t)\,dt`$. Rotating its phase about the midpoint of the support, the real part is at least $M\cos(\nu T)$ for $\nu T\le1/2$. The exact correction costs at most $M/3$. Since $\cos(\nu T)\ge7/8$ in that range,

$$
 |B(\nu)|\ge (7/8-1/3)M>M/2,\qquad
 |\beta(\nu)|>\frac{M}{4\nu}=\frac{\lambda I}{2s(x+z)D}. \tag{1}
$$

There is no assumption that the profile is smooth on the scale of the probe, and no truncation of the scattering series in this inequality. Nonnegativity of the receiver's effective mass squared matters.

## 3 · Picking one incident wave

Suppose all three positive roots lie between known numbers $m>0$ and $R$. Fix a target gap $\delta>0$. Set

$$
 s=\frac{\delta}{2RL},\qquad \lambda I=\frac{\delta m}{2L}.
$$

If $\Delta\ge\delta$, then $d\ge2m\delta$ gives $TM\le1/4$, and $b\ge\delta/(2R)$ gives $\nu T=sL/(2b)\le1/2$. Equation (1) now implies

$$
 \boxed{|\beta|>\frac{m}{8R}},\qquad
 s< s r_{\rm out}\le 1/L .
$$

The lower bound on the response is independent of the target gap. The apparatus is not. The incoming wavelength grows as $1/\delta$, intensity of the driving profile is reduced in proportion to $\delta$, and the receiver must maintain phase and resolve the outgoing wave throughout the search band. If the coupling is known only within a positive interval, choose $I$ using its upper bound and multiply the guarantee by the ratio of lower to upper bound. If that ratio can be zero the exclusion fails.

For example take $m=1,R=2,L=1,\delta=1/4$. Then $s=1/16$, $\lambda I=1/8$ and the amplitude guarantee is $1/16$. With $x=3/2$ and $y=z=1$, the companion wave number is $5/16$. [The computation](pulse.py) uses four profiles and a first approximation with a rigorous error budget.

**Decision rule.** An upper bound on the largest phase-conjugate response below $m/(8R)$ excludes $\Delta\ge\delta$ for this ordering. The reverse experiment excludes the opposite signed gap. This inference needs coverage of the band, including the effect of finite width, incoming amplitude, angular resolution, phase error, aperture and noise. The continuum calculation alone gives no such instrument. [Finite packets](Exchange.md) give the existence of approximants for fixed strict mismatches. An ordinary reflection peak, a blind spot, or a null result at a single arbitrarily chosen frequency is insufficient.

## 4 · If every direction passes

Suppose both orderings exclude differences of at least $\delta$ in a common calibration for each of the nine labels. Suppose roots in both models at those settings lie in $[m,R]$. The differences in drift coordinates are then below $\delta$ and the diagonal differences of $B$ are bounded by $2R\delta$. At a basis sum $k$, the drift difference is at most $2\delta$, and the drift magnitude in each model at the sum is at most $R$ by the two signed basis pairs. Expanding $r^2-2d r$ bounds the difference of $B(k,k)$ by $8R\delta$. Polarization therefore bounds off-diagonal differences by $6R\delta$. This is a statement about coefficients in the measured basis. Converting it to a relative cone error requires conditioning bounds.
