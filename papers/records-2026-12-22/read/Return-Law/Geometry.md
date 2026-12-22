[All studies](../../ORDER.md) · [Original source](../../collection/Return-Law/Geometry.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Why extra channels cannot shorten a calibrated turn

[Guide](README.md) · [Second proof](Return.md) · [Earlier model](../Area-Detector/Transfer.md) · [Checks](../../collection/Return-Law/geometry.py) · [Results](../../collection/Return-Law/geometry.txt)

Suppose a receiver has to recover its original calibration after the signal changes direction. Let the experiment use any finite number of auxiliary fields. Even if **only the selected receiver direction** has to return, its leading response cannot turn through a right angle more cheaply than in the two-field example. There is also an exact price for limiting the largest intermediate change in sensitivity.

## 1. What must return?

Use the positive quadratic kinetic class and area clock in [chapter 24](../Area-Detector/Transfer.md). In a frame normalized by the initial kinetic matrix, let $U$ be the direct wavefront propagator and $C=U^T$. Write $s=\log(t/t_0)$, $S=\log T$. The model gives

```math
 C(0)=I,\qquad \frac{dC}{ds}=A(s)C,\qquad A^T=A,\qquad
 \|A\|_{\rm op}\le 1/2,\qquad C^TC=M^{-1}.
```

The bound follows from imposing the dominant energy condition on the sector at every gradient. Conversely such a path defines a positive $M=(C^TC)^{-1}$, and differentiation verifies the same transport and order conditions. Use accumulated cost $`\tau=\int_0^s\|A(v)\|_{\rm op}dv`$ and terminal cost $\ell\le S/2$. Absorb the change of speed in the generator. Below primes differentiate in $\tau$ and $`\|A(\tau)\|_{\rm op}\le1`$. Intervals of zero speed leave the solution fixed. Equivalently integrate the original equation with respect to the cost measure and use $`A/\|A\|`$ wherever the speed is positive. This gives an absolutely continuous path in the new parameter.

Write $`C_*=C(\ell)`$. Fix a real unit output $b$. We impose

```math
 C_* b=C_*^{-T}b,\quad\text{equivalently}\quad M_* b=b .
```

This is weaker than calibration of the whole matrix. It is stronger than just measuring $`|C_* b|=1`$, which leaves the cross terms with other outputs unconstrained. Under this condition $`a=C_*b`$ is a unit vector. Its angle from $b$ is $\theta=\arccos(b^Ta)\in[0,\pi]$.

**Sharp cost.** Every such experiment satisfies
$$
 \boxed{\ell\ge g(\theta)=\sqrt{\theta(2\pi+\theta)}} .
$$
For any orthogonal unit input $v$ the normalized response is $|v^Ta|$, bounded by $`\sin(\min\{\pi/2,\sqrt{\pi^2+\ell^2}-\pi\})`$. Complete alignment thus needs $S\ge2g(\pi/2)=\pi\sqrt5$. Section 3 constructs equality using only two fields, even with full return. These statements concern the direct front in the specified model. They make no assumption of high fidelity at finite signal strength.

## 2. A vector and its reciprocal

Follow the same direction by both transport laws,
$$
 x=Cb,\qquad y=C^{-T}b,\qquad p=(x+y)/2,\qquad q=(x-y)/2 .
$$
Symmetry of the generator gives $x'=Ax$, $y'=-Ay$, hence $p'=Aq$ and $q'=Ap$. Since $x^Ty=1$, the difference $|p|^2-|q|^2$ stays one. Put $r=\mathrm{arsinh}|q|$ and $d=p/\cosh r$. Then $|d|=1$ and

```math
  \sinh^2r\,(r')^2+\cosh^2r\,|d'|^2=|p'|^2\le\sinh^2r.
```

Thus $|r'|\le1$ and $|d'|\le\tanh r\sqrt{1-(r')^2}$ almost everywhere. At zeros of $r$ one has $p'=0$, and $r'=0$ almost everywhere on that level set. All these functions are absolutely continuous. The difference of squares and the hyperbolic functions arise from the reciprocal transports, independently of the number of fields.

Both endpoints have $r=0$, while $d$ joins $b$ to $a$. Write $R=\max r$. If $R=0$ then $p$ is constant. Otherwise set $\mu=\coth R$ and $f(u)=\sqrt{1-\mu^2\tanh^2u}$ for $0\le u\le R$. Cauchy–Schwarz gives
$$
 1\ge\mu |d'|+f(r)|r'|.
$$
The spherical length of $d$ is at least $\theta$. The primitive of $f$ evaluated along $r$ has to rise to its maximum and then come back. Integration gives

```math
 \ell\ge \mu\theta+2\int_0^R f(v)\,dv
       =(\pi+\theta)\mu-\pi\sqrt{\mu^2-1}.
```

For the integral set $\mu\tanh v=\sin z$. It becomes

```math
 \mu\int_0^{\pi/2}\frac{\cos^2 z}{\mu^2-\sin^2 z}\,dz
 =\frac\pi2(\mu-\sqrt{\mu^2-1}),
```

using $w=\tan z$ in the simple denominator integral. Equivalently
$$
 \ell\ge F_\theta(R)=\theta\coth R+\pi\tanh(R/2).
$$
For $\theta>0$ its derivative is $[\pi(\cosh R-1)-\theta]/\sinh^2R$. Its unique minimum occurs at $`R_*= \mathrm{arcosh}(1+\theta/\pi)`$ and equals $`\pi\sinh R_*=g(\theta)`$. In particular the right-angle path of minimum cost has $\max |q|=\sqrt5/2$.

## 3. The exact cost with a finite sensitivity range

Suppose the eigenvalues of $M$ must stay in $[1/B,B]$ throughout, $B>1$. The singular values of $C$ then lie between $B^{-1/2}$ and $B^{1/2}$. In a singular value decomposition the half-difference $(C-C^{-T})/2$ has the same two frames with diagonal entries $(\sigma-\sigma^{-1})/2$. Thus $r\le R_c=(\log B)/2$. For $\theta>0$ the sharp answer is

```math
 \boxed{\ell_{\min}(\theta,B)=F_\theta\big(\min\{R_*,R_c\}\big).}
```

The lower bound follows from §2. At a right angle the uncapped optimum requires $B\ge(7+3\sqrt5)/2$. A cap of four gives $\ell_{\min}=7\pi/6$, hence $T\ge e^{7\pi/3}$. The case $B=1$ forces $M=I$ throughout and only zero angle is possible.

Here is a construction proving sharpness. Put $`R=\min\{R_*,R_c\}`$, $\mu=\coth R$, $\nu=\sqrt{\mu^2-1}$. Rise from zero to $R$ with $\sinh r=\sin(\nu\tau)/\nu$ on $0\le\tau\le\pi/(2\nu)$. Hold at $R$ for time $h=\mu[\theta-\pi(\cosh R-1)]\ge0$ and descend by reflection of the rise. Define
$$
 \beta'=\mu\tanh^2 r,\quad \beta(0)=0,\quad
 \gamma=\mu\tau,\qquad
 \cos\varphi=r',\quad \sin\varphi=\mu\tanh r,\quad 0\le\varphi\le\pi.
$$
On the two moving legs $\varphi'=\mu/\cosh^2 r$ and on the hold $\varphi=\pi/2$. Thus $\beta+\varphi$ advances by $\mu$ per unit cost on the legs. Together they contribute $\pi(\mu/\nu-1)=\pi(\cosh R-1)$ to $\beta$, and the hold adds $h/\mu$. The total angle is $\theta$ and the duration $\pi/\nu+h=F_\theta(R)$.

Let $Q_\alpha$ be a planar rotation and $D=\mathrm{diag}(1,-1)$. Use the two-by-two matrices

```math
 P=\cosh r\,Q_\beta,\quad N=\sinh r\,D Q_{-\gamma},\quad
 A=D Q_{-(\gamma+\beta+\varphi)},\qquad C=P+N .
```

Since $D Q_\alpha=Q_{-\alpha}D$, $A$ is a symmetric involution. Differentiation gives $P'=AN$, $N'=AP$. Hence $C'=AC$, $C^{-T}=P-N$ and the singular values of $C$ are $e^{\pm r}$, since $Q_{-\beta}D Q_{-\gamma}$ is a reflection. The path ends at $Q_\theta$. Taking $\tau=s/2$ gives an admissible physical path. The generator is continuous and piecewise smooth, including where the hold occurs. All other channels can be left at rest.

The same capped formula holds for any target $O\in SO(n)$ with $\theta$ its largest principal rotation angle in magnitude. Resolve $O$ by an orthogonal basis change into real rotation blocks and fixed directions, pairing any $-1$ eigenvalues. A vector in the largest-angle block gives the lower bound. Run all the block constructions concurrently, slowing the shorter ones by a constant time rescaling. This respects both the operator norm and the spectral cap. Negative angles follow by reflection.

## 4. Equality in the unrestricted bound

The following classification is for **full** terminal return $`C_*=O`$ orthogonal, $0<\theta\le\pi$ and $\ell=g(\theta)$. We use the accumulated-cost clock. On the subspace needed for $b$, the generator is a fixed orthogonal change of basis of one or two identical rotating two-dimensional blocks,
$$
 Q_{\mu\tau}\mathrm{diag}(1,-1)Q_{-\mu\tau},\qquad
 \mu=(\pi+\theta)/\ell .
$$
The orthogonal complement can evolve independently with operator norm at most one and orthogonal endpoint. Conversely these blocks give a turn through $\theta$ on every vector in their sum. A zero-cost interval in the original time leaves the result unchanged. Equality in the physical area bound requires full permitted speed almost everywhere.

**The common scalar trajectory.** Equality in §2 forces $`R=R_*`$, so $`\mu=\coth R_*`$. At almost every time with $r>0$ it forces $|r'|=f(r)$ and $|d'|=\mu\tanh^2r$. No positive time can be spent at $r=0$ since the cost inequality would be strict there. Equality of the total variation of the primitive forces one monotone ascent and one monotone descent. Each leg takes $\pi/(2\sqrt{\mu^2-1})$ by the substitution for $\sinh r$ in §3. These legs exhaust $\ell$, leaving zero dwell time. Thus the trajectory is the one in §3 with $h=0$. The spherical path has minimal length $\theta$, so $`d=\cos\beta\, b+\sin\beta\,e`$ on a great circle, $e$ unit perpendicular to $b$. At antipodal endpoints there may at first appear to be a choice of $e$.

**Shifting the start.** Extend the solution by $C(\tau+\ell)=O C(\tau)$, with $A(\tau+\ell)=O A(\tau)O^T$. Every segment $C(\tau) C(u)^{-1}$ starting at $u$ ends at $O$ after the same cost. Apply the preceding equality description on that segment, with the same $b$. Write $v=\tau-u$, and call the possibly start-dependent great-circle tangent $e_u$. Put
$$
 m_u=\cos(\mu v)b+\sin(\mu v)e_u,\qquad
 n_u=-\sin(\mu v)b+\cos(\mu v)e_u .
$$
On the open segment the corresponding half-sum has derivative $`p'=\sinh r\,m_u`$ since $\beta+\varphi=\mu v$. The equality $|Aq|=|q|$ for a symmetric contraction implies $A^2 q=q$. Thus $A^2 m_u=m_u$ and
$$
 A m_u=q/\sinh r,\qquad (A m_u)'=-\mu A n_u .
$$
For the derivative use $q'=A p$ and $`p=\cosh r(r' m_u-\mu\tanh r\,n_u)`$. The first identity gives a locally absolutely continuous representative for $A m_u$ even when the generator was only measurable.

Take two starts $u,w$ with overlapping open segments. Differentiate $\langle A m_u,A m_w\rangle=\langle m_u,m_w\rangle$ on the overlap. Since $A^2 m_i=m_i$ almost everywhere and $m_i'=\mu n_i$, the two sides have opposite derivatives. Therefore

```math
 0=\langle n_u,m_w\rangle+\langle m_u,n_w\rangle
   =\sin(\mu(2\tau-u-w))\,(\langle e_u,e_w\rangle-1).
```

The sine cannot vanish throughout an open interval. This forces $e_u=e_w$, also for a half-turn. Chaining overlapping segments gives one fixed $e$.

**The invariant space.** Let $B$ have columns $b,e$, and $J=Q_{\pi/2}$. Two different starts with $\mu(u-w)$ not a multiple of $\pi$ give a basis $m_u,m_w$ of the same plane. On their overlap $AB$ has a locally absolutely continuous representative. Differentiating on these two vectors gives $(AB)'=-2\mu ABJ$. Such overlaps cover the time axis. By uniqueness and agreement almost everywhere, $AB=D_1 Q_{-2\mu\tau}$ for a fixed isometric two-column map $D_1$. Since $A^2B=B$, also $A D_1=B Q_{2\mu\tau}$. The sum of the column spaces of $B,D_1$ is invariant and has dimension at most four.

On that sum the last two formulas give $A=\cos(2\mu\tau)H+\sin(2\mu\tau)N_1$ with constant symmetric matrices. Indeed any two times of validity with independent coefficient rows recover these matrices by linear combination. As $A^2=I$ there, the coefficients satisfy $H^2=N_1^2=I$ and $HN_1=-N_1H$. Pairing an orthonormal basis of the positive eigenspace of $H$ with its image under $N_1$ gives the claimed two-dimensional blocks. In each block the evolution is $Q_{\mu\tau}\exp[\tau(\mathrm{diag}(1,-1)-\mu J)]$. The matrix in the exponential squares to $(1-\mu^2)I$ and $`\sqrt{\mu^2-1}\,\ell=\pi`$, yielding endpoint $Q_\theta$. This proves necessity and sufficiency on the active subspace.

## 5. Imperfect return and excess cost

First allow arbitrary terminal $`C_*`$. Let $`r_f=\mathrm{arsinh}(|C_*b-C_*^{-T}b|/2)`$ and $`\theta_x=\angle(b,C_*b)`$. The descent term in §2 loses at most $\int_0^{r_f} f(v)dv\le r_f$. For $\theta_p=\angle(b,p(\ell))$ we get $g(\theta_p)\le\ell+r_f$. The endpoint $x=p+q$ lies in the ball of radius $|q|<|p|$ around $p$. The largest angle from $p$ is the angle of a tangent to the ball, $\arcsin(\tanh r_f)$. Consequently

```math
 \theta_x\le \min\left\{\pi,\,\ell,\,
 \sqrt{\pi^2+(\ell+r_f)^2}-\pi+\arcsin(\tanh r_f)\right\}.
```

The separate bound $\ell$ follows by normalizing $x'=Ax$. The same result bounds the normalized response to an orthogonal input via the sine of the smaller of this angle bound and $\pi/2$. If all final kinetic eigenvalues lie in $[e^{-\epsilon},e^\epsilon]$, one may use $\epsilon/2$ in place of $r_f$ by §3. This works without a bound on the rest of the trajectory. If the angle and calibration are estimated from finite pulses, the separate propagation, timing and measurement errors must still be accounted for. For example at $T=e^{2\pi}$ and $\epsilon=0.10$ the bound on the response is below $0.984$ even though additional fields and an imperfect reset are allowed.

There is also a quantitative statement for exact return and small excess cost $\eta=\ell-g(\theta)$. In §2 take $R>0$ and put $z=|d'|/\tanh r$ where $r>0$, zero elsewhere. Then

```math
 F_\theta(R)-g(\theta)\le\eta,\qquad
 \int_0^\ell |d'|\,d\tau-\theta\le\eta/\mu ,
```

$$
 \int_0^\ell \left[(|r'|-f(r))^2+(z-\mu\tanh r)^2\right]d\tau\le 2\eta.
$$
Indeed the vector $(|r'|,z)$ has norm at most one and $(f(r),\mu\tanh r)$ has norm one. Half their squared distance is bounded by the pointwise slack in the cost inequality. All discarded terms in §2 are nonnegative. These estimates control a scalar excursion and directional speeds. They do not assert operator-norm closeness of unobserved channels to a particular optimal path.

The [replay](../../collection/Return-Law/geometry.txt) checks the radial integral, exact and capped controls, the two-block realization, and return-error inequalities for finite products in several dimensions. The checks illustrate the written proof. No experimental observation or unique physical material law is inferred.

