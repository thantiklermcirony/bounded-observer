# Can the observers use the memory they inferred?

**Daniel John Murray · Bounded Observer R484 · 31 December 2026 · Written theorem with exact calculations**

[Main paper](Main.md) · [Earlier memory count](../Draft-R481/Capacity.md) · [Calculation](access.py) · [Output](access.txt)

Imagine two four-state systems. In the first, the two available moves flip phases on different parts. In the second, the moves act on the same part, leaving another part untouched. Every squared pair overlap of every history can agree. In the second system, observers using only the moves and swap measurements can prepare a correlation that violates a Bell inequality after **independent** unknown histories. In the first system no such violation is guaranteed. The observers need no device that directly addresses the untouched part.

## 1. A task that requires an actual preparation

Fix a finite alphabet of reversible moves on one $D$-level carrier. Write the algebra spanned by the words in the [R481 decomposition](../Draft-R481/Capacity.md),
$$
 \mathcal H=\bigoplus_i A_i\otimes B_i,\qquad
 \mathcal A=\bigoplus_i M_{n_i}(\mathbb C)\otimes I_{m_i},
 \qquad \dim A_i=n_i,\quad \dim B_i=m_i .
$$
Each history moves $A_i$ and leaves $B_i$ untouched within that sector. This description helps analyze the experiment. The observers need no preferred basis or known decomposition.

* A source can use independent maximally mixed carriers, physical permutations, projective swap measurements with Lüders update, free classical choices and the same selectable forward moves on individual carriers. It may herald a preparation by its outcomes. All heralding is complete before the subsequent test settings are chosen.
* The source distributes $k_A$ carriers to Alice and $k_B$ to Bob. Each carrier undergoes its own arbitrary unreported word, including possibly the identity. There are no extra quantum systems or bypasses across this stage. In particular a phase reference stored from preparation would count among the carriers. The parties may share classical records.
* Each party independently chooses one of two settings and reports a sign using the same local controls, including fresh independent maximally mixed ancillas. There is no communication between parties during readout. The setting choices are independent of the preparation, histories and previous records. No accepted trial is discarded at readout.
* With $E_{xy}$ the mean product for settings $`x,y\in\{0,1\}`$, the goal is a fixed experiment giving
$$
                    \mathcal B=-E_{00}+E_{01}+E_{10}+E_{11}>2
$$
for **every** tuple of intervening histories. The classical bound follows by assigning signs to the two settings at either end. Exactly one of the sum and difference of Bob's signs vanishes. Averaging over shared randomness preserves the bound. This is a [CHSH test](https://doi.org/10.1103/PhysRevLett.23.880).

**Theorem.** Such an experiment with positive herald probability exists if and only if
$$
              \max_i m_i\ge2,\qquad k_A\ge3,\qquad k_B\ge3.
$$
For each fixed generator family satisfying this condition, a sequence of finite protocols reaches a limiting value at least $515/248>2$. Consequently a finite protocol suffices. A four-state example below has an exact finite test giving $51/20$. Section 7 shows why the number of generator applications needed at readout can grow without bound even at fixed dimension and carrier count.

This criterion concerns usable quantum correlations with the specified access. It does not give a universal encoder of an externally supplied unknown state. The demand for independent histories matters. A common unknown rotation on all carriers permits a different [three-carrier memory](../Draft-R481/Six.md).

## 2. Why fewer carriers cannot guarantee it

Consider the independent average of the hidden history on each carrier over the compact closure of the word action. This average can also be realized by a finite mixture of actual forward histories by [R481, section 4](../Draft-R481/Capacity.md). It erases coherences between sectors and on sector $i$ acts as

```math
                X\mapsto (I_{A_i}/n_i)\otimes\mathrm{Tr}_{A_i}X.
```

If every $m_i=1$, this is a measurement of a classical label followed by preparation of a fixed state. Independently applying it to every carrier leaves a separable state across the two parties.

For general multiplicities let $G=\prod_i U(m_i)$ rotate the untouched factors. Every allowed local effect commutes with the same action of $G$ on all its carriers. Indeed the moves commute with $G$, the swaps commute with collective actions, and discarding a system or adjoining a mixed state preserves this covariance. Fixing each classical branch proves the same claim with adaptation.

Pull the endpoint effects back through the independent average. They are block diagonal on **ordered** sector labels, identity on moving factors and invariant under $G$ on untouched factors. On one carrier this leaves only scalars in each block. On two different sector labels the two rotations are independent, again leaving only scalars. With two equal labels, the remaining commutant is spanned by identity and swap on $B_i\otimes B_i$ by [Schur–Weyl duality](https://arxiv.org/pdf/math-ph/0402073#page=4). These effects all commute. If either party has at most two carriers, its two binary measurements therefore have a joint measurement. Its joint outcomes provide both local answers, with a conditional state for the other party, giving a classical model for the two-setting test. This reasoning also applies conditional on shared preparation records.

An experiment beating 2 for every tuple would beat 2 for this mixture. Thus the mixture suffices to rule out the guarantee. The argument does not require the observers to implement or even know the adversarial distribution.

## 3. Measuring an invisible swap by repeated visible swaps

Call the preceding one-carrier average a reset. It acts on the moving part of a carrier. Initially use exact independent resets in the calculation. Section 5 replaces them by random forward words.

On two equal sector labels $i$, abbreviate $n=n_i$, $m=m_i$. In factor order the physical swap is $S_A\otimes S_B$. Its sign is a noisy reading of the desired multiplicity swap $S_B$. Reset both carriers, measure the physical swap, then reset again. Writing $P_\lambda=(I+\lambda S_B)/2$, the conditional unnormalized operation for observed sign $s$ on a multiplicity matrix $M$ is
$$
             M\mapsto\sum_{\lambda=\pm1}
              \frac{1+s\lambda/n}{2}\ P_\lambda M P_\lambda.
$$
In fact the gauge projectors $(I+s\lambda S_A)/2$ for opposite $\lambda$ are orthogonal, and their ranks are $n(n+s\lambda)/2$. The calculation remains valid with other systems entangled with the pair.

Thus repeated readings preserve the multiplicity parity. They have independent signs of mean $\lambda/n$ conditional on its first ideal outcome. On **unequal** sectors the physical swap takes the ordered sector tuple to a different one. Either sign has probability $1/2$. The next reset destroys the cross terms between the two orders, leaving an equal mixture of the two assignments. The same pair remains unequal throughout repetitions on it.

For a block of $r$ readings return $+$ if the sample mean exceeds $1/(2D)$, return $-$ if below $-1/(2D)$, and otherwise report unequal. For equal sectors this implements an ordinary projective multiplicity swap with a possible classical labelling error. For unequal sectors it reports a mismatch except with small probability. The two-sided bounded-variable tail bound gives in either case
$$
                        e_r\le2\exp[-r/(8D^2)].
$$
The exact-reset trace calculation gives a coupling to the ideal records, with the correct projected state whenever the label is correct. In particular no negative or unbounded weights are used to synthesize a state.

## 4. A single preparation valid for every repeated sector

Use six carriers initially independently mixed. Perform the following ten **multiplicity** tests, in chronological order, retaining exactly the indicated signs. For example $13-$ means the pair of slots 1 and 3 with negative parity. Reject an unequal result at preparation.
$$
      13-,\quad26-,\quad45-,\quad24+,\quad12+,\quad36+,
             \quad56+,\quad45-,\quad24+,\quad15+ .
$$
For the moment consider ideal multiplicity tests. The tested edges are connected, so acceptance requires all six labels to agree. Along an accepted branch swaps of equal-sector carriers preserve their labels. A sector with $m=1$ cannot pass a negative test. For a given equal label $i$ the initial multiplicity state is $I/m^6$. Distribute slots 123 to Alice and 456 to Bob and allow any intervening independent histories. They leave the multiplicity state unchanged. Any extra slots can travel independently mixed and be ignored. Alice tests 12 or 23 and Bob tests 45 or 56. In the physical approximation a readout labelled unequal always returns $+1$.

Here is an integer certificate for the entire dimension range. Start a formal sum at the identity permutation. For each retained test with swap $S$ and sign $s$, replace the current sum $X$ by $(I+sS)X(I+sS)$. Call the final sum $Y$. In the permutation trace on six $m$-level factors a permutation with $c$ cycles contributes $m^c$. Let $P(m)$ be the trace of $Y$. Let $H(m)$ be the trace of
$$
    (-S_{12}S_{45}+S_{12}S_{56}+S_{23}S_{45}+S_{23}S_{56})Y.
$$
Then the probability and conditional correlation are $p_m=P(m)/(4^{10}m^6)$ and $\mathcal B_m=H(m)/P(m)$. The [calculation](access.py) expands in the 720-element permutation group. The coefficients in ascending powers of $m-2$ are

| Polynomial | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $P$ | 185856 | 574592 | 709056 | 449920 | 155264 | 27648 | 1984 |
| $H$ | 464640 | 1397504 | 1671280 | 1025960 | 342520 | 59096 | 4120 |

Compare coefficients of $P$ to those of $4^{10}m^6$, and of $H$ to those of $P$. For every integer $m\ge2$,
$$
                   p_m\ge31/16384,\qquad \mathcal B_m\ge515/248 .
$$
At $m=2$ the four correlations are $(-1,1/2,1/2,1/2)$, giving $5/2$. With multiple sectors, label $i$ initially occupies all six slots with probability $(n_i m_i/D)^6$. Weighting each sector by its contribution to successful preparations preserves the CHSH lower bound.

**Sharp bounds for this preparation.** In the ideal protocol with at least one repeated sector, the total herald probability $p$ and the unconditional excess over the classical bound satisfy
$$
 p=\frac{\sum_{i:m_i\ge2}n_i^6 P(m_i)}{4^{10}D^6}
 \ \ge\ \frac{363}{2048D^6},
$$
$$
 p(\mathcal B-2)=
 \frac{\sum_{i:m_i\ge2}n_i^6 [H(m_i)-2P(m_i)]}{4^{10}D^6}
 \ \ge\ \frac{363}{4096D^6}.
$$
Every coefficient of both $P$ and $H-2P$ in powers of $m-2$ is positive. Keeping one repeated sector with $n_i\ge1$ and its constant terms proves both bounds. Equality holds simultaneously with one $n=1,m=2$ sector and all remaining sectors distinct singletons. One diagonal move with a single repeated eigenvalue of multiplicity two realizes this case. No sector name needs to be measured.

## 5. Finite controls suffice

**Exact reset for a known family.** The finite mixture in [R481, section 4](../Draft-R481/Capacity.md) works both as an adverse choice of hidden histories and as a deliberate reset. It uses at most $D^4+1$ forward words, with lengths and probabilities that can depend on the family. Draw independently from that mixture before each physical sign measurement and once more at the end of each block, separately on each carrier in the pair. Ignore the draws in all later decisions.

For each setting pair the total variation distance $\delta$ between the actual and ideal joint records of herald and answers is at most $12e_r$. There are ten preparation blocks and two readout blocks. Until the first incorrect label the coupling of Section 3 follows the ideal branch, and the chance of a first error in any given block is at most $e_r$.

Include the herald indicator in each CHSH contribution, assigning zero on failure. Each mean changes by at most $2\delta$, so the CHSH numerator changes by at most $8\delta$. Twice the success probability changes by at most $2\delta$. The sharp excess bound leaves a positive success probability and a genuine violation whenever
$$
                   \delta<\frac{363}{40960D^6}.
$$
With exact resets, $r>8D^2\log(24\cdot40960D^6/363)$ suffices by Section 3. This proves finite existence. A small herald probability can still demand many attempts.

**Approximate reset without knowing the matrices.** A single prescription also works in the limit for every fixed family. For each reset draw $t$ independent letters from a fixed distribution giving positive probability to identity and each forward generator. Use fresh randomness and again ignore the draws. The single-step averaged conjugation fixes exactly the commutant of the generators. On its Hilbert–Schmidt orthogonal complement it has operator norm $\kappa<1$ when that complement is nonzero. Equality would require all conjugations of a maximizing unit vector to coincide, including the identity action, making it fixed. This uses finite-dimensional compactness and strict convexity. The complement is preserved since every conjugation and its inverse fix the commutant pointwise. Thus the $t$-step channel converges to the reset.

For instance its diamond distance to the ideal reset is at most $\eta=D\kappa^t$. To see the dimension factor, one can test the difference of two channels on pure inputs with a reference of dimension at most $D$, reducing larger references by Schmidt decomposition. The Hilbert–Schmidt norm shrinks by at most the same factor with this reference and the trace norm is at most $D$ times the Hilbert–Schmidt norm. With a zero complement the reset is already identity and $\eta=0$.

Replacing one reset at a time costs at most $\eta$ per carrier since later physical operations contract trace distance when outcomes, including failures, are retained. Each block uses $r+1$ resets on each of two carriers. Thus
$$
                 \delta\le12\big(e_r+2(r+1)\eta\big).
$$
The bounds are independent of the intervening words. First choose $r$ as above, then take $t$ sufficiently large. Even the fixed sequence $t=r\to\infty$ converges to the ideal records for each family. Certifying a particular finite stopping point by this estimate requires control of the mixing rate.

## 6. Exact finite readout for a four-state example

Take the two models with moves $(Z\otimes I,I\otimes Z)$ and $(Z\otimes I,X\otimes I)$, with $X,Z$ the Pauli matrices. The first has four sectors of multiplicity one. The second has a single sector with $n=m=2$. The zero-versus-positive guarantee therefore applies to these two models despite their equal pair comparisons for all words.

For the second model the following method entirely removes the statistical reset overhead. To read a multiplicity swap, measure the physical swap three times, conjugating each test by a move on the **first carrier** of the pair. Use identity, the first move, then the second move. Undo each move after the physical test by applying it again. These are ordinary forward steps in this model. Keep the majority sign.

On the two moving qubits, the three conjugated swaps have negative eigenspaces given by the singlet and its images under $Z$ and $X$ on the first qubit. They are three mutually orthogonal lines. Each tested swap is the corresponding reflection tensored with the same untouched-factor swap. The three tests commute. In every joint eigenspace at most one moving-factor sign is negative. Thus the majority equals the multiplicity sign with certainty. Resolving the additional moving-factor information does not change the projected multiplicity state after the moving part is discarded. In detail, for fixed majority the moving-factor projectors in the refined outcomes are orthogonal and sum to identity. Summing their contributions to the partial trace yields the Lüders instrument on the untouched factors. The [script](access.py) checks all eight sign strings as matrices.

For these two-level multiplicities a shorter preparation is
$$
                      13-,\quad26-,\quad45-,\quad12+,\quad46+,\quad24+ .
$$
Use the same four settings as above. Exact matrix multiplication gives
$$
   p=15/4096,\quad
   (E_{00},E_{01},E_{10},E_{11})=(-17/20,3/4,4/5,3/20),
   \qquad \mathcal B=51/20 .
$$
This uses eighteen physical parity measurements for a completed preparation attempt and three per party for the chosen readout. The herald is determined at the source before the settings. The value is an expectation for accepted preparations. An actual Bell experiment would also need appropriate independent settings, isolation, efficiency and statistical controls.

## 7. A lower bound on the cost of any local readout

Can a different readout always avoid long sequences of moves? Even with unlimited source preparation, a fixed carrier dimension and two generators, the answer is no.

**Claim.** Take three carriers per party with $D=14$, a moving factor of dimension seven and an untouched qubit. For $0<\theta<1$ use the two moves
$$
 U_j=e^{i\theta H_j}\otimes I_2,\qquad
 H_1=\mathrm{diag}(0,1,\ldots,6)/6,\qquad H_2=J/7,
$$
where $J$ is the seven-by-seven all-ones matrix. Suppose one party makes at most $L$ individual generator applications over its entire local readout on every branch, including applications to ancillas. A guaranteed violation requires
$$
                          L\theta>3/392.
$$
The count includes each elementary application inside a word. Swaps, classical adaptation and fresh maximally mixed ancillas are unrestricted. The claim concerns the worst-case number of local applications with three incoming carriers. It puts no bound on the intervening histories. A controller can return a fixed sign if asked for application $L+1$ on an otherwise unreachable branch. This enforces the same budget when we compare circuits below.

For every such $\theta$, the first move has seven distinct moving eigenvalues, so its polynomials contain the seven coordinate projections. Sandwiching $I+(e^{i\theta}-1)J/7$ between them gives every off-diagonal matrix unit up to a nonzero scalar. Thus the algebra is $M_7\otimes I_2$ throughout, and Section 5 guarantees some finite protocol.

**What pure swaps can resolve.** Use the adverse independent average of Section 2 on the three incoming carriers at the party with budget $L$. It replaces each moving factor by $I_7/7$. Fix the shared classical records and one setting. For comparison replace every generator application in this party's readout by identity, leaving the adverse average and the preparation unchanged. Let $E$ be its effect for the positive answer on the three full carriers. It commutes with every collective $U(14)$ rotation, by the same covariance argument as in Section 2. Schur–Weyl duality gives
$$
 E=\sum_{\pi\in S_3} c_\pi S_\pi,
$$
where $S_\pi$ permutes the three carriers. Apply $E$ to a product of three distinct basis vectors. Its six permutations are orthogonal. On this orbit every diagonal entry is $c_e$, and the column of the original vector contains all six coefficients. Positivity of $E$ and $I-E$ on each two-by-two principal submatrix gives
$$
 0\le c_e\le1,\qquad |c_\pi|\le\min(c_e,1-c_e)\quad(\pi\ne e).
$$
After averaging the moving factors, the positive-answer effect on the three untouched qubits is

```math
 A^0=\sum_{\pi\in S_3}c_\pi\,7^{\#\mathrm{cycles}(\pi)-3} S_\pi^B.
```

Indeed the normalized trace of the moving permutation contributes the displayed power of seven. With three transpositions and two three-cycles, the operator norm obeys

```math
 \|A^0-c_e I\|\le(3/7+2/49)\min(c_e,1-c_e)\le 23/98.
```

Thus the difference $w(A^0)$ between the largest and smallest eigenvalues is at most $23/49$.

**Restoring the small moves.** Each $`\|U_j-I\|\le\theta`$ since $`\|H_j\|\le1`$. Replacing one application by identity changes any subsequent answer probability by at most $2\theta$, by expanding $U_j^\dagger F U_j-F$ for the remaining effect $0\le F\le I$. This holds with spectators and conditional on every earlier record. Group the adaptive branches by their first, second and subsequent applications, padding shorter branches with identity. Replacing one such stage at a time costs at most $2L\theta$ in total, uniformly over input states. Hence the actual averaged effect $A$ satisfies

```math
                 \|A-A^0\|\le2L\theta,\qquad
                 w(A)\le23/49+4L\theta.
```

**Why a narrow spectral range rules out a violation.** A binary measurement with positive effect $A$ can be performed by returning a fixed positive sign with probability $\lambda_{\min}(A)$, a fixed negative sign with probability $1-\lambda_{\max}(A)$, and using a measurement with positive effect $(A-\lambda_{\min}(A)I)/w(A)$ with the remaining probability $w(A)$. Omit this last branch if $w(A)=0$. Two such measurements are jointly measurable whenever their widths sum to at most one. Allocate disjoint random branches of the two specified widths to the two state-dependent measurements. For each setting outside its own branch, supply its answer by a coin with its two fixed-sign probabilities normalized to sum to one. This gives both answers with the required marginals.

If $L\theta\le3/392$, each setting has width at most $1/2$. Its party therefore has a joint measurement after the adverse average, conditional on every shared record. Section 2 rules out a violation guaranteed for every tuple of histories. Letting $\theta$ approach zero proves that no dimension-only bound on total local generator cost works even for this fixed algebra.

## Scope and precedent

The observer can directly measure noncommuting relations among repeated factors even though a single factor has no accessible orientation. A common unknown basis change on all physical carriers leaves this experiment unchanged. Unknown independent changes of the **multiplicity bases** along different paths would constitute extra motions outside the fixed algebra and can destroy the result.

Protected subsystems and alignment-free Bell proposals have a substantial history. See [Cabello on a Bell test without alignments](https://arxiv.org/abs/quant-ph/0303076), [Bartlett, Rudolph and Spekkens on physical reference frames](https://arxiv.org/abs/quant-ph/0610030), and [R481 on the memory algebra](../Draft-R481/Capacity.md). The claim here concerns this specific access model and the explicit preparation and readout. The [recorded checks](access.txt) are exact calculations in that model. The general argument is a written proof. No experimental Bell violation or historical priority is claimed.
