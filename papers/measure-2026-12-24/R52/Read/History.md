# What can the whole site know before the second arrival?

**R52 · The 128-step history model**  
[Model](../README.md) · [Exact checks](history.py) · [Output](history.txt)

At one site the first sign is available with probability above **99.9959%**. Even an optimal joint measurement of all the site's degrees of freedom guesses an independent fair second sign with probability below **50.0022%** at the same stage. The probability of obtaining the first sign and later seeing both completed returns exceeds **99.9919%** under the feedback conditions below.

These results use the moving head and five-state pointers of this model. They do not require the separate fermion occupation model.

## 1. A sharp bound even with the head present

On a private track let $n=0,\ldots,128$ label orthogonal histories, initially at zero. A site at distance $0<\ell<64$ records sign $d=\pm1$ once on the outward leg and once on return. The local pointer is

```math
R_\ell(n)=d\big({\bf1}_{n\ge\ell}+{\bf1}_{n\ge128-\ell}\big)\pmod 5 .
```

The unqueried history weights are binomial with parameters $128,p=|S|^2$. Write $`T_k(p)=\Pr\{\mathrm{Bin}(128,p)\ge k\}`$.

Before the first visit the local apparatus for this track is blank, including an absent head. Its off-diagonal terms with visited histories disappear on tracing out the exterior. For an on-site head the exterior has no head, whereas the unvisited history has one outside. For a visited history with the head outside, its exterior head position or path label differs from every unvisited one. On a retraced path the direction or step label must be included if positions coincide. Equivalently, for the two sites here, the records written farther down the path distinguish the returning histories. The two possible visited pointer supports are $`\{1,2\}`$ and $`\{4,3\}`$, orthogonal to each other and to zero. Coherences within a visited support do not affect the result.

For a fixed surrounding preparation the local states therefore have a common blank block of weight $1-T_\ell(p)$ and disjoint signed blocks of weight $T_\ell(p)$. The other tracks tensor on the same state under either hypothesis. This uses private tracks, sign-independent expansion, no other local copy of the target and no side information correlated with it. Thus for **all** site degrees of freedom, including any passing head,

```math
\tfrac12\|\rho_+-\rho_-\|_1=T_\ell(p),\qquad
P_{\rm guess}=\tfrac12(1+T_\ell(p)).
```

The guessing formula is for equal prior probabilities. The pointer alone attains it by guessing fairly when blank. For a fair bit the accessible information is exactly $T_\ell(p)$ bits, since even revealing the blank flag gives no information in that block and the other block reveals the entire bit.

## 2. Read at a scale, then at a later scale

Let $x=1/b$ decrease from one. An early trigger is the scale where the instantaneous upper eigenvector has $S$ component $1/2$,

```math
x_*=\frac{\rho}{1-\epsilon^2-2\epsilon/\sqrt3},
\qquad \epsilon=1/50,\quad\rho=1/2 .
```

Section 4 allows a window around this value. It uses the local scale or a calibrated density proportional to $x^3$. No external phase stopwatch is required. The readout and trigger are idealizations.

At $0.20\le p\le0.30$, the two tracks at distances 10 and 60 satisfy
$$
\alpha=\Pr(\text{first blank})\le T_{119}(0.8)<0.000040164,\qquad
\beta=\Pr(\text{second visited})\le T_{60}(0.3)<0.000043431 .
$$
These follow by coupling binomial draws monotonically in $p$. The second bound holds also at every earlier unqueried snapshot before the end of the stated early window. It is not a bound on a sequence of interventions.

For an unqueried reference state at **any fixed** $x\le1/4$, $1-p<0.0053$. Seeing both returns requires $n_1\ge118$ and $n_2\ge68$. The union bound gives
$$
\delta\le T_{11}(0.0053)+T_{61}(0.0053)
<1.278\times10^{-10}+2.226\times10^{-102}.
$$
This is a bound at a late read chosen anywhere in that range. There is no assumption of monotone motion in the history basis.

## 3. An early measurement changes the history

Read only the first pointer with the projectors for blank, plus and minus. Combine the first and second visits of each sign in the **same** projector. Leave the head and other pointers untouched. For the fixed actual sign the successful projector $P$ simply keeps $n_1\ge10$. The normalized successful state overlaps the unqueried state by $\sqrt{1-\alpha}$. Their trace distance is $\sqrt\alpha$.

Follow the successful branch's scale trajectory. Evolve a reference copy of the pre-query state by exactly the same unitary along that trajectory, without the projection. The overlap is preserved. If $F$ is the final both-returns projector, the reference misses $F$ with probability at most $\delta$. The conditional miss probability on the queried branch obeys
$$
q\le\left(\sqrt{\alpha(1-\delta)}+
              \sqrt{(1-\alpha)\delta}\right)^2 .
$$
Indeed, decompose the two states into the $F$ and $1-F$ sectors and use Cauchy–Schwarz. Their angle is at least the difference of the arcsines of the square roots of their miss probabilities. The bound is sharp from the overlap and reference error alone when $\alpha+\delta\le1$. Here $q<0.00004031$. Counting an early blank as a failure, the total failure is
$$
\alpha+(1-\alpha)q<0.00008048 .
$$
One may also check at the early trigger that the second pointer is still blank. For the combined desired outcome replace $\alpha$ by $1-(1-\alpha)(1-\beta)$ using the initial product. The failure probability for this stricter test and both late returns is below $0.0001675$.

## 4. Why the reference still works with one change of expansion rate

The projected state generally loses its binomial form. Only the unprojected reference needs that form. On a given scale path its spinor evolves in dimensionless proper time $\tau$ by

```math
i\dot\psi=\Omega\begin{pmatrix}x&\epsilon x\\
\epsilon x&\rho+\epsilon^2 x\end{pmatrix}\psi,
\qquad \Omega=10^6,\qquad \psi(0)=(1,0).
```

It suffices that $x$ is continuous, $\dot x=-xh$ with $`0<h\le2.35`$, and $h$ nonincreasing on each side of the single early query. For example the homogeneous feedback $h^2=(1+x^3)^2+\lambda x^3\bar e$, $0\le\lambda\le1$, has these properties between queries. Here $\bar e$ is the mean track energy divided per track by $128\Omega$. On each history sector the Hamiltonian is the symmetric sum of 128 copies of the displayed two-level generator. Its scaled energy lies between zero and $1+\epsilon^2+\rho$ even after projection. Its derivative along a unitary leg equals the expectation of its explicit derivative, nonpositive because the coefficient of $x$ is positive semidefinite. Hence $h^2\le4+1+\epsilon^2+\rho$ and $h$ decreases on each leg. A rate jump between the legs is allowed in this estimate.

Here is the uniform bound. Set
$$
g^2=((1-\epsilon^2)x-\rho)^2+4\epsilon^2x^2,\qquad
g\ge2\epsilon\rho/(1+\epsilon^2).
$$
The upper eigenvector is $(\cos\theta,\sin\theta)$ with $\theta_x=-\epsilon\rho/g^2$. In instantaneous eigenvectors with dynamical phases removed, use $du/d\tau=\Omega g$. The amplitudes obey
$$
A_u=k e^{iu}B,\qquad B_u=-k e^{-iu}A,\qquad
k=\frac{\epsilon\rho xh}{\Omega g^3}=\theta_u,\quad
|B(0)|<0.04 .
$$
Write $M=0.00295$. Then $`k<M`$. On each continuous leg $xh$ decreases and $g^{-3}$ is unimodal. The positive variation of their scaled product is at most $M-k_{\rm start}$, by bounding increases of the second factor with the initial first factor. Thus $k_{\rm start}+k_{\rm end}+\mathrm{Var}(k)\le2M$ on each leg. Integrate $B_u$ by parts separately on both legs. Since $`\int k\,du\le\pi/2`$ and $|A_u|=k|B|$,
$$
\sup|B|\le\frac{0.04+4M}{1-M\pi/2}<0.0521 .
$$
Throughout $0.497\le\sin\theta\le0.502$ the triangle bounds on $|S|$ give the early probability interval. The upper estimate $\sin\theta+0.0521\cos\theta$ increases up to this window, establishing the earlier-snapshot claim. At $x\le1/4$ one has $\cos\theta<0.02$, so $1-p=|L|^2<(0.02+0.0521)^2<0.0053$.

**Physical boundary.** An ideal projective read is an extra operation. For the first pointer, discarding the outcome removes just the $9\leftrightarrow10$ contribution to its track's mean energy. The absolute change in scaled energy is bounded by
$$
\frac{2\epsilon x\sqrt{10\cdot119}}{128}
\sqrt{\Pr(n=9)\Pr(n=10)}<5.33\times10^{-7}
$$
using the early interval. This bounds the ensemble mean. Individual branches need their own energy accounts. Uniform feedback based on spatial averages, whether conditioned or unconditioned, ignores possible local metric changes. The argument supplies no stress tensor for a measuring apparatus, no self-consistent instantaneous gravitational jump and no bound for a measurement that resolves individual histories or monitors the head continuously.
