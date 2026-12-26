# Which interaction can a record reveal?

**Daniel John Murray · The Bounded Observer · R206 · 26 December 2026**

[Guide](README.md) · [Record threshold](Records.md) · [Energy of discrimination](Energy.md) · [Local control](Local.md)

## 1 · A family with an actual scattering theory

Put $B_v(z)=(\sinh z-iv)/(\sinh z+iv)$ for any $v>0$. It has unit modulus on the real line and satisfies $B_v(-z)=1/B_v(z)$, $B_v(i\pi-z)=B_v(z)$ and $B_v(0)=-1$. For real $r\ge0$,

$$
 B_v(r)=-\exp(i t_v(r)),\qquad t_v(r)=2\arctan(\sinh r/v).
$$

It is bounded and analytic on $`-\kappa<\mathrm{Im}\,z<\pi+\kappa`$ for $0<\kappa<\arcsin(\min(v,1))$. A pole requires $\sinh x\cos y=0$ and $\cosh x\sin y=-v$ for $z=x+iy$. For $x=0$ these are excluded by the strip margin. For $\cos y=0$ the only interior choice is $y=\pi/2$, with positive sine. At large $|x|$ convergence to one is uniform. For real rapidity and $`0<v\le1`$,

```math
 |B'_v(r)|=2v\cosh r/(v^2+\sinh^2 r)\le 2/v .
```

Take two self-conjugate equal-mass species. Choose $`0<a,b\le1`$ and set

$$
 d(r)=-B_b(r)^2,\qquad c(r)=B_a(r) B_b(r)^2.
$$

For equal species take $\omega_{ij}=d$ and for different species take $\omega_{ij}=c$. In exchange convention take the flip times these coefficients. It is $-F$ at zero. A common Lipschitz constant is $2/a+4/b$. Multiplying every coefficient by $B_A^2$ for **any** $A>0$ preserves the analytic class and the value at zero.

Use the trivial and sign representations of the two-element group. They are inequivalent, one dimensional and real. The flip with symmetric diagonal phases commutes with simultaneous action of this symmetry and conserves mass. The phases satisfy $\omega_{ij}(i\pi+r)=1/\omega_{ij}(r)$ on the real axis. See [Alazzawi and Lechner, §2.1](https://arxiv.org/pdf/1608.02359#page=4). Their [Eqs. 5.10–5.11, Proposition 5.4 and Theorem 5.3](https://arxiv.org/pdf/1608.02359#page=37) give the diagonal construction and nuclearity with these hypotheses. [Theorem 3.4](https://arxiv.org/pdf/1608.02359#page=15) supplies cyclic local regions of sufficiently large size. In the ordinary ordered momentum representation for asymptotic states the exchange flips cancel the reordering. The scattering operation multiplies by one $\omega_{ij}(|u_i-u_j|)$ per unordered pair of particles, with $i,j$ indexing their species and $u$ their rapidities. See [Lechner and Schützenhofer, Theorem 5.3, Eqs. 5.9–5.11](https://arxiv.org/pdf/1208.2366#page=20). For the single scalar $B_a$ in [Pairs](Pairs.md) see [Lechner, Eq. 3.25](https://arxiv.org/pdf/math-ph/0601022#page=10) and [Theorem 6.3](https://arxiv.org/pdf/math-ph/0601022#page=35).

We allow operations of the full local field algebra, treating the two-element symmetry as global. Restricting every device to a fixed-point algebra can forbid the relative label preparations. A suitable physical reference would then need justification. [Local](Local.md) specifies the control assumptions. Factorization, the mass shell, locality, the symmetry and the dimension of spacetime are inputs. Bounded observation alone has not selected them.

## 2 · Exactly what labels miss

Fix all incoming and outgoing calibrations. Consider effects that act on the label and any spectator memory at each configuration of particle number and ordered momenta, with no interference between distinct configurations. Counting outgoing momenta jointly with labels is allowed. For one pass, two diagonal scattering laws give the same probabilities for **every** preparation and such effect if and only if their two-body coefficients differ by a single phase function common to all labels.

**Proof.** A common multiplier per pair produces a unit scalar on each configuration. It commutes with every allowed effect and cancels out. This works even for coherences among labels or entanglement with memory. Conversely restrict to two particles at any chosen nonzero rapidity difference. Compare any two label assignments by putting equal amplitude on them and measuring their real and imaginary interference. This measures the ratio of their coefficients. Use narrow normalized packets and continuity for the point value. Equality of all ratios leaves only a common phase at that separation. Continuity covers the endpoint. This assumes joint access to the two label systems in the converse. The cancellation holds even with separate access.

Thus $b$ is invisible to all these statistics, including the optimal threshold in [Records](Records.md), at every energy. For $`r_c=\mathrm{arsinh}\,1`$, the two eigenvalues $d,c$ of the ordered two-particle matrix each have multiplicity two. The ratio $c/d=e^{it_a(r_c)}$ is nonreal, so the same unordered spectrum for fixed $a$ cannot be obtained by swapping them. Since $d(r_c)=-e^{-4i\arctan b}$ is injective on $`0<b\le1`$, different $b$ cannot be removed by conjugating both incoming and outgoing spaces with a common one-particle basis change.

## 3 · One reader, two velocity alternatives

In this family even a single fixed source label suffices. For a logical qubit proportional to $(1,z)$, $|z|=1$, the normalized projections onto $(1,1)$ and $(1,i)$ give probabilities $`(1+\mathrm{Re}\,z)/2`$ and $`(1+\mathrm{Im}\,z)/2`$ on separate trials.

* Place the source near $r_c$ and the reader near zero in an equal superposition of labels, equal to the source first. Then $z=c(r_c)/d(r_c)=e^{2i\arctan(1/a)}$. The real projection gives $p=a^2/(1+a^2)$, so $a=\sqrt{p/(1-p)}$.
* Keep both labels equal. Prepare **one particle** in the reader in a superposition of two slower packets. One is just below the source, the other near zero. The two gaps approach zero and $r_c$. Then $z=d(r_c)/d(0)=e^{-4i\arctan b}$. The real projection gives $p=((1-b^2)/(1+b^2))^2$, so $b=\sqrt{(1-\sqrt p)/(1+\sqrt p)}$. This comparison uses a fixed particle count throughout.

The second reading mixes different momenta. A measurement of which packet arrived destroys the required interference. The ideal scalar endpoint $d(0)=-1$ provides a known reference. Two quadratures stabilize inversion. For $b,b'$ in the given interval,

$$
 |z_b-z_{b'}|=2\sin(2|\arctan b-\arctan b'|)\ge(4/\pi)|b-b'|.
$$

This follows from the chord bound for sine and the derivative of arctangent. If each gap is within $\delta$ of its reference, the outgoing state differs from the specified limiting vector by at most $(2/a+4/b)\delta$ in norm. Each binary probability changes by at most this much, plus preparation and readout errors. A uniform width prescription requires known positive lower bounds on the parameters. Disjoint packet supports inside one reader interval are enough by [Local](Local.md). The required region can be very large. The phases of the incoming branches and of the detector must be calibrated in one convention.

The same two-velocity experiment recovers any continuous phase coefficient relative to its value at zero by scanning the far separation and recording both quadratures with the labels held fixed. A known zero-gap sign then identifies that coefficient. This is an ideal identification procedure with an externally supplied choice of preparations and effects. It does not prove that an unknown apparatus can calibrate itself. [Energy](Energy.md) shows why even exact identifiability does not imply uniform experimental access.
