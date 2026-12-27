# Four drives in physical time

**Daniel John Murray · The Bounded Observer · R244 · Finite sources on a changing background**

[Guide](README.md) · [Calculation](dynamics.py) · [Replay](dynamics.txt)

A signal travels away from the first switch. Operating that switch with the opposite sign later will generally send a second signal. Undoing the first operation requires reaching the wave where it has gone.

Here is an explicit construction for the linear field used in R243. It realizes the four factors of the desired loop in ordinary chronological order, including the time-dependent phase of each drive. It also shows why a correct interference phase can hide an unclosed experiment.

## 1 · Which equality is being sought?

Take the real linear signal on a prescribed smooth solution in the transverse-independent sector. Work on a globally hyperbolic signal domain with a common future time $t$. A finite subdomain suffices when all required Cauchy evolutions fit inside it without side leakage or extra causal paths. Use the density and source conventions

$$
 P\psi=\partial_a(K^{ab}\partial_b\psi)=j,\qquad
 S_{\rm source}=\int j\psi,\qquad
 E=G_R-G_A.
$$

Here $K$ is a symmetric Lorentzian inverse metric density times a positive weight, $G_R,G_A$ are the retarded and advanced inverses of $P$, and $j$ is a density. Use real compact sources and write $\langle f,h\rangle=\int f h$. The free solution $h_j=Ej$ has spatially compact Cauchy data. For two such solutions set

```math
 \omega(h,g)=\int (h\pi_g-g\pi_h)\,dz,\qquad
 \pi_h=K^{ta}\partial_a h.
```

The divergence identity gives $\omega(h,G_R k)$ on a slice after the source as $\langle k,h\rangle$ for any source-free $h$. Spatial boundary terms must vanish. Hence

$$
 \sigma(j,k)=\omega(h_j,h_k)=\langle k,Ej\rangle .
$$

Take the original R243 ordered pair $j$ earlier than $k$. Then $\Gamma=\sigma(j,k)=\langle k,G_R j\rangle$. Assume the real lifted quantum field with its canonical commutator, $\hbar=1$, no extra source-dependent terms in the Hamiltonian and linear evolution on the same background in every branch. In the interaction picture,

$$
 [\Phi_j,\Phi_k]=i\sigma(j,k){\bf1},\quad
 W(j)=\exp(i\Phi_j),\quad W(j)W(k)=e^{-i\sigma(j,k)/2}W(j+k).
$$

All statements involving operators below use these assumptions. No choice of a stationary vacuum or identification of particles in the distant future is needed. To discuss a coherent reference we also assume a representation permitting the controlled operations. Common free evolution cancels when comparing branches at the same final time.

For strengths $a,b$ put $U=W(aj)$, $V=W(bk)$. The target is $`U^* V U V^*=e^{iab\Gamma}{\bf1}`$. Four applied forces must act in order $`V^*,U,V,U^*`$, reading the product from right to left. The original source supports cannot simply be used in that order.

## 2 · Put the same operation into another time interval

Let $\chi(t)$ be zero before a chosen interval and one after, with a smooth transition. For $h=h_j$ drive with

$$
 f_{j,\chi}=P(\chi h)=[P,\chi]h.
$$

The source is compact since only derivatives of the step enter and the solution has spatially compact support over the finite slab. The two inverses are explicit,

$$
 G_R f_{j,\chi}=\chi h,\qquad
 G_A f_{j,\chi}=(\chi-1)h,\qquad
 E f_{j,\chi}=h.
$$

The retarded and advanced conditions fix these solutions by uniqueness. On the free field algebra $W(f_{j,\chi})=W(j)$. Indeed $f_{j,\chi}-j=P(\chi h-G_R j)$ and the expression in parentheses is compact, vanishing in both time tails. The free field equation removes this difference.

Choose all four intervals **after** the prescribed supports of $j,k$. On them $h_j=G_Rj$ and $h_k=G_Rk$. No advanced signal needs to be sent. The original profiles define the operations and can be used in separate calibration trials. They are not extra drives in the four-step sequence.

For a homogeneous cell $K=\mathrm{diag}(B,-C)$, $B,C>0$, the actuator profile is

```math
 \boxed{f_{j,\chi}=\partial_t(B\dot\chi)\,h_j+2B\dot\chi\,\dot h_j.}
```

The spatial coefficient $C$ acts through the actual waveform. In principle an independently measured retarded waveform, its local derivative and the kinetic calibration suffice. This requires reproducible trials or an independently justified propagation model. An actuator trying to construct a waveform from an unknown incoming field in the same trial would need a causal measurement and feedback model.

For unit-integral generating sources on a line, $`\int f_{j,\chi}\,dt\,dz=1`$. Integrate the equation through the slice and use the change in $`\int B\dot\psi\,dz`$. In particular a mechanism confined to compact spatial divergences cannot implement an individual slot of this example. Its integral would vanish. The full sequence has zero net integral.

### A lower bound on the required aperture

For the homogeneous equation write $`T(t)=\int_0^t\sqrt{C/B}\,ds`$. Suppose a positive generating source begins at $t_0$, ends before the new interval starts at $t_1$, and has support reaching the right edge $z=L$ arbitrarily near $t_0$, as in the product bumps below. The free solution at any later $t_f$ reaches out to $L+T(t_f)-T(t_0)$. To see this, approach that front from inside. Contributing source points lie in a thin strip next to the first outgoing characteristic. With $u=T-z,v=T+z$, $Z=(BC)^{1/4}$, the retarded kernel there is $R(q,p)/(2Z(q)Z(p))$ where

```math
 R=1+\int_{[p,q]} (Z_{uv}/Z)\,R\,du\,dv .
```

This follows by substituting $Z\psi$ and integrating the two characteristic derivatives. Iteration bounds $|R-1|$ by $e^{M\Delta u\Delta v}-1$ with $M=\sup|Z_{uv}/Z|$. Near the front $\Delta u$ tends uniformly to zero while $\Delta v$ stays bounded. The kernel is positive there, and the source is positive on an open subset of contributing points. This establishes the stated support edge, including in the presence of tails.

Any later source starting at $t_1$ and confined to $|z|\le R_{\rm act}$ reaches no farther right than $R_{\rm act}+T(t_f)-T(t_1)$ after the slot. Equality of its Weyl displacement with the old one, up to sign, therefore requires

$$
 \boxed{R_{\rm act}\ge L+T(t_1)-T(t_0).}
$$

This concerns the whole free solution, not one selected receiver. The cutoff construction with the step ending at $t_2$ suffices within radius $L+T(t_2)-T(t_0)$ for a source supported within $|z|\le L$. The infimum is sharp with unbounded control strength, by narrowing the step at the beginning of the slot. The construction below quantifies the cost of doing that.

## 3 · The phase of an implemented drive

For a time-ordered linear drive the exact propagator is

$$
 \mathcal D(f)={\cal T}\exp(i\Phi_f)=e^{iS(f)}W(f),\qquad
 S(f)=\tfrac12\langle f,G_R f\rangle .
$$

In a product of thin time slices the central commutator of a later generator $i\Phi_{\rm late}$ with an earlier one $i\Phi_{\rm early}$ is $+i\langle f_{\rm late},G_R f_{\rm early}\rangle$. The factor $1/2$ comes from multiplying the exponentials. Higher commutators vanish. The smooth retarded expression is the limit. In particular $S(-f)=S(f)$, so changing the sign alone generally fails to implement the adjoint propagator.

For the cutoff drive the phase has a definite sign,

$$
 S(f_{j,\chi})=-\tfrac12\int h_j^2 K^{ab}\partial_a\chi\partial_b\chi\le0 .
$$

Use $P h_j=0$, expand $P(\chi h_j)$, multiply by $\chi h_j$ and integrate the compact derivative terms by parts. The inequality uses a timelike step gradient. The integration does not discard a final boundary term from $\chi h_j$ itself.

Take four disjoint increasing steps $\chi_1,\ldots,\chi_4$ with separated derivative supports. Write $X=h_j,Y=h_k$. The actual slot displacements in chronological order are

| Slot | Drive | Displacement |
|---|---|---|
| 1 | $-b f_{k,\chi_1}$ | $-bY$ |
| 2 | $a f_{j,\chi_2}$ | $aX$ |
| 3 | $b f_{k,\chi_3}$ | $bY$ |
| 4 | $-a f_{j,\chi_4}$ | $-aX$ |

The sum of displacements vanishes. The sum of cross phases is $`\tfrac12\sum_{i<j}\omega(h_i,h_j)=ab\Gamma`$ with $h_i$ now denoting the signed slot solutions. The six terms before division by two are $ab\Gamma,0,-ab\Gamma,ab\Gamma,0,ab\Gamma$. Write $S_X$ for the sum of the unit-strength self-phases of slots 2 and 4, and $S_Y$ for those of 1 and 3. The physically ordered sequence gives

$$
 \boxed{\mathcal D_{\rm seq}(a,b)
 =\exp[i(a^2 S_X+b^2 S_Y+ab\Gamma)]{\bf1}.}
$$

This is an operator statement under the assumed linear Weyl law. The ordinary loop is the result after removal of the two individual phases.

### Three different ways to handle the self-phases

**Separate calibrations.** Compare the sequence with zero drive in a coherent reference experiment. Divide the measured complex fringe at $(a,b)$ by those at $(a,0)$ and $(0,b)$, multiplying by the fringe at $(0,0)$. With stable nonzero readout factors and separable controller phases this isolates $e^{iab\Gamma}$. If only cosine is observed, there is a sign ambiguity. Both quadratures or an independently calibrated phase scan are needed.

**Opposite branches.** In a single coherent comparison use $b/2$ on one branch and $-b/2$ on the other, with $a$ unchanged. The two self-phases agree exactly. The relative operator is

```math
 \mathcal D_{\rm seq}(a,-b/2)^*\mathcal D_{\rm seq}(a,b/2)=e^{iab\Gamma}{\bf1}.
```

However, any branch-independent final unitary cancels in this comparison. Even omitting slot 4 entirely leaves the same relative operator while both branches retain displacement $aX$. Comparing branches alone cannot certify that the system was restored. Check both final fields and their conjugate momenta independently. An application to the finite-dimension test also needs independent evidence that each late operation represents the intended earlier one or its inverse, and that the specified rather than a selected preparation is being tested.

**A true single-slot correction in the model.** A compact supplementary source $Pq$ has $E(Pq)=0$ and $\mathcal D(Pq)=\exp[-\tfrac i2\int K^{ab}\partial_a q\partial_b q]{\bf1}$. On a homogeneous background choose $q=w(t)g(z)$ compactly supported in a separate slot. Its phase is positive when $\int C w^2\int (g')^2>\int B\dot w^2\int g^2$. Narrowing $g$ achieves this within any open spatial interval. Scale $q$ by a real factor to cancel the negative phase of an individual cutoff source. Cross phases with separated slots vanish since this additional displacement is zero. Thus ideal individual Weyl factors, including their inverses, can be realized up to no residual scalar in this model if the compensating drives are available and calibrated. Arbitrarily high gradients may exceed the range of a physical source.

This last construction also exposes a risk. A supplemental drive $(a+b)Pq$ produces a mixed phase $2ab S(Pq)$ even though the field returns identically. Require independently controlled profiles linear in their own amplitudes, separated slots and checks for cross-coupling of the controller. The existence of a central phase cannot by itself establish the proposed mechanism.

## 4 · Explicit finite example with a gravitational clock

Use the tilted homogeneous background of R243. The untilted transverse area $A$, lapse $D$, derivative $Q$ and scalar clock obey

$$
 A'=Q,\quad Q'=2D,\quad
 D'=D[(2D+1/A)/Q-Q/(2A)],\qquad Y_{\rm clock}'=1/A ,
$$

starting at $(A,Q,D,Y_{\rm clock})=(1,2,1,0)$. The prime denotes the original conformal time derivative in units $\kappa=H=1$. Wind on the oblique transverse cell with tilt squared eight. The two weak laws have identical gravitational blanks and

$$
 B=(1+A)/2,\qquad C=B+8g_s D,\qquad g_s=1/2\ \hbox{or}\ 3/8 .
$$

Set $t,z$ in this example equal to the original base coordinates divided by $10^{-3}$. The two-dimensional kinetic coefficients are unchanged under this common rescaling. Densities below refer to $`dt\,dz`$ in these scaled coordinates. The background derivatives in $t$ acquire a factor $10^{-3}$.

Take $0\le t\le2.1$. A containing box is $1\le A\le1.01$, $2\le Q\le2.01$, $0.99\le D\le1.01$. The first two derivatives are positive and bounded by $0.00201$ and $0.00202$, and $|\dot D|\le0.00255$ throughout this box. Multiplying by 2.1 prevents a first exit. Thus $1\le B\le1.005$, $3.97\le C\le5.045$, $1.98<\sqrt{C/B}<2.25$ and $|\dot C/C|<0.003$.

Let $b_0(u)=630u^4(1-u)^4$ on $[0,1]$ and zero elsewhere. It integrates to one. With $w=1/5$ put

$$
 j(t,z)=w^{-2} b_0((t-0.025)/w)b_0((z+0.1)/w),\qquad
 k(t,z)=j(t-0.75,z).
$$

These fit the original timelike windows. Use step derivatives $\dot\chi_i=w^{-1}b_0((t-t_i)/w)$ with $t_i=1.05,1.30,1.55,1.80$. The reference solutions are obtained by retarded propagation of $j,k$. Actual profiles use only the four slots. The active radius required for the fourth slot exceeds $0.1+1.98(1.8-0.025)>3.61$. All four profiles fit in $|z|\le4.55$ by the upper speed bound. These distances are in the scaled base coordinates. The transverse mode still requires coordinated access across the selected cell.

The polynomial bumps admit ordinary finite-energy solutions and compact differentiated drives. If the algebra is defined only on smooth test functions, convolve each unit bump in each coordinate with a nonnegative smooth unit mollifier supported within $10^{-4}$ in scaled coordinates. For example normalize $\exp[-1/(1-u^2)]$ for $|u|<1$ and rescale. The support margins, ordering, radius and norm bounds survive. All exact operator statements then apply to the smoothed experiment. The script uses the polynomial profiles.

### How strong must the controls be?

Write $`\|f\|_{1,2}=\int\|f(t,\cdot)\|_2 dt`$, $\rho=0.003$, $T=2.1$. The retarded solution has energy

```math
 {\cal E}=\tfrac12\int [B\dot h^2+C h_z^2]\,dz,\qquad
 \dot{\cal E}=\int [j\dot h-\tfrac12\dot B\dot h^2+\tfrac12\dot C h_z^2]\,dz .
```

Since $B\ge1$ is increasing, the derivative of $\sqrt{2{\cal E}}$ is bounded above by $`\|j(t,\cdot)\|_2+\rho\sqrt{2{\cal E}}/2`$, by regularization at zero. Thus on the active intervals $`\|\dot h\|_2\le M`$ and $`\|h\|_2\le TM`$ with $`M=e^{\rho T/2}\|j\|_{1,2}`$. This applies to both generating sources. Put $`m=\|j\|_{1,2}^2=\int\dot\chi_i^2dt=630^2(8!)^2/(17!\,w)`$ and $`p_*=\sup\dot\chi_i=630/(256w)`$. The total variation of the step derivative is $`2p_*`$. Hence for a unit slot,

```math
 \|f_{j,\chi}\|_{1,2}
 \le [(2p_* B_{\max}+\sup|\dot B|)T+2B_{\max}]M<170,\qquad
 |S(f_{j,\chi})|\le B_{\max}T^2M^2 m/2<210 .
```

These are upper bounds on drive size and self-phase in source units. They are neither minimum work costs nor bounds on stress from a physical controller. The cutoff drive estimate grows inversely with its slot width when the generating pulse is held fixed.

For source error $e$ in a total drive $f$, the residual raw field at the end of an otherwise closed run has $L^2$ norm at most $`T e^{\rho T/2}\|e\|_{1,2}`$. The change of the time-ordered scalar term is bounded by

```math
 |S(f+e)-S(f)|\le
 \tfrac12 T e^{\rho T/2}(2\|f\|_{1,2}\|e\|_{1,2}+\|e\|_{1,2}^2).
```

Expand the quadratic term and apply the same retarded estimate to both inputs. The bound assumes unchanged coefficients. A nonzero residual displacement also acts on the prepared state. No uniform operator-norm error for arbitrary states follows from these classical bounds.

## 5 · Direct replay and a failed control

[The code](dynamics.py) uses source strengths $a=5/4,b=4/5$, so $ab=1$. It checks two independent signed histories with $b$ replaced by $\pm b/2$. On a uniform grid use centered flux differences for $P$, arithmetic mean $B$ on half steps and spacing $\Delta z=3\Delta t$. Build the retimed source from the discrete commutator of that wave operator with each step. Evolve the resulting forces from zero data, independently of the reference solutions. The discrete self-phase formula uses the product $h_{n+1}h_n$ on a temporal link, as follows by summing both orientations of that link.

| Generating law | Retarded comparison | Common self-phase | Relative phase |
|---|---|---|---|
| $g_s=1/2$ | 0.223517391 | −4.93752 | 0.223517391 |
| $g_s=3/8$ | 0.249898478 | −5.51878 | 0.249898478 |

The table uses the finest mesh. The common phase is much larger than the desired difference. On the three meshes the initial symplectic product, original retarded integral and relative phase agree within $10^{-8}$ and the final field and velocity errors are below $10^{-8}$ in the discrete checks. These are internal identities of the numerical model. They do not bound its continuum discretization error. The comparison values also lie inside the independent finite bounds derived in R243.

**Wrong waveform control.** Keep the four profiles computed for one law and evolve them under the other. In both directions the driven phase difference still looks close to the original answer. The residual difference between the branch velocities instead has spatial norm above $0.97$ in scaled units. When branches remain open, their relative operator contains a Weyl displacement and an additional phase $\sigma(f_-,f_+)/2$ for the two complete signed drives. The complex fringe can depend on the state. [The replay](dynamics.txt) reports the two phase terms separately. A close numerical angle without a closure check can be misleading.

The analysis establishes a chronological realization within the prescribed linear field theory. It does not construct the source or its reference qubit from the same matter, compute their gravitational stress, remove the canonical quantization premise or prove that arbitrary controls are available to a finite observer.
