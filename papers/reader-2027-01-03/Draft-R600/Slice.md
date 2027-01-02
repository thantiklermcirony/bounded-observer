# Spreading a pressure signal across a slice

**R600 · The exact degree of coherent correction with the original 31 local levels**

[Material](../Draft-R595/Material.md) · [Reference score](../Draft-R598/Rate.md) · [Long waves](../Draft-R599/Infrared.md) · [Exact checks](slice.py) · [Transcript](slice.txt) · [Supporting Lean](Slice.lean)

Widening a slice can reduce the pressure **average** associated with a given phase. With the original finite alphabet it cannot make that average sharp at every cell. The local fluctuations have a cost. They also present a useful opportunity. By adjusting the fluctuations of different logical alternatives to have identical low moments we can remove their effect on the stored phase to a prescribed order.

For the error space defined below the maximum correctable degree is **15** at sufficiently large finite area. Degree 16 is impossible at any area greater than one. A construction using only 15 cells handles degree two. Degree counts powers of the mean-subtracted local generators. It measures neither the number of damaged cells nor the order of the Einstein equations.

## 1. Charge, area and pressure

Let $A$ be the **number of original cells per axial slice**, increasing the transverse coordinate area by that factor at fixed initial number density. Use $N$ slices as in R599. The reader has $NA$ cells of the original mass. Its expected launch energy at the calibrated mean scales accordingly. Write $S$ for the set of [31 integer offsets](../Draft-R595/spectrum.py), $Y_i$ for the offset operator at transverse site $i$, $`h_*=17.56406/3200000`$, and $\Omega=320000000$. The local coefficient of [R595](../Draft-R595/Material.md) is $`1/16+h_*Y_i`$.

On prescribed worldlines with density actions $`s_i=\int f(D_i)\,d\tau_i`$, the phase relative to the common carrier is

```math
 \exp[-i\Omega h_* \sum_i s_iY_i].
```

This uses a tensor product of copies of the R595 internal Hamiltonian. The passive action supplies the write. Entangled preparations, controlled recovery and an interpretation of the outgoing fields are additional inputs. In particular the original action uses local *expectation* stress. Its pure internal vector per material element does not by itself specify the dynamics of an entangled register and gravity.

To give logical letter $n\in S$ its exact phase for all nearby common actions requires $Y=\sum_iY_i=n$ on its codeword, by differentiation. Hence its transverse average shifts by exactly $`h_* n/A`$. Copying the same letter at every site would multiply the phase by $A$. Replacing each eigenvalue by $n/A$ is impossible for the entire alphabet when $A>1$, since $1220$ is the smallest positive letter. A uniform superposition of a single letter at one of $A$ sites gives the desired mean at each site and the exact total, but retains local fluctuations.

For any conditional word the R595 launch density and pressure shifts at fixed density ratio one are $`25h_*Y_i/64`$ and $`5h_*Y_i/4`$. If the remaining stresses in the comoving frame are fixed, the change of the Einstein Ricci contraction $R_{\mu\nu}u^\mu u^\nu$ is $`265 h_*Y_i/384`$ from $\kappa(\rho+3p)/2$ for the added stress. This does not solve the transverse constraints or turn a quantum variance into a classical random metric. In expectation sourcing, the permutation codes below on the nominal symmetric input have zero mean shift at every site.

For the transversely constant sector alone the [action normalization](../Draft-R596/Canonical.md) gives $h=1/(\Omega NA)$. Each source coefficient for a fixed vector of slice totals is divided by $A$, and the action multiplier increases by $A$. Thus the spatial dephasing and quadratic phase exponents in [R599](../Draft-R599/Transfer.md) both scale as $1/A$ **in this sector**. For example the four-site pattern retains the wave-number-250 cost above $`1109000000\, h_*^2(n-n')^2/(NA)`$ for two distinct register totals. A correction of transverse errors cannot undo an independent environment record of a logical total. The other modes have to be analyzed separately.

## 2. Necessary transverse power

Put $Z_i=Y_i-Y/A$ and $T_n=\langle\sum_i Z_i^2\rangle_n$ for the encoded basis state $n$. This is the expected integrated squared deviation, in integer units. By Parseval it equals the sum of expected powers in all nonconstant transverse modes for a unitary discrete Fourier transform. It includes variation of the local means if they differ. For a permutation-invariant preparation all means agree and it is entirely fluctuation power. The corresponding integrated pressure power at launch is $`(5h_*/4)^2 T_n`$.

Let $B_n$ be the minimum of $\sum_i y_i^2$ over finite tuples of letters of total $n$. Since the operators commute,
$$
 T_n\ge B_n-n^2/A.
$$
The [check](slice.txt) computes $B_n$ by shortest paths on integer totals. Appending $m$ adds cost $m^2$. Zero letters can be omitted. Below any cost there are finitely many reachable sums, and the direct one-letter word supplies an upper bound. The largest cost is $B=6622^2=43850884$, at $n=\pm6622$. Surprisingly, the letter 10000 costs less. The word $(-1229,-1229,2749,2749,2749,4211)$ costs 43424406. All the minimizing words found use at most fourteen letters. For $A\ge16$ the smallest possible worst-case power is exactly

```math
 T_* = B(1-1/A).
```

The lower bound follows from 6622. For the upper bound the finite check verifies $16(B-B_n)\ge B-n^2$ for each letter, so each minimum is at most $`T_*`$ after centering.

## 3. A recovery that does not learn the letter

Say a code corrects degree $d$ if one isometric decoder takes each vector $P(Z)|n_{\rm code}\rangle$ to $|n\rangle|\sigma_P\rangle$ for every polynomial of total degree at most $d$. The residual vector can depend on the polynomial but must be independent of the logical letter. Polynomial errors can occur coherently with an environment. The definition includes the identity. This is the error-space formulation of the quantum correction condition.

The condition is equivalent to independence of all moments through degree $2d$ from $n$. Necessity follows by taking inner products and factoring monomials. Sufficiency follows because off-diagonal logical matrix elements vanish by distinct conserved totals, and the Gram matrices inside each sector are identical. Identify the spans by these Gram matrices and extend the resulting isometry on an enlarged finite space. The operation can preserve total charge, using neutral syndrome labels and returning the logical letter with all other charged cells blank.

A permutation code uses a probability law on word multisets and, within each multiset, the uniform distribution over distinct permutations. Use square roots of these probabilities as amplitudes. Equal multisets are combined first. For these codes the moments of individual $Z_i$ are determined by expectations of products of the power sums $p_k=\sum_i Z_i^k$ with total weighted degree at most $2d$. Indeed a product of power sums counts all choices of indices. Subtract the terms with collisions recursively to get the sum over distinct indices, then divide by the number of such choices. Here $p_1=0$ and $p_0=A$.

**Sharp cost at degree one.** For each $n$ use its minimizing tuple with zeros appended. With probability

```math
 \frac{T_* -B_n+n^2/A}{2\cdot10000^2}
```

insert an additional pair $10000,-10000$ into two blank positions before permuting. The probability lies in $[0,1]$. Every total now gives the same expected $`p_2=T_*`$. This achieves the optimal worst transverse power **and** corrects degree one. The variance of one site is $`T_*/A`$, and the variance of any unit-norm mean-zero combination is $`T_* /(A-1)`$ by permutation symmetry. The local rms fluctuation therefore decreases more slowly than the $1/A$ mean shift. By comparison, the simple one-letter superposition has power $n^2(1-1/A)$ and fails the common moment test.

## 4. Fifteen cells already correct degree two

Use units of 10000 for the next calculation. Let $x=n/10000$, $t=1/A$. Append the letter $n$ to one of five neutral templates below, pad to $A\ge15$ with zeros, and permute. The entries in the list are in original integer units.

* Empty.
* Two copies of $(-1229,-1229,2749,2749,2749,4211,-10000)$.
* The negative of the preceding template.
* Five copies of $(6622,-6622)$.
* Two copies of $(10000,-10000)$.

Let $b_k$ be the raw power sums of a template in units of 10000. Choose the five probabilities to give centered expectations of $(p_2,p_3,p_4,p_2^2)$ in those units equal to $(K,0,L,F)=(3.48,0,2.75,13.86)$. Equivalently solve for the mixture of columns $(1,b_2,b_3,b_4,b_2^2)$ with right-hand side
$$
 \left(1,\ K-r,\ 3xtK+(t^2-1)x^3,
 L+6x^2t^2K+(t^3-1)x^4,\ F-2rK+r^2\right),
 \qquad r=x^2(1-t).
$$
These identities follow by centering at $xt$ after inserting $x$. The rational inverse exists. For each of the 31 totals the probabilities are cubics in $t$. All 620 Bernstein coefficients on $[0,1/15]$ exceed $.04138$, as checked by [slice.py](slice.py). The probabilities sum to one by the first row. These four moments cover every partition of degrees two through four without a part of size one. The common decoder therefore corrects all centered linear and quadratic errors, including cross terms between sites.

**Exact syndrome count.** In this construction the degree-two Gram rank is exactly $A(A+1)/2$, hence 120 for 15 cells. There are at most that many independent monomials since $\sum_i Z_i=0$. For the converse use logical input zero. A polynomial of degree at most two with zero Gram norm must vanish on every word of positive probability. The empty template fixes the constant to zero. The last template includes every permutation of $(1,1,-1,-1,0,\dots,0)$ in the scaled units, together with its negative. Thus the linear and homogeneous quadratic parts vanish separately there. The linear part vanishes on all site differences by subtracting two permutations. Write $Q$ for the quadratic part. For disjoint site pairs let $v=e_i-e_j$ and $w=e_k-e_l$. Both $Q(v+w)$ and $Q(v-w)$ vanish, giving $Q(v)+Q(w)=0$. Using three pairwise disjoint pairs forces each value to zero. Every site difference belongs to such a triple. In the basis $e_i-e_A$ all diagonal terms and all pair differences vanish, so polarization gives $Q=0$ on the sum-zero space. This proves full rank there. It quantifies the discarded space for exact coherent correction, independently of which logical letter is stored.

For an actual commuting write put $\delta_i=s_i-\bar s$. If $\max_i|\delta_i|\le e$ then $`|\Omega h_*\sum_i\delta_i Y_i|\le76220\Omega h_*e`$ on this code's support. The bound uses the largest absolute sum among the listed words. The Taylor polynomial through degree two is corrected coherently. The omitted exponential has norm at most $`(76220\Omega h_*e)^3/6`$ on the support. Projecting away from the ideal logical state including a reference kills the corrected polynomial exactly. Thus the reference loss per slice is at most

```math
 (76220\Omega h_*e)^6/36.
```

For $e=10^{-10}$ this is below $1.61\cdot10^{-13}$. This assumes that prescribed action accuracy. The intended phase uses the actual average action. Errors in that average are a different channel.

## 5. Why degree 16 is impossible

For one logical input, 1220, put $X_i=Z_i/10000$, $s_n=n/10000$, and $q(z)=\prod_{n\in S}(z-s_n)$. Form
$$
 R(t)=\sum_i\langle X_i q(X_i+t)\rangle_{1220}.
$$
The sum of $X_i$ vanishes. Therefore $R$ has degree at most 30 and the coefficient of $t^{30}$ is $31T_{1220}/10000^2$. It is at least $31(.122)^2(1-1/A)>0$ for $A>1$, by section 2 or simply because at least one letter is nonzero.

Degree-16 correction would make all the moments through degree 32 common to every logical letter. For every $n\in S$, evaluate $R(s_n/A)$ using the state for $n$. Since $X_i+s_n/A=Y_i/10000$ on that state, this gives zero. There are 31 distinct roots. The [polynomial bound in Lean](Slice.lean) then forces the leading coefficient to vanish. This contradiction works with arbitrary arrangements and unaffected ancillas.

There is a numerical version even without exact correction. Let $d_n=\prod_{m\ne n}(s_n-s_m)$. Interpolating $R$ at these 31 arguments gives
$$
 \max_{n\in S}|R(s_n/A)| \ \ge
 \frac{31(.122)^2(1-1/A)}{A^{30}\sum_n |d_n|^{-1}}
 > \frac{3.09\cdot10^{-17}(1-1/A)}{A^{30}}.
$$
The corresponding polynomial observable has expectation zero on input $n$. This exhibits an unavoidable moment difference. The lower bound can be extremely small and does not on its own supply a useful bound on the fidelity of a physical channel.

## 6. A matching degree-15 construction

Here is an explicit finite upper bound on the area sufficient to attain degree 15. It is deliberately inefficient. The large size illustrates the difference between mathematical existence and a plausible material design. Use integer units again.

**A grid of neutral words.** Take $H=10^{15}$ and $A\ge 2\cdot10^{23}$. Counts are indexed by $s\in S$, and $e_s$ denotes the unit count of letter $s$. Start with $6000000H$ occurrences of each letter, filling out the remaining area with blanks. For each $`s\in S\setminus\{0,1220\}`$ choose $`j_s\in\{0,\dots,15\}`$ independently and add
$$
 H j_s \big[1220 e_s-s e_{1220}+(s-1220)e_0\big].
$$
Call the resulting counts $c(j)$. These 29 directions preserve size and total. The [bounds](slice.py) check the subtracted counts leave every count positive. At logical input $n$ the physical templates are
$$
 c(j)+e_n-e_0 .
$$
The neutral target distribution on $j$ is a product of binomials with probabilities $p_i=2^{-15}\binom{15}i$. We will change the distribution for each $n$ while keeping the centered power-sum moments of this neutral target.

**A fractional point for interpolation only.** Let $L_s$ be the degree-30 cardinal polynomial on $S$, equal to one at $s$ and zero at other letters. Given a neutral grid point $j$, put $\delta=n/A$ and set

```math
 c'_s=\sum_{r\in S} c_r(j)L_s(r+\delta).
```

Interpolation gives $`\sum_s c'_s(s-\delta)^k=\sum_r c_r(j)r^k`$ through $k=30$, including size and total. Therefore $c'=c(j')+e_n-e_0$ for the fractional coordinates

```math
 j'_s=j_s+\frac{c'_s-c_s(j)-\mathbf 1_{s=n}}{1220H},\qquad s\ne 0,1220.
```

Size and total fix the other two counts. A physical state will use only the integer templates.

The grid displacement is small. Write $D_s=\prod_{v\ne s}(s-v)$. At $r\ne s$, extract the factor $\delta$ in the cardinal polynomial to bound
$$
 |L_s(r+\delta)|\le |\delta|\left|\frac{D_r}{D_s(r-s)}\right|(1+|\delta|)^{29}.
$$
At $r=s$ use $|L_s(s+\delta)-1|\le (1+|\delta|)^{30}-1\le60|\delta|$. The largest cross ratio is below $8.2\cdot10^9$, and the growth factor is below two. Thus $`|c'_s-c_s(j)|\le2(8.2\cdot10^9)10000`$ and $`|j'_s-j_s|<\epsilon=1/6000`$.

**Turn interpolation into probabilities.** Write $\lambda_i$ for the cardinal polynomials on the 16 integers $0,\dots,15$ and define the physical probability at grid point $a$ by

```math
 P_n(a)=\mathbb E_j \prod_s\lambda_{a_s}(j'_s),
```

where the product uses only the 29 free coordinates. Each centered power sum is affine in the counts. A product of weighted degree at most 30 involves at most 15 factors after eliminating $p_1$ and constants. It is a polynomial of degree at most 15 in each grid coordinate. Tensor interpolation therefore gives exactly the required neutral moments, including normalization.

It remains to prove positivity despite the signed interpolation formula. For $|u|\le\epsilon$,

```math
 |\lambda_i(j+u)-\mathbf 1_{i=j}|
 \le
 \begin{cases}
 16\epsilon & i=j,\\
 2\epsilon\,\binom{15}i/\binom{15}j & i\ne j .
 \end{cases}
```

For the diagonal use $(1+\epsilon)^{15}-1$. Off the diagonal extract the vanishing factor as before and use $|D_j/D_i|=j!(15-j)!/[i!(15-i)!]$ on this grid. The average of the displayed envelope over $j$ is at most $46\epsilon p_i$. Replacing two by $(1+\epsilon)^{14}<1.01$ in the off-diagonal estimate improves this to $(16+15\cdot1.01)\epsilon p_i<32\epsilon p_i$. Expand the product into indicator terms and errors. The shifts can depend on all coordinates, but the envelopes factor over the independent original grid. Consequently
$$
 \left|P_n(a)-\prod_s p_{a_s}\right|
 \le\big[(1+32\epsilon)^{29}-1\big]\prod_s p_{a_s}.
$$
The bracket is below $.167$. All probabilities are positive. The second-moment condition generalized to total degree 30 now gives the asserted recovery. The construction has $16^{29}$ templates per letter before taking site permutations. No efficient synthesis claim accompanies this bound.

**What is protected?** A coherent recovery can also act on one slice of a larger entangled code. Products of errors of allowed degree in each slice have factorized Gram matrices before outer encoding, so correcting each inner code works on their linear span. Any operator depending solely on slice totals commutes with the diagonal errors and still acts on the outer record. Large exponentials, a changed noise spectrum and mixed terms with coefficients dependent on the logical total need separate estimates. The exact polynomial threshold imposes no impossibility for correcting a narrower error set.

## 7. The cost of reading the slice

With ideal extra control the encoding is a finite charge-preserving isometry. For example one can prepare a superposition of the required multisets in the correct charge sector, then produce the uniform permutations by sequential rotations with amplitudes equal to square roots of the fractions remaining. A count register can be erased by reversing a count of the final letters. For recovery a neutral system of dimension at most $\binom{A-1+d}{d}$ can label the Gram span, since $\sum_i Z_i=0$. These are existence arguments with arbitrary calibrated gates. The passive action has no such controller. Preparing a spatially uniform code from one unknown localized input requires sending influence to every site since $\langle Y_i\rangle_n=n/A$ depends on that input.

There is also a lower bound after writing, even at zero noise. Give a single observer $a$ of the $A$ cells of the permutation code, leaving $b=A-a$ unobserved. Exclude extra registers preloaded with the logical input. The discarded sum has conditional mean $bn/A$ and variance $ab T_n/[A(A-1)]$ by sampling without replacement. The formula remains true for mixtures of multisets since their conditional means agree. The [direct checks](slice.txt) include 60 finite examples. As in [R599 Control](../Draft-R599/Control.md), the overlap of the accessible states with the ideal referenced output is at most the probability-weighted sum of the discarded distributions' pairwise affinities. Applying Cauchy–Schwarz to their square roots about the midpoint of the two means, for $T_n\le T$ and $\Delta=n-n'$, gives
$$
 1-\mathcal A_{nn'}\ge
 \frac{b(A-1)\Delta^2}{8a A T+2b(A-1)\Delta^2}.
$$
Average over the nominal probabilities, with $\nu=\mathrm{Var}(n)>20000000$ and $\Delta^2\le400000000$. The reference loss is at least

```math
 \frac{\nu\,b(A-1)}{4 a A T+400000000\, b(A-1)} .
```

At one million sites, one part per million loss needs at least 999992 accessible sites for the first-order construction, or 999931 for the second. With bounded $T$, loss of order $1/A$ permits omitting only a bounded number of sites. This is a single-slice claim with the full nominal distribution. An outer code can change the task.

For a square transverse array of fixed initial site pitch on the [six homogeneous backgrounds](../Draft-R599/Control.md), this coverage costs proper time at least of order $A^{3/2}$ from launch. Indeed $V\asymp t^2$, $a_3\asymp t^{2/3}$ and bounded $VJ$ imply bounded $\sinh(2u)$ from $U\le J$ in that paper. Both transverse scale factors therefore grow as $t^{2/3}$ up to constants. The rotating axes do not change the least scale factor. A causal signal can traverse coordinate distance at most of order $t^{1/3}$, while collecting a positive fraction requires radius of order $\sqrt A$. This uses those homogeneous backgrounds, no initial side channel, and no faster-than-light controls.

The observer can therefore dilute the mean, pay a nonvanishing integrated fluctuation cost, and correct a specific finite error space. Keeping the pressure signal, controls, transport and their stress in one autonomous dynamical law is still open.

## 8. Reproduction and scope

Run **python -B slice.py** with the sibling R595 folder available. The checks use exact rational comparisons, including all Bernstein coefficients and the bounds on the large interpolation grid. They do not enumerate the full grid. [Eleven Lean statements](Slice.lean) cover selected variance, source, moment and polynomial root identities. The [axiom log](Slice-log.txt) is included. The error correction, interpolation, physical assumptions and causal estimates remain paper arguments.
