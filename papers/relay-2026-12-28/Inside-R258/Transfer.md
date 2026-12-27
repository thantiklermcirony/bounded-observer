# Which charge can a finite circuit move?

**R258 · An obstruction, a cyclic construction in three spatial dimensions and a test after compression**

[Guide](README.md) · [Checks](Checks.md) · [Exact cochain check](cochain.py)

An auxiliary register can absorb every charge on a circle of $N$ labels because a shift can wrap around. A finite list of ordinary integer charges has a first and a last entry. Adding the charge of a second system changes at least one endpoint. That distinction decides whether one particular symmetry transfer is possible.

We prove an obstruction to the exact continuous transfer, construct a finite cyclic version on a closed triangulation, and show where an attempt to reuse that circuit after cutting down the registers fails. These are statements about symmetry actions. They establish no mirror gap or light particle spectrum.

## 1 · The precise question

In [Thorngren, Preskill and Fidkowski, arXiv v2, equations 79 and 80](https://arxiv.org/pdf/2601.04304v2#page=24), write $U_M$ for the matter symmetry and $U_A$ for the on-site auxiliary symmetry. Denote the entire circuit by $W$. With operators acting on kets from the rightmost factor first, the requested identity is

$$
W(I\otimes U_A(b))W^\dagger=U_M(b)\otimes U_A(b). \tag{1}
$$

The adjoint circuit removes the matter action. The same auxiliary representation occurs on both sides. A circuit that moves a symmetry to some *other* on-site representation need not satisfy (1).

[Fidkowski and Xu, pp. 1–4](https://arxiv.org/pdf/2306.10105#page=2) discuss a different obstruction. They consider a compact quasi-local charge acting as chiral particle number on an isolated Weyl sector, with assumptions about locality, the low-energy content even on nontrivial spatial manifolds, and the impossibility of a chiral edge for a two-dimensional commuting-projector system. Their same-helicity, equally charged argument does not settle the hypercharge combination with cancelling anomalies. The following elementary obstruction applies even when the anomalies cancel.

## 2 · Two finite-dimensional bounds

Let $M,A$ be Hermitian generators of continuous $U(1)$ representations on nonzero finite-dimensional spaces. Use the angle convention $U_M(b)=e^{ibM}$ with period $2\pi$, and similarly for $A$. For every unitary $W$,

```math
\left\|W(I\otimes A)W^\dagger-(M\otimes I+I\otimes A)\right\|_{\rm op}
\ \geq\ \|M\|_{\rm op}. \tag{2}
```

Indeed, the top eigenvalues differ by $`\max\mathrm{spec}\,M`$ up to sign, and the bottom ones by $`\min\mathrm{spec}\,M`$ up to sign. The variational principle bounds the absolute value of either difference by the norm. Equality holds for $W=I$. Differentiating (1) at zero proves that exact transfer requires $M=0$.

For $M\ne0$ the exponentials also obey

```math
\sup_b\left\|W(I\otimes U_A(b))W^\dagger-U_M(b)\otimes U_A(b)\right\|_{\rm op}
\ \geq\ \sqrt{2}. \tag{3}
```

Choose a unit eigenvector of the right-hand generator with charge outside the spectrum of $A$. Such a charge exists at one of the two ends. On this vector the mean squared difference of the two actions over a period is 2. The cross term averages to zero by orthogonality of distinct integer frequencies. This proves (3). The result concerns the full space uniformly in the angle. It permits convergence on specified low-energy states. If an overall character is physically immaterial, allow an integer scalar shift of $M$ throughout. A nonscalar $M$ still fails.

No geometry, locality or depth assumption enters this proof. It also explains why the proof does not apply to an unlimited rotor with neither endpoint. The [rotor construction and its domain warning](https://arxiv.org/pdf/2601.04304v2#page=28) do not promise invariance of a finite angular-momentum cutoff.

## 3 · A finite cyclic circuit

Here is a separate construction adapted from the rotor charges and shear in [equations 48 and 58–69](https://arxiv.org/pdf/2601.04304v2#page=15). We give the entire phase and verify its order directly. The proof uses ordinary ordered simplicial cochains. It requires no continuum extrapolation.

### Data and statement

Take a finite closed oriented triangulated three-manifold with a total ordering of its vertices. Write $\int$ for evaluation on its signed fundamental chain. Let $d$ denote the simplicial coboundary and $\smile$ the ordered cup product using the common last and first vertex. For example

```math
(T\smile dT)_{ijkl}=T_{ij}(T_{kl}-T_{jl}+T_{jk}),\qquad i<j<k<l.
```

There are $m$ matter clocks and one auxiliary clock at every vertex, all with values in $\mathbb Z_N$ for $N\ge2$. The integer coefficients $(a_\alpha,v_\alpha)$ satisfy

$$
\sum_{\alpha=1}^m a_\alpha v_\alpha^2=0\pmod N. \tag{4}
$$

The integer cancellation of [equation 78](https://arxiv.org/pdf/2601.04304v2#page=24) suffices for every $N$. An example is three layers $(-1,3)$ and one $(3,3)$. The weaker modular condition here is sufficient for this circuit. It is no criterion for a continuum gauge theory.

Use hats for fixed lifts in $`\{0,\ldots,N-1\}`$ and $[x]=\lfloor x+1/2\rfloor$ on increasing edges, extended by orientation. Thus $[x+n]=[x]+n$ for integer $n$, including ties. For the matter configuration $s$ set

$$
R^\alpha=[d\hat s^\alpha/N],\qquad
Q(s)=\sum_\alpha a_\alpha\int R^\alpha\smile dR^\alpha .
$$

An integer change of lift adds an exact cochain to $R^\alpha$ and leaves $Q$ unchanged by Stokes. A spatially uniform shift in each layer does the same. Write $\zeta=e^{2\pi i/N}$. With $b\in\mathbb Z_N$ now a discrete step, define

$$
U_A(b)|\theta\rangle=|\theta+b\rangle,\qquad
U_M(b)|s\rangle=\zeta^{bQ(s)}|s+vb\rangle . \tag{5}
$$

The invariance of $Q$ makes these group actions. For this finite problem (1) holds exactly with the following circuit.

### Construction

Use input labels $(u,\theta)$. Form the integer edge cochains

$$
T^\alpha=\left[(d\hat u^\alpha+v_\alpha d\hat\theta)/N\right],\qquad
T_0=[d\hat\theta/N],\qquad L=\sum_\alpha a_\alpha v_\alpha T^\alpha .
$$

Define the three-cochain $D$, exponent $F$ and unitary $W$ by

```math
\begin{aligned}
D&=\sum_\alpha a_\alpha(T^\alpha-v_\alpha T_0)\smile dT^\alpha
       + dT_0\smile L,\\
F(u,\theta)&=\int\hat\theta\smile D,\\
W|u,\theta\rangle&=\zeta^{F(u,\theta)}|u+v\theta,\theta\rangle .
\end{aligned} \tag{6}
```

Thus the phase is evaluated on the input and the shear is applied second. The shear is invertible by subtraction. The phase is a product of diagonal gates, one on each tetrahedron. For fixed $m$ and bounded vertex incidence, colouring intersecting tetrahedra gives a bounded number of layers of disjoint gates independent of volume. This is a depth statement for gates of bounded support at fixed $N$. It does not bound their compilation cost as $N$ grows.

### Proof of the phase identity

First, for $s=u+v\theta$, the difference $T^\alpha-R^\alpha$ is exact. The cup product satisfies the graded Leibniz rule. Keeping its order fixed gives

$$
D-\sum_\alpha a_\alpha T^\alpha\smile dT^\alpha
=dT_0\smile L-T_0\smile dL=d(T_0\smile L).
$$

Consequently $\int D=Q(s)$ as integers. The closed-manifold assumption is used here and in the change of lift. No commutation of cup factors is assumed.

Second, shift the input $\theta$ uniformly by $b$ while holding $u$ fixed. Let $\widehat{\theta+b}=\hat\theta+\hat b-Nn$ with integer vertex cochain $n$. Then

$$
T^\alpha\longmapsto T^\alpha-v_\alpha dn,\qquad
T_0\longmapsto T_0-dn,\qquad
L\longmapsto L-\Big(\sum_\alpha a_\alpha v_\alpha^2\Big)dn.
$$

By (4) the density $D$ is unchanged modulo $N$ on **each tetrahedron**. This is stronger than equality of its integral and is needed because of the factor $\hat\theta$ in (6). It follows that

$$
F(u,\theta+b)-F(u,\theta)=bQ(s)\pmod N. \tag{7}
$$

Finally, $W^\dagger$ takes $(s,\theta)$ back to $(u,\theta)$ with the negative phase. The auxiliary shift followed by $W$ gives $(s+vb,\theta+b)$ with exponent (7). This is precisely (1) with the sign in (5).

### Independent arithmetic check

[cochain.py](cochain.py) checks incidence and orientation on the boundary of a four-simplex and a periodic triangulation of the three-torus. Its output-label oracle uses the centered residual $r=d\hat s-NR$ and computes $\int r\smile dr/N^2$ in each layer. This equals $\int R\smile dR$ by Stokes and uses no auxiliary variable. The input-label calculation uses (6).

The binary test exhausts all $2^{15}$ input configurations on the five-vertex sphere for $(1,1),(-1,1)$. Further seeded tests use $N=3,4,5,7,8$, including cancellation only modulo $N$. All 36,992 nonidentity shifts passed. Dropping the correction $dT_0\smile L$ failed 4,043 times. Reversing the phase sign failed 1,086 times. These counts concern the bosonic circuit only.

## 4 · What a fermionic decoration would require

The following conditional calculation separates the circuit order from the physical identification. Use the pairing prescription of [§3.3, equations 73–76](https://arxiv.org/pdf/2601.04304v2#page=22) as motivation. Assume each layer has local, oriented, disjoint Majorana pairs $p_\alpha(s)$ controlled by bounded neighbourhoods and unchanged under $s\mapsto s+vb$. Assume the assigned nearby vertex $j(e)$ of each pair $e$ is unchanged too. Pairings controlled solely by $dR^\alpha\bmod 2$ have this invariance. With $`\{\gamma_i,\gamma_j\}=2\delta_{ij}`$ define

```math
P_e=(1-i\gamma_e\gamma'_e)/2,\qquad K(s)=\sum_\alpha a_\alpha\sum_{e\in p_\alpha(s)}P_e .
```

For fixed $s$ the $P_e$ are commuting even projectors. Their integer eigenvalues make the following rotation independent of lifts. On the **output** labels let

```math
C(s,\theta)=\prod_\alpha\prod_{e\in p_\alpha(s)}
\exp\!\left(\frac{2\pi i}{N}a_\alpha\hat\theta_{j(e)}P_e\right),\qquad
W_f=C(W\otimes I_f).
```

All controlled rotations commute since they are diagonal in the clocks and use disjoint pairs in each configuration. For bounded incidence and a bounded number of possible local pair types they can be scheduled in bounded depth. The shift ratio is

$$
C(s+vb,\theta+b)C(s,\theta)^\dagger=\exp(2\pi i bK(s)/N).
$$

Thus $W_f$ supplies precisely this extra factor in the matter action of (5). If written as $W W'$ with the fermion identity implicit, the pre-shear control must be $W'=W^\dagger C W$, hence evaluated at $s=u+v\theta$. We use the target identity in equation 80 and specify our own rotations explicitly. This calculation verifies neither the identification of a given pairing with the desired anomalous Weyl theory nor its vortex parity or gapped dynamics. It does not assume a cancellation between the two halves of a physical particle spectrum.

## 5 · Cutting down the clocks

**An exact continuous symmetry can survive on local terms.** In the on-site description, take the Fourier basis of the auxiliary clocks with eigenvalues $\zeta^p$ under a one-step shift. Restrict each to $-r\le p\le r$ with $`2r+1<N`$. Let $P$ be the product projector. If a local Hamiltonian term commutes with the cyclic symmetry and touches at most $k$ charged clocks, its compression commutes with ordinary integer total charge whenever

```math
2kr<N.
```

Indeed, each surviving matrix element changes that charge by a multiple of $N$ of absolute value at most $2kr$. Only zero is possible. For a globally invariant sum one may first average each term over the on-site group without enlarging its support. The assertion is exact for the compressed Hamiltonian. It says nothing about how far its spectrum moves.

**The same circuit cannot in general be reused.** In fact take this proper band on every auxiliary clock and retain all matter. The projector $P$ commutes with both actions in (1), so $PWP$ intertwines their restrictions. Write $S$ for the one-step auxiliary shift on the retained space and $d_M$ for the matter dimension. If $PWP$ were invertible there, equality of traces would require

```math
d_M\mathrm{tr}\,S=\mathrm{tr}\,U_M(1)\mathrm{tr}\,S.
```

The auxiliary trace is a product of factors $\sum_{p=-r}^{r}\zeta^p$, each nonzero since $`0<2r+1<N`$. A unitary of dimension $d_M$ has trace $d_M$ only if it equals the identity. Thus for every nontrivial matter action $PWP$ is singular on the retained space. There is a unit vector in that space sent entirely outside it, so $`\|(I-P)WP\|_{\rm op}=1`$. A polar decomposition cannot restore a unitary intertwiner on these same spaces. This argument works even without the inequality $`2kr<N`$. Different source and target spaces, or a restricted set of physical states, require their own tests.

## 6 · What remains

The finite problem solved here is an identity between symmetry operators. The finite cyclic theory permits charge changes by multiples of $N$. The local cutoff above removes those changes in one description at the cost of losing the original unitary equivalence. A physical continuation would require an explicit Hamiltonian and control of the unwanted sector's gap, symmetry breaking, ground-state structure and retained light fields uniformly as the volume grows.

[Thorngren et al., §§4–5](https://arxiv.org/pdf/2601.04304v2#page=26) leave their three-dimensional gapped interface as a further problem. [Lu, Seifnashri and Shao](https://arxiv.org/pdf/2604.06307#page=7) use continuous variables with infinite local Hilbert spaces. [Lootens and Singh](https://arxiv.org/abs/2611.06880) give finite cyclic precedent and numerical tests in one spatial dimension. None of those comparisons turns the present three-dimensional symmetry calculation into a derivation of the particle content or forces of nature.
