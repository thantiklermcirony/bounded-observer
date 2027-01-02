# Which wave can a moving detector excite for free?

**R579 · A transition test of the common cone and the mass condition**  
[Front and interference readings](Edges.md) · [Controls](edgecheck.py) · [Transcript](edgecheck.txt) · [Scalar threshold in Lean](Edges.lean)

The programme asks why different waves should agree on a speed and what selects the dynamical role of rest frequency. There is a common conditional answer in a finite internal, first-order wave model. Test whether an occupied mode can move to a vacant mode of opposite momentum while releasing energy relative to an observer travelling just below the leading signal speed. The leading cost measures a discrepancy of speeds. The remaining cost measures how differently the rest generator acts on states travelling together.

## 1. The operational bet

Let $H(p)=M+L(p)$ and use the [notation and offsets](Edges.md) for a finite Hermitian pencil. For a fixed input direction $u$ let $b_1\le\cdots\le b_n$ be the eigenvalues of $L(u)$, including multiplicities. Let $E_j(s)$ be the ordered eigenvalues of $H(su)$. For $h>0$ measure

$$
 D_+(h)=E_{k+1}(h)-E_k(-h)-2h b_n,\qquad
 D_-(h)=E_{k+1}(-h)-E_k(h)+2h b_1 .
$$

The same $`1\le k<n`$ lower bands are filled in the sense of **rank**, at every momentum, with full access to transfer from any filled to any empty state. This is a proposed free-particle occupation rule. Suppressing all transitions between two sectors changes the inference. These are neutral energy differences so shifting the energy by a constant cancels. Adding a common linear drift cancels against the shift of the measured endpoints.

For a velocity $v$ projected on $u$, the signed phase rate of a transition along a moving trajectory is its energy difference minus $v$ times its momentum difference. The formula uses only evaluation of a plane phase on that trajectory. It assumes no boost transformation. Suppose detectors can approach the measured boundary velocities $b_1,b_n$ from the interior. The [front analysis](Edges.md) explains why these are the projected extremes of the system's propagation. Requiring nonnegative rate for each accessible transition at every such velocity implies $D_\pm(h)\ge0$ by taking endpoint limits. A negative value would allow a negative phase rate already at some interior velocity. Interpreting that as usable work needs an appropriate coupling and recoil accounting. We use the rate inequality as a testable extra premise. It is not derived from boundedness.

Nonnegative energy for all moving observers has substantial precedent. [Bros and Epstein](https://doi.org/10.1103/PhysRevD.65.085023) obtain Lorentz-invariant dispersion restrictions from energy positivity in all Lorentz frames and microcausality in a field-theoretic setting. The present calculation uses just two opposite-momentum transition costs per tested direction and scale, at the price of an affine finite matrix pencil, an occupation boundary and ideal access to the endpoint test. It supplies no general field-theory result or priority claim.

## 2. The necessity and converse

**Theorem.** Suppose there is at least one nonscalar kinetic direction. Test an independent basis modulo scalar drifts and their pairwise sums. In each direction suppose $D_\pm(h)\ge-o(1)$ along a sequence with $h\to\infty$. Then $n=2k$ and

```math
 B(u)^2=q(u,u)I,\qquad
 \{M-\alpha I-B(z),B(u)\}=0
```

for all directions. Here $B(u)=L(u)-\tau L(u) I$, $q(u,v)=\tau(B(u)B(v))$ and $\alpha,z$ are determined in [Edges](Edges.md). Conversely this form with $k=n/2$ gives nonnegative costs at every scale and in every direction. This theorem includes the possible existence of zero masses.

**Slope proof.** For $`W=\mathrm{diam}(\mathrm{spec}\, M)`$, the min-max principle bounds $E_j(h)-h b_j$ between the smallest and largest rest eigenvalues. It bounds $E_j(-h)+h b_{n+1-j}$ in the same interval. Thus if $D_\pm(h)\ge-\epsilon$,

$$
 (b_n-b_{k+1})+(b_n-b_{n+1-k})\le (W+\epsilon)/h,
$$

$$
 (b_k-b_1)+(b_{n-k}-b_1)\le (W+\epsilon)/h .
$$

Every term on the left is nonnegative. In the limit the top and bottom velocities must each have multiplicity at least $\max(k,n-k)$. When they differ this requires $n=2k$, exactly half the states at each velocity. Hence $B(u)^2$ is scalar in every tested direction. Polarization gives the full quadratic form. An error of order $o(h)$ is already sufficient for this step.

**Intercept proof.** With balanced velocities write $B(u)=c\Gamma$, $c=\sqrt{q(u,u)}>0$, $\Gamma^2=I$. Remove the drift. Let $P_\pm=(I\pm\Gamma)/2$, $M_\pm=P_\pm M P_\pm$ restricted to the respective ranges, $X=P_+ M P_-$, and $`w_\pm=\mathrm{diam}(\mathrm{spec}\,M_\pm)`$. For $g=2hc-W>0$ we have

```math
 -w_\pm \ \le\ D_\pm(h)\ \le\
 -w_\pm+\sqrt{g^2+4\|X\|_{\rm op}^2}-g .
```

For the plus test the $`(k+1)`$st energy at $+h$ is bounded below by $hc+\lambda_{\min}(M_+)$ using just the $k$ dimensional positive-velocity space in the max-min formula. For the upper bound use the $k+1$ dimensional subspace consisting of the negative-velocity space and a minimum eigenvector of $M_+$. Its Rayleigh quotient is bounded by that of a two-by-two matrix with the same upper endpoint, a second diagonal entry at least $g$ lower, and mixing at most $`\|X\|_{\rm op}`$. Its upper eigenvalue exceeds the first endpoint by at most $`(\sqrt{g^2+4\|X\|_{\rm op}^2}-g)/2`$. The corresponding lower-band energy at $-h$ is bounded above by $-hc+\lambda_{\max}(M_+)$ and below by this value minus the same error, by applying the first calculation to $-H(-hu)$. Subtraction gives the two-sided estimate. Interchange the velocity blocks for the other sign.

The error tends to zero. Consequently $\lim D_\pm=-w_\pm$. Nonnegative limiting rates force both compressions to be scalar, exactly the condition of [the front proof](Edges.md). This gives the rest relation. In fact each $D_\pm$ is nonincreasing in $h$ by the ordered eigenvalue bounds on increments of $H$. Testing a finite endpoint alone cannot establish its limiting sign.

**Converse.** Put $A=M-\alpha I-B(z)$. Each eigenspace of $A^2$ is invariant under every $B$. On a block of nonzero mass, a normalized kinetic operator exchanges opposite mass signs. The kinetic trace vanishes there. The massless part has balanced kinetic signs by subtraction from the total trace. Thus at half filling the central gap edges, after the drift and energy origin are removed, are the positive and negative of $\sqrt{\mu^2+q(z\pm h u,z\pm h u)}$ with $\mu$ the smallest mass. Their sum of magnitudes is at least $2h\sqrt{q(u,u)}$ by the triangle inequality. This proves both costs are nonnegative. The same argument applies to any pair of momenta by replacing $2hu$ by the momentum difference.

### Finite precision

If an instrument misses the endpoint velocity by $\eta$ and has a transition-energy error $\epsilon$, the cost tolerance includes $2h\eta+\epsilon$. A fixed velocity shortfall can completely hide a rest obstruction at large momenta. In the balanced case a single observation gives $w_\pm\le\sqrt{g^2+W^2}-g+2h\eta+\epsilon$ if the observed costs are nonnegative, since $`\|X\|_{\rm op}\le W/2`$ by subtracting the midpoint of the rest spectrum. With no velocity shortfall or energy error this shrinks as $O(1/h)$.

For a $q$-orthonormal basis use the largest such width $w_i$ in the two blocks of each direction. The centred generator $A=M-\alpha I-B(z)$ differs from an exactly anticommuting $`A_*`$ by

```math
 \|A-A_*\|_2^2\le \tfrac14\sum_i w_i^2 .
```

Indeed each dropped diagonal block in the [commuting projections](Edges.md) has zero mean after calibration. Its normalized mean square is at most the squared width divided by four, by centring at the midpoint before minimizing over constants. This is a mean-square bound over internal states.

## 3. A coupled model that passes any prescribed finite band

Take Pauli matrices $X,Y,Z$, $I$ the two-state identity, $\sigma(p)=p_1X+p_2Y+p_3Z$, and

$$
 B(p)=X\otimes\sigma(p)\otimes I,\qquad
 M=Z\otimes I\otimes(mI+dZ)+\eta I\otimes I\otimes X .
$$

Here $d,\eta>0$, $r=\sqrt{d^2+\eta^2}$ and $m>r$. This competitor uses three Euclidean coordinates explicitly. It has a common isotropic kinetic square, parity under $Z\otimes I\otimes I$, and signed energy pairing under $Y\otimes I\otimes Z$. Rotations act on the middle spin. All trace offsets vanish. Yet

```math
 \{M,B(p)\}=2\eta X\otimes\sigma(p)\otimes X .
```

No constant basis change can split the model into disconnected laws. A commuting matrix for the three kinetic matrices must have the form $I\otimes I\otimes T+X\otimes I\otimes S$, since their products generate the middle Pauli algebra. Commutation with the mass term requires $T$ to commute with both $Z$ and $X$ and requires $`\{S,mI+dZ\}=0`$. Thus $T$ is scalar and $S=0$ by strict positivity.

Squaring the pencil gives three pairwise anticommuting traceless terms beyond a scalar. Their coefficients are $2md,2m\eta,2\eta|p|$ on unit involutions. The squared energies are therefore

$$
 E_\pm^2(s)=s^2+m^2+r^2\pm2\sqrt{m^2r^2+\eta^2s^2},\qquad s=|p|.
$$

Both positive branches have a nonzero rest gap and increase strictly with $s>0$, since $\eta^2/(mr)<1$. Opposite momenta have identical frequency lists at all energies. Both neutral costs are $2(E_-(s)-s)$. Squaring positive quantities gives the exact criterion

$$
 D_\pm(s)\ge0\quad\Longleftrightarrow\quad
 s\le (m^2-r^2)/(2\eta).
$$

[Lean](Edges.lean) checks the scalar threshold algebra. Taking $\eta$ small pushes it beyond any prescribed finite momentum band, even though the obstruction is nonzero. For all momenta inside that band the general transition costs also pass by $E_-(s)\ge s$ and the triangle inequality.

For $m=13,d=3,\eta=4$ the threshold is exactly 18. The [interference test](Edges.md) at momentum 8 with $t=0.075$ gives a flag probability of 0.019547907. The two leading front amplitudes have total modulus $|\cos(t\eta)|$, about 0.921061 at $t=0.1$. [The calculation](edgecheck.txt) checks 200 exact rational threshold comparisons, opposite spectra, 100 translated massive controls and 250 random pencils. The [Lean source](Edges.lean) also checks the square comparison, the two compressed-block implications and saturated trace identity. Spectral arguments, physical preparation, occupation and the limiting procedures are outside those formal statements.
