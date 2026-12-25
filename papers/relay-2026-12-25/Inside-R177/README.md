# What can stay invisible for an entire history?

**Daniel John Murray · The Bounded Observer · R177 · Main physics research in progress**

[Formal checks](QuietSector.lean) · [Exact examples](quiet.py) · [Results](quiet.txt) · [Replay](Checks.md)

A perfect clock history can tell an observer a great deal about one specified field. Can the history also establish that only that field exists?

**No, in the classical model below.** Even access to every experiment that manipulates the metric and the clock alone can leave a second, initially quiet field undetected. Its signal speed can take any positive value up to the tensor speed at a chosen preparation. A controlled disturbance in the extra field distinguishes the laws. This is a limit on what the observer can infer from specified access.

## 1. A family with the same visible solutions

Take the ordinary positive Einstein branch in three space dimensions, signature $(-,+,+,+)$, with an affine scalar clock $T$, real fields $U_i$ for $1\le i\le n$ and a constant positive semidefinite symmetric matrix $B$ on the field labels. Define $g^{-1}(dT,dU_i)=Z_i$. In units with tensor speed one, the matter Lagrangian per invariant volume is

$$
 L=-1-\tfrac12 g^{-1}(dT,dT)-\tfrac12\sum_i g^{-1}(dU_i,dU_i)
      +\tfrac12 Z^T B Z .                                           \tag{1}
$$

A homogeneous clock with future normal rate $p>0$ and constant $U_i$ has the canonical scalar law used in R176. The construction adds field labels explicitly. It does not derive their number or assert that any of them exist. We consider smooth classical data and regular solutions where the Legendre map and evolution make sense, including a neighborhood of this background.

For **every** solution of the clock and metric problem with the $U_i$ absent, choose the $U_i$ constant. The $U_i$ field equations are divergences of currents linear in $dU$ and vanish identically. All added stress terms and the added clock current are quadratic in $dU$, hence zero. The full solution follows exactly for every $B$, even on inhomogeneous and time-dependent visible histories. There is no restriction to a single traced trajectory. This holds also with additional controls which neither couple to nor source the $U_i$, provided the controlled visible problem has a solution. In a local uniqueness regime the constant-field initial condition stays in that sector.

Thus a sequence of controls chosen from previous visible records also produces the same records at every step. An induction uses the same prescribed rule and, if randomized, the same seed. Nothing in the classical argument cancels quantum fluctuations, vacuum corrections, incoming disturbances or direct detector couplings. Those are different experiments.

## 2. Does this obey the matter condition?

In an orthonormal frame put $a=\partial_\perp T$, $b_i=\partial_\perp U_i$, $h=d_{\rm space}T$, $k_i=d_{\rm space}U_i$ and $G=BZ$, so $Z_i=-a b_i+h\cdot k_i$. In this paragraph $h$ denotes the spatial clock gradient. The momenta per volume are

$$
 q_T=a-G\cdot b,\qquad q_i=b_i-aG_i .
$$

The derivatives of the Legendre transform $H$ with respect to the momenta are $a,b_i$, and its derivatives with respect to the spatial gradients at fixed momenta are $h-\sum_i G_i k_i,\ k_i-G_i h$. Consequently

$$
 H_{q_T}H_h+\sum_i H_{q_i}H_{k_i}
 = a(h-\sum_i G_i k_i)+\sum_i b_i(k_i-G_i h)
 =q_T h+\sum_i q_i k_i .
$$

This is the normalized flux identity of the gravitational comparison. At a homogeneous clock with the other fields constant the temporal Hessian is block diagonal with blocks $1$ and $I+p^2B$, strictly positive. This gives a local Hamiltonian. There is no assertion of stability for arbitrarily large gradients or a microscopic ultraviolet completion.

## 3. A direct test that separates the laws

At the homogeneous mark the quadratic action of the extra fields has kinetic matrix $I+p^2 B$ and spatial stiffness $I$. There is no linear mixing with the metric or $T$ about $dU=0$. Freezing coefficients gives the principal wave equation

```math
 (I+p^2B)\,\partial_\perp^2\delta U=\Delta\delta U,\qquad
 D=(I+p^2 B)^{-1}.
```

The eigenvalues of $D$ are squared speed ratios to the tensor cone. These ratios do not require an external time convention. For one extra field and any target $`0<d\le1`$ at a fixed $p$, choose

```math
 B=\frac{1-d}{d\,p^2}.
```

At $p=2$, $B=0$ and $B=3/4$ give **the same visible histories** and extra-field speeds one and one half. Perturbing that field breaks the agreement. The second model also predicts $d=4/7$ at $p=1$. More generally $(d^{-1}-1)/p^2$ must stay constant if (1) uses a constant one-field coupling. Testing that statement requires measuring the excited field at more than one background value. The speed is measured relative to a tensor wave in each case. The clock's own scalar channel has the canonical response in both examples.

At a fixed state the only inferred coupling without independent calibration of $p$ is $p^2B$. Knowing the visible dynamics on the symmetric sector cannot bound the count of extra fields in this family. A change in their number changes the underlying model, which is exactly the freedom this example tests.

## 4. How much extra access suffices?

Suppose the field space is known to have dimension $n$, with a calibrated inner product and full control over initial spatial curvature of the field profiles. At one background a probe with label vector $z$ imposes the initial Laplacian proportional to $z$ and zero initial time derivative. Assume the leading acceleration can be read in **every** label relative to the same spatial and tensor calibration. The ideal observation is $Dz$. This is an instantaneous linearized protocol. Reading an entire free trajectory or multiple spectral moments of one pulse can convey more.

**Full vector observations.** At most $n$ basis inputs determine $D$, hence $p^2 B=D^{-1}-I$. In the worst case fewer independent directions cannot suffice, even adaptively. Run the protocol against $D=I$. If all queried vectors span a proper subspace, choose a unit vector $u$ orthogonal to it. For any $`0<b<1`$ the operator

$$
 D'=I-buu^T,\qquad p^2B'=\frac{b}{1-b}uu^T
$$

agrees on every query and changes the response along $u$. It gives the same answers in order, so the same adaptive inputs are selected. With a constant $B'$ annihilating a fixed accessible subspace, even nonlinear histories confined to that subspace agree with the free theory. The quartic term and all its first variations vanish there.

**One projected number per input.** If the instrument sees just $z^TDz$, basis vectors and all pairwise sums suffice by polarization. The worst case needs $n(n+1)/2$ such exact numbers. Run a protocol with fewer against $D=I/2$. The linear functionals $D\mapsto z^TDz$ have a common nonzero symmetric null direction $L$. Both $I/2\pm\epsilon L$ are strictly between zero and one for small positive $\epsilon$, so both occur in the family. They give the same adaptive readings. This proves sharpness in the specified protocol. It makes no estimate of trials, robustness or cost of realizing the probes.

**What this changes.** The R176 reconstruction on an interval is conditional on its field content and clock calibration. No increase in the length or temporal resolution of a visible history can replace the missing variation in this example. The next physical question is which fields a clock, source and detector built from the same matter can actually excite and read, and whether unavoidable fluctuations supply access outside the classical sector. A formal proof that all of nature has been reconstructed cannot assume that access for free.
