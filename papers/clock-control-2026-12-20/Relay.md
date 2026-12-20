# Does the signal care which way round?

[Illustrated guide](The-Return-Route.pdf) · [Model](Strip.md) · [Exact calculations](Relay.py) · [Transcript](Relay.txt) · [Lean algebra](Relay.lean) · [Finite filters](Ray.md) · [Moving frame](Array.md)

**Result.** A particular compact, conserved pattern can both drive the field and read it back. Measure six one-way impulse responses between three places and combine the records in the two possible orders around the triangle. In the [stable linear family](Strip.md), a suitable triangle gives identical records in both directions **if and only if the extra shift is zero**. Each clock can have its own time origin. Each station can have its own send and receive delays and gains. The measurement uses a common tick rate.

Microscopic time reversal in a stationary, reversal-invariant state, with matched probes of the same parity under reversal, is sufficient for agreement. This is a possible physical reason why a fourth access order would be redundant. Merely allowing observers to store finitely many bits, undoing the update, or being in a stationary state is insufficient.

This is a conditional reconstruction. We retain the staggered grid, three clock orders, free signed variations, finite translated linear law, reciprocal work, conservation and stability assumptions of the cited classification. We additionally identify a retarded solution, a particular source and a particular local detector. No physical experiment has been run. Sections 1–4 use an infinite grid, or a comparison known to be free of boundary and wraparound effects.

## 1. A source with an actual tensor solution

Use full-cell offsets $e_i$ and sampling operators $T^v$ on each component's registered parity. A positive exponent $v$ puts the response to a point input at **minus** $v$. Keep the half-step differences $d_i$ and the raw and complementary curvature loops $K,H$ of [Conserve](Conserve.md). Write
$$
 S=e_0+e_1+e_2+e_3,\quad P_0=t+\gamma(2-T^S-T^{-S}),\quad P_i=p_i\ (i=1,2,3),
$$
$$
 D=p_1p_2p_3,\qquad L=d_0^2+P_0\sum_{a=1}^3 d_a^2/p_a,\qquad
 b_i=-t\alpha_i^2/(p_i\alpha_0^2)>0,\quad \delta=\gamma/(-t).
$$
Choose the common sign so $p_i>0$ and $t<0$, reversing the source sign if needed. Put $F=L/\alpha_0^2$. Here $F$ denotes the scalar operator of [the circuit argument](FreeCircuit.md), not a curvature component.

**Full driven law.** For a compact symmetric input $J$ with $\sum_i d_i J^{ij}=0$ set
$$
 \tau=\sum_a P_a J^{aa},\qquad
 N_{ij}=(P_iP_j J^{ij}-\mathbf 1_{i=j} P_i\tau/2)/D .
$$
Then $W(N)=LJ$, where $W$ is the tensor law in the classification. To check this, first take $P_0$ to be any nonzero scalar. The weighted trace of $N$ is $-\tau/D$ and its weighted divergence is $-d_j\tau/(2D)$. Expanding the [weighted Ricci formula](ORDER.md) thus gives $R_{ij}(N)=-(L/P_0)N_{ij}$. Subtraction of half the weighted trace and multiplication by $-P_0D/(P_iP_j)$ give the asserted identity. The resulting equation is polynomial in the scalar $P_0$, so it persists on substituting the commuting operator. No division by the shift operator is used.

Solve $Lh=N$ by the scalar update of [FreeCircuit, sections 6 and 7](FreeCircuit.md) with zero past in the sum of the three ranks. It exists and is unique in the class bounded below in that sum. The leading term is $\alpha_0^2T^{e_0}$. Every other term sends data strictly forward in the sum and weakly forward in each individual rank. Each event has finitely many predecessors above any given lower cutoff. Now $L(W(h)-J)=0$, and the residual is bounded below in the same sum. Uniqueness gives $W(h)=J$. This construction handles the tensor constraint left open by the scalar example. It assumes that the effective field can take real values.

**Matched preparation and meter.** Put one symmetric entry $f_{23}=f_{32}=f$ on its parity and form $J^{ij}=H_{i0,j0}(f)$. Its nonzero entries, up to symmetry, are
$$
 (J^{11},J^{12},J^{13},J^{23})=(2d_2d_3,-d_1d_3,-d_1d_2,d_1^2)f .
$$
All time entries vanish. Column divergence cancels by commuting the differences. The meter reads $M=H_{20,30}(h)=-K_{12,13}(h)$ at the translated source centre. The source is conjugate to this meter in the ordered-index pairing. Indeed $\langle J,h\rangle=2\sum f M$ by summation by parts. The factor two is common to all stations. This algebra explains the choice of detector. Physical conjugacy still has to be justified in the apparatus.

Substitute $N$ into the two loops, using $N_{23}=d_1^2 f/p_1$, $N_{00}=-P_0d_2d_3 f/(p_2p_3)$ and $N_{0i}=0$ for $i>0$. Then
$$
 LM=p_1(d_1^2/p_1+d_2^2/p_2)(d_1^2/p_1+d_3^2/p_3)f,
 \qquad
 L E_{23}=(-d_0^2d_1^2/p_1+P_0d_2^2d_3^2/(p_2p_3))f
$$
with $E_{23}=K_{02,03}$. The second equation gives a local electric test. For the unit impulse, at $e_1-m(e_2+e_3)$ the electric response is exactly $-(\alpha_1^2/p_1)(\delta b_1)^m$ for each $m\ge0$. Indeed the highest source offset for the pair grade $6v_0-5v_1$ is $e_0-e_1$ of grade 11. The only propagation step tying this grade is $-e_2-e_3$ with weight $\delta b_1$. Thus the geometric tail is present in an actual component of the tensor solution. [Ray](Ray.md) treats cancellation and unknown filters.

The integer check at $\alpha=(2,1,1,1)$ finds 15 nonzero entries counting a mixed pair once. Register the table at $2n-e_i-e_j$ in doubled coordinates with factor $\alpha_i\alpha_j$. Forward divergence becomes the centred divergence times $\alpha_j$. The [positive lane construction](corners.py) realizes this table on eight cells with populations from 4064 to 4112 and 19 controlled swaps, all reversed in the check. One reported table unit represents 16 raw flux units. Here the prepared controls and their gravitational contribution remain external assumptions. A single classical command could be distributed in advance, including enough delay for the aperture. This is not a microscopic derivation of the driving term.

## 2. Three places suffice even with unequal spatial weights

In chronological ticks the scalar update never runs backward. The offsets other than the leading $e_0$ have time component at most one. The numerator of $M$ is spatial, so its impulse response starts no earlier than tick one. The weak clocks apply to propagation. A physical setting that creates the distributed source or collects a loop may need extra local time. A fixed station delay is allowed below.

Put $X,Y,Z$ for the three spatial sampling variables, $D_X=X+X^{-1}-2$ and similarly for the other two. Define
$$
 (x,y,z)=(\alpha_1^2/p_1,\alpha_2^2/p_2,\alpha_3^2/p_3),\quad
 g=\gamma/\alpha_0^2,\quad c=p_1/\alpha_0^2,\quad q_i=\delta b_i .
$$
In particular $q_1=gx$. At tick one the response is
$$
 c(xD_X+yD_Y)(xD_X+zD_Z)
 \sum_{m\ge0}\left[g XYZ(xD_X+yD_Y+zD_Z)\right]^m .
$$
The series enumerates paths with zero elapsed original ticks after the first injection. Every factor in brackets has only nonnegative spatial exponents with sum at least two. Every requested coefficient therefore uses finitely many terms, for any allowed shift. No convergence in spatial Fourier norm is needed.

Permute the spatial labels so $x$ is largest, and use the indicated shear on the other two axes. For the following three successive displacements the leading coefficients follow by multiplying the displayed polynomials. The displacements sum to zero.

| Edge | Displacement | Tick-one response divided by $c$ |
| --- | --- | --- |
| A to B | $(2,-1,-1)$ | $gx^3$ |
| B to C | $(-1,1,0)$ | $y(x+gyz)$ |
| C to A | $(-1,0,1)$ | $z(x+gyz)$ |
| B to A | $(-2,1,1)$ | $0$ |

For instance the first coefficient needs exponent $(-2,1,1)$, forcing the initial $X^{-2}$ followed by the single $YZ$ term. The last needs both $Y^{-1}$ and $Z^{-1}$. Only the unshifted numerator can supply these together, and it has no $X^2$ at that pair. In each middle row one negative exponent restricts the series to its constant and first power.

The middle coefficients cannot vanish. For $g<0$, insert spatial phases $(2\pi/3,2\pi/3,2\pi/3)$ into [strict stability](Strip.md). This gives $(1-4\delta)3\sum b_i/4<1$, hence $|g|(x+y+z)=|\delta|\sum b_i<1/3$. Thus $|g|yz/x<1/3$. For $g\ge0$ positivity is immediate. Testing all three choices of the first axis avoids having to know the ordering in advance.

**[P] The closed comparison.** Let $G_{ij}$ denote the series of readings at $j$ from a pulse at $i$. Multiplication denotes time convolution, which adds delays. Form
$$
 C_+=G_{AB}G_{BC}G_{CA},\qquad C_-=G_{AC}G_{CB}G_{BA}.
$$
At nonzero shift the coefficient at tick three is nonzero in $C_+$ and zero in $C_-$. At zero shift the whole scalar equation and the numerator are invariant under spatial inversion. Its retarded solution is then invariant too, giving $C_+=C_-$ at all ticks. This proves the claimed equivalence. Local ports on this short triangle may overlap. The next section gives a separated version.

Each station can have its own nonzero time responses for sending and receiving. Formally write the measured series as $a_i b_j s^{o_j-o_i}G_{ij}$, with $s$ the unit delay and $o_i$ a clock origin in integer ticks. Both products acquire exactly the same nonzero factor, since each sender and receiver occurs once. The origin offsets sum to zero. Formal Laurent series bounded below have no zero divisors, by their first nonzero coefficient. Hence the equivalence survives. The six impulses can be measured separately. No physical propagation backward round a loop or trigger at a threshold is required.

## 3. Move the stations apart

Take the calibrated cubic family $t=-1$, $p_i=1$, $\alpha=(2,1,1,1)$, $|\delta|\le1/16$ and set $q=\delta/4$, $a=1/4-2q$. Fix any integer $n\ge2$. Put the three centres at $(0,0,0),(n,0,0),(n,n,0)$.

**[P]** At nonzero shift $C_+$ starts at tick $2n$ before station delays. The reverse direction has no term earlier than $4n-3$. This works at arbitrary separation in this infinite grid. The early signal decays rapidly with separation.

Here is a path count giving the exact coefficients. Starting from the spatial numerator at tick one, a propagation step has one of the following forms. Let $u=(1,1,1)$ and use spatial unit vectors.

| Ticks | Displacement |
| --- | --- |
| 0 | $-u$ or $-u\pm e_i$ |
| 1 | zero or $\pm e_i$ |
| 2 | zero, $u$ or $u\pm e_i$ |

The list follows by solving for the coefficient of $T^{e_0}$ in $F$. Each coordinate increase is at most the ticks spent. To attain the maximum in the first coordinate only three steps are possible. They have times $0,1,2$, transverse displacements $(-1,-1),(0,0),(1,1)$ and weights $q,a,q$. Equal numbers of the first and last steps are needed for a net zero transverse displacement. Define
$$
 A_r=\sum_{k=0}^{\lfloor r/2\rfloor}\binom{r}{k}\binom{r-k}{k}a^{r-2k}q^{2k}>0 .
$$
The first leg needs at least $n-1$ ticks, because the numerator reaches two along axis one, at zero transverse displacement. Its first value is $A_{n-2}/4$. The second leg needs $n$ ticks, since the numerator reaches one along axis two. In that leading plane the numerator is $D_X+D_Z$. Only its central coefficient $-4$ has equal transverse displacements. Hence the second first value is $-A_{n-1}$.

For the return leg at tick one, take exponent $(n,n,0)$. Write $V=X+X^{-1}+Y+Y^{-1}$. In the series of section 2 the constant coefficient in $Z$ at power $m$, apart from $q^m/4$, is
$$
 (XY)^m(V-4)\big[X+X^{-1}-4+m(V-6)\big].
$$
The second term in brackets comes from combining the single $Z^{-1}$ available in the numerator with one linear power of $Z$ in the update. Only $m=n-1,n,n+1$ can contribute. This gives the return amplitude
$$
 \tfrac14 q^{n-1}\big[2n-1+(28n+18)q+(2n+3)q^2\big].
$$
The bracket is positive by $q\ge-1/64$. Multiplication gives a nonzero value at the sum $(n-1)+n+1=2n$. For the reverse direction every step has nonnegative value under each row $(1,1,-1,-1)$ and its spatial permutations. On the first injection each row has value at least $-1$. Applying appropriate rows to displacements $(-n,0,0),(0,-n,0),(n,n,0)$ gives times at least $n-1,n-1,2n-1$. This proves the reverse bound. These rows bound the calculated support directly. We have imposed no new observer deadlines.

At $n=4$ and $\delta=-1/24$ the individual first values are approximately $0.018392,-0.020042,-0.000001596$. Their product is $5.882\times10^{-10}$. An instrument can miss the entire early effect. A comparison based on the first *detectable* arrival can consequently give the wrong order.

## 4. Estimate the size with two senders and two receivers

Use the general positive weights of section 2. Address senders at $A=(0,0,0)$ and $B=(1,-2,-1)$ and receivers at $C=(2,-1,-1)$ and $D=(1,-1,0)$. The first time coefficient matrix with rows for senders and columns for receivers is

```math
 c\begin{pmatrix}gx^3 & xy+2gx^2z \\ xy & yz\end{pmatrix}.
```

All four coefficients use the same series as section 2. For the upper right entry the extra two terms come from $YZ$ on $X^{-1}Z^{-1}$ and $XY$ on $X^{-2}$. No higher powers fit the exponents.

Form products of the measured series $P=G_{AC}G_{BD}$ and $R=G_{AD}G_{BC}$. Both acquire identical instrument factors and origin shifts. Take $r$ to be the index of the first nonzero coefficient of $R-2P$. With $p=P_r$ and $`h=(R-2P)_r`$, **the observed ratio is**
$$
 p/h=gxz/y=\delta b_1 b_3/b_2 .
$$
Indeed before instrumentation the first possible coefficient of $R-2P$ is $c^2 x^2 y^2$ at tick two, strictly positive. The corresponding coefficient of $P$ is $c^2gx^3yz$. Even if it vanishes, the first coefficient of the common instrument factor multiplies both. This estimate needs no prior gain, onset or synchronization in exact records.

The ratio vanishes exactly at zero shift. In the cubic example $p/h=-1/96$. Permuting the design gives the three numbers $\delta b_1 b_3/b_2,\delta b_1 b_2/b_3,\delta b_2 b_3/b_1$. The product of the first two is $(\delta b_1)^2$ and the sign is common. The other products work in the same way. Thus the local comparison predicts the complex invariant of [a moving wave array](Array.md) without calibrating the spatial coefficients separately. If $w=\delta b_1$ with this sign, the array must give
$$
 \mathcal J=\left(\frac{1-2iw}{1+2iw}\right)^2 .
$$
These tests must refer to the same law and registration. The array uses simultaneous modes under specified frame motion in a periodic preparation. Equal local dynamics in those two settings is an additional experimental hypothesis. The [joint check](Relay.txt) uses five shifts, eight windows and two registration protocols. It infers the shift from the delayed local records, then compares the array output with the inferred value and a chosen rival. These are synthetic comparisons under the same model, not independent observations.

**Error control.** In a finite experiment bound the possible onset times independently and include the complete earlier history from the no-signal baseline. For an observed convolution coefficient sum over all contributing products of entries. Given simultaneous absolute error bounds $\eta_i$ on the measured factors $z_i$, sum $\prod_i(|z_i|+\eta_i)-\prod_i|z_i|$ over those products. This bounds the coefficient error by expansion. Add any independent bound on missing history. The route null fails if one difference exceeds the sum of the two bounds. A candidate ratio $v$ fails at an admissible leading index if $|\widehat p-v\widehat h|$ exceeds the bound on $p$ plus $|v|$ times the bound on $h$. If the onset is unresolved retain the union over compatible indices, allowing the signal to be lost altogether if warranted. Record every trial. A filter specific to an ordered pair, a changed aperture, feedback or a dependence on the selected setting can defeat the comparison. In particular a link-specific extra delay alters just one route even at zero shift.

## 5. What would make the routes agree?

Here is a sufficient microscopic assumption, using the usual time-reversal reciprocity argument. For background see [Sun, Kazantsev, Principi and Vignale, supplementary section I](https://arxiv.org/pdf/2410.20668#page=12). The application to this grid and these probes uses further hypotheses.

Consider a finite quantum system with one-tick unitary $U$, a stationary density matrix $\rho$ and an antiunitary $\Theta$ taking $U$ to $U^{-1}$ and leaving $\rho$ invariant. Each Hermitian probe $B_i$ transforms into $\sigma_i B_i$ with $\sigma_i=\pm1$ at its own station. At station $i$ apply $\exp(-i\lambda B_i)$ and read the unconditional expectation of $B_j$ after $n$ ticks. Its derivative at zero is

```math
 G_{ij}(n)=-i\mathrm{Tr}\,\rho[B_j(n),B_i],\qquad B_j(n)=U^{-n}B_j U^n.
```

This number is real. Reversing the operators conjugates the trace and sends $-i$ to $+i$. Stationarity then carries $[B_j(-n),B_i]$ to $[B_j,B_i(n)]$. Exchanging the entries gives $G_{ij}(n)=\sigma_i\sigma_j G_{ji}(n)$. The parity signs even cancel around a closed route. The same relation holds for limits of these responses at fixed finite times. Only a finite window of this symmetry is needed for a contradiction with a known nonzero early coefficient.

**Conditional implication.** If these stationary microscopic susceptibilities implement the matched tensor drive and reading of section 1 up to the station factors, the comparison in section 2 forces $\gamma=0$. A time origin for each station is sufficient. Full equilibrium, strict clock advance and an assigned Euclidean distance are absent from this argument. The time-reversal and probe assumptions are substantial. Reciprocal work for the spacetime stencil exchanges whole histories. It does not supply the required symmetry of two forward experiments.

**What goes wrong with stationarity alone.** Use four orthogonal states, one vacuum and one excitation at each of three sites. The vacuum is fixed. Send an excitation at site $j$ to $i$ times the state at $j+1$ modulo three, where $i$ here is the imaginary unit. This unitary has an inverse. Take $B_j$ to interchange the vacuum and excitation $j$ on their span and vanish elsewhere. A kick on the vacuum makes tangent $-i$ times excitation $j$. After a tick its amplitude at the next site is one. The derivative of the next probe's expectation is two and the reverse derivative is zero. The two first products are eight and zero. This is a counterexample to inferring reciprocity from stationarity and invertibility. It is not a second implementation of the tensor model.

**Boundary of the result.** The compact source has a positive population realization in the existing controlled model. Whether a physical operation couples through that source to the same local curvature it measures is open. A moving background, an externally imposed circulation or a reversal that exchanges the stations can invalidate the symmetry hypothesis. The result removes one free coefficient under stated conditions. It does not derive the three original access orders, the field content, nonlinear gravitational dynamics or their observed scales.

[Relay.lean](Relay.lean) checks eleven algebraic results, including the sign bound, route arithmetic, cancellation of clock origins, and recovery of the ratio after gain factors. [Relay.py](Relay.py) expands the doubled-cell tensor response, tests station placements and evaluates the retarded solution by recursion in the summed rank. The checks of polynomial coefficients include parameters outside the stable regime. Only the proof under the stated conditions makes the physical inference within the model. The geometric, tensor and time-reversal arguments are written proofs. [Ray](Ray.md) and [Array](Array.md) give independent ways of challenging the indicated coupling and detector assumptions.

**A test with the drive switched off.** [Quiet detectors](Quiet.md) compares this calibrated response with the response of a finite quantum walk. Two different initial states agree on the specified impulse derivatives and disagree on the fluctuations before the first impulse.
