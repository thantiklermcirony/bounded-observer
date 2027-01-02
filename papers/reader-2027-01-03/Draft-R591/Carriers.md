# Sixty stress contrasts in one reversible transport experiment

**R591 · Finite mathematical construction**  
[Reproduce](carriers.py) · [Transcript](carriers.txt) · [Stress criterion](../Draft-R590/Reach.md) · [Earlier moving registers](../Draft-R590/Grid.md)

A laboratory can sort a single moving density pattern by spatial frequency, phase and harmonic. Here the same occupied links carry a quantum record and provide all sixty stress contrasts required by the preceding rank argument. One mass and two speeds suffice. Within the free-stream model a **single speed always fails**, even if the streams have mass. This is a statement about the rank of the stress probes. A failed probe does not establish an alternative gravitational law.

The result concerns the **source side** of the argument. It starts in a flat Lorentz frame, allows preparation of the occupation pattern, and counts all the kinetic flux in the specified dynamics. It does not produce a metric response or show that external material will preserve the contrasts. Below we distinguish an exact finite measurement, a scaled continuum family, and an obstruction to interpreting the latter at fixed physical particle mass.

## 1. One finite rule

On a periodic cubic lattice of mesh $h$, a tick lasts $Qh$. Each site contains a fixed list of lanes. Each lane is empty or holds a packet with a tag and a two-level memory. A tick applies local controlled unitaries on the degenerate memory labels, then translates the entire lane by its fixed integer vector $r$. Each site has one incoming and one outgoing slot of every type, so the rule is an invertible permutation with local gates. Its inverse translates by $-r$ and reverses the gates. No aspect of the update uses a future arrival time or a time-varying control. The initial conditions choose the patterns.

For the main construction $Q=3$. Choose the two sets
$$
 |r|^2=5,\qquad |r|^2=8.
$$
Use $g=\mathrm{diag}(1,-1,-1,-1)$ and common rest mass 2 in packet units. The velocities $v=r/3$ have energies and momenta
$$
 p=(3,r)\quad\text{or}\quad p=2(3,r)
$$
respectively. Both give $p^Tg p=4$. These are integer charges. The relation between velocity and momentum, the Lorentzian frame and the price of a packet are model inputs.

Write $n(s,m)$ for the binary occupation at integer tick $s$ and site $m$. On each link all four entries of $p$ are conserved because $n(s+1,m+r)=n(s,m)$. The net outgoing charge at any site equals its net incoming charge. If a packet carries a component $p^b$, its flux in direction $i$ is $v^i p^b$. Thus the tensor per unit cell volume in packet units is
$$
 T^{ab}(s,m)=\sum_{\text{lanes}} n(s,m) P^{ab},\qquad
 P^{ab}=p^a p^b/p^0.
$$
In particular $T^{0b}$ counts the transported charge. The spatial entries are the first moments of oriented link transport per tick. For long links one must measure the full displacement or count every crossed cut. This formula makes no assertion that a nearest-neighbour difference of the nodal $T$ equals zero. The exact conservation law uses the actual link endpoints. A conserved interpolation is given below. Lower both indices and remove the trace for the comparison with [R590](../Draft-R590/Reach.md).

To put a genuine record in motion, tag one occupied packet with an odd displacement component. Place stationary memory slots at every site with the same occupation and constant rest cost. Mark two stations $0$ and $Mr/2$ modulo $M$. Both swap their stored qubit with the passing marked packet. The spatial period is $M$, a power of two. The first visit to the second station is after $M/2$ ticks. With blank memories in the travelling slot and receiving station, the logical register of the first station arrives intact, including any entanglement with a reference. The two swaps permute the slots $(A,C,B)$ into $(C,B,A)$. No fresh copy remains in the other two slots. The code checks this permutation and the actual contacts for the chosen pattern. Degenerate gates leave the link charges unchanged. The stationary rest cost has only zero frequency. The model assigns no further work to the gate. An implementation with clock drive, recoil, or dissipation must include its extra stress.

## 2. The exact choices and why speed diversity matters

Take these ten spacelike covectors $d=(d_0,\mathbf d)$ in one common frame.

```math
 \begin{pmatrix}
 -2&3&6&0\\
 2&3&0&-6\\
 2&6&3&0\\
 2&6&0&-3\\
 -2&0&6&-3\\
 2&0&3&-6\\
 -2&6&0&-3\\
 -2&6&3&0\\
 2&6&0&3\\
 2&3&-6&0
 \end{pmatrix}
```

For each row enumerate the two sets of $r$ in lexicographic order. Retain those with $3d_0+\mathbf d\cdot r=0$, accepting a lane exactly when its trace-free tensor increases rank modulo 1009. Stop at six. The ten rows all succeed. Use separate slots for these 60 lanes even where displacements coincide. The occupancy never calls on more than a single packet per slot.

For each $d$, all the undetraced tensors lie in $\mathrm{Sym}^2(\ker d)$ of dimension six. Trace removal is injective on that space because $g^{-1}$ does not annihilate $d$. Six independent columns modulo a prime after clearing denominators therefore certify the full real span. The script also builds the derivative tests using the six curvature inputs $(d\wedge p^\flat)^{\otimes2}$ for each row, where $p^\flat=gp$. For a spacelike $d$, wedging $d$ with lowered vectors in $\ker d$ is injective. Consequently these six span the required symbol space. The 360 by 180 integer matrix for the obstruction $d\wedge (L(C)g^{-1}d)$ has rank 170 modulo 1009. The ten exact kernel maps in [the full response calculation](../Draft-R590/Source.md) give the matching upper bound over the reals. The choices in this note therefore impose the same derivative condition as the earlier ten-direction menu.

**A sharp speed obstruction.** Suppose every lane has the same speed $c$ in the chosen frame and its stress is the free flux above. Every linear combination $X$ of the full stream tensors satisfies
$$
 \sum_{i=1}^3 X^{ii}-c^2 X^{00}=0 .
$$
On $\mathrm{Sym}^2(\ker d)$ this is a nonzero functional. Indeed $\ker d$ contains nonzero spatial vectors. Thus at most five independent columns are possible after trace removal, regardless of the number of particles, frequencies or phases. This holds also for $c=1$. The two-speed construction proves sharpness. The argument would not apply to independent interaction stresses.

This obstruction is quantitative. Use unit-energy columns and the Frobenius norm on all 16 components in this frame. On the six-dimensional space of trace-free images recover the unprojected $X$ from $Y=X^\circ$ by

```math
 X=Y-\frac{d^T Y d}{d^Tg^{-1}d}\,g^{-1}.
```

Write $F_c$ for the preceding speed functional on this recovered $X$. Its norm is at least $2/\sqrt3$. To see this, take $X$ the square of a purely spatial unit vector in $\ker d$. The value is one and $`\|X^\circ\|=\sqrt3/2`$. If all six normalized columns have squared speed within $\delta$ of $c^2$, applying the unit functional $`F_c/\|F_c\|`$ to the column matrix gives a row of norm at most $3\delta/\sqrt2$. By the variational characterization this bounds the smallest singular value from above. A near-monochromatic set of speeds can therefore require correspondingly fine stress measurements even when it passes the exact rank test.

There is a specific blind spot for all-null probes. Consider a trial response $`\Phi(R)=f(\mathrm{Scal}(R))\,\mathrm{Ric}(R)^\circ`$ with smooth nonconstant positive $f$. For $d(p)=0$ and null $p$, the symbol $C=(d\wedge p^\flat)^{\otimes2}$ has $\mathrm{Ric}(C)=d^2 p^\flat\otimes p^\flat$ and zero scalar curvature. The extra $f'$ term is invisible on all these inputs. Rescaling each such $C$ therefore gives the desired null stress response at the derivative level. This example addresses the restricted tests alone. It need not admit a conserved completion on arbitrary metrics.

## 3. One pattern instead of sixty preparations

Let $\phi_d=2\pi(3d_0 s+\mathbf d\cdot m)/M$. For the six lanes of a row use harmonics $k=1,2,4$ and phases $j=0,1$ at each harmonic. Prepare occupation by

```math
 n_{d,k,j}(s,m)=
 {\bf1}\{\cos(k\phi_d-j\pi/2+\pi/M)>0\}.
```

Only the slice $s=0$ is prepared. Since $3d_0+\mathbf d\cdot r=0$, the fixed shift produces every other slice. Each mask has exactly half the sites occupied at every tick. Its complement gives a second possible preparation with exactly the same total four-momentum. If comparing against the complement the nonzero coefficients double. Comparing against an empty moving sector instead introduces a constant contribution as well.

Let $u=k(3d_0,\mathbf d)$ and $P_u=M/\gcd(M,u_0,u_1,u_2,u_3)$. Use $M$ a power of two at least 32. The phases before the small offset are uniformly distributed over the $P_u$ roots of unity, with $P_u$ divisible by four. For $j=0$ the occupied residues are $-P_u/4,\ldots,P_u/4-1$. The complementary half is displaced by half a turn. Hence all nonconstant Fourier support consists of **odd** multiples of $u$. Direct summation of the finite geometric series gives the coefficient at $u$ for the aggregate stress with Fourier sign negative,
$$
 \widehat T(u)=\frac{e^{i\pi/P_u}}{P_u\sin(\pi/P_u)}
 \big(P_{d,k,0}-i P_{d,k,1}\big).
$$
Here the two $P$ tensors are the packet fluxes of the paired lanes. This formula uses the absence of contributions from the other masks. The test enumerates all odd multiples modulo 32, verifying no such hits and no self-conjugate target. Congruence modulo any higher power of two would imply congruence modulo 32. Thus the same separation holds at every refinement. At 16 there are ten conflicts for this menu. Aliasing is a real finite obstruction.

Multiplying by the inverse complex scalar and taking the real and negative imaginary parts recovers the six tensors per direction. Three distinct nonzero modes per direction are the least possible for this linear decoding from real tensor fields with two quadratures per mode. This is a count of independent Fourier columns, not a bound on every experimental design.

The simulation propagates every lane of a $32^3$ lattice for 32 ticks and measures the Fourier coefficients of the total tensor. The kinetic tensor entries are multiplied by three to work with integers. The 300 complex entries agree with the prediction to within $2\cdot10^{-11}$. The code checks all ten integrated tensor entries against those of the complement at every tick. Only the occupation arrays have to recur after 32 ticks, since data have moved to the receiver.

## 4. What survives a continuum limit?

For a small scale $\epsilon$ choose mesh $h=2\pi\epsilon/M$ with $M\to\infty$ through powers of two. Use many repeated periods on a finite torus whose side in rescaled coordinates tends to infinity. All lane counts and local register sizes stay fixed. In coordinates $y=x/\epsilon$ the limiting full field in units of the occupation contrast is

```math
 S(y)=\sum_{d,k,j} P_{d,k,j}\,
 {\bf1}\{\cos(kd\cdot y-j\pi/2)>0\}.
```

Its selected complex coefficients are $(P_{d,k,0}-iP_{d,k,1})/\pi$. The harmonics of other rows cannot hit these frequencies since their covectors are nonparallel. Within a row the three powers of two have disjoint odd multiples. Each summand has zero distributional divergence because $d_aP^{ab}=0$. The field is bounded everywhere.

A precise interpolation uses cubes of side $h$ centered on each lattice site at time zero and transported with their lane velocity, without changing shape. Each lane tiles space at every time. Across the moving boundaries the normal annihilates the stream tangent, giving exact conservation of the interpolated flux. This is a representation of the same discrete data. It only specifies a continuation between samples. Spatial smoothing by the same normalized nonnegative smooth kernel of radius at most $h$ preserves positivity and conservation.

For one lane write $m_y$ for the initial center index of the cube containing the characteristic through $y$. In scaled spatial coordinates the center error is at most $\pi/M$ per coordinate. The phase error, including the initial half-bin offset, is bounded by

```math
 \delta=\frac{\pi}{M}(1+k\|\mathbf d\|_1).
```

The occupation can differ from the limiting square wave only within $\delta$ of a cosine zero. Its mean absolute error on a complete period box is at most $\min(1,2\delta/\pi)$, by the uniform distribution of the continuous phase. This gives an explicit bound on every normalized Fourier coefficient after weighting by the tensor norms and summing over the lanes. If smoothing is used, replace $`k\|\mathbf d\|_1`$ by $`3k\|\mathbf d\|_1`$. On a fixed compact region the same argument gives local $L^1$ convergence by covering it with complete period boxes. The exact nodal coefficients in section 3 have an even smaller magnitude error, of order $M^{-2}$, after correcting their phase.

**The price of this first limit.** If one packet unit has energy $e_\epsilon$, the physical tensor is $e_\epsilon T/h^3$. Taking $e_\epsilon=\epsilon^2 h^3$ produces precisely the $\epsilon^2$ amplitude and uniform bound used in [the stress argument](../Draft-R590/Reach.md). All particles in each model have the same mass, but that mass vanishes along this sequence. For nonnegative occupation on an empty moving background, any occupied cell has physical energy density at least $3 e_\epsilon/h^3$. A uniform bound $C\epsilon^2$ therefore requires
$$
 e_\epsilon\le C\epsilon^2 h^3/3.
$$
At fixed nonzero energy quantum this bound eventually rules out **every** nonempty preparation at such resolution. Against the complementary preparation the same cutoff applies to each lane's absolute changes, though total signed changes can cancel.

## 5. A fixed packet alternative and its limitation

Keep the microscopic spacing, tick and energy quantum fixed. Let $L$ be a growing power of two and take $M=32L^2$. For each row there is a spatial axis $a$ with $d_a=0$. Thin each lane by an additional mask

```math
 {\bf1}\{m_a-r_a s=0\pmod L\}.
```

This is transported by exactly the same rule. The preparation uses a sparse initial configuration and no extra state on the links. The mask leaves one packet in every $L$ eligible sites along that axis. With $\epsilon=L^{-1/2}$ the mean amplitude relative to fixed cell density is $\epsilon^2$.

At the selected modes all coefficients are **exactly** divided by $L$. Indeed the added frequencies are multiples of $(M/L)(-r_a,e_a)$ with $e_a$ a spatial unit vector. Reduction modulo 32 excludes any wrong odd harmonic row or any added constant hitting a target. In the correct row the chosen spatial component of the target and its odd multiples vanishes, forcing the extra frequency to vanish modulo $M$. The calculation checks these conditions independently for $M=128,L=4$ and $M=512,L=16$ as well.

After division by $\epsilon^2$, the pointwise density can now be as large as $L$ times the full-lattice value. The field still converges weakly to $S$. In scaled coordinates, group $L$ adjacent cells along the unused axis. The other mask is identical within each group. Testing the normalized sparse cubes against a Lipschitz function differs from testing all cubes by at most

```math
 (2\pi L/M)\,\mathrm{Lip}(f)
```

in period-averaged scalar units, by moving the mass only inside that group. Translation of each group with its own lane preserves this estimate at every time. Localization on compact sets follows by the same estimate with a surrounding box. Averaging over an axis-aligned cube of side $Lh$ at fixed time even recovers the correspondingly averaged dense field exactly after normalization. Each lane's unused axis integral spans a complete thinning period. This averaging commutes with flat conservation.

This is a **large laboratory limit**. A unit of macroscopic length is now $Mh/(2\pi\epsilon)$ in fixed microscopic lengths. The physical wavelength grows while its ratio to the laboratory size shrinks. One must not insert the averaged stress into a nonlinear equation without proving that the metric and the constitutive response admit the same averaging. In particular weak convergence of stress by itself does not give the bounded curvature required by the earlier proof. The fixed-quantum construction and the shrinking-cell construction resolve different parts of the problem.

## 6. Exactly what this supplies to the gravity argument

Assume a background and a scaled trial whose **total** limiting stress difference has the coefficients just found, with no loss of their independence. Require a real linearized trace-free response $L_R$ at that background and enough control to take the Fourier limits of the differential Bianchi identity as in [Reach](../Draft-R590/Reach.md). For each $kd$ the curvature coefficient must then lie in the six-dimensional symbol space $\mathcal K_{kd}=\mathcal K_d$. Its real and imaginary parts separately lie there. The outputs are related by the same real linear map $L_R$ at all these frequencies. The six independent real outputs at each direction therefore force a basis of curvature inputs. Multiplying a complex Fourier coefficient by a known phase only mixes these real columns invertibly.

One such trial family against each required background would suffice in place of sixty separately prepared families. The large-window test uses both sine and cosine weights. It can recover the coefficients of the bounded periodic limiting field because averages over expanding windows converge to the period averages. This follows by partition into period boxes and bounding the variation of the smooth weight on each box. Extract a common subsequence for the finite number of curvature averages. None of this prescribes which polarization the curvature takes. None guarantees that a matter-loaded and a curved-space evolution have the same limiting stress.

The next physical test is whether the same preparation can survive on perturbed geometries with the clock, support and response fields included in the measured total. That requires a coupling rule. The present derivation fixes a flat lattice and verifies which stress information it can actually deliver.

### A conditional check on a curved continuation

There is a useful intermediate estimate for the first scaling above. Continue the prepared binary packets as collisionless massive geodesics in smooth trial metrics. This is an additional dynamical hypothesis replacing the rigid lattice shifts after launch. Suppose, in common coordinates $x=\epsilon y$ on every fixed compact region of $y$, that $g_\epsilon=g_{\rm flat}+O(\epsilon^2)$ and the connection in the original coordinates is $O(\epsilon)$. At $y^0=0$ launch from the lattice centers with the prescribed velocities measured in nearby orthonormal frames differing from the coordinate frame by $O(\epsilon^2)$. Require the geodesics covering the test region to stay within the controlled neighborhoods, with no additional particles arriving from outside the prepared region.

Parametrize by $y^0$. The coordinate acceleration equals
$$
 \frac{dv^i}{dy^0}
 =-\epsilon(\Gamma^i_{ab}-v^i\Gamma^0_{ab})(1,v)^a(1,v)^b .
$$
On any fixed finite time interval this is $O(\epsilon^2)$ as long as velocities stay bounded. The initial speed is uniformly below one, so integration preserves a timelike margin for small $\epsilon$. Velocities, rescaled positions and the unit-mass momentum weights consequently differ from the flat transports by $O(\epsilon^2)$. No differentiation of the wave mask is required.

In particular, pair the rescaled stress against a smooth compactly supported test tensor, using the metric volume element. For each particle the point-particle stress contributes the integral along its path of its momentum square divided by its time momentum, contracted with the test tensor. The formula follows by integrating a four-dimensional path delta against coordinate time. The geodesic equation and integration by parts give distributional conservation. With the shrinking packet unit $e_\epsilon=\epsilon^2h^3$, the weight in the normalized test is proportional to $(h/\epsilon)^3$. The number of relevant packets is $O((\epsilon/h)^3)$ per time slice. Thus the total change of the test pairing is $`O(\epsilon^2)\|f\|_{C^1}`$ on the fixed region. Flat center transport and flat cube transport differ in the same test by $`O(M^{-1})\|f\|_{C^1}`$. The limiting weak stress of these streams is therefore unchanged. One can also start with the entire cube distribution of initial positions, using the same integral estimate.

This controls their own transport on a supplied metric, including gravitational deflection. It does not bound curvature produced by the streams, justify treating singular microscopic sources in a nonlinear equation, prove convergence of local density derivatives, or include unspecified other matter. The argument concerns stress, with no claim that pointlike receivers remain aligned after the perturbation.

## 7. Other spacings and the original directions

The code checks two additional menus by exact rank and finite frequency separation. The original ten covectors work with $Q=18$. In fact that is the minimum common positive integer tick length for those particular covectors on this mesh with integer timelike hops. The first row forces $3\mid Q$. The sixth forces $r_2=3j$ and $r_3=Q-j$, so strict timelikeness requires $r_1^2+10j^2<2Qj$. For $Q\le15$ the integer $j$ is either 1 or 2. The quadratic relation $(r_2-3)(r_2-6)=0$ on this affine slice homogenizes using the fixed time coordinate $Q$, giving a nontrivial constraint on the six dyad components. Thus rank six fails. The code exhibits the required bases at 18.

A different menu works at $Q=2$ using at most 27 displacements, all in $`\{-1,0,1\}^3`$. The directions are the array called **near** in the code. A unit tick would leave only stationary timelike integer hops. These two additional tests allow several speeds and masses. The explicit propagated array experiment uses the single-mass $Q=3$ construction throughout.

Run **python -B carriers.py** with Python 3.11 and NumPy 2.3.3. Integer ranks certify lower bounds, with the upper bounds proved separately. The smallest singular values in the transcript use unit-energy columns and full trace-free arrays in the chosen coordinates. They are diagnostics of the chosen bases, without claims of optimality. All data are synthetic.
