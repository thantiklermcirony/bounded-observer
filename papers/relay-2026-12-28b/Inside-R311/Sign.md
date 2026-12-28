# Can a positive count give the attractive sign?

**Daniel John Murray · Bounded Observer · R311 · Local derivation for review**

[Guide](README.md) · [Calculation](sign_test.py) · [Results](sign_test.txt)

**The answer turns on what is counted.** A nonnegative invariant spectrum with no independent two-derivative term fails a stronger check than the sign of the pull. A change of overall scale and a shear demand opposite signs for the same Einstein coefficient. Already for one massless scalar the two inferred coefficients differ by a factor of $-5$.

Positive physical states alone allow either sign. Below, two finite Hamiltonians have identical flat dynamics, identical responses to every spatially uniform source and the same counts of accessible pairs. Both use only positive local operators with positive weights. Redistributing where they sample a nonuniform source reverses the static Einstein coefficient. That freedom is extra physical input.

## 1. A second check on the sign

Take the Euclidean static action per unit time, with the curvature convention in which a round sphere has positive scalar curvature. Use the gravitational term $-\int\sqrt g R/(16\pi G)$ and write $B=1/(4\pi G)$. The lapse is $1+P$ and the spatial length factor is $1-Q$. Work to quadratic order on periodic weak perturbations. The two-derivative part is

$$
 B\int\left(\nabla P\cdot\nabla Q-\tfrac12|\nabla Q|^2\right).
$$

Indeed writing $N=1+P$ and $a=1-Q$, the curvature integral reduces up to a divergence to $\int Na(-4\Delta\log a-2|\nabla\log a|^2)$. Integrate by parts and expand. Opposite definitions of a source require changing its coupling too.

Use two separate perturbations varying along $x$. For the conformal perturbation $P=\sigma,\ Q=-\sigma$ the coefficient of $(\partial_x\sigma)^2$ is $-3B/2$. For the volume-preserving shear

$$
 ds^2=d\tau^2+dx^2+e^{2h(x)}dy^2+e^{-2h(x)}dz^2
$$

the determinant is one and $R=-2(\partial_x h)^2$, giving coefficient $B/2$. Thus **any nonzero Einstein term has opposite slopes on these probes**. Testing only $P,Q$ misses the second check.

## 2. What a positive invariant sum can and cannot do

Let $t=k^2$ and $F_a(t)$ be the coefficient of the squared source amplitude for $a=\sigma,h$, with the same real-mode norm in both cases. The corresponding linear operators are the stress trace and the transverse difference $T_{yy}-T_{zz}$ up to overall signs. Both are invariant under boosts along $x$. Suppose the separated contributions have the form

$$
 F_a(t)-F_a(0)
   =\frac{t}{2}\int_{s>0}\frac{d\rho_a(s)}{s(s+t)}
    +c_a t+o(t),\qquad d\rho_a\ge0.
$$

Here $s$ is invariant mass squared. In the pure sum the first term is the entire difference. To see its origin, each mass contributes $1/(s+t)$ to the static connected correlator. Equivalently the momentum state normalization gives $1/(2E)$ and the integration of $\exp(-E|\tau|)$ gives $2/E$ with $E^2=s+t$. The quadratic coefficient of $-\log Z$ from two linear insertions is minus one half this correlator. Subtracting its value at zero momentum yields the displayed positive difference. An arbitrary nonnegative weight depending only on invariant mass can be absorbed into the measure. Degeneracies and interference within a matrix element are allowed. This argument concerns scalar and transverse operators for momentum along $x$.

The constants $c_a$ allow an independent local slope, including a contact contribution to the correlator, a second variation of the action or a subtraction polynomial. None is an on-shell state multiplicity. If a UV subtraction is necessary even to define the integral, positivity of the unsubtracted measure alone gives no sign for its renormalized finite part.

When $J_a=\int d\rho_a(s)/s^2$ is finite, matching the two slopes requires

$$
 -3B=J_\sigma+2c_\sigma,\qquad B=J_h+2c_h.
$$

* With zero independent slopes, the only joint solution is $B=J_\sigma=J_h=0$. A divergent positive $J_a$ gives no finite slope in the pure sum by monotone convergence. A pole at zero requires separate treatment and lacks this ordinary expansion.
* For attraction the conformal term must satisfy $c_\sigma<-J_\sigma/2$. Matching also fixes $c_\sigma+3c_h=-(J_\sigma+3J_h)/2$. These are exact conditions for these two slopes alone.
* At any finite pair of pitches the pure sum is nondecreasing in each channel. A resolved decrease in either one excludes that prescription without extrapolating a derivative. Such a test needs errors smaller than the decrease and control of other contributions.

An independent Einstein term shifts $B$ by any $\Delta B$ and shifts $(c_\sigma,c_h)$ by $(-3\Delta B/2,\Delta B/2)$ without changing either separated spectrum. Thus even the joint test leaves the absolute normalization free if this term is allowed. The earlier trace sign argument is discussed explicitly by [Adler, chapter on gravitation, p. 82](https://arxiv.org/pdf/hep-ph/0505177#page=82). For the stress variation and the contact ambiguity see [Casini, Mazzitelli and Testé, Eq. (3) and section 6](https://arxiv.org/pdf/1412.6522#page=2).

### One normalization check

For a minimally coupled real massless scalar in four dimensions use relativistic normalization and stop at $s=\Lambda^2$. In the rest frame the pair has opposite spatial momenta $`\sqrt{s}\,n/2`$ with $n$ a unit direction. The canonical trace $-(\partial\phi)^2$ has vacuum-to-pair amplitude of magnitude $s$. The shear amplitude has magnitude $s|n_y^2-n_z^2|/2$ from the two derivatives and two orderings. Its squared angular average relative to the trace is $(2/5-2/15)/4=1/15$. The massless two-body phase space integrated over angles is $1/(8\pi)$, obtained by integrating the radial delta function $\delta(\sqrt{s}-2p)$ in $d^3p/[4p^2(2\pi)^2]$. Divide by $2!$ for the identical particles and $2\pi$ for the spectral convention above. Hence

```math
 d\rho_\sigma(s)=\frac{s^2\,ds}{32\pi^2},\quad
 d\rho_h(s)=\frac{d\rho_\sigma(s)}{15},\qquad
 B_\sigma=-\frac{\Lambda^2}{96\pi^2},\quad
 B_h=+\frac{\Lambda^2}{480\pi^2}.
```

These last two numbers are **incompatible inferences** from the same restricted rule. One cannot read off a repulsive Einstein theory from the first number.

There is an exact cross-check against the longitudinal test in [the pair calculation](Pairs.md). In its notation the shear density is $2\mu$ and the trace density is $S$. Since $3D=S/3+2\mu$, the uncorrected inferences obey

```math
 B_h-B_\sigma=3\int D(s)\,ds/s^2
             =-6\left.\frac{d K_{nn}}{d(k^2)}\right|_{k=0}.
```

The apparent disagreement between two physical polarizations and the response to a pure coordinate change measure the same missing cancellation under those hypotheses.

## 3. A finite counterexample to a broader prohibition

Use a periodic cubic lattice of unit spacing. Write $L_e=2I-T_e-T_{-e}$ for a nearest-neighbor second difference and $L=\sum_e L_e$ over the three positive coordinate axes. Its symbol is $|k|^2+O(|k|^4)$. A nonnegative local average is $M_e(u)=I-uL_e$ for $0\le u\le1/2$. Its weights are $u,1-2u,u$.

Each site has two independent channels labelled $Q,h$, each built from two qubits. In each channel write $\Pi=I-|00\rangle\langle00|$ and $X=|00\rangle\langle11|+|11\rangle\langle00|$. The Hamiltonian uses ten terms of each sign on the **same** two qubits, with operators

$$
 H_\pm=I+\Pi/20\ \pm X .
$$

Both are positive since $I\pm X$ and $\Pi$ are positive. At zero sources the sum is $20I+\Pi$. The product vacuum is unique, with gap one. The only excitation coupled to it by a source flips both qubits. To specify the Hamiltonian at each site multiply the two operators in each term by the following weights evaluated there.

1. For channel $a=Q,h$ the first pair has weights $1+P+a$ and $1+P$.
2. For each $e$ and each $z=0,Q,h$ the next nine pairs use $M_e(u_\pm)(1+P+z)$. Put $u_+=\max(-\delta,0)$ and $u_-=\max(\delta,0)$ with $\delta$ from the table.

| Channel | $z=0$ | $z=Q$ | $z=h$ |
|---|---:|---:|---:|
| $Q$ | $-3B/4$ | $B/4$ | $0$ |
| $h$ | $B/4$ | $0$ | $-B/4$ |

Take $B=+1/2$ or $-1/2$. All averages are convex and all operator weights stay positive for weak sources. A uniform lapse perturbation alone rescales the whole Hamiltonian. The two models coincide exactly on every spatially constant perturbation. They differ only in which operator sees which local average. The Hamiltonian is affine in the sources, so there is **no explicit second source derivative**.

The amplitudes from the vacuum to local pairs are sums of the differences of the weights, since $\langle11|H_\pm|00\rangle=\pm1$. They are

$$
 f_Q=Q-\frac B4 L(2P-Q),\qquad
 f_h=h-\frac B4 Lh .
$$

Second-order ground-state perturbation theory sums $-|\langle n|\delta H|0\rangle|^2/(E_n-E_0)$. All denominators here are one. With real site inner products the exact quadratic energy is therefore

```math
 \begin{aligned}
 E_2={}&-\|Q\|^2-\|h\|^2\\
 &+B\left(\langle P,LQ\rangle-\tfrac12\langle Q,LQ\rangle
                   +\tfrac12\langle h,Lh\rangle\right)\\
 &-\frac{B^2}{16}\left(\|L(2P-Q)\|^2+\|Lh\|^2\right).
 \end{aligned}
```

The total is nonpositive for every source, yet its two-derivative coefficient can have either sign. The difference between the two quadratic responses is precisely the middle bracket at **every** lattice momentum. Even the four-derivative remainder agrees. The replay checks the rational coefficients and diagonalizes the local Hamiltonians on an inhomogeneous $5\times6\times7$ lattice.

The price is identifiable. The preferred lattice and the source assignment were supplied. In particular the momentum-dependent transition amplitudes are outside the invariant prescription of section 2. There is no bare quadratic term, but this spatially local response can look like a contact contribution in a static effective description. The pair retains a real temporal excitation gap. The construction chooses the response to an inhomogeneous bend and proves no spacetime covariance or propagating gravitational law.

### How much freedom was supplied?

In this construction the answer is essentially the entire static two-derivative form with zero lapse square. For $m$ other real sources collected in $\phi$, use one channel per source. Allow finitely many directions $e$ and set $`r=1+(m+1)\#\{e\}`$. Replace $H_\pm$ by $g I+\Pi/(2r)\pm g X$ with $g>0$, so the gap is still one. In each channel use the same first pair as before and one further pair per direction and source including $z=0$. The transition vector can be written

$$
 f=g\left[\phi+\sum_e L_e(d_e P+D_e\phi)\right].
$$

Indeed set the nonzero-source columns of smoothing differences to $D_e$ and the column for $z=0$ to $d_e-D_e\mathbf 1$. The two-derivative part of $`-\|f\|^2`$ can thus realize any prescribed

```math
 \sum_e\left(2\langle P,L_e\,\ell_e^\top\phi\rangle+
                  \langle\phi,R_e L_e\phi\rangle\right)
```

with real symmetric $R_e$. Take $d_e=-\ell_e/g^2$ and $D_e=-R_e/(2g^2)$. One sufficiently large common $g$ places all smoothing differences in $[-1/2,1/2]$ for any finite list of target forms. The coordinate directions and their pairwise sums span the spatial quadratic symbols by polarization. In particular, treating the remaining components as independent real sources, this includes the entire local static polynomial $k^2\mathcal E$ of [the pair calculation](Pairs.md) with either sign. This is freedom to fit, hence a warning about treating a fitted static coefficient as a prediction. The missing physical input is a constraint on how nonuniform geometry couples to the actual degrees of freedom.
