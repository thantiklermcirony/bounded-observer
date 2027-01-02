# What joint occupation records determine about exchange

**Bounded Observer R588 · Written identification and separation results**  
[Python checks](exchange.py) · [Transcript](exchange.txt)

Two particles can move on the same four-site junction, with identical single-particle motion and identical instantaneous hopping magnitudes at every occupation. In one model a specified pair of output sites fills with certainty. In the other it **never** fills from that launch. One ideal occupation reading distinguishes the two. Section 1 gives the fastest such perfect transfer in the specified family.

The general result concerns what is identifiable without choosing transverse axes. For an arbitrary connected hard-core exchange graph with every allowed exchange enabled, repeated occupation readings fix the Hamiltonian in a specified particle-number sector up to three freedoms. These are the choice of phase for each configuration, the energy origin, and a simultaneous reflection of all energies with complex conjugation. A calibrated quarter turn at **one** site removes the last ambiguity. The result allows occupation-dependent complex hopping and arbitrary diagonal many-body energies.

## 1. A weighted Y with a perfect outcome

Let a centre $C$ have three leaves $A,B,D$ and positive real hopping strengths $a,b,c$ respectively. No diagonal fields or other terms. One particle occupies at most one site, and a move to an occupied site is forbidden. Compare two specified Hamiltonians with the same one-particle generator.

* Hard-core bosons have the given hopping entry on every allowed move.
* Free spinless fermions have that entry times $(-1)^m$, with $m$ the number of occupied sites strictly between the endpoints in a fixed site order. This sign follows by moving the annihilation and creation operators through the occupied sites in an ordered state. Changing the order is a basis rephasing.

Prepare $CA$ and test for $BD$. Use $\hbar=1$ and a positive scale $g$.

```math
 (a,b,c)=g(2,\sqrt{3/2},\sqrt{3/2}),\qquad t_*=\pi/(2g).
```

**Hard-core bosons.** Order the configurations by the two lists $(CA,CB,CD)$ and $(BD,AD,AB)$, each entry opposite its complement. The Hamiltonian is block off-diagonal with both blocks

```math
 M=\begin{pmatrix}0&c&b\\c&0&a\\b&a&0\end{pmatrix}.
```

The transition amplitude is $`-i[\sin(tM)]_{11}`$. When $b=c$ the first coordinate only sees the two-dimensional block with first row $(0,\sqrt2 b)$ and second row $(\sqrt2 b,a)$. Its eigenvalues at the displayed strengths are $3g,-g$. Both sines are $-1$ at $`t_*`$. **The probability is one.**

**Fermions.** The two-particle generator is the sum of the two single-particle generators restricted to the antisymmetric subspace. Its propagator is the exterior square of the single-particle propagator. The amplitude is the determinant of the transfer block from $(C,A)$ to $(B,D)$. The single-particle drift couples $C$ only to the leaf vector $(a,b,c)$ and annihilates the orthogonal leaf plane. The projections of both evolved input columns on $(B,D)$ are multiples of $(b,c)$. **The determinant is zero at every time** for any of the positive strengths.

**Optimal time for the stated transfer.** Put $J=\sqrt{a^2+b^2+c^2}$. For perfect transfer every eigenvalue of $M$ seen by coordinate 1 must have sine of unit magnitude and the same sign. If all three eigenvectors had overlap, their eigenvalues times $2t/\pi$ would be odd integers with sum zero, impossible. In a degenerate eigenspace we can always take a vector perpendicular to coordinate 1. An eigenvector $(0,u,v)$ requires $u=\pm v$ and $cu+bv=0$, forcing $b=c$. Write the two visible eigenvalues as $p\pi/(2t),-q\pi/(2t)$ with positive odd integers $p>q$ and $p+q$ divisible by four. Their sum and product give

$$
 a=(p-q)\pi/(2t),\quad 2b^2=pq(\pi/(2t))^2,\quad
 Jt=\frac{\pi}{2}\sqrt{(p-q)^2+pq}\ \ge\ \frac{\pi\sqrt7}{2}.
$$

Equality occurs just at $(p,q)=(3,1)$. This is the optimum for this launch and output on the bare Y at fixed $J$. More general controls and devices lie outside the optimization.

**Error tolerance.** At fixed $`t_*`$, a Hamiltonian error of operator norm at most $\epsilon$ in the two-particle sector changes the state vector by at most $`t_*\epsilon`$, by integrating the difference of the propagators. In either model the wrong-event projector annihilates the ideal vector. The error probability is thus at most $`(t_*\epsilon)^2`$, below 1% for $\epsilon=0.06g$. A time offset of magnitude $\tau$ can be covered by adding $`\tau\|\widetilde H\|`$ inside the square for the implemented generator. These estimates assume exact launch and readout. No physical calibration is claimed.

The exchange sign is one way of realizing a phase around the six configurations. A device with conditional hopping could deliberately imitate either sign. The experiment identifies a contrast between specified Hamiltonians. It cannot establish fundamental particle statistics from this contrast alone.

## 2. Exact scope of the inverse problem

Fix $`1\le k<n`$ occupied sites among $n$ labelled sites. Each $k$-subset $X$ labels one basis vector. Prepare any $X$ or condition on it from a full-coverage complete initial reading. Use nonnegative timed waits and instantaneous individual occupation measurements with Lüders back action. Record selective outcomes or ignore them as specified. No preparation with a prescribed relative phase between distinct configurations is used. Assume a closed time-independent Hermitian generator $H$ on this sector.

* The diagonal $V_X$ is arbitrary.
* Off diagonal, $H_{XY}\ne0$ precisely when $Y$ can change to $X$ by moving a particle along one edge of an unknown connected simple site graph $G$ to an empty site. Magnitudes and phases may depend on all spectator occupations. No simultaneous multiple hops occur in one matrix element. Occupation changes at two sites in each hop.

Within the rank-one sector model, the off-diagonal support and every hopping magnitude can first be checked. The probability of a complete transition $Y\to X$ with $X\ne Y$ begins with $|H_{XY}|^2t^2$ if the coefficient is nonzero. Every physical edge occurs at this filling. The all-spectator nonzero condition will be used to transport information.

**Identification theorem.** Two such generators on the same labelled sector give the same probability law for every sequence of occupation readings if and only if for a diagonal unitary $D$ and a real $c$ one has one of

$$
 H'=D H D^\dagger+cI,\qquad H'=D(-\overline H)D^\dagger+cI .
$$

If a known pulse $\exp(-i\pi n_r/2)$ is available at just one site $r$, the first relation alone suffices and is necessary. One use per trial suffices. The site can be chosen arbitrarily before learning the graph. Several unconnected number sectors may have separate energy origins, basis freedoms and, without a pulse, separate reflections when the generators are unconstrained across sectors.

The sufficiency follows by telescoping diagonal phases and complex conjugating the entire branch amplitude in the reflected case, since occupation projectors are real and diagonal. Conditioning, randomization and adaptive choices of the next measurement preserve this equality. A known pulse need not be real. We now prove necessity.

## 3. Observing coherences through occupation readings

Use the real Hilbert space of Hermitian matrices with $\langle U,V\rangle=\mathrm{Tr}(UV)$. Let $LQ=-i[H,Q]$. A mask below is a signed combination of outcomes from different trials. It acts on **unnormalized** branches. In particular one must include the probability of reaching a retained branch.

A slot $`p=\{X,Y\}`$ is any unordered pair differing by moving one occupation to another site, whether or not that move is an edge in $G$. For ordered coordinates use $z_{XY}=\sqrt2 Q_{XY}$ and $z_{YX}=\bar z_{XY}$. The two-real-dimensional projection $P_p$ retains only these conjugate entries. To implement it, read all sites except the two differing ones and retain their common pattern. At fixed $k$, precisely $X,Y$ remain. Subtract the two separate complete postselections onto $X$ and $Y$. The real inner product within the slot is $\mathrm{Re}(\bar z z')$.

For any set $F$ of four sites use a second mask retaining matrix entries whose endpoints differ on exactly $F$. Dephase all sites outside $F$, then on each site inside $F$ take identity minus unread measurement. This works because unread occupation measurement deletes just the entries differing at that site. It need not resolve which member of the pair carries each particle. Denote this mask by $Q_F$.

With complete projectors $E_X=|X\rangle\langle X|$ as input and output, words of masks and generators $L$ are accessible as real coefficients of positive-time experiments. Replace each $L$ by $e^{tL}-I$ in the word, using the same $t$ throughout. A word with $m$ generator occurrences has desired coefficient at $t^m$. Identity terms can be dropped between orthogonal masks. Section 7 gives the cost and exact finite settings.

### What the masks measure

The launch $P_p L E_Y$ has coordinate $-i\sqrt2 H_{XY}$. Within $p$, the map $P_p L P_p$ multiplies by $-i(V_X-V_Y)$.

Let $\sigma$ swap the two sites of an edge of $G$, acting also on configurations, and put $X'=\sigma X$, $Y'=\sigma Y$, $`q=\{X',Y'\}`$. When $q\ne p$, an operation from $p$ to $q$ multiplies $z_{XY}$ by the indicated number in the **transported order** $(X',Y')$.

| Which configurations move? | Operation | Multiplier |
|---|---|---|
| Only $X$ | $P_q L P_p$ | $-iH_{X'X}$ |
| Only $Y$ | $P_q L P_p$ | $i\overline{H_{Y'Y}}$ |
| Both, moving a common spectator | $P_q L Q_F L P_p$ | $2H_{X'X}\overline{H_{Y'Y}}$ |

In the last row $F$ consists of the two differing sites and the two swapped sites. The first commutator must toggle the two additional bits on one side, giving either $(X',Y)$ or $(X,Y')$. The second must toggle them on the other side to reach the final slot. The two products agree and add. This is what allows an occupation frozen in both branches to move without losing the relative comparison. The transpose branch cannot reach $(X',Y')$ in this order. In the first two rows the surviving single-sided term follows directly from the commutator.

Each map is a known positive scale times an orthogonal map of real planes. Its determinant sign is known. In fixed orders on the two slots it is negative precisely when the transported order reverses. The graph of slots connected by these maps is connected. Site transpositions along edges of a connected graph generate every permutation of the sites, and those permutations act transitively on the slots. Steps with unchanged unordered slot can be omitted. This is the point at which a forbidden spectator exchange could invalidate the proof.

## 4. One common choice of orientation

Pick a root slot on a physical edge incident to the designated site $r$. The root configurations differ at $r$. Normalize its nonzero launch to a unit vector $w$. Choose a spanning tree of the slot graph. Let $S_p$ transport the root plane to slot $p$ along the tree using the maps divided by their known positive scales. Each $S_p$ is orthogonal. A finite list of root-plane vectors suffices.

1. Include $w$ and each nonzero launch pulled back by $`S_p^*`$, using a fixed order per slot.
2. Include $`S_p^*(P_p L P_p) S_p w`$ for every slot.
3. For each map $T_{qp}$ in the table include $`S_q^* T_{qp} S_p w`$.

All mutual inner products are measurable. Concatenate the word generating one vector with the adjoint of the word generating the other. The masks are self-adjoint, $`L^*=-L`$, and the starting and ending symbols are complete projectors. Reversing the algebraic word needs only reversing the order of the tested settings with the known sign.

If these Gram tables agree, a root-plane orthogonal map $O$ carries all listed vectors for $H$ to their counterparts for $H'$. Indeed the Gram table fixes the linear relations and inner product on their span, and an orthonormal basis of its orthogonal complement can be chosen freely. Set $`O_p=S'_p O S_p^*`$. The maps $O_p$ have one common determinant sign, since primed and unprimed tree transports have identical determinant signs.

These $O_p$ identify the launches and intertwine the maps in the table. For the latter assertion the two sides $O_q T_{qp}$ and $`T'_{qp} O_p`$ have the same scale, same determinant sign and agree on the unit vector $S_p w$. This fixes the whole real plane. For the within-slot maps, conjugation by $O_p$ preserves skew symmetry. Two skew-symmetric real plane maps agreeing on one unit vector are equal. These arguments also cover collinear root lists and zero fields.

If $\det O=-1$, replace $H'$ by $-\overline{H'}$. Conjugating all its intermediate Hermitian matrices complex conjugates each slot coordinate, intertwines the generators and masks, and reverses every plane orientation. Thus we may reduce to $\det O_p=+1$ for every slot, at the price of the possible common reflection.

**With a quarter turn** the pulse on the root plane acts as $J$ or $-J$ depending on the chosen order, where $Jz=iz$. Measure overlaps with $w$ and $Jw$ for each listed vector in place of the Gram table. The latter uses a single pulse and a known sign. The ordered orthonormal pair $(w,Jw)$ now fixes an orientation-preserving alignment even if the original list spans only a line. No reflection is needed.

For a simple case in which the extra operation matters, in the one-particle basis of two sites take

```math
 H_\pm=\frac1{\sqrt3}\begin{pmatrix}\pm1&\sqrt2\\\sqrt2&\mp1\end{pmatrix}.
```

The two laws agree on every unpulsed occupation history by reflection and rephasing. Starting at the first site, wait $\pi/3$, apply $\mathrm{diag}(-i,1)$ and wait $\pi/3$ again. Since $H_\pm^2=I$ the resulting return probabilities are **one and zero** respectively. For this interface and model pair, one calibrated pulse is necessary and sufficient.

## 5. Why the local phases must fit one global basis

An orientation-preserving $O_p$ multiplies $z_{XY}$ by a unit complex number $r_{XY}$, with $r_{YX}=\bar r_{XY}$. Set $r_{XX}=1$. Within-slot intertwining gives all energy differences $`V'_X-V'_Y=V_X-V_Y`$ for slots, hence the energies differ by one constant. The launch gives $`H'_{XY}=r_{XY}H_{XY}`$ on physical transitions.

The table and intertwining imply

$$
 \frac{r_{\sigma X,\sigma Y}}{r_{XY}}
    = r_{\sigma X,X}\overline{r_{\sigma Y,Y}}
 \qquad\text{for every physical transposition }\sigma .
$$

If the slot is unchanged, either both configurations are fixed or they are exchanged, and the equality holds directly. Take the product around a triangle of slots, meaning three configurations pairwise differing by a single move. The right sides telescope. Therefore the triangle product $r_{XY}r_{YZ}r_{ZX}$ is invariant under all site permutations.

A triangle can be permuted to make $Y,Z$ differ across a physical edge. Swapping those sites leaves $X$ fixed. Indeed $X$ either occupies both swapped sites or neither, since it is adjacent to both $Y$ and $Z$ in the graph of all single moves. Apply the identity to $X,Y$. It gives $r_{XZ}/r_{XY}=\bar r_{ZY}=r_{YZ}$. Every triangle product is thus one.

**Triangle consistency suffices.** The graph on configurations with all single moves is the Johnson graph. Root it at a configuration $B$. Shell $d$ consists of the sets $X$ with $|X\setminus B|=d$. Each vertex at $d>0$ has lower neighbours obtained by deleting an element of $X\setminus B$ and adding one from $B\setminus X$. These neighbours are connected within shell $d-1$ since one can change the deleted element or the added element separately. Every adjacent pair in shell $d>0$ has a common lower neighbour. If the two sets differ by an outside element, remove that element and add a missing element of $B$. If they differ by an inside element, take their union and drop one common outside element.

Set $g_B=1$. Assign $g_X=r_{XY}g_Y$ from one lower neighbour $Y$ at each step outward. Triangle consistency and the two facts above give first independence of $Y$, then $r_{XZ}=g_X\bar g_Z$ also on same-shell edges. This proves the required diagonal unitary and finishes necessity. The argument includes the two-configuration case with no triangles.

### Constructive inversion

For clarity, the [code](exchange.py) implements a reconstruction from the real plane data. With the pulse, measure all coordinates in the transported frames, correcting the known orientation sign of the tree route. Choose the measured real axis at each slot. Let $b_{XY}$ be its unknown complex phase in computational coordinates, so an actual entry is $b_{XY}$ times its measured coordinate. Put $b_{YX}=\bar b_{XY}$ and $b_{XX}=1$. The launches yield $\tilde H_{XY}=H_{XY}/b_{XY}$. For each transposition the measurable quantity

$$
 \kappa_{XY,\sigma}=\frac{b_{\sigma X,\sigma Y}}
 {b_{XY}b_{\sigma X,X}\bar b_{\sigma Y,Y}}
$$

equals the table multiplier formed with $\tilde H$ divided by the measured multiplier in transported order. Use $\kappa=1$ for an unchanged unordered slot. When $\sigma$ fixes $X$ and swaps $Y,Z$, the triangle product of $b$ is $\bar\kappa_{XY,\sigma}$. Permuting a triangle multiplies its product by the three corresponding $\kappa$ values for that transposition. This determines every triangle product. Set $b=1$ on an outward rooted spanning tree of configuration edges and propagate the remaining phases via those triangle products, using the shell argument above. Combine them with $\tilde H$ and the inferred diagonal differences. Without the pulse, factoring the Gram matrix yields the same procedure with the free choice of root orientation.

## 6. What this says about statistics on any connected bare graph

Take the two models of section 1 on any connected simple site graph, with arbitrary positive real hopping on each edge and zero diagonal. For fixed filling $`1\le k<n`$, **occupation readings without pulses can distinguish them exactly in the following two cases**.

* The graph has a vertex of degree at least three and $2\le k\le n-2$.
* The graph is an even cycle and $k$ is even.

Here distinguishability means that some finite experiment gives different outcome probabilities. The certainty claim in section 1 uses a particular calibrated Y.

Along a closed configuration walk, the fermion-to-boson sign ratio is the sign of the permutation of particle labels transported by the walk. This follows by reordering after each hop. The ratio is a diagonal rephasing exactly when all such products are $+1$, by multiplication along a spanning tree. Since the entries are real, the other possibility in the theorem is that every loop of length $l$ has sign $(-1)^l$.

At a branching vertex, with two available particles and two vacancies, run the six moves
$$
 A\to C,\quad C\to D,\quad B\to C,\quad C\to A,\quad D\to C,\quad C\to B ,
$$
starting with occupied leaves $A,B$ and empty $C,D$. Keep all other particles fixed. The label swap has sign $-1$ at even length, excluding both equivalences. The argument uses a product of hopping entries. It does not require switching off extra links. For one particle the sign is always trivial. With one vacancy each hop exchanges a particle with the vacancy, so a closed walk has sign $(-1)^l$.

Without branching the graph is a path or cycle. On a path particles never pass. Around a cycle order the sites linearly with a single seam. Only seam hops can change the sign, by $(-1)^{k-1}$. A closed sequence has the same net directed count $w$ across each edge by flow conservation, and $l\equiv nw\pmod2$. The total sign is $(-1)^{(k-1)w}$. For odd $k$ it is trivial. For even $k$ on an odd cycle it equals $(-1)^l$. For even $n,k$, a loop with $w=1$ exists. Place the $k$ particles consecutively, move the leading one through the $n-k$ empty sites, advance the others one step each from front to back, and move the leader across the seam into the vacated trailing site. This uses $n$ moves and excludes both equivalences.

A calibrated quarter turn removes the reflected equivalence. Then it suffices to find a loop of negative sign. For example, on an odd cycle with even filling the pulse changes the answer. This contrast depends on the measurement interface and on the specified Hamiltonian family. A magnetic phase or diagonal field can change the classification.

## 7. Exact settings and finite precision

Let $d=\binom nk$ and $`M=d\,k(n-k)/2`$ be the number of slots. The root list has at most $1+M(2+|E(G)|)$ vectors. If the slot tree has depth $b$, each event uses at most $4b+3$ generator occurrences, and a Gram comparison at most $8b+6$. The list counts scalar coefficients, not laboratory trials. Each slot mask costs at most three unnormalized branches. A four-site mask costs at most sixteen. Products can therefore be expensive.

For a word with $m\ge1$ occurrences, replace each $L$ by $e^{tL}-I$ as in section 3. The resulting scalar is a finite linear combination of exponentials with at most

$$
 R=[1+d(d-1)]^m
$$

distinct frequencies, since an exponential factor contributes an energy difference or zero. The two-delay argument can be stated directly. Choose $u,v>0$ in irrational ratio and measure at all $t=pu+qv$ with nonnegative integers $p+q\le 2R-1$. Two possible words, each with at most $R$ frequencies, give a difference with at most $2R$ frequencies. Each real frequency $\omega$ corresponds to a distinct point $(e^{i\omega u},e^{i\omega v})$. The sampled difference is a collection of monomial moments on these points. For any point in the union, a product of at most $2R-1$ linear factors can vanish at all the others but equal one there. Choose for each other point a coordinate on which they differ and normalize that factor. Thus zero sampled difference forces all coefficients in the difference to vanish. This proves finite exact determination of the word, hence its derivative coefficient, under the model assumptions. It supplies no uniform numerical conditioning for arbitrarily high frequencies.

For a bound at a finite wait, suppose $`\|H-cI\|_{\rm op}\le\Lambda`$ and use raw words with orthogonal masks, unscaled launches, and no division by transport magnitudes yet. On Hilbert–Schmidt space both $L$ and $(e^{tL}-I)/t$ have norms at most $2\Lambda$ and differ by at most $2\Lambda^2t$. This follows by integrating the unitary evolution twice. The initial and final complete projectors have norm one. If the signed experimental probability combination has absolute error at most $\epsilon$, the error on the desired raw coefficient after dividing by $t^m$ is at most

$$
 m(2\Lambda)^m\Lambda t+\epsilon/t^m .
$$

This is the telescoping bound for the product of the $m$ factors. The signed error must include all branches and clock errors. Dividing by weak hopping amplitudes can further amplify errors in reconstruction. The one-setting Y result has a different error analysis in section 1.

## 8. Can the whole exchange law be made local?

Assume every filling is available, all share the same connected site graph, and the one-site pulse fixes orientation. Each bit string labels a line. A compatible labelled qubit factorization chooses a phase on each line as in R587, *Graph*. Combining the sector results determines the generator up to precisely such phases and an arbitrary real function $f(N)$ of total occupation. Neither freedom changes any tested record. The sectors $k=0,n$ have only one configuration apiece. Without a pulse run the test below over the finite set of independent sector reflections as well.

Use the graph distance of $G$ recovered by the hopping tests. Fix an integer $R\ge1$. Ask whether some compatible generator has every Pauli word supported on a set of graph diameter at most $R$. The following conditions together are necessary and sufficient. They also separate a change of energy convention from a genuine restriction on how distant sites interact.

**Diagonal test.** From the measured sector representatives write

$$
 V(X)=\sum_{T\subseteq X}v_T,\qquad
 v_T=\sum_{Y\subseteq T}(-1)^{|T|-|Y|}V(Y).
$$

Each $v_T$ multiplies a product of occupation projectors. Adding $f(N)$ shifts all coefficients of a given cardinality by the same amount. The shifts at different cardinalities are arbitrary since $\binom{N}{j}=\sum_{|T|=j}\prod_{i\in T}n_i$. Thus at each cardinality, **all coefficients on sets of diameter greater than $R$ must be equal**. This suffices to remove them. For instance, on a path of five sites a single end-to-end diagonal pair term of strength one can be removed by subtracting $\binom{N}{2}$. Its price is a coupling of $-1$ on every other pair. The shortest possible range of this diagonal law is three, even though the endpoints are four steps apart. At range two the forbidden distance-three coefficients would have to agree with the original end-to-end coefficient, and they do not.

**Hopping test.** Let $g_X$ be unknown unit complex numbers, one per configuration. Orient each edge $i\to j$ once. For a spectator set $S$ disjoint from that edge write $`Si=S\cup\{i\}`$ and put

$$
 a_{ij}(S)=\bar g_{Sj}H_{Sj,Si}g_{Si}.
$$

There must be one simultaneous choice of all $g_X$ satisfying

```math
 \sum_{S\subseteq T}(-1)^{|T|-|S|}a_{ij}(S)=0
 \quad\text{whenever}\quad
 \mathrm{diam}_G(T\cup\{i,j\})>R
```

for every edge and spectator set $T$. These are explicit quadratic equations in the real and imaginary parts, including the unit-circle constraints. This is a finite feasibility criterion. Its general computational cost may be high.

To see sufficiency, the left side is exactly the coefficient of the hop $i\to j$ multiplied by the occupation projectors on $T$. Add the adjoint. All surviving terms have the required supports. For necessity expand an allowed Pauli word using occupation projectors and the two raising and lowering matrices at each site. No expansion can enlarge its support. Restrict to each particular direction of hopping, or to the diagonal, and apply uniqueness of the subset expansion. Thus cancellations across larger supports cannot evade the conditions. Replacing the diameter constraint by a cardinality constraint gives the corresponding test for the number of sites in a term.

**An explicit range-one decision.** If $G$ has no triangles, any spectator touching an exchange term forces diameter at least two. The required hopping is therefore independent of the spectators. Take the hopping matrix from the one-particle sector and predict the same amplitudes in every filling, as for hard-core bosons. A different one-particle phase convention lifts to the product of those phases on each occupied set. Check that every actual magnitude agrees with the prediction. Divide each measured hopping by its predicted value. The ratios must be phases multiplying to one around all configuration loops. Checking the fundamental loops of any spanning tree per filling suffices, because the ratios on the tree determine vertex phases and each remaining edge checks one loop. This condition with the diagonal test is necessary and sufficient for range one.

The Y example has minimum Pauli range one for the hard-core model and two for the fermionic model. Their single-particle graphs and all direct transition magnitudes agree. The negative six-step product rules out every labelled range-one representation of the latter, and two suffices since the Y has diameter two. This is an inference about compatible qubit representations of the measured law. It does not assert that a microscopic fermionic hopping interaction is spatially nonlocal.

## 9. Checks, context and limits

The [numerical record](exchange.txt) includes 90 synthetic sector reconstructions with calibrated pulse coordinates and the same 90 after reducing the data to unpulsed Gram matrices, with arbitrary complex spectator-dependent hopping and diagonal energies. The tests use paths, stars and complete graphs on two through six sites. Four further fillings of an irregular graph check the collinear Gram case. Coefficients are calculated by exact-form projected derivatives in floating arithmetic. The Gram checks use scalar products of the synthetic plane data, rather than sampling every concatenated physical history. A separate four-site example explicitly sums all 144 mask settings at each of four positive delays. It moves a common spectator, and the estimated fourth coefficient approaches $-4$. Another check compares the classification with diagonal-phase equivalence and its reflection on 3,035 graph and filling cases through five sites, and on cycles through eight sites. These checks support the written arguments. They provide neither formal verification nor measurements on material systems.

[Harrison, Keating and Robbins](https://arxiv.org/abs/1101.1535) already describe particle statistics through configuration-graph phases, including the Y graph and its six-cycle. [Schirmer and Oi](https://arxiv.org/abs/0902.3434) developed two-qubit Hamiltonian tomography from preparation and measurement in one basis, including the freedom in the basis phases. [Burgarth and Yuasa](https://arxiv.org/abs/1104.0583) develop a general framework for identifying quantum systems from their input and output behaviour. R401, *Mirror*, used a special free chain and a parity return. R586, *Three*, developed Gram reconstruction from timed readings. R587, *Graph* and *Split*, distinguished shared records from control-dependent geometry. Here we examine the inverse problem for a connected graph with arbitrary nonzero exchange amplitudes in every spectator background. No general priority claim is made.

The result presupposes sharp occupation labels, conditional access to every configuration, the stated exchange support and ordinary finite quantum mechanics. It does not establish a fundamental particle species, a choice of statistics by nature, or the number of physical dimensions. If a site edge can be blocked in some spectator configurations, the slot transports used in the proof may become singular. This case remains open here.
