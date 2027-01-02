# A finite reader for the two directions on a line

**R594 · A moving tag and a recoiling station**

[Hidden directions in R593](../Draft-R593/Moments.md) · [Clock precedent](../Draft-R593/Reader.md) · [Tests](quantum.py) · [Output](quantum.txt)

Eight possible momenta point to the corners of a cube. Four belong to one regular tetrahedron and four to its opposite. Swapping their populations leaves the homogeneous gravitational data of R593 unchanged. Here a local quantum interaction distinguishes them. One implementation rides with the particle. A second stays in a small region, where its reach has an exact geometrical limit in a snapshot. Neither needs an external spatial origin. The reader must carry a reference that says which tetrahedron to compare against.

Two striking features are worth testing. A station on a coordinate sheet gets **no** instantaneous sign information, even from the whole sheet. A station occupying just two diagonally opposite corners of one elementary cube can attain the maximum information advantage per site. And a clock reference and an orientation reference can be completely uninformative separately while together permitting an error-free answer for the two pure tetrahedra.

## 1. The two populations and a finite world

Write $v=(\pm1,\pm1,\pm1)$ and $s_v=v_xv_yv_z$. One uniformly selected particle in the two alternatives $\theta=\pm1$ has state

$$
 \rho_\theta=\frac18\sum_v (1+\theta b s_v)|v\rangle\langle v|,
 \qquad 0\le b\le1.
$$

Here $|v\rangle$ is a single **plane wave** in the indicated momentum, with a common spinless internal species. The mean momentum vanishes and the second moment is $I$. The third mixed moment is $\theta b$. Every even moment agrees. Multiplying the one-particle measure by four gives exactly the weights of R593. Use a diagonal mixture, with no additional phase information about the populations. The single selected particle need not have momentum zero. Section 7 gives a preparation with strictly zero total momentum.

Take a periodic cubic lattice of $N^3$ sites, $4\mid N$, spacing $a=\pi/2$, $\hbar=1$. Write position as an integer triple $x$. Momentum $p$ labels the character $\exp(iap\cdot x)$ with components in multiples of $4/N$ modulo 4. The free dispersion and sign operator are

$$
 E(p)=2-\sum_i\left(\frac{\cos(ap_i)}{\pi}
       +\left(\frac13-\frac1\pi\right)\cos^2(ap_i)\right),
 \qquad S(p)=\prod_i\sin(ap_i).
$$

The minimum energy is one. On all eight waves $E(v)=2$, $\nabla E(v)=v/2$, $S(v)=s_v$ and $\nabla S(v)=0$. Thus energy, momentum, group velocity and kinetic flux on this shell agree with the unit-mass R593 inputs. The derivative refers to the extension of the dispersion, since the allowed momenta are discrete. The cosine terms hop one or two sites along an axis. The product of sines hops between opposite corners of elementary cubes. In particular $S$ is a Hermitian, purely imaginary matrix in position space. These are finite-range couplings with actual crystal momentum. The lattice has a preferred frame. Its off-shell dispersion is different from a relativistic one and no gravitational law for these interactions has been supplied.

## 2. What the reader must bring

A cube symmetry $h$ permutes axes and changes signs. Put $\chi(h)$ equal to the product of the sign changes. Then $s_{hv}=\chi(h)s_v$. Even a proper quarter turn can exchange the tetrahedra. Handedness alone is insufficient. Allow the reader to carry a finite reference state $\rho$ on which the symmetries with $\chi=-1$ act as a real orthogonal involution $F$ and the others act trivially. Spinless time reversal is complex conjugation in the position and internal basis. It sends $v$ to $-v$. The calibrated state $\rho$ is independent of the unknown alternative. The accessible reference is included explicitly.

Consider a static cube-invariant and time-reversal-invariant instrument with neutral blank registers and a scalar, time-even binary record. Require performance robust to exchanging tetrahedra by rotating the **entire** preparation, and to running the same amount of time with either sign. Specifically compare at times $+t,-t$ from the same blank. At time $-t$ the probability equals the $+t$ probability on the conjugated input. This second requirement disallows a separately calibrated time arrow. It is stronger than requiring a time-reversal-invariant Hamiltonian. Use equal priors on $\theta$. With only one selected particle, define

```math
 D=\tfrac14(\rho-F\rho F-\rho^*+F\rho^*F),\qquad
 \boxed{P_{\rm best}=\tfrac12(1+b\|D\|_1)} .
```

A star here means entrywise conjugation. This optimum is for a prescribed completion magnitude of the elapsed time, with the reader constructed below. It also holds for a self-reported ready branch of that construction. It makes no promise of completion at every unknown time.

**Upper bound.** The worst sign of elapsed time cannot outperform the average over the two. Average the two inputs over the cube and the two time choices. Equivalently average over applying the tetrahedral exchange and complex conjugation independently. Since each reverses the population contrast, the difference of averaged joint states is

$$
 2b A\otimes D,\qquad A=\tfrac18\sum_v s_v|v\rangle\langle v|.
$$

Here $`\|A\|_1=1`$. A binary effect between zero and identity extracts at most the positive eigenvalue sum of the difference. For equal priors this gives the displayed bound. It applies to unconditional decisions, including a guess on a missing record. An arbitrary instrument with selective abstention need not obey the same bound on its selected subensemble.

**Reference examples.** Let $X,Y,Z$ be Pauli matrices, $F=X\otimes I$. One bit is a tetrahedral pointer whose two positions are exchanged under a quarter turn. The other can be the two degenerate senses of circulation of a four-level internal cycle. In the real cosine and sine basis the circulation is $Y$. The cycle labels may be scalar internal states. On this restricted reference space both levels have the same energy. A common positive rest offset can be added without changing any transition. The assumption that the reference transforms in this way is a hardware input.

* For $\rho=(I+rZ)\otimes(I+cY)/4$, the contrast is $|rc|$.
* For $\rho=(I\otimes I+Z\otimes Y)/4$, both marginals are maximally mixed, yet $`\|D\|_1=1`$. In a mixture of two equally likely branches both pointers reverse together. Their relative sign never changes.
* If the reference is invariant under either exchange or conjugation, $D=0$. If the time sign is externally known, the second obstruction can disappear. For example use a known pointer $Z_r=+1$, a meter initially along $+X$ and interaction $g S Z_r Y_m$. It is time-reversal invariant. At $gt=\pi/4$ the meter's $Z$ reading is $-s_v$, but the two answers exchange at the reverse time. A constant shift can make this interaction positive.

## 3. A local autonomous instrument that attains the bound

Attach the reference, one blank meter and stages $0,\dots,L$ to the selected particle. This is an internal detector prepared on the particle. Section 6 removes that requirement. Set $Q=\mathrm{sign}(D)$, zero on the kernel, $P=Q^2$, $P_\pm=(I\pm X)/2$ on the meter, and $H_2=(X+Z)/\sqrt 2$. The transition

$$
 W(p)=(I-P)\otimes H_2+P\otimes P_+ +S(p)Q\otimes P_-
$$

is Hermitian with norm at most one. It squares to identity on the eight waves. In a nonzero $Q$ eigenspace of sign $q$, it leaves a blank meter in zero for $q s_v=+1$ and flips it to one otherwise. On the kernel the Hadamard gives a fair answer. The meter's mean $Z$ on wave $v$ is $`s_v\,\mathrm{tr}(\rho Q)=s_v\|D\|_1`$. Indeed both exchange and conjugation negate $Q$, so $\mathrm{tr}(\rho Q)=\mathrm{tr}(D Q)$. The product $S Q$ is even under both transformations. The same observation shows that a design calibrated to $D$ is a symmetric interaction, including when $D=0$.

With $g>0$, $L\ge1$ and $V_0=W$, $V_j=I$ for $j>0$, use the time-independent Hamiltonian

$$
 H=E(p)+gI-\frac{g}{L}\sum_{j=0}^{L-1}\sqrt{(j+1)(L-j)}
   \left(|j+1\rangle\langle j|\otimes V_j+\mathrm{h.c.}\right).
$$

Only one stage transition has a spatial hopping term. The stage and meter need $2(L+1)$ states times the reference dimension. The reference may use four states as above. The tag has no extra spatial centre. The design commutes with lattice translations and the full cubic action. It is real in position space. Each particle keeps its crystal momentum, and $\partial_i H(v)=(v_i/2)I$ on the eight waves. The signed quantity is measured by hopping, without an assumed central oracle for momentum.

The clock correction $H-E$ lies between zero and $2g$. To see this, bound a path quadratic form by replacing each stage vector by its norm and each edge by its positive scalar magnitude. The scalar hopping matrix is $g/L$ times the sum of $L$ bit flips restricted to symmetric strings, in the basis of Hamming weights. Its norm is $g$. On shell, conjugating by the stage-diagonal blocks $I,W,\ldots,W$ reduces the Hamiltonian exactly to that scalar path plus the offset. From stage zero the stage $j$ amplitude, up to phase $\exp(-it(E+g))$, is

$$
 \sqrt{\binom Lj}(i\sin u)^j\cos^{L-j}u,\qquad u=gt/L.
$$

At every $j\ge1$ the data have undergone $W$, since the conjugating block is then $W$. This proves the instrument attains the bound identically at either sign of $\tau=\pi L/(2g)$. For any elapsed time the internal ready flag $j\ge1$ has probability $1-\cos^{2L}u$, independent of momentum, sign and reference. Conditional on this flag the decision works with the same accuracy, even with unknown elapsed time. If a fair answer replaces failure, multiply the advantage above one half by the ready probability. With finite $L$ the clock returns to its blank after $2\tau$. This is a readable window, without permanent storage or a specification of the next reader.

**Bandwidth and energy.** In the dynamic blank the tag raises mean energy by $g$ and has energy standard deviation $g/\sqrt L$. On the source shell the variance follows from the first edge. With any static Hamiltonian, a pure initial state and a ready projector of initial probability zero, the probability $p$ obeys $|\dot p|\le2\Delta H\sqrt{p(1-p)}$ by centring the Hamiltonian and projector in their commutator and applying Cauchy–Schwarz. Integrating gives $|t|\Delta H\ge\arcsin\sqrt{p(t)}$. The single-edge clock saturates it up to its first maximum. A strictly sharp total energy cannot produce changing unconditional probabilities. One can instead prepare a stationary history at energy 2 on each wave. Use stage amplitudes $\sqrt{\binom Lj/2^L}$ and the same dressing blocks $I,W,\ldots,W$. This is the scalar all-plus ground state after dressing. Conditioning on a nonblank stage gives the answer. That preparation already contains the correlations. It does not describe a fresh record created from an uncorrelated blank.

**Detuning.** For $L=1$, a definite $q=\pm1$ and $s=S(p)$, at $\tau$ the missed flag probability is $(1-y^2)/2$ and the joint wrong-and-ready probability is $(1-y)^2/4$, where $y=\sin(\pi|s|/2)$. In the meter's two $X$ sectors the edge acts by $1$ and $sq$, giving these expressions directly. If $|p_i-v_i|\le\delta<1$ then $1-|s|\le h=3(a\delta)^2/2$. The probabilities are at most $\pi^2h^2/8$ and $\pi^4h^4/256$. This is a calibration check on momentum spread, with ideal couplings and timing.

## 4. What a stationary observer can see in one snapshot

A tag has access wherever its particle goes. A strictly local station has a different limit. Let $R$ be an arbitrary set of sites, $P_R$ its position projector. Count $n_c$ sites of each coordinate parity $`c\in\{0,1\}^3`$ and write $\bar c$ for the opposite triple. Suppose the only access is to the one-particle field restricted to $R$ in an instantaneous snapshot, with a calibrated frame. Tracing out the exterior leaves the same vacuum weight $1-|R|/N^3$ for both alternatives. The best equal-prior decision succeeds with probability

```math
 \frac{1+b f_R}{2},\qquad
 \boxed{f_R=\|P_R A P_R\|_1=
 \frac{2}{N^3}\sum_{\{c,\bar c\}}\sqrt{n_c n_{\bar c}}
 \le \frac{|R|}{N^3}}.
```

The sum runs over four unordered pairs. Indeed

```math
 A_{xy}=\frac{-i}{N^3}\prod_{k=1}^3\sin\!\left(\frac\pi2(x_k-y_k)\right).
```

It vanishes except between complementary parity classes. On a fixed such pair the nonzero rectangular block is an outer product up to a constant phase, since shifting either site by two along one axis just changes the sign. Its single nonzero singular value is $\sqrt{n_c n_{\bar c}}/N^3$ when both sets are occupied. The adjoint block contributes equally. The positive spectral subspace gives the optimal binary test. The inequality follows from the arithmetic and geometric means, with equality exactly when each complementary pair balances.

A layer of any fixed coordinate is completely blind. Two opposite corners of a unit cube suffice to attain the bound for their volume fraction. One full elementary cube also attains it. These conclusions concern measurements of the **complex field**, including off-diagonal coherences. Counting occurrences in position alone gives no information. The two-site optimum presumes a calibrated basis across the pair. For a cube invariant under rotation about its centre, imposing the restrictions of section 2 multiplies the advantage by $`\|D\|_1`$, since the same averaging gives the difference $2b(P_RAP_R)\otimes D$. Its spectral test is symmetric. A region that changes under the rotations may itself supply a reference and has to be included in the transformation. The snapshot inequality does not apply without modification to a station that gathers data over a long time.

## 5. Why the station has to account for recoil

With a separate station coordinate, an interaction $V$ supported on source positions in $R$ satisfies $V=P_R V P_R$ for a fixed station. Suppose the translated copy $R+x$ misses $R$. Conjugating $V$ by translation of the source alone produces an operator supported on an orthogonal spatial subspace. Hence $`\|[V,T_x]\|=\|V\|`$. In particular, a nonzero interaction of this type cannot commute with all translations of the source alone. The argument also holds conditional on each stationary detector position for a position-diagonal interaction. It allows a design that restores the incident momentum at the end. A permanently attached tag escapes the hypothesis because its interaction acts throughout the lattice.

## 6. A quantum station with genuine momentum exchange

Give the station a position $y$ on the same torus, a two-stage clock, a blank bit and the section 2 reference. Begin with a fixed rest energy $E_d>0$. Its translational band is initially flat, a heavy-detector idealization with no kinetic cost to storing a crystal momentum. The interaction will entangle station momentum and field momentum. Initially one may put the station in the uniform zero-momentum state. This uses no localized external origin. Treat $y$ as the lower corner of the cube $`R_y=y+\{0,1\}^3`$, with the centre transforming as the detector position under the cubic group.

Set $Q=Z\otimes Y$ on the reference, prepared in its $+1$ space, for example in the correlated state of section 2. Write $P_y=P_{R_y}$ and define

$$
 K_y=N^3 P_y A P_y,\qquad
 W_y=I-(P_y\otimes I-K_y\otimes Q)\otimes P_- .
$$

By section 4, $K_y$ has one unit-magnitude entry per cube row, at the opposite corner. Also $K_y^2=P_y$ and $K_y|v\rangle=s_v P_y|v\rangle$. For the latter, the eight plane waves restricted to these eight sites are orthogonal with squared length $f=8/N^3$. Consequently $W_y$ is a Hermitian involution. It is identity outside the cube. Inside, it flips the meter when the signs disagree and leaves it alone when they agree. The clock runs everywhere. The deviation from its free motion is confined to the eight sites. The full Hamiltonian is

$$
 H_{\rm station}= E(p)+E_d+gI
 -g\sum_y |y\rangle\langle y|\otimes X_{\rm clock}\otimes W_y .
$$

The clock interaction is positive after including its shift $gI$. Its matrix elements are real because $K_y$ and $Q$ are both imaginary. Cube symmetries multiply both by the same sign. Simultaneously translating station and source just permutes the summands. Thus their total crystal momentum is conserved exactly. The station has two stages, four reference states, one output bit and $N^3$ positions. We assume a single particle can couple to this station. The test does not model independent simultaneous hits by many particles.

**A finite-time detection bound.** At any time a matching $s_v=+1$ wave gives no click, since $W_y$ is then identity on the input and free motion preserves the wave up to phase. For $s_v=-1$ at $|t|=\pi/(2g)$,

$$
 \Pr(\text{meter one})\ \ge\ f\left(1-\frac{\sqrt2}{g}\right)^2,
 \qquad g\ge\sqrt2 .
$$

Energies use the units of section 1. For the proof first replace $E(p)$ by $2I$ in the evolution, retaining all other terms. Up to a phase, this ideal evolution is $\cos(gt)I+i\sin(gt)X_{\rm clock}W_y$. At the stated time the meter-one branch has norm $\sqrt f$. In the actual evolution the perturbation $E(p)-2I$ has norm at most one and annihilates the initial wave for any fixed internal state. On the ideal intermediate state it therefore acts only on the difference between the conditional flip and identity. Its output has norm at most $\sqrt{2f}|\sin(gt)|$. Integrate the derivative of the actual backward propagator times the ideal forward propagator. The endpoint state error is at most $\sqrt{2f}/g$, which gives the inequality after projection. The same estimate holds for the reverse time and any station position superposition because the position blocks are orthogonal. A click is self-identifying. Inferring a matching sign from silence requires an opportunity to complete the observation. The bound uses a specified duration and the model does not export a permanent archive.

**The cost in the fast limit.** For the opposite sign the limiting state after the clock flips, suppressing the unchanged reference, is

$$
 (I-P_y)|v\rangle|0\rangle+P_y|v\rangle|1\rangle .
$$

The hit probability tends to $f$, reaching the visibility bound of section 4 for the two pure alternatives with one click rule, hence success $(1+f)/2$. A source momentum measurement at the end would find $v$ again with probability $(1-f)^2+f^2$. For a station starting in zero momentum the complementary probability $2f(1-f)$ represents nonzero station recoil. Total momentum fixes its value opposite the source change modulo reciprocal momentum. The source's mean bare energy changes in the limit by

$$
 2\langle v|P_y (E-2I)P_y|v\rangle
   =-\left(1-\frac{3}{\pi}\right) f .
$$

The equality on the left follows by expanding the two branches and using $(E-2I)|v\rangle=0$. In the cube the nearest-neighbour expectation vanishes by the quarter-period phases. Each squared cosine gives $f/2$ because a two-step displacement leaves this cube. At every finite $g$ the change is balanced by the clock and its interaction in the exact autonomous Hamiltonian. One cannot compute this balance by taking the limiting state and then multiplying its zero correlation by an unbounded coupling. The fast limit uses unbounded energy. A finite example on $4^3$ sites at $g=2$ gives hit probability $0.124376594$ against a limiting $0.125$, and recoil probability $0.217803389$. The station stores crystal momentum, without a derived continuum mass, momentum-dependent recoil energy or gravitational field.

**Giving the station a finite recoil energy.** Now add station kinetic energy

$$
 B(k)=\alpha\sum_{i=1}^3(1-\cos(ak_i)),\qquad \alpha>0,
$$

with station crystal momentum $k$ and the same zero-momentum preparation. Near rest this corresponds to an effective mass $1/(\alpha a^2)$. The detector itself can now hop. The total translation symmetry and the zero click probability for the matching sign persist. The same perturbation proof works on the entire two-body state, since $E(p)-2I+B(k)$ annihilates the undisturbed input and has norm at most $1+6\alpha$. In the hit bound replace $\sqrt2$ by $\sqrt2(1+6\alpha)$, also in the threshold for $g$.

The station gains **$3\alpha f$ mean kinetic energy** in the fast limit on an opposite-sign input. Indeed the conditional source and meter outputs for detector positions separated by one site have overlap $1-f$. The two cubes share four sites, so the assignments of the meter disagree on exactly eight sites. The expectation of each station cosine is this overlap. Combining the two energy changes gives the limiting draw from the clock and coupling,

$$
 \lim_{g\to\infty}\big(g-\langle H_{\rm clock+interaction}\rangle_{\rm out}\big)
 = (3\alpha-1+3/\pi)f .
$$

At $\alpha=1/3-1/\pi$ this draw vanishes in the limit, despite nonzero mean energy transfer between the bodies and nonzero momentum exchange. This balance concerns expectation values. Clock bandwidth and preparation energy still grow with $g$. The stationary and moving detectors have the same limiting hit and recoil probabilities but very different energy accounting.

At finite $g=4$, $N=4$ and $\alpha=1/6$, the opposite-sign input gives hit probability **0.124878675**. The detector gains 0.062398469 in kinetic energy, the incident particle loses 0.006114546, and the rest is supplied by the clock and interaction. In the total-momentum-$`v`$ sector, write the state as $N^{-3/2}\exp(iav\cdot y)\phi(x-y)$. The field kinetic term acts by $E(p)$ and the station by $B(v-p)$ in the relative wave. The relative Hamiltonian is therefore finite even with the detector motion included. The test reconstructs both position registers and checks the energy against the joint momentum distribution.

## 7. What it takes to separate five populations

Realize the five R593 biases $\beta=-1,-1/3,0,1/2,1$ by $6(1+\beta s_v)$ particles in each direction. Each preparation contains 48 particles with total crystal momentum zero even before reduction modulo 4, bare energy 96, second moment $48I$ and the same symmetrized distribution. Use distinguishable packets or independent species with a random permutation of the momentum assignments. The tag set is fixed before the assignment. This implements selection without replacement, with no knowledge supplied to the selector. The tags have an additional common energy cost. In section 3 the mean cost is $ng$ for $n$ tags in their independent blank states.

The counts $K$ with positive sign are $0,16,24,36,48$. With perfect reference and completed tags the sign count $r$ is hypergeometric. Under equal priors the best identification probability from the $n$ sign outputs is exactly

```math
 \frac{1}{5\binom{48}{n}}
 \sum_{r=0}^n\max_{K\in\{0,16,24,36,48\}}
 \binom{K}{r}\binom{48-K}{n-r}.
```

Impossible choices have coefficient zero. The sign order carries no extra information by exchangeability. For certainty the smallest sufficient number of tags is **41**. The two nearest counts differ by eight. With seven unobserved particles the possible observed count intervals are disjoint. With eight unobserved particles the counts 16 and 24 can both yield 16 positive signs, and smaller samples cannot improve the zero-error threshold. At 40 tags success is already approximately 0.999610. One tag perfectly distinguishes the two extreme preparations. The 41-tag statement refers to these five populations and this sampling design. It presumes access to the resulting meter records. Routing them to a common register through local interactions remains a separate task. When there are several tags, the independently prepared references specify a common calibrated sign. A common unknown reversal across all tags would survive repetition.

## 8. Verification and outstanding physics

Run **python -B quantum.py** with NumPy and assertions enabled. The [transcript](quantum.txt) includes direct density-matrix comparisons, all 48 cubic actions on a random lattice vector, translation and time-reversal checks, full position-space time evolution for all eight waves at both time signs, finite clock spectra, detuning tests, exact hypergeometric decisions and random region trace norms. The flat-band station simulation diagonalizes the complete moving-source, clock and meter Hamiltonian in a fixed position and $Q=+1$ block. The mobile detector simulation uses fixed total momentum. Translating the result and Fourier-transforming both spatial registers independently checks compensating recoil. The numerical tests are examples supporting the algebra, with no Lean formalization in this file.

The result answers a specific question left open by the homogeneous experiment. The odd population is physically accessible in another finite dynamics, through a local coupling with a known transformation under spatial and temporal reversal. The sign is relational. The instrument can be attached or it can recoil. These designs assume a cubic dispersion, reference resources, coherent hopping, and specified preparations. They do not establish that the required coupling follows from bounded observation, that arbitrary continuum rotations can be calibrated exactly, or that the device and the R593 spacetime can be put into one self-consistent evolution.
