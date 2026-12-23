# What the expansion records

**R51 · An inverse theorem and a counterexample**  
[Guide](README.md) · [Action](Action.md) · [Finite measurements](Finite/README.md) · [Algebra checked in Lean](Capture.lean)

Four messages can have the same complete gravitational history. Can we still tell when the apparatus was writing? The answer depends on what is known about the carriers of energy. In the case below one can recover the transfer of energy, including how much redshift occurred before storage. The message itself is absent from this reconstruction.

## 1. Complete histories

Take the [gated model](Writes.md) or [continuous receiver](Stream/README.md), with their respective known background components. Use scale $b=(n_i/n)^{1/3}$ measured from material dilution, expansion rate $h=H/H_0$ and
$$
 R(b)=b^4\left[h^2-(1+b^{-3})^2\right]-\gamma,\qquad
 \gamma=0\quad\text{or}\quad 1/12
$$
respectively. The second choice subtracts the continuous clock contribution. Assume that the only remaining energy can be divided into a radiation component and a store with zero pressure. Let $L$ be the remaining conformal radiation, $u$ the stored proper energy in the normalizations of the action. For this page primes denote differentiation in **scale**. The energy and work equations are
$$
 R=L+bu,\qquad b u'=-L',\qquad R(1)=L(1)=\lambda>0,\quad u(1)=0 .
$$
Consequently
$$
 \boxed{u=R',\qquad L=R-bR',\qquad -L'=bR''.}
$$
[Lean](Capture.lean) checks the derivative identities and uniqueness algebra. These formulas show why earlier storage has more effect at a later scale. It spends less time losing energy as radiation.


**Range theorem.** Among twice continuously differentiable histories on a compact interval $1\le b\le b_f$, the conditions
$$
 R(1)=\lambda,\qquad R'(1)=0,\qquad R''\ge0,\qquad R-bR'>0
$$
are necessary and sufficient for this nonnegative transfer model with initially empty storage and strictly positive remaining radiation. Necessity follows above. Conversely define $u,L$ by the displayed inverse. Convexity gives $u\ge0$, and substitution proves the work law and all signs. The positive square root gives $h$ and integration of $d\sigma=db/(bh)$ gives elapsed time uniquely from launch.

Under extra regularity, with $R''>0$, $\gamma=0$ and a short enough elapsed time, there is also a realization of any such transfer using [programmed lines](Action.md). Prescribe the clock functions along the reconstructed history by
$$
 Q=L/\lambda,\qquad
 \sum_j K_j=-\frac{dQ}{ds}=\frac{b^3h R''}{w\lambda} .
$$
Indeed $db/ds=b^2 h/w$. Use fixed positive shares of this last function, smooth enough for the action and extended positively to the blank segment. Select the matching load and stop before the far-end reflection. This construction supplies a transfer history. A usable readout still requires an appropriate waveform, schedule and observable. A curve prescribed by fitting that same expansion cannot then count as a prediction of it.

The **constant** line with $\gamma=1/12$ is more restrictive. With known parameters and initial data it predicts

```math
 b^3 h R''/(\lambda w)=1/8,\quad\text{equivalently here}\quad
 R-bR'=\lambda(1-s/8),\qquad s(b)=\int_1^b\frac{w}{v^2 h(v)}\,dv .
```

Changing this ratio over the interval would defeat the specified model. Estimating the second derivative directly from noisy observations is poorly conditioned.


## 2. Four scale readings of the programmed receiver

The [gated example](Writes.md) has a continuing reference current. Subtract its known contribution $\lambda\delta(b\log b-b+1)$ from $R$ and call the answer $Y$. Between the two pulses, and after both, the remaining relation is affine,
$$
 Y(b)=\lambda(1-F_1-F_2)+b\lambda G .
$$
The timing bounds put $1.03,1.18$ between pulses and $1.30,1.50$ after them. For the final scale to be available, note $b(0.30)>1+1.88(0.30)>1.50$. The slope from any such pair $(a,c)$ is the stored pulse energy. The intercept is the radiation budget after deducting the pulses alone. The [computed values](capture.txt) for $\lambda=1$ are

| Scales | Intercept | Slope |
|---|---:|---:|
| 1.03 and 1.18 | 0.750000 | 0.2472502530 |
| 1.30 and 1.50 | 0.500000 | 0.4514986352 |

The second pulse deposited $0.2042483822$ in these units. The conformal cost of each pulse was exactly $1/4$. If the two values of $Y$ have errors at most $\epsilon$, then the slope and intercept uncertainties are bounded by $2\epsilon/(c-a)$ and $(a+c)\epsilon/(c-a)$ respectively. At $\epsilon=0.001$ the two intercept uncertainties are at most 0.01474 and 0.014. These are errors on the transformed observations, assuming known scales, reference current and other parameters. With no knowledge of pulse timing see the [finite-data bounds](Finite/README.md), which include smoothness and unattained endpoints.


## 3. A causal fluid with no writing and the same expansion

Keep the known background components of the continuous model. For **one** load, replace its light and memory together by a single separately conserved perfect fluid. Use another conserved number density proportional to $b^{-3}$ and specify a rest energy as a function of it. In units of $6K_gH_0^2$ this gives
$$
 \rho_{\rm ex}=b^{-4}R(b),\qquad
 p_{\rm ex}=-\rho_{\rm ex}-b\rho_{\rm ex}'/3=b^{-4}L(b)/3 .
$$
The density decreases strictly, hence this defines a barotropic law on the visited interval. There are no signal fields or stored signs in this extra component. The pressure work and the entire expansion are identical to the active system. Moreover the squared sound speed of this fluid is
$$
 \frac{dp_{\rm ex}}{d\rho_{\rm ex}}=
 \frac{4L+b^2R''}{3(4R-bR')} .
$$
It is positive, and at most one precisely when $b^2R''\le8L+9bu$. For the continuous case through $s=\pi$, $b^2R''=\lambda w/(8bh)\le3.25\lambda$ while $L>0.6\lambda$. Thus even a subluminal fluid law suffices to make the ambiguity exact. This argument makes no such sound-speed claim for arbitrarily fast programmed writes.

There is a way to test the explanation. [Two preparations have different pressures at the same total density](Stream/Discriminate.md). One fixed total barotropic law therefore fails. A separate instantaneous directional test detects anisotropic stress under a change of the fields. Neither test excludes every alternative that can carry stresses or extra internal state. For a broader analysis of cosmological component ambiguity see [Kunz, The dark degeneracy](https://arxiv.org/abs/astro-ph/0702615).
