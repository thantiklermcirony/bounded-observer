# Five signed records at a finite time

**R594 · A gravitational readout using a moving pattern and a material clock**

[Numbers and interval check](helix.txt) · [Source](helix.py) · [Independent calculation](rays.py) · [Comparison](rays.txt) · [Decoding in Lean](Marks.lean) · [Scope](README.md)

**Question.** If the four preferred paths of the [R593 gas](../Draft-R593/Moments.md) are supplied, can an observer learn which way particles travel along them? In R593, any uniform change in the populations of opposite directions that preserved total momentum left every homogeneous beam experiment there unchanged. To see the sign we need a physical reference that changes along a trajectory.

**Result.** Rotate the momentum pattern with position, and align a known difference in initial expansion with it. Five possible directional populations with the same initial stress now send a marked light stream to five disjoint intervals at proper time $1/4$. One gravitating comoving clock can distinguish them from the local light label. The interval calculation allows a total position error of three millionths in model coordinates. The label rule below is an explicit idealization. These units have no assigned laboratory scale.

This example changes the preparation. The invisible original gas does not spontaneously acquire the twist. For a method that leaves its initial momentum distribution spatially uniform, see [the curvature inverse](Evolution.md).

## 1. What is present in the room?

Set $\kappa=1/3$ and no cosmological constant. On a three-torus with periods $2\pi$, use the coframe
$$
 \eta_1=\cos(kz)dx+\sin(kz)dy,\qquad
 \eta_2=-\sin(kz)dx+\cos(kz)dy,\qquad \eta_3=dz.
$$
The metric is $dt^2-\sum_i a_i^2\eta_i^2$. This is locally a Bianchi VII$`_0`$ model when $k\ne0$. See the [Einstein–Vlasov literature](https://arxiv.org/abs/2111.01065) for related kinetic evolution with this symmetry. The torus need not have a global continuous screw symmetry. The periodic local equations suffice.

Use $a_i(0)=1$, $B_i=\dot a_i/a_i$ and
$$
 B(0)=(H+s,H-s,H),\qquad H=9/8,\quad s=3/4,\quad k=2.
$$
The initial spatial metric is flat. Every component listed below gravitates.

| Component | Initial assignment | Energy density |
|---|---|---:|
| Moving gas | Unit masses, eight momenta $(\pm1,\pm1,\pm1)$ in the coframe, individual weight $(1+\beta p_1p_2p_3)/2$ | 8 |
| Clock material | Unit comoving density of unit masses initially at rest | 1 |
| Signal | Two counterpropagating null streams along $z$ with equal energies | $b=45/64$ |

The only choice to infer is $`\beta\in\{-1,-1/2,0,1/2,1\}`$. All cases have zero momentum, the same initial geometry and the same spatial pressure $\mathrm{diag}(2,2,2+b)$. The initial constraint reads $3H^2-s^2=\kappa(9+b)$. The moving gas has the same ordinary spatial statistics at every point through order two, while its third moment follows the coframe. The clock and the marked beam are identical in all five runs.

## 2. The equations and their reduction

Write $L_i=a_i^{-2}$, $\theta=\sum_i B_i$, $D=(a_1a_2a_3)^{-1}$ and $n_i=ka_i^2 D$ for $i=1,2$. Use $n_3=0$. For a particle of unit mass put $u=(1+\sum L_i p_i^2)^{-1/2}$. The canonical transverse momenta in coordinates $x,y$ stay constant. Rotate them to coframe momenta $p_1,p_2$ at the particle's current $z$. Hamilton's equations give
$$
 \dot p_1=kL_3 p_2p_3u,\quad \dot p_2=-kL_3 p_1p_3u,\quad
 \dot p_3=k(L_2-L_1)p_1p_2u,\quad
 \dot u=u^3\sum_i B_i L_i p_i^2 .
$$
The first two expressions follow from $\dot z=L_3p_3u$. The third uses the derivative of the energy with the coordinate momenta held fixed. These three terms cancel in the energy derivative, leaving the change in $L_i$.

The equations commute with flipping any two momentum signs. Each quartet therefore stays a quartet, with zero net momentum and diagonal pressure. Its initial $z$ translates by an offset independent of launch location, while $x,y$ translate by amounts that can depend on the initial $z$. The spatial Jacobian is one. Thus one representative $(1,1,\sigma)$ per quartet suffices, with weight $W_\sigma=2(1+\sigma\beta)$. Light along $z$ stays axial. Its normalized energy $w=1/a_3$ satisfies $\dot w=-B_3 w$, and the marked right-moving light travels the comoving distance $`\chi=\int_0^t w\,dt`$.

The diagonal spatial Ricci tensor in the instantaneous orthonormal frame has entries $r,-r,-(n_1-n_2)^2/2$ with $r=(n_1^2-n_2^2)/2$. The [coordinate check](rays.py) calculates this tensor directly from spatial derivatives. With those entries denoted by $r_i$ the rest of the system is

```math
 \begin{aligned}
 \rho&=D(1+bw+\sum_\sigma W_\sigma/u_\sigma),\\
 P_i&=D(\delta_{i3}bw+L_i\sum_\sigma W_\sigma u_\sigma p_{\sigma i}^2),\\
 \dot B_i&=-\theta B_i-r_i+\kappa\left[P_i+\tfrac D2(1+\sum_\sigma W_\sigma u_\sigma)\right],\\
 \dot D&=-\theta D,\quad\dot L_i=-2B_iL_i,\quad\dot n_i=(2B_i-\theta)n_i .
 \end{aligned}
```

Here the final term in brackets is half the trace of the stress-energy tensor. The equations are polynomial in the evolved variables. The spatial momentum constraints hold by the diagonal form and vanishing momentum. Equivalently, in the coordinate frame the transverse derivative terms vanish, while the $z$ connection on the transverse plane is off diagonal in the rotated basis. The Hamiltonian constraint is
$$
 \theta^2-\sum B_i^2-(n_1-n_2)^2/2=2\kappa\rho .
$$

The first sign term in the initial transverse pressure derivatives is $\pm2k\beta$ from the rotation of transverse momenta. At this calibration the [exact coefficient calculation](helix.py) gives

```math
 D_\beta-D_0=\tfrac7{96}\beta\, t^4+O(t^5),\qquad
 \chi_\beta-\chi_0=-\tfrac{19}{480}\beta\,t^5+O(t^6)
```

for the five choices. Using the leading term at $t=1/4$ would substantially overestimate the signal. The following test uses the full evolution.

## 3. A finite reading, with the energy of light included

| Bias | $D$ | Received frequency ratio | Distance $\chi$ |
|---:|---:|---:|---:|
| −1 | 0.51024140 | 0.79588399 | 0.221884271 |
| −1/2 | 0.51025512 | 0.79576670 | 0.221877211 |
| 0 | 0.51026899 | 0.79564904 | 0.221870135 |
| 1/2 | 0.51028300 | 0.79553102 | 0.221863044 |
| 1 | 0.51029716 | 0.79541263 | 0.221855936 |

Rounded figures are from the second implementation. The [integer enclosures](helix.txt) give a strict lower bound **$7.0588\times10^{-6}$** on the smallest gap in distance at $t=1/4$. No speed measurement, spectral analysis or estimate of a derivative is needed for the following readout.

* Mark a strip $|z|\le10^{-6}$ in the resting matter. At the start, the physical spatial metric is the identity. Place the five labels on the right-moving light at launch coordinates $-z$ in the five enclosed distance intervals enlarged by $3\times10^{-6}$ at each end. Use an additional blank label outside them. Equivalently make a partition into distinguishable populations of equal energy. Boundaries can be smoothed within the unused gaps. Total intensity stays uniform. A simultaneous translation of marks and detector changes no outcome.
* The resting clock measures proper time since initialization. Read during $1/4-10^{-6}\le t\le1/4$. The interval test proves $B_3>0$ throughout, so $`0<w\le1`$. The time uncertainty costs at most $10^{-6}$ in travel distance. Clock location and relative registration may each cost another $10^{-6}$. The label arriving at the clock has index $j=2+2\beta$, throughout the stated window. [Lean](Marks.lean) verifies the interval separation and the error addition using the computed endpoints.
* For an explicit classical latch, let the dust carry a blank register in $\mathbb Z/6$ and a clock with a once-only threshold in that window. At crossing add the incoming label $1+j$ modulo six to the register, leaving the light label unchanged. Otherwise leave the register constant. This is a local permutation conditional on the label, with no reset. The answer persists on the dust. Only the material mark, clock and codebook are supplied beforehand. They do not depend on the selected $\beta$.

The stress model treats all internal labels as degenerate and the clock as an internal proper-time variable of the massive dust. The read interaction preserves the two four-momenta separately **by assumption**. It is consistent with conservation of the modeled stress. A microscopic interaction that implements this permutation, a preparation with finite particles, synchronization costs, noise, and protection of the register are unresolved. The interval guarantee bounds time, placement and registration errors only. Emission recoil is outside this initial-value problem. The right and left light populations are already present, and their total momentum cancels.

**The original menu.** The earlier [R593 code](../Draft-R593/recover.py) used $-1/3$ in place of $-1/2$. The additional displacement at $-1/3$ is enclosed between $0.2218748538$ and $0.2218748550$. The exact five R593 choices remain distinguishable with a **combined** position budget $2\times10^{-6}$. The six choices together remain distinguishable with a combined budget $10^{-6}$ and six stripes plus blank. These tighter budgets require correspondingly narrower clock and registration windows. Both gaps are checked in [Marks](Marks.lean). The calculation transfers the populations into the new patterned preparation. The original homogeneous setup remains blind.

## 4. Controls and independent calculations

- Set $k=0$. With no twist, coframe momenta are fixed and the signs disappear from every stress sum.
- Set $s=0$, adjusting the beam to satisfy the constraint at fixed $H$. Exchange axes 1 and 2, exchange $p_1,p_2$ and negate $p_3$. This maps the $+\beta$ evolution to the $-\beta$ evolution and leaves $\chi$ unchanged. The control loses the sign even though the gas pattern rotates.
- In a separate comparison, omit the beam energy, keep the initial shear and adjust $H$ to satisfy the constraint. The [numerical shift](rays.txt) for each bias exceeds $0.000924$, more than one hundred times the smallest signal gap. This changes the initial data. Neither calculation treats a missing beam as a small perturbation measured in an otherwise identical world.

[Interval integration](helix.py) uses 32 steps of length $1/128$. Fixed-point products round outward at scale $10^{24}$. For each initial box enlarge every coordinate by ten step lengths. Check strict containment of the initial box plus the range of derivatives over the enlarged box times $[0,1/128]$. A first-exit argument validates the step. Compute coefficients through order five on the starting box, and the sixth on the enlarged box for the Taylor remainder. The code also checks overlapping constraint and auxiliary identity intervals. Those overlap checks alone would not justify the enclosure.

[Independent integration](rays.py) evolves all eight trajectories in canonical coordinates, evolves $h,\dot h/2$, forms the spatial connection and its derivative, and solves by adaptive DOP853. Its 15 outputs land inside the 15 enclosures. Both computations use the same physical assumptions. Neither is a measurement in nature.
