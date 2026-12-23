# A bound on the record inside the expanding branch

[Hamiltonian and definitions](Branch.md) · [Exact arithmetic](joint.py) · [Results](joint.txt) · [Scalar inequalities](Branch.lean) · [Checks](Checks.md)

Let $s\ge1$ be an integer, $J=\sqrt{\mathcal A}=10^{52}s^{18}$. We compare the exact solution with one trial path, before taking any probabilities. Terms containing the direct pulse can be large even when the sign of the answer is fixed. The proof keeps that pulse in the trial and uses its **actual action on that state**.

## 1. Trial path and projection

Start with the [order-eight compact orbital path](Base/Contact/README.md) on each line, taking the exterior product within that guide. Use the reference register operations of [the guide](Base/Guide/README.md) on rank two and the exact free scalar with its ideal signed drives at $`0<k\le\Lambda`$. Its initial Gaussian would reach the fixed reference vacuum at $z=1$ under free flight. The signed drives include the full profile products, direct terms and spatial self contacts of [the wave calculation](Base/Wave/README.md). The trial includes the free phases of the three static slots and the frame rest mass. The reference controls perform the spin gates only. Write this norm-at-most-one path as $\Phi$. At the endpoints its norm is one. The final error projection $Q$ satisfies

```math
 \|Q\Phi_f\|^2<1-0.99952569
```

by the [wave bound](Field/README.md). This is for either input sign. The sectors with opposite receiver labels remain orthogonal when applying an operator on the field and orbital factors alone.

Use $\varphi=P\Phi$ as the trial in the projected system. At launch take the normalized projection of the compact initial state, also projecting the orbitals to the instantaneous positive-energy band. Those launch projections commute. For a unit vector $v$ and projection $T$ with nonzero image, $`\|Tv/\|Tv\|-v\|\le2\|(1-T)v\|`$. Thus the initial mismatch relative to $P\Phi_i$ is bounded by twice the positive-band tail plus twice the $P$ tail. By the [packet recursion](Base/Contact/README.md), the positive preparation and integrated free orbital defect together cost less than $1.74\times10^{-8}/s$. Every positive inverse power of $M$ decreases at least this fast. The normalization denominator improves.

### Band leakage

The [orbital bound](Spread/README.md) gives at most $2.9\times10^{-71}s^{-30}$ in discarded vector norm. Indeed the margin $B-5M/4$ grows at least as $s^{12}$ and the weakest decay in the bound is the power $-5/2$. A finite tensor product of band projections on each wedge replaces one orbital at a time with contraction on the others. No orthogonality at encounters is needed.

There are $d<3\times10^{14}s^3$ real field modes by the enclosing cube. Let $\mathcal N$ count in the fixed $z=1$ basis. On each normalized reference field branch,

```math
 \|(\mathcal N+1)^{30}\psi\|\le(10^{18}s^3)^{30}.
```

Here are details for the change of oscillator basis. The [mode equation](Base/Wave/README.md) for $(g,p/C)$ with $p=v\dot g/k$ is a rotation with nonnegative damping on its second component, $C=va$ increasing. The initial condition at $z=1$ is $(1,-i)$. Forward, each component has modulus at most one by taking any real phase projection. Backward the real projection grows by at most $C_0/C<2$. Consequently $|g|,|p|/C_0\le4$ on the full interval since $C<3$, $C_0>1$. In the free Heisenberg picture the annihilator in the fixed basis has coefficients $(g+i p/C_0)/2$ and $(\bar g+i\bar p/C_0)/2$ of modulus at most four. It transforms by pairs after changing to traveling modes. The trial field vector is free propagation of a coherent state with displacement norm below 7000. Conjugating the number operator by that propagation and displacement gives the sum of squares of transformed annihilators, each linear plus a scalar. The displacement vector in these annihilators has norm below $8\cdot7000$.

On number sectors at most $r$ the transformed number plus one has quadratic form at most $1+3(16r+16(r+d)+(8\cdot7000)^2)$. It changes occupation by at most two. To bound the operator from $\le r$ into $\le r+2$, use the positive compression at $r+2$. For $r+2\le60$ the bound is below $10^{18}s^3$. Iterate thirty times on vacuum. The number tail above $N$ is therefore at most $10^{-240}s^{-30}$ per branch. Allow a factor two and put

```math
 \epsilon=(2.9\times10^{-71}+2\times10^{-240})s^{-30},\quad
 \|(1-P)\Phi\|\le\epsilon .
```

Field momentum commutes with this cutoff, including simultaneous free evolution of opposite wave vectors.

## 2. Norms for the functional calculus

All pulse estimates below are uniform in the comparison time. Write $x=R/h^2$, $F=R/(2hK)$, $D=\mathcal A v h^2$. Use the following bounds,

```math
 \|x\|_\infty\le2\times10^5/J,\quad
 \|\bar x\|\le 51/J,\quad
 \|J F\|_\infty<4\times10^5,\quad
 \|\nabla(JF)\|_{\rm sum}<4\times10^{15},\quad
 \|\Delta(JF)\|_{\rm sum}<6\times10^{24}.
```

The last two norms sum each scalar profile's normalized spatial $L^2$ norm times the operator norm of its label, *after* taking the derivative. They control noncommuting products by Cauchy–Schwarz. Occupancy on one wire costs at most four. For $x$ use the [absolute profile sums](Base/Local/README.md) of 3503 and $1.4\times10^7$, with strengths $23.5$ and $1/200000$. For the mean use the partition of a nonnegative profile of mean one and the zero integral of every receiver patch. For $JF$ the factor apart from strength and pulse is $(v+2)/24\le1$. For a sender patch the absolute Laplacian is below $2500(1.4\times10^7)$ by the receiver definition. For the receiver use $5\times10^{25}$ from [the derivative bounds](Base/Mobile.md). Integration by parts bounds the squared gradient norm by the product of the profile and Laplacian bounds. This gives gradient caps $2\times10^7$ and $3\times10^{16}$. Sum over 4,913 sites with the weights above. During controls, disjoint from the signals, the integrated register norm count is below 60,000, the normalized gate profile is below $140\cdot8$, and $JF$ carries the additional factor $\pi(v+2)/(12J)$. The [gate profile moments](Base/budget.txt) give $`\|\Delta C\|_2<5\times10^{11}`$ and $\sup C<121\times10^6$.

The field term satisfies $H_\chi\le13\Lambda(\mathcal N+d/2)$ in quadratic form. Compare kinetic and potential pieces mode by mode with the fixed oscillator of coefficient $C_0$ using $C_0/v$ and $v a^2/C_0$. Compression up to $N+2$ thus gives a bound $2\times10^{33}s^5$, also valid across the cutoff because the quadratic operator moves at most two levels. The guide generator has norm below $10^{33}s^{12}$ on its band. With $|P_{\rm g}+P_\chi|\le34384B+N\Lambda$, the frame energy is below $10^{33}s^{12}$.

For the material term put $r=2\times10^5/J$. Pointwise $`\|Y-I\|\le r`$ and $`\|Y-I-x/2\|\le r^2/2`$ by rationalization. Thus

```math
 \big\|\mathrm{Var}(Y)-(\langle x^2\rangle-\bar x^2)/4\big\|\le4r^3 .
```

Subtract the two squares in each part of the variance and bound by the sum of norms times the norm of the difference. Also $`\|\mathrm{Var}(Y)\|\le4r^2`$. The nonlinear part after $D\bar x$ therefore costs at most $3\times10^{12}$ in operator norm. The spatial gradient term costs less than $3\times10^{32}$. The linear signal and gate field term has coefficient square-sum norm at most $13\cdot6\times10^{24}<10^{26}$ in the fixed basis by the field normalization $1/\sqrt{4\mathcal A C_0 k}$, Parseval and the profile sum bound. Creation and annihilation together cost below $5\times10^{39}s^2$ on the band through $N+2$.

For the load put $E=10^5B=10^{33}s^{12}$. On the band each guide energy, longitudinal pressure and momentum coefficient after removing the smoothing and dilution has norm below $2B$. The total coefficient cap is $E$, using the common [guide matrices](Base/Guide/README.md). The [load field estimate](Base/Recorder.md) gives at most $5\cdot142 E/J$ in coefficient square-sum norm in the fixed basis. Hence the linear load drive between the indicated number sectors has norm less than one. The remaining load contacts are bounded below in §3.

Consequently $`\|H\|,|d_*|\le L=1100J<D/2`$, where $`d_*`$ is the direct sender eigenvalue on the compact trial during its pulse and zero otherwise. Explicitly $`d_*=(23.5/2)J v h^2 f(z-1)t`$ with sender sign $t$. On that trial the receiver has zero direct signal mean and every active occupancy takes its desired value. The gate direct energy is bounded by $18\pi\cdot140\cdot8\cdot60000$. Dropping just the sender eigenvalue leaves

```math
 \|(H-d_*)\varphi\|\le10^{40}s^{12}.
```

In this last bound one must include a leakage term of at most $2L\epsilon$ for the direct pulse, since the compact support assertion holds before projection. The estimate uses the scalar $`d_*`$ separately for each definite classical sign. We never assume that the large generator vanishes on arbitrary states.

## 3. Compare the exact generator on that path

For scalar $\lambda\ge-D$ put $g=2D(\sqrt{1+\lambda/D}-1)$. The [algebra](Branch.lean) gives $g=\lambda-g^2/(4D)$, $|g|\le2|\lambda|$, and
$$
 g-\lambda+\lambda^2/(4D)=g^2(\lambda+g)/(16D^2).
$$
Thus the spectral theorem gives a shifted estimate valid even when $H$ and individual pulses fail to commute,

```math
 \big\|[G_D(H)-H+d_*^2/(4D)]\varphi\big\|
 \le\frac{3L^3}{4D^2}+\frac{L}{2D}\|(H-d_*)\varphi\|.
```

Here only $`d_*`$ is a scalar. The two terms decrease at least as $s^{-18}$ and $s^{-6}$, respectively. Their sum at $s=1$ is below $5.51\times10^{-10}$.

On the unprojected trial the removed mean square $`d_*^2/(4D)`$ is exactly the signal contact $D\bar x^2/4$ during the signal windows. The spatial variance supplies the rest of $D\langle x^2\rangle/4$. The gradient term already has its full profile. The net reference therefore contains precisely the signed wave Hamiltonian and contacts. The cubic difference is bounded at all times by $4D r^3$, including controls. During gates $`d_*=0`$ and the remaining quadratic spatial variance is bounded above by the full averaged square.

Here are the other comparison terms. Time integrals below are in $\tau$ and use $\Delta\tau<1$ unless stated otherwise.

* **Body.** Use $\sqrt{m^2+q^2/b^2}-m\le q^2/(2m b^2)$. The projections commute with the combined momentum. Its [second-power norm](Spread/README.md) including the [wave](Field/README.md) is below $5.31\times10^{14}$ on the trial. All orbital derivative bounds improve or stay fixed with $s$, and the wave estimate is uniform. The conformal duration $\int d\tau/b<0.44$ yields $1.1682\times10^{-10}s^{-4}$.
* **Load on the field.** Evaluate the projected load coefficients on the trial with the field still in full coherent branches. They have the same norm bounds on the projected guide factor. Relative to the free-propagated field, use $|g_k|<2$ and the [coherent estimate](Base/Recorder.md) $5\cdot142(1+2\cdot7000)E/J$. A contraction on the output is harmless. The input occupation cutoff difference is included with the leakage below.
* **Mixed and self terms.** For any input of norm one the spatial $L^2$ norm of the action of $G_\perp$ is at most $7000 E/(2h\mathcal A v)$ by Parseval and $\langle C^2\rangle<49\times10^6$. The action of $F$ has norm at most $`h\|x\|_\infty/(2K)`$. Apply Cauchy–Schwarz to matrix elements with both orderings. The mixed cost is below $7000 E(2\times10^5)/(2J)$. The $\mu$ term has the [coefficient bound](Base/Recorder.md) $3E|C_k|/(2k\mathcal A v)$ with $k>31$, giving a cost below $2\cdot49\times10^6(E/J)^2$.
* **Controls.** The direct gates agree on the compact path. The omitted control force on the field and the quadratic control terms obey the [gate estimates](Base/Recorder.md) with operator count 60,000 and minimum $z$ width $1/8$. The bound for the full spatial square also bounds the variance, by positivity. No gate overlaps a signal.
* **Projection.** First evaluate the preceding comparisons on the ideal path, with the external projection only on the output. When restoring the input projection, the free guide and body commute with $P$. A linear field term can cross the occupation boundary by one level and the free field can cross it by two. The remaining source operators preserve field number. Their maps into $P$ from the excluded sector have the same bounds as in §2, since they use at most $N+2$ on the field side, and the occupancy operators are bounded even outside the guide band. Load operators already carry the guide projection. The combined leakage here is bounded by $2L\epsilon$. The scalar shift commutes with the projection. Allow $4L\epsilon$ overall, covering also the initial projection mismatch, and leaving slack for comparison with the unprojected endpoint. This is below $1.28\times10^{-15}s^{-12}$. The separate $2L\epsilon$ used in estimating the shifted spectral error was included inside the allowance $10^{40}s^{12}$.

Differentiate the exact backwards propagator applied to $\varphi(\tau)$, then integrate in norm. The endpoint difference is bounded by the initial mismatch plus the integral of the trial defect. The estimate uses no measurement during transport, no favorable selection of branches and no approximation of the exact state by a product *inside* any expectation of that state. The [rational sum](joint.txt) is below $1.82\times10^{-8}$ at $s=1$. Since $Q$ commutes with the projection and $\sqrt{1-0.99952569}<0.02178$, the stored success satisfies
$$
 \Pr(\text{correct}\mid t)\ \ge\ 1-(0.02178+1.82\times10^{-8})^2>0.9995256 .
$$

## 4. Why the probability converges

The guide term is $O(s^{-1})$ or smaller. Recoil is $O(s^{-4})$. The mixed and load drive terms scale as $E/J=10^{-19}s^{-6}$, with the self term at its square. The gate force and cubic correction decrease as $1/J$, and the quadratic gate as $1/J^2$. Projection and spectral remainders also vanish by the estimates above. Adding the discarded endpoint norm $\epsilon$ if necessary shows convergence in vector distance to the corresponding finite-mode reference in each model. The probability difference goes to zero by the norm bound for a projection on two unit vectors.

Finally the finite-mode wave probabilities converge to the ideal signed continuum value by the absolutely summable [reference tails](Base/Wave/README.md). This last step compares numbers. No common Hilbert space for a continuum interacting vacuum, or convergence of the physical laws on a fixed apparatus, is inferred.
