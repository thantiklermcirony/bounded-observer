# Can short trips select one cone for several kinds of matter?

**Bounded Observer R588 · A conditional reconstruction and an equilibrium mechanism**  
[Independent calculation](metric.py) · [Results](metric.txt)

A position detector can miss a change of internal state during flight. Here are two finite machines with **the same transition probabilities through sixth order at every destination**. In one, two independent kinds of excitation propagate with different rest gaps. In the other the motion keeps mixing them. A reading halfway through an out-and-back trip resolves the ambiguity. At a longer wait, an ordinary return test distinguishes this particular pair with less than 1% error using 150 trials.

The calculation leads to two general results.

1. In a specified class of graphs, short-time **position records alone** can certify a common spatial wave operator and diagnose the internal mixing. The result allows arbitrary matrices on the links before testing. Several masses can survive. In a long-wavelength scaling limit their wave equations have the same characteristic cone. At fixed lattice spacing even their fastest group velocities can differ.
2. For a separate variational model on open boxes, **maximizing a free fermion partition function at sufficiently high temperature selects the required destructive interference and alternating potential together**. This includes onsite matrices with several distinct absolute eigenvalues. The model holds link strengths and local absolute spectra fixed and lets the orientations change without extra cost. Equilibration of the particles alone would never vary a fixed Hamiltonian. Section 6 removes even the premise of equal strengths between carriers in a joint large-budget and high-temperature limit.

These are written arguments and synthetic calculations. No physical implementation of the variational rule is asserted.

## 1. What the observer is given

Use a finite direct sum of internal spaces indexed by the positions $x$. The Hamiltonian $H$ is Hermitian, constant in time. Its blocks are $V_x=H_{xx}$ and $T_{yx}=H_{yx}=T_{xy}^\dagger$ for distinct positions. Prepare the uniform mixture at one position. Measure position sharply, preserving its entire internal space on each outcome. No spin preparation, internal readout, phase reference or time reversal is needed. Time is calibrated and $\hbar=1$.

Let $p_{yx}(t)$ be the probability of reading $y$ after time $t$ from $x$. Let $b_{yx}(t)$ be the **joint** probability of reading $y$ after $t$ and $x$ after another $t$. Both use fresh preparations. A subscript in square brackets denotes a power-series coefficient, with the factorial already divided out. Define $r_{yx}=[t^2]p_{yx}$ for distinct positions.

Join $x,y$ if $r_{yx}>0$. This tests exactly for a nonzero block because $r_{yx}=\mathrm{Tr}(T_{yx}^\dagger T_{yx})/\dim\mathcal H_x$. Require the rates to agree in opposite directions. On a connected graph this certifies a common internal dimension $n$. Use $\tau=\mathrm{Tr}/n$ within a site and $`\|A\|_2^2=\tau(A^\dagger A)`$.

**Graph test.** Require the connected graph at every position through three steps to be isomorphic, as a rooted graph, to the three-step neighbourhood of the integer grid with moves $\pm e_i$, $d\ge2$. Its degree fixes $2d$. This is a restrictive, observable combinatorial premise. No physical lengths or angles are needed. [Benjamini and Ellis, Theorem 1](https://arxiv.org/pdf/1409.7587#page=3) give a covering by that grid under even slightly weaker conditions. We work on the lift. With our stronger ball premise the cover is one-to-one on each three-ball by surjectivity and equality of ball sizes. Thus squares and opposite directions lift as stated. A quotient can still carry global twists.

## 2. Four local tests for the hopping and rest terms

Write a two-step endpoint $z\ne x$ as straight when it has one common neighbour with $x$, and as a corner when it has two. Require the following identities at all sites.

| Observation | Test |
|---|---|
| An edge traversed and retraced with a middle reading | $[t^4]b_{yx}=r_{yx}^2$ |
| A corner reached without a middle reading | $[t^4]p_{zx}=0$ |
| A straight continuation through $y$ | $4[t^4]p_{zx}=r_{yx}^2$ |
| The same unobserved corner at the next even order | $[t^6]p_{zx}=0$ |

**Result.** These are equivalent on the lift to the following description in some choice of internal bases. There are constants $a_i>0$ and Hermitian matrices $C,M$ such that

```math
 T_{x+e_i,x}= \mathrm{i} a_i(-1)^{\sum_{j<i}x_j} I,\qquad
 V_x=C+(-1)^{\sum_j x_j} M .
```

Here the factor before the strength is the imaginary unit. No commutation between $C,M$ is assumed. The local rates give $r_i=a_i^2$.

**Proof.** The first reading gives $\tau((T^\dagger T)^2)$ at fourth order. Subtracting $r^2$ gives $`\|T^\dagger T-rI\|_2^2`$. Thus each edge is a positive weight times a unitary. In a corner, four times the second test coefficient equals

```math
 \|T_{zy}T_{yx}+T_{zw}T_{wx}\|_2^2 ,
```

where $y,w$ are the intermediate sites. The two ordered transports must be negatives of one another, with equal weight products. Applying this on both diagonals forces opposite weights equal. Indeed the four positive cyclic weights satisfy $ab=cd$ and $bc=da$. The straight test compares the product along a straight continuation with the square of the first weight, forcing identical weights there too. Thus one strength per direction suffices everywhere.

The unitary product around any square is $-I$. Divide every oriented edge unitary by the corresponding scalar phase in the displayed formula. The resulting product around any square is $I$. On the grid, interchanging consecutive different axes by a square and cancelling backtracks reduces any closed walk to an empty walk. The new transport is path independent and defines an internal basis at each site by transport from the origin. This proves the first formula. Arbitrary mixtures of internal labels encountered along open links can disappear in this basis.

The first two amplitudes at a corner vanish. At order three, only two hops and one onsite action can contribute. The two end insertions cancel and the intermediate ones subtract. The fourth test coefficient is therefore $`r_i r_j\|V_y-V_w\|_2^2/36`$ in these bases. All positions of a given parity are connected by such diagonal displacements. The vectors $\pm e_i\pm e_j$ generate precisely the even sublattice when $d\ge2$. Thus only two onsite matrices survive. Their half-sum and half-difference give $C,M$. Each implication reverses. All coefficients used here involve paths within the covered three-ball. The criterion holds on a quotient even when there is no single-valued global basis of this form.

## 3. Does the rest label survive the motion?

For one directed edge in direction $i$, abbreviate $p=p_{yx}$, $b=b_{yx}$, $r=r_i$, and put

$$
 R=\sum_j r_j,\qquad \lambda=2R+r,\qquad
 \mu=\lambda^2+2\sum_j r_j^2-r^2,\qquad
 L=[t^6]p/r,\quad U=[t^8]b/r^2-2L .
$$

**Identity.** Once the preceding tests pass, these position data determine

$$
 m_2=\tau M^2=-3[t^4]p/r-\lambda,\qquad
 m_4=\tau M^4=9U-\lambda^2-2\lambda m_2 ,
$$

```math
 \boxed{\ \|[C,M]\|_2^2=90\left(L-\frac25U-\frac{\mu-\lambda^2}{60}\right).\ }
```

Zero on the right is necessary and sufficient for a common basis of independently conserved internal labels on the lift. More precisely, after the hopping is scalar the two onsite matrices can be simultaneously diagonalized exactly in this case. The data are unchanged by a common internal basis change or a shift of the origin of energy. A positive obstruction means that the signed rest matrix and the common offset cannot be diagonalized in the same internal basis. It does not imply that every initial state changes its mass squared. Even a scalar $M^2$ can coexist with this obstruction.

**Derivation.** Call the hopping part $K$ and the parity sign $\beta_x=(-1)^{\sum x_j}$. With $S_v$ the grid shift by $v$,

```math
 K^2=2R I-\sum_j r_j(S_{2e_j}+S_{-2e_j}),\qquad \{K,\beta\}=0 .
```

Consequently $`(K^3)_{yx}=\lambda T_{yx}`$ and $`(K^5)_{yx}=\mu T_{yx}`$. For the latter, the constant coefficient of $K^4$ is $4R^2+2\sum r_j^2$ and its coefficient at $2e_i$ is $-4Rr$. The sign of the hop back from there supplies the plus sign. Paths of length five connecting neighbours stay within three steps of their start.

Write $A=C+M,B=C-M$ in the order of the two sites, interchanging the sign of $M$ if necessary. Divide the adjacent amplitude by the scalar hopping. It begins

$$
 -itI-\tfrac{t^2}{2}(A+B)+\tfrac{it^3}{6}(A^2+BA+B^2+\lambda I)+O(t^4).
$$

Multiplying by its adjoint in either order gives $t^2 I-t^4(\lambda I+M^2)/3+O(t^5)$, with zero cubic coefficient. The joint $b$ is the trace product of the forward output and the reverse effect. The reverse block at $t$ equals the adjoint of the forward one at $-t$, so the sixth trace coefficients agree. Hence $9U=\tau(\lambda I+M^2)^2$. This proves the moment formulas.

If $C$ commutes with $M$, removing the common evolution $e^{-itC}$ and using $(K+\beta M)^2=K^2+M^2$ gives

$$
 L=\frac{\tau(\lambda I+M^2)^2}{36}
    +\frac{\mu+2\lambda m_2+m_4}{60}.
$$

Without commutation, the sixth coefficient terms with four or more total hops between the amplitude and its conjugate contain at most two onsite letters. Trace removes order at that degree, so the same expression applies to those terms. The remaining part comes from one hop on each side. Up to the hopping and a phase that amplitude is

```math
 \int_0^t e^{-i(t-s)B} e^{-isA}\,ds .
```

For spectral projections $P_a$ of $A$ and $Q_b$ of $B$, its squared norm has sixth coefficient $\sum_{a,b}\tau(Q_b P_a)(b-a)^4/360$. This follows by expanding the squared integral of a scalar exponential. The numerator equals

```math
 \|B^2-2BA+A^2\|_2^2=\|4M^2-2[C,M]\|_2^2
 =16m_4+4\|[C,M]\|_2^2
```

by the orthogonality of the blocks $Q_b P_a$ and then of Hermitian and skew-Hermitian parts in the real trace product. The extra term in $L$ is therefore $`\|[C,M]\|_2^2/90`$, proving the identity.

**How much of the mass list is visible?** On the grid when the defect vanishes, the probability of $j$ consecutive successful hops on the same alternating edge is $\tau f_t(M^2)^j$, where $f_t$ is the ordinary one-hop probability conditioned on the eigenvalue of $M^2$. It has expansion $r t^2[1-t^2(\lambda+m^2)/3+O(t^4)]$. Taking moments of $3(1-f_t/(rt^2))/t^2-\lambda$ by binomial expansion and letting $t$ tend to zero recovers $\tau M^{2j}$. On a finite quotient these limits require care because many successive unconditioned propagators allow winding. For the two moment formulas above the short paths already suffice. For higher moments one can work on the lift or boxes growing with the desired order. If $n$ is known, the first $n$ power sums identify the squared masses with multiplicities by Newton's identities. Neither their signs nor commuting internal energy offsets follow from this test.

## 4. The large-scale geometry

Use the grid or increasing systems before wraparound. Set $c_i=2h a_i$, with $h$ the coordinate increment assigned to each label, and take $c_i$ fixed in the scaling limit. This fixes the space-time comparison from the measured rates up to units. The graph did not assign lengths to directions. The forms below are diagonal in the supplied grid axes, which are a substantial discrete structure.

In each simultaneous internal eigenspace remove its scalar energy offset. Group the Fourier modes $hp+\pi\alpha$ with $`\alpha\in\{0,1\}^d`$. In this finite block the generator and its square are

$$
 H_h(p)=m\Gamma_0+\sum_i c_i\frac{\sin(hp_i)}h\Gamma_i,\qquad
 H_h(p)^2=\left(m^2+\sum_i c_i^2\frac{\sin^2(hp_i)}{h^2}\right)I .
$$

Here $\Gamma_0$ flips all the bits of $\alpha$ and $\Gamma_i$ multiplies by $(-1)^{\alpha_i}$ and flips all bits before $i$ in axis order. These are Hermitian involutions anticommuting pairwise, directly from the hopping phases. The internal index of the Fourier block is additional to the measured position labels. This is the familiar staggered lattice construction. Unwanted copies of continuum modes can survive. See [Diamantini, Langmann, Semenoff and Sodano, Appendix B](https://arxiv.org/pdf/hep-lat/9301014#page=37). The inverse question above concerns inferring that form without having specified these matrices.

**Continuum statement.** At fixed momentum the norm difference between the lattice and linear generators is at most $h^2\sum_i c_i|p_i|^3/6$ by Taylor's inequality. The unitary discrepancy is at most this times $|t|$ by integrating the difference of the evolutions. Thus the approximation is uniform on compact momentum and time windows. In the limit all the equations separately square to

$$
 (\partial_t^2-\sum_i c_i^2\partial_i^2+m^2)\psi=0.
$$

The common characteristic equation is $\omega^2=\sum_i c_i^2u_i^2$. Each independent mass has the same limiting velocity ellipsoid $\sum_i v_i^2/c_i^2\le1$. Equivalently the cone is the null set of $dt^2-\sum_i dx_i^2/c_i^2$. Standard wave energy gives the propagation bound for compact initial data in the limiting equation. In the rescaled coordinates $x_i/c_i$, the magnitude of normal energy flux is bounded by energy density by $2ab\le a^2+b^2$. Integration outside an expanding sphere proves the assertion. The limiting speeds are approached by high-momentum packets. The overall metric normalization and any boost symmetry of an interacting theory remain additional questions.

**A fixed lattice has a different answer.** The largest positive coordinate velocity in direction $i$ for one mass is exactly

$$
 v_{i,\max}=\sqrt{c_i^2+h^2m^2}-h|m| .
$$

Differentiate the energy. Other sine components only enlarge the denominator. With $s=\sin^2(hp_i)$ maximize $c_i^4s(1-s)/(h^2m^2+c_i^2s)$ over $[0,1]$. This yields the formula, with the zero-mass case understood by limits. Thus the macroscopic common law has finite-spacing corrections even after every proposed local test passes.

**Excluding tiny precursors.** A finite lattice or continuous-time hopping model does not acquire a sharp causal cutoff from the differential equation. For a unit vector state supported at $u\cdot x\le0$ in physical coordinates on the grid, the one-particle probability beyond $u\cdot x\ge vt$ at $t>0$ satisfies, for any $\theta>0$,

```math
 P\le \exp\left[-2t\left(\theta v-
 \sqrt{\sum_i c_i^2\,\sinh^2(\theta h u_i)/h^2}\right)\right] .
```

Conjugate the dynamics by $e^{\theta u\cdot x}$. In the momentum block this is $p\mapsto p+i\theta u$. The imaginary Hermitian part is a real sum of the anticommuting $\Gamma_i$, with coefficients $c_i\cos(hp_i)\sinh(\theta h u_i)/h$. Its norm is bounded by the square root displayed. Integrate the norm growth of the conjugated state and remove the weight on the target. Finite-support vectors justify the conjugation by the convergent hopping series, then use density. Therefore any speed above $\sqrt{\sum_i c_i^2u_i^2}$ has exponentially suppressed arrivals even after a subexponential number of repetitions. For related general upper bounds see [Cedzich, Joye, Werner and Werner](https://arxiv.org/abs/2408.02108).

This outer support is sharp in the massless case and in the limit $h\to0$ for each fixed mass. Take momentum $p=P u$, first making $P$ large relative to the mass and then $hP$ small. The directional derivative of the positive energy approaches $\sqrt{\sum_i c_i^2u_i^2}$. For any strictly lower speed there is a smooth patch with larger velocity. A point launch with the internal state mixed has positive weight there. To see this, average also over the $2^d$ starting sites in one parity cell. In the folded momentum representation this is proportional to identity at each momentum. The characteristic function of displacement divided by time pairs projectors at momenta differing by a fixed vector divided by time. Away from the finitely many nodal points the cross terms vanish by orthogonality in the limit and each same-band term gives the exponential of the corresponding group velocity. Bounded convergence then yields the velocity distribution with the normalized trace weights. Thus a broad detector above the lower threshold receives positive limiting mass. No claim of one-shot transmission to a fixed small receiver follows. R587 *Cone* explains this distinction. Taking $P$ large costs energy and is separate from the fixed-window continuum approximation.

**Two failures.** With scalar equal-phase links $T_{x+e_i,x}=\mathrm{i}a_i I$ and zero onsite term, all strengths and measured retracing tests pass. Corner amplitudes add. The velocity body becomes the box with support $\sum_i c_i |u_i|$. Conversely, take two independent staggered copies with different strengths along one axis and present the same position labels to both. Corner interference still cancels. The fourth retracing excess on that axis is the variance of the two squared strengths and detects the speed split. A weakly populated extra type can make that excess small while keeping a different fastest speed. Exact saturation cannot be substituted by a fixed numerical tolerance with no lower bound on tested weight.

## 5. What could select those cancellations?

Here is a sufficient equilibrium principle within a restricted model. It applies in any dimension $d\ge2$. The point is to vary an actual physical functional instead of requiring zero corner readings as a postulate. The functional itself and its variable parameters require a separate physical justification.

Use a finite open rectangular grid box. Fix a positive strength $a_i$ per direction. On each edge allow an arbitrary unitary $U_{yx}$ times the specified strength, with the adjoint on reversal. Allow arbitrary Hermitian $V_x$ with one fixed multiset of absolute eigenvalues, having maximum $`M_*>0`$. In particular both signs of each local energy are allowed. Use the centered free fermion Hamiltonian with quadratic part given by $H$ and scalar subtraction $`\mathrm{Tr}\,H/2`$. The Gibbs log partition function per internal dimension at inverse temperature $b$ is

```math
 \Phi_b(H)=\frac1n\mathrm{Tr}\,\log(2\cosh(bH/2)).
```

Indeed a single energy level $e$ contributes $e^{be/2}+e^{-be/2}$, summing empty and occupied states. The scalar subtraction affects the comparison when the trace changes. One may instead impose a fixed total trace compatible with a minimizer of the defects, for example zero on an even box with a balanced staggered choice. The variational rule maximizes this function over static link and site choices at zero additional cost. It does not integrate over fluctuations of those choices.

**High-temperature theorem.** Let $`L=M_*+2\sum_i a_i`$ and $`z=\min\{\min_{i<j}a_i^2a_j^2,\min_i a_i^2 M_*^2\}`$. If

```math
 0<bL\le1/8,\qquad 2\cdot 6^5(bL)^6 < b^4 z/96 ,
```

then the global maximizers are exactly the choices satisfying

$$
 W_p=-I\quad\hbox{on each elementary square},\qquad
 V_yU_{yx}=-U_{yx}V_x\quad\hbox{on each edge}.
$$

$W_p$ is the product of oriented link unitaries around that square. The condition on temperature is conservative and independent of box size. The proof below uses no limit of zero temperature or infinite volume. In suitable bases these choices are the staggered model with $C=0$ and **any** one constant $M$ with the supplied absolute spectrum. Hence independent rest labels and a common continuum metric are selected together, conditional on the assumed budgets. In the case where all onsite matrices vanish one can drop every term involving $`M_*`$ and remove the second entry from the minimum.

The preference for flux $\pi$ has important precedents. [Lieb's flux-phase theorem](https://arxiv.org/abs/cond-mat/9410025) covers half-filled systems and includes interaction terms under its hypotheses. The elementary high-temperature argument here uses a different sufficient regime, with arbitrary unitary orientations and a separate onsite spectrum constraint. It gives no result about the low-temperature optimum. No priority claim is made.

### Proof

Choose a reference $`H_*`$ satisfying both conditions by the explicit phases and alternating matrix in section 2. Set

```math
 D_p=\|W_p+I\|_2^2,\qquad
 D_{xy}=\|V_y U_{yx}+U_{yx}V_x\|_2^2/M_*^2,\qquad
 D=\sum_pD_p+\sum_{\{x,y\}}D_{xy}.
```

Write $`\Delta_k=n^{-1}\mathrm{Tr}(H^k-H_*^k)`$. The second moment is fixed. The fourth moment is the sum of squared block norms of $H^2$. Diagonal blocks have fixed squared norms since they equal $V_x^2$ plus a scalar fixed by the incident strengths. Straight two-hop contributions have fixed norms too. The two diagonals of each square each occur in two orientations. A corner contribution is the squared norm of the sum of its two path matrices. In either orientation that equals $a_i^2a_j^2 D_p$, since reversing a loop takes an adjoint and changing its base conjugates it. The nearest-neighbour blocks are exactly the onsite defects above multiplied by the link and onsite scales. Hence

```math
 \Delta_4=4\sum_{p\parallel i,j} a_i^2a_j^2 D_p+
 2\sum_{\{x,y\}\parallel i}a_i^2 M_*^2 D_{xy}\ \ge\ 2zD ,
```

where the sums run over each square and unoriented edge once, with its own directions.

It remains to control **all** higher terms, including for arbitrarily small defects. For even $k\ge6$,

$$
 |\Delta_k|\le k^5 L^k D .
$$

Here are details of this estimate. Expand the trace in closed walks with steps that hop or stay. The number of stays $\ell$ is even by bipartiteness. Factor out the strength of each hop and $`M_*`$ per stay. Move all unitary transports to the left so that each normalized site matrix is conjugated back to the starting site by the preceding transport. Include the parity $`(-1)^{\#\text{preceding hops}}`$ in each conjugate, extracting the same sign from the product. Call the resulting matrices $B_j$. Compare them with $`A=V_{\rm start}/M_*`$. All are Hermitian contractions with $\tau B_j^\ell=\tau A^\ell$ for even $\ell$. Telescoping along the path gives

```math
 \sum_{j=1}^\ell\|B_j-A\|_2^2\le k^2\sum_{\rm hops}D_{xy}.
```

The final loop transport differs from the reference sign by a unitary $W$ after that sign is removed. Interchange different axes successively to group them, then cancel adjacent backtracks. This stays in the rectangular box and uses at most $k^2$ square swaps. Each swap differs from the reference minus sign in squared norm by $D_p$. Thus $`\|W-I\|_2^2\le k^2\sum_{\rm swaps} D_p`$, counting repetitions.

Up to the extracted signs, compare the real normalized trace of the product of $W$ and the $B_j$ to $\tau A^\ell$, its reference value. Interpolate all factors linearly from $I,A,\ldots,A$ to their actual values. Each intermediate factor is a contraction. Put $`s=\|W-I\|_2^2+\sum_j\|B_j-A\|_2^2`$. The second-order Taylor remainder in the product trace is bounded by $\ell s/2$. Indeed each ordered pair of differentiated factors contributes at most the product of their normalized Hilbert–Schmidt norms by trace Cauchy–Schwarz and the remaining contractions. At first order the unitary contribution is at most $`\|W-I\|_2^2/2`$ in absolute real part since $2I-W-W^\dagger=(W-I)^\dagger(W-I)$. For each Hermitian factor, $`|\tau((B_j-A)A^{\ell-1})|\le(\ell-1)\|B_j-A\|_2^2/2`$ follows by applying the same remainder estimate to the $`\ell`$th power with equal endpoint traces. Thus the difference is at most $ks$, also for $\ell=0$.

For a fixed step list use the same order of swaps in every admissible translate. Each specified hop, summed over starts, samples each corresponding edge at most once. Each specified swap similarly samples each corresponding square at most once. The summed trace difference for that shape before its scalar strength is at most $k^3(k\sum D_{xy}+k^2\sum D_p)\le k^5D$. The total of all scalar strength products is at most $L^k$, proving the claim.

Finally $\log(2\cosh(w/2))=\log2+w^2/8-w^4/192+\cdots$. Each nonconstant Taylor coefficient has magnitude at most one. This follows by bounding the absolute sum of the series of $\log(1+(\cosh(w/2)-1))$ on $|w|=1$ by $-\log(2-\cosh(1/2))<1$. The tail in the pressure difference starting at degree six is therefore bounded by $2\cdot6^5 (bL)^6 D$ using the geometric ratio bound $(7/6)^5 bL<1/2$. The fourth-order loss is at least $b^4 zD/96$. Hence every choice with $D>0$ has strictly lower pressure, and $D=0$ yields the reference pressure by the same bounds. This completes the finite-box proof.

**Physical limit.** The theorem is about choosing static coefficients. Nonunitary hopping blocks, different onsite absolute spectra, a background energy for the links, a fixed chemical potential without the centering prescription or general interactions can all change the variational question. Even in this model increasing all hopping strengths as $1/h$ requires checking the temperature condition again. This is not a derivation of the equilibrium postulate from the finiteness of an observer.

## 6. Can the speeds themselves be selected from one total budget?

The preceding theorem held all strengths fixed. Here the starting model even allows **different directional speeds for each carrier**. They share only one total kinetic budget. The distinction between a fixed lattice and a scaling limit becomes decisive.

Take any fixed finite number of independent sectors $s$ of the preceding variational model on the same open cube of side $N\ge3$ sites. Let $w_s>0$ be their fractions of the total internal dimension, summing to one. Keep their absolute onsite spectra fixed and bounded. Write $m_{2s},m_{4s}$ for their mean second and fourth powers. Vary the link and onsite orientations as before and now also the strengths $r_{si}=a_{si}^2\ge0$ independently, homogeneous along each axis within each sector. Constrain only

$$
 R_s=\sum_i r_{si},\qquad \sum_s w_s R_s=R .
$$

This is a constraint on the **sum of measured short-time hopping probabilities per time squared**, averaged over the box and internal states, up to a known boundary factor. Maximize the sum of sector log partition functions with weights $w_s$ as above. The sectors are independent for propagation. Their parameters compete for the same resource. Before taking the limit, a position measurement pooling sectors with different strengths can fail the first retracing test of section 2. Apply that test sector by sector if the sectors can be prepared separately.

Put

$$
 \nu=2(1-1/N),\quad B=(2/N)(1-2/N)+2(1-2/N),\quad A=\nu^2+B/d .
$$

At fixed $R$ and $N$, as $b\to0^+$ the optimizing squared strengths tend to

```math
 r^*_{si}=R_s^*/d,\qquad R_s^*=\max(0,(\kappa-\nu m_{2s})/A),
```

where the budget determines $\kappa$. In particular when all sectors remain active,

```math
 R_s^*=R+\frac{\nu}{A}\left(\sum_t w_t m_{2t}-m_{2s}\right).
```

Distinct mass spectra can receive unequal allocations. If the kinetic budget is small some sectors can even stop propagating.

**Proof.** Divide traces also by the box volume. The second moment is fixed, with weighted value $\sum_s w_s m_{2s}+\nu R$. In the fourth moment the minimum over orientations is attainable by the staggered choices for every allocation including those with zero strengths. Within one sector it is exactly

$$
 F_s=m_{4s}+2\nu m_{2s}R_s+\nu^2R_s^2 +B\sum_i r_{si}^2 .
$$

At a random box position, the numbers of neighbours along different axes are independent, each equal to one with probability $2/N$ and two otherwise. The square of the diagonal block of $H^2$ contributes the first three terms and the variance $(2/N)(1-2/N)\sum_i r_{si}^2$. Straight continuations add $2(1-2/N)\sum_i r_{si}^2$. The remaining blocks supply nonnegative defects as in section 5. The strictly convex weighted sum of these polynomials is minimized by equal division within each sector, then by the displayed constrained quadratic minimization. On the compact parameter set the pressure expansion after its fixed first two terms, divided by $-b^4/192$, converges uniformly to the fourth moment. This proves convergence of all optimizing allocations to the unique listed values.

**A common continuum cone.** In the same dimension and with fixed sector weights, take $h\to0$, $hN\to\infty$, $h^2R\to dc^2/4$ for $c>0$ and $bR\to0$ in fixed units. Then every global maximizer eventually has the exact alternating onsite matrices and flux of section 5 in every sector. Moreover

$$
 \boxed{\ \lim_{h\to0} 2h\sqrt{r_{si}}=c\quad\text{for every sector and direction}.\ }
$$

To see the uniformity in box size, all operator norms are $O(\sqrt R)$ by the budget and positive fixed weights. Per internal state and site the pressure remainder after the fourth term is $O(b^6R^3)$ uniformly, by the same series bound. Comparison with the optimal fourth-moment choice gives an excess fourth moment $O(b^2R^3)$. Since $B$ stays bounded below, subtracting the minimizing quadratic gives

```math
 \sum_s w_s \sum_i (r_{si}-r^*_{si})^2=O(b^2 R^3).
```

In particular all $r_{si}=R/d+O(1+b R^{3/2})$ and hence are comparable to $R$. Now the temperature test of section 5 holds for each sector. In that test $L=O(\sqrt R)$ and $z$ is bounded below by a positive constant times $R$ whenever $`M_*>0`$, or by a constant times $R^2$ for a sector with no onsite potential. Thus $b^2L^6/z\to0$. The exact orientation optimum follows. Use the interior or the infinite grid in applying section 4. For fixed times and initial states away from the boundaries, missing paths to a wall at graph distance $D$ are bounded by the exponential-series tail starting at $D$ with argument $O(t/h)$. This vanishes when the physical distance to the wall diverges. Compact momentum wave packets on the infinite grid may first be approximated by spatial truncation in norm before this comparison.

This selection uses the symmetry of the cube and freedom to redistribute strength, a centered free-fermion ensemble and an increasingly hot variational limit. It provides a mechanism linking a shared resource to a common cone without demanding equal strengths as input. It neither explains why nature would implement this optimization nor establishes that thermally excited states at these temperatures are the vacuum. The test particles in section 1 probe the selected one-particle Hamiltonian. Their preparation differs from the equilibrium ensemble used to select its parameters. Couplings between the competing sectors after selection have not been analyzed.

## 7. A finite pair of models and a test that could refute either

Take a periodic $10\times10$ array with the displayed hopping phases, $a_1=1,a_2=2$, two internal states at each position, and Pauli matrices $X,Y,Z$. Prepare the maximally mixed internal state at the origin. Use the rightward edge for section 3.

| Internal terms | $[t^4]p$ | $[t^6]p$ | $[t^8]b$ | $\tau M^2$ | $\tau M^4$ | $\lVert[C,M]\rVert_2^2$ |
|---|---:|---:|---:|---:|---:|---:|
| $C=0,\ M=I-Z$ | $-13/3$ | $1483/180$ | $357/10$ | 2 | 8 | 0 |
| $C=X-Y,\ M=X+Y$ | $-13/3$ | $1483/180$ | $3173/90$ | 2 | 4 | 16 |

At the measured coefficients, a change of the internal fourth moment compensates for ongoing mixing in the unobserved trip. Reading the intermediate site breaks this compensation. The calculation uses exact Gaussian integer block powers and rational coefficients. It verifies agreement of all 100 final-position probabilities from that starting state through order six and checks 54 directed-edge reconstructions. It does not claim that eight is the smallest degree for all possible instruments. An independent calculation applies unrelated internal basis rotations at each position of the commuting machine. All 200 eigenvalues agree with the folded momentum spectrum to within $10^{-11}$. Three nonzero-time joint hop probabilities also agree with the scalar sine propagator to within $10^{-11}$.

**A test with one wait per trial.** At time 5 the return probability to the starting position is approximately $0.064303290$ in the first case and $0.201423048$ in the second. For these particular machines the longer period gives a useful effect without estimating high derivatives. The [calculation](metric.py) uses the exact degree-160 Taylor polynomial on the two launch columns with integer numerators. The column sum bound gives $`\|H\|_{\rm op}\le10`$. Integrating the Taylor remainder for a unitary gives an amplitude error at most $\delta=50^{161}/161!$ and probability error at most $2\delta+\delta^2<10^{-12}$, also checked against floating-point diagonalization. Thus the first probability is below $0.06431$ and the second above $0.20142$.

* Under the two exact alternatives and independent repetitions, call the second model on at least 18 returns in 150 preparations. Exact binomial tails give error bounds 0.806% and 0.311%.
* Allow up to one percentage point of error in the return probability conditional on the entire earlier record. Call the second model on at least 27 returns in 225 preparations. The respective bounds are 0.969% and 0.156%. To see why history is allowed, threshold fresh uniform variates at each conditional probability. The resulting count is bounded on the relevant side by the corresponding extreme binomial count. The assumed conditional accuracy requires independent justification.

These counts cover only this specified pair. A third device can agree at time 5. Applying a confidence interval to the measured return fraction can reject both candidates when neither interval is compatible. For testing the general identities, one must instead estimate the short-time coefficients with error and truncation bounds. A degree-$`k`$ Taylor remainder for a position probability is bounded by $`(2t\|H\|)^{k+1}/(k+1)!`$ from the trace-norm commutator bound, with $`4t\|H\|`$ for a two-wait joint probability by the product rule and contraction of the projection instrument. Fitting high-order coefficients can be very expensive. No finite null result establishes exact cancellation.

**Equilibrium checks.** In an open six-by-six box with equal weights for two scalar sectors of absolute masses zero and two, the fourth-moment optimum at $R=1$ assigns $31/16$ to one sector and $1/16$ to the other. At $R=1/2$ the second gets zero. The code verifies the fourth-moment formula directly by diagonalization, checks the rational budget optimum on a grid that contains it and compares actual pressures at selected allocations. The example at inverse temperature 0.1 is a numerical comparison, outside the conservative analytic bound used for exact orientation selection. The thermodynamic calculation does not say that the two periodic machines above are Gibbs optima.

## 8. What this contributes

R578 *Front* extracted an outer speed from a scalar recurrence for discrete walks. R579 *Edges* used front amplitudes or coherent phases in a continuum pencil. R587 *Cone* showed how different speeds can survive equal strengths. The input here is an internal mixture, position-resolved probabilities, and a local graph test. A weighted spatial operator, alternative rest spectra and a diagnostic for conversion follow in the tested class. A separate high-temperature model makes the required destructive interference and internal alignment energetically favourable in the stated free-energy sense. Its single-budget version selects equal leading continuum speeds when the mass scales stay bounded.

A graph of this combinatorial type, freely adjustable orientations, local energy spectra, the ensemble and scaling assumptions have not been derived from observation alone. The number of dimensions is measured by the graph. The calculation does not select three, predict particle species or measured masses, remove the lattice copies, establish Lorentz invariance of interacting sectors, or derive a gravitational equation.
