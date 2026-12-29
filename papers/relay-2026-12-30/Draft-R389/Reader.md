# An exchange clock with no scheduled reading time

**Daniel John Murray · Bounded Observer · R389 · Written theorem and finite checks**

[Starting problem](../Draft-R388/Three.md) · [Exchange identification](../Draft-R388/Motion.md) · [Calculation](reader.py) · [Output](reader.txt)

Three carriers and timed measurements suffice for the two-field experiment of R388. Take away every scheduled delay, the upper bound on the fields, and the need to record any arrival time. Give the observer pairs of carriers that can run together until a local bell rings. Let different pairs stop independently. The bell rate is unknown.

**With repeated readings on overlapping pairs, three qubits suffice to recover both nonparallel fields, including which kind turns faster. No more than ten arrivals are needed in any trial.** Section 5 gives that reader. We first establish an exact threshold for the more restricted experiment with two layers of disjoint readings. Six pairs suffice and five can fail even with unlimited repetitions. Both experiments use only exchange signs and require no coherent phase reference.

There is also a general result. In the stronger coherent comparison model of R388, independently counting arrivals in each pair recovers the entire earlier classification of finite generators, up to the unknown common rate. No upper bound on their magnitudes is required in that result either.

## 1. Precisely what runs

Let the two traceless qubit generators be $A=\boldsymbol a\cdot\boldsymbol\sigma$ and $B=\boldsymbol b\cdot\boldsymbol\sigma$, with $\hbar=1$. Put

$$
u=-2\boldsymbol a/\lambda,\qquad v=-2\boldsymbol b/\lambda .
$$

These are the angular velocity vectors for the Heisenberg evolution of observables, measured in units of the bell rate $\lambda>0$. The slots keep their laws even when their states are exchanged. The observer can prepare $r$ independent pairs, one slot of each kind per pair, each carrier maximally mixed. A perfect matching partitions the $2r$ slots into disjoint pairs. There are just two rounds of readings.

1. Measure the swap signs on an arbitrary initial perfect matching, using the sharp projections $(1\pm F)/2$, with $F$ the two-qubit exchange. Retain the signs. Take this operation as preparation and common launch.
2. Each original $A,B$ pair evolves freely until **its own** first arrival. At that instant measure the swap sign on that pair and latch it. Read the final signs after all flags are set. Nobody needs to know when that was.

Both matchings are fixed before launch. We assume independent exponential waits of the same rate, independent of the carriers, and one common identification of qubit spaces across the experiment. There is no control selecting a spin direction. We supply local exchange projections, the ability to prepare the first matching together, and a stable record of its results. Separate initial readings with unknown amounts of intervening free motion are a different experiment.

**One autonomous realization.** At each final pair give a three-state record the labels ready, plus and minus. Use the fixed jump operators

```math
L_s=\sqrt\lambda\,|s\rangle\langle{\rm ready}|\otimes(1+sF)/2,\qquad s=\pm1 .
```

Take independent Markov reservoirs and keep the free generators running. On ready, $\sum_s L_s^\dagger L_s=\lambda I$. Thus survival to time $t$ has probability $e^{-\lambda t}$ and the normalized state conditional on no arrival evolves freely. The jump reads exactly the stated sign. No later jump acts on that pair. The construction works on an initially entangled state across pairs because the total hazard for each ready pair is scalar. The records are diagonal and can be inspected repeatedly without resetting them, including inspection of completion alone. This is the quantum jump description of a time-independent open system, compare [Dalibard, Castin and Mølmer](https://www.rle.mit.edu/cua_pub/8.422/Reading%20Material/dali92_QMC.pdf) and the [earlier open reader](../Draft-R386/Jumps.md).

There are $r$ initial sign bits, $r$ fresh three-state records and $2r$ qubits per trial. The mean time to the last arrival is $(1+1/2+\cdots+1/r)/\lambda$, by successive exponential races. The probability of incompletion by $t$ is at most $r e^{-\lambda t}$. These are costs, never times that must be set on a dial. The apparatus consumes initialized memory and an environment. A finite closed unitary system cannot have the exact irreversible latch for all later times. Simultaneous recurrence of finitely many energy phases brings the ready population arbitrarily close to its initial value. A permanently available answer here relies on the open dynamics. An internal rate remains in the law.

## 2. What one stopped pair carries

Write $`[u]_\times x=u\times x`$. In the Heisenberg picture the swap sign averaged over one random wait is

```math
\overline F=\tfrac12\left(1+\sum_{jk}Q_{jk}\,\sigma_j\otimes\sigma_k\right),
\quad
Q=\int_0^\infty e^{-s}e^{s[u]_\times}e^{-s[v]_\times}\,ds .
```

This follows from $F=(1+\sum_j\sigma_j\otimes\sigma_j)/2$ and ordinary spin rotation. The two factors in the integrand rotate the first and second Pauli indices. Integration by parts gives

```math
Q-[u]_\times Q+Q[v]_\times=I . \tag{1}
```

Interchanging $u,v$ transposes $Q$. Uniqueness of the solution for given fields follows because the operator added to the identity on matrix space is skew-adjoint for the Frobenius product.

**Why this single average is enough if we can recover its matrix.** For nonparallel $u,v$, the largest singular value of $Q$ is strictly below one. Otherwise some unit vector would be carried to the very same vector by the relative rotation at all $s$, since an average of unit vectors has unit length only for identical vectors. At $s=0$ the relative rotation is the identity. Following the vector under either separate rotation therefore produces the same trajectory. Differentiating, that trajectory is always parallel to $u-v$. It has to be constant, forcing a common axis.

All three singular values are then **distinct**. If two agree, use a signed singular value decomposition $Q=U\Sigma V^T$ with proper rotations and $\Sigma=\mathrm{diag}(d,d,e)$, placing any necessary sign on the third entry. Equation (1) gives a rotation $O=U^TV$ whose diagonal equals that of $\Sigma$ and whose entries satisfy $O_{12}+O_{21}=0$. For a rotation about a unit vector $n$ through angle $\theta$, $O_{jj}=\cos\theta+(1-\cos\theta)n_j^2$ and $O_{12}+O_{21}=2(1-\cos\theta)n_1n_2$. Equal first two diagonal entries then force either identity or $n_1=n_2=0$. Both give $O_{33}=1$, impossible.

Consequently (1) determines both vectors by a linear solve. Two solutions would have skew differences $C,D$ satisfying $CQ=QD$. Taking transposes shows that $C$ commutes with $QQ^T$ and $D$ with $Q^TQ$. A skew matrix commuting with a real symmetric matrix of simple spectrum is zero. Thus there is no rate alias for nonparallel fields. In contrast, collinear fields give an ordinary average of rotations around one axis. They have singular value one, and $`\mathrm{Tr}\,Q=1+2/(1+|u-v|^2)`$. Their difference magnitude is all that can be recovered. Adding a common collinear field leaves every comparison unchanged.


## 3. Getting the matrix without an axis

Draw the initial and final matchings together. Each connected component is an alternating ring, possibly just one pair matched twice. Traversing a ring of $r$ final pairs writes a binary word $w$ of length $r$. Traversing a final pair from $A$ to $B$ writes 0 and the reverse writes 1. Any word can be realized. Orient each final pair as specified and connect each exit to the following entrance by an initial edge, closing the last back to the first. Set

$$
Q_0=Q,\quad Q_1=Q^T,\qquad W(w)=\mathrm{Tr}(Q_{w_1}\cdots Q_{w_r}).
$$

The **full joint law** of the $2r$ signs on one ring is

$$
p(s)=4^{-2r}\left[\prod_{j=1}^{2r}(2+s_j)+W(w)\prod_{j=1}^{2r}s_j\right] . \tag{2}
$$

Indeed, on the tracial input each initial sign projector appears just once by idempotence. The averaged final sign effects factor across pairs by independence of their waits. Each edge operator is

$$
\frac{(2+s)I+s\sum_{jk}M_{jk}\sigma_j\otimes\sigma_k}{4}
$$

with $M=I_3$ for an initial edge and $M=Q$ for a final one in its original order. In the normalized trace at a vertex a single Pauli matrix has zero trace and two give a Kronecker delta. Only the choice of identity everywhere or of Pauli terms everywhere survives around the ring. The latter contracts to $W$, with reversed edges transposing $M$. This proves (2). Disjoint rings are independent. In particular the mean product of the signs is $W(w)/4^r$.

**Why lengths through six suffice.** Write $Q=S+K$ with $S$ symmetric and $`K=[h]_\times`$ skew. Any trace of products in $S,K$ is a linear combination of word traces of the same length, by substituting $(Q\pm Q^T)/2$. The first three power traces of $S$ give its three eigenvalues with multiplicity. Since $K^2=hh^T-|h|^2I$ we also know

$$
|h|^2=-\mathrm{Tr}(K^2)/2,\qquad
h^TS^jh=\mathrm{Tr}(K^2S^j)+|h|^2\mathrm{Tr}(S^j),\quad j=1,2 .
$$

These three moments determine the squared lengths of the projections of $h$ onto the distinct eigenspaces by the Vandermonde equations. This fixes the pair $(S,h)$ up to an orthogonal transformation. If any eigenspace contains a nonzero vector perpendicular to $h$, a reflection in that direction fixes the pair and we can take the aligning transformation proper. Otherwise all three eigenvalues are simple and all components are present. In an oriented eigenbasis direct multiplication gives

$$
\det[h,Sh,S^2h]=-\mathrm{Tr}(KSKS^2K).
$$

The determinant is then nonzero and fixes the orientation. In both cases we know $Q$ up to a proper rotation, exactly what is needed in (1).

**Why five can fail.** Swapping the two laws sends $Q$ to $Q^T$ and hence each word trace to the trace for the reversed word by transposing the product. Up to length five a binary word is always a cyclic shift of its reversal. The rarer letter occurs at most twice and a cyclic shift can interchange the two gaps between its occurrences. Thus (2) agrees for *every* outcome of *every* matching experiment of this size. Even choosing fresh trials adaptively from these experiments cannot distinguish the two laws. We use only the two rounds of signs, without retaining arrival order or intermediate flags as additional data.

Length six breaks this symmetry. Expanding the trace, using cyclic shifts and transposition, gives

$$
\mathrm{Tr}(KSKS^2K)=\frac{W(001011)-W(001101)}{16}.
$$

The second word is a cyclic shift of the complement of the first. For nonparallel fields of unequal lengths this difference must be nonzero. Otherwise the orientation test above could not distinguish $Q$ from $Q^T$ and (1) would make the ordered fields equivalent to their interchange by a rotation, contradicting their unequal lengths. Equal lengths already allow the interchange by rotation.

## 4. Detectability costs

For $u=(0,0,1)$ and $v=(2,0,0)$, equation (1) has solution

```math
10Q=\begin{pmatrix}5&1&-2\\5&3&4\\0&-4&2\end{pmatrix}.
```

The word 001011 gives $0.209456$ and $0.204320$ for the two assignments. For all twelve signs together, (2) gives one-trial total variation distance $321/512000000$. Exact identifiability here can coexist with extremely poor visibility.

The statistic $T=\prod_j(2s_j-1)$ gives $\mathbb E T=W$ and $\mathbb E T^2=9^r+4^rW$ directly from (2). For two specified alternatives separated by $\Delta$ in $W$, comparing the sample mean with their midpoint has error at most $\delta$ with at least

$$
\frac{4(9^r+3\cdot4^r)}{\delta\Delta^2}
$$

independent trials by Chebyshev and $|W|\le3$. This sufficient bound is above a trillion trials for the example at $\delta=0.05$. It gives no lower bound for a better reader. There is no uniform separation as the two lengths merge.

The [calculation](reader.py) checks the word reduction exactly, solves the inverse problem on 100 nonparallel examples and compares (2) with direct matrix evolution for all 164 outcomes across five smaller rings. The direct calculation uses $A=Z/2,B=X,\lambda=1$. Its two field vectors are simultaneously negated relative to the displayed example, a common rotation by $\pi$ about their normal. No measured probabilities change.

## 5. A smaller device when the same slots can be read again

Allow repeated readings on overlapping pairs, triggered by successive ticks on **one** Poisson counter. This changes the threshold dramatically. **Three qubits suffice and two can fail. Eight count settings on two qubits and eight on three suffice without a phase reference or a frequency bound.** Among these sixteen settings the longest uses ten arrivals. The unknown common rate must be stable across trials.

Write $x=-u,y=-v$ for the two state rotation vectors in bell units, $a=|x|,b=|y|$. All times in this section are in these units. The reader can use one eleven-state progress counter, retaining four sign bits, with the last required count absorbing. At a reading step use two alternative jumps advancing the counter and writing the corresponding sign, with projector $(1\pm F)/2$ on the two selected slots as in section 1. Intermediate unobserved ticks simply advance it. Initialize with the first sign reading on the tracial input. The total hazard stays constant until completion. The mean completion time is at most $10/\lambda$. Two qubits alone cannot assign unequal nonparallel fields since interchanging their laws conjugates the entire experiment by the exchange itself.

### Getting the unordered fields

On one pair measure the sign at launch and after $n=1,\ldots,8$ arrivals. Conditional on elapsed time $t$, the mean product of signs is, by [R388](../Draft-R388/Three.md),

$$
q(t)=\left[p\cos((a-b)t/2)+(1-p)\cos((a+b)t/2)\right]^2,
\qquad p=(1+\cos\theta)/2
$$

where $\theta$ is the angle between nonzero vectors. For a zero vector the two cosines coincide. Expansion gives a probability mixture of cosines with frequencies in $`\{0,|a-b|,a+b,a,b\}`$. An $n$-tick wait changes each cosine into $\mathrm{Re}(1-i\omega)^{-n}$. This is a degree-$`n`$ polynomial in $z=1/(1+\omega^2)$ with nonzero leading coefficient. Indeed $P_0=1,P_1=z$ and $P_{n+2}=2zP_{n+1}-zP_n$ by the quadratic equation for the conjugate roots.

Thus the eight readings plus the known normalization give moments through degree eight. Two candidate measures together have at most nine distinct nodes including $1$. The Vandermonde equations force the measures equal. This recovers $q$ itself. Its analytic square root taking value one at zero is unique because the root is fixed on an interval about zero. Distinct cosine frequencies are linearly independent, so for nonparallel fields this identifies $a+b,|a-b|,p$, even if some frequencies in the squared expression collided. A single cosine in the root is the collinear case and fixes only the difference magnitude.

### Assigning the fields

Use three slots $A,A,B$ and the four sign readings of R388 in order,

$$
(23,-),\quad(13,+),\quad(23,+),\quad(13,-).
$$

The three successive gaps contain $1,n,1$ ticks, with $n=1,\ldots,8$. Let $P_n(x,y)$ be the joint event probability including the first sign. Define the matrix map

```math
\mathcal R_{xy}(M)=\int_0^\infty e^{-s}e^{s[x]_\times}M e^{-s[y]_\times}ds ,
\qquad C=\mathcal R_{xy}(I_3),\qquad L=\mathcal R_{xy}^*(I_3)=\mathcal R_{-x,-y}(I_3)
```

with adjoint for the Frobenius inner product. The exact contrast is

$$
64\big(P_n(x,y)-P_n(y,x)\big)=
\left\langle L,(\mathcal R_{xx}^n-\mathcal R_{yy}^n)(C^T)\right\rangle . \tag{3}
$$

**Derivation.** Write $M_{ij}$ here for the Pauli sum with coefficient matrix $M$ on slots $i,j$ in that order, and $J=I_3$. After the first reading and first tick the unnormalized density is $(I-C_{23})/32$. Projection onto the symmetric sector of slots 1 and 3 sends a single Pauli matrix on slot 3 to the half-sum on slots 1 and 3, since the sum vanishes on the singlet. The state just after that projection is

$$
(3I+J_{13}-2C_{21}-2C_{23})/128 .
$$

The middle wait therefore gives coefficients $\mathcal R_{xy}^n J,-2\mathcal R_{xx}^n C,-2\mathcal R_{xy}^n C$ on those respective edges, in the same units. The next projection on 23 sends the first two contributions to edge 13 with total coefficient $\mathcal R_{xy}^n J/2-\mathcal R_{xx}^n(C^T)$. The third contribution affects the scalar through the trace of its coefficient, unchanged under interchanging $x,y$ by transposition. Only the scalar and edge 13 contribute to the final minus probability. The final wait contracts the latter with $L$, and the minus sign gives multiplier $-8/(4\cdot128)$. The term from $J$ cancels under interchange by transposition. Transposing the interchanged remaining term proves (3).

**Why some setting must work.** Under a common rotation about $x$ the matrix space has frequencies $0,\pm a,\pm2a$ by taking products of the vector rotation entries. Thus (3) is a sum of powers $(1-i\omega)^{-n}$ for at most nine distinct frequencies drawn from those for $x$ and $y$. It vanishes at $n=0$. If it also vanished at $1,\ldots,8$, all coefficients would vanish by Vandermonde.

Suppose $a>b>0$ with nonparallel axes, placing $x$ along the third axis and $y$ in the first–third coordinate plane. The highest frequency $2a$ is unique to the first map. Its real two-dimensional plane consists of symmetric traceless matrices in the first two coordinates. Represent that projection by

$$
m(M)=M_{11}-M_{22}+i(M_{12}+M_{21}).
$$

Conjugation by the rotation of angle $as$ multiplies this coordinate by $e^{2ias}$. Its contribution to the real inner product is $\mathrm{Re}(\overline{m(L)}m(C^T))/2$ before rotation. Direct rotation of the transverse block gives

$$
m(C^T)=m(C)=\sin^2\theta\int_0^\infty e^{-s}e^{ias}(1-\cos bs)ds
=\frac{b^2\sin^2\theta}{(1-ia)((1-ia)^2+b^2)}\ne0,\qquad
m(L)=\overline{m(C)} .
$$

Hence the highest-frequency coefficient cannot vanish. Exchanging the labels covers $b>a$. Equal lengths already allow the interchange by a proper rotation. The eight settings always suffice, and once the unordered candidates are known one can compute which single setting gives the largest gap.

The [replay](reader.py) compares (3) to direct eight-dimensional matrix evolution for 45 choices, including collisions and degenerate cases. For the orthogonal example $a=1,b=2$, the event probability gap at $n=3$ has magnitude about $0.005796$. This illustrates the gain from allowing repeated readings on the same slots. There is still no uniform resolution for arbitrarily close alternatives.

## 6. Counting arrivals for arbitrary finite carriers

Now allow the stronger coherent comparison device of [R388, section 4](../Draft-R388/Motion.md). As there, let the carrier dimension be $D$, with labelled parts, independently available copies, a finite family of traceless Hermitian generators $H_\alpha$ and known exchanges $F_i$ of corresponding parts. A comparison uses one coherent path bit, a product $P$ of permutations of the copies of each part on one path at launch, and one controlled exchange on each disjoint pair on that path. Both paths undergo identical free evolution. The final two quadratures on the path bit, in separate runs, give the complex normalized return trace. We retain that calibrated phase capability in this section only.

**Claim.** Replace each scheduled exchange by an exchange at its own pair's $`n`$th arrival, using independent Poisson processes of the same unknown rate $\lambda$. It suffices to use the finite menu

$$
1\le n\le d=2(D^2-1).
$$

For $D=1$ there is no traceless motion. Otherwise agreement for all such comparisons gives exactly agreement for the timed comparisons of R388 in the units $H_\alpha/\lambda$. In particular its classification by common product basis changes and the invariant subspace of common local motions holds unchanged. There is no prior frequency bound.

**Apparatus.** Give each pair a counter with states $0,\ldots,n$. Each jump $j-1\to j$ has operator $`\sqrt\lambda\,|j\rangle\langle j-1|\otimes V_j`$ with identity for $V_j$ until the last step, when $V_n$ is the controlled exchange. Use a single jump channel for both paths at each step, so the reservoir records no path choice. A separate channel for each path would destroy the required coherence. All counters stop at their own terminal states. For $r$ pairs, the mean completion time is at most $\sum_{a=1}^r n_a/\lambda$. This realization assumes stable counters, a clean coherent comparison bit with no uncontrolled drift, and no leakage of the route. After the last exchange subsequent free evolution is common, leaving the returned overlap unchanged.

**What the counter measures.** On a pair $\alpha,\beta$ put

$$
\mathcal L(X)=i[H_\alpha\otimes I+I\otimes H_\beta,X]/\lambda,\qquad
R=(I-\mathcal L)^{-1},\qquad Y_{i,n}=R^n F_i .
$$

Integration of $e^{s\mathcal L}$ against $e^{-s}ds$ gives $R$ by integration by parts. Each successive independent interval applies the same average. Conditioning first on all arrival times and then averaging the disjoint factors gives exactly

```math
\mathrm{tr}_{\rm norm}\left[\left(\bigotimes_a Y^{\alpha_a\beta_a}_{i_a,n_a}\right)P\right].
```

As in R388 these contractions separate common product-unitary orbits of the finite tuple of Hermitian $Y$ matrices. Hermiticity lets conjugated entries be transposed. Averaging polynomial coefficients over the product group leaves linear combinations of permutations of the copies of each part by Schur–Weyl duality. Invariant polynomials separate compact orbits by polynomial approximation of distance to an orbit and group averaging. Thus agreement aligns the whole tuple in one common product basis. The zero-count $Y_{i,0}=F_i$ already agrees in that basis. As in R388 the polynomial ideal of comparison differences is finitely generated, so finitely many comparisons suffice in principle. The count bound $d$ is per pair and gives no practical bound on the number of simultaneous copies.

**Why a finite menu recovers every continuous trajectory.** Fix a pair after alignment. Take the difference $Z$ of the two candidate pair generators, each divided by its own model's bell rate. Subtracting the two recurrences

$$
(I-\mathcal L)Y_{i,n}=Y_{i,n-1}
$$

gives $[Z,Y_{i,n}]=0$ for every part and $1\le n\le d$. Consider the real space $\mathcal V$ of $A\otimes I+I\otimes B$ with both entries traceless Hermitian. It has dimension $d$, contains $Z$, and is invariant under $\mathcal L$. Start with $W_0=\mathcal V$. At step $j$ keep only matrices commuting with the last $j$ counts,

```math
W_j=\{X\in\mathcal V:[X,Y_{i,n}]=0\ \text{for all }i,\ d-j+1\le n\le d\}.
```

Then $\mathcal L W_{j+1}\subseteq W_j$. Indeed for the last $j$ counts, $X\in W_{j+1}$ commutes with both $Y_{i,n}$ and $\mathcal L Y_{i,n}=Y_{i,n}-Y_{i,n-1}$. Apply the derivation rule to their commutator with $X$.

If all $d$ inclusions are strict, $W_d=0$ forces $Z=0$. Otherwise $W_j=W_{j+1}$ at some step, so this space is invariant, contains $Z$ and commutes with each $Y_{i,d}$, also when $j=0$. By the derivation rule again it commutes with every $\mathcal L^k Y_{i,d}$. Since $F_i=(I-\mathcal L)^dY_{i,d}$ it therefore commutes with every $\mathcal L^k F_i$. The difference between the candidate derivations annihilates all these terms. Their iterates on $F_i$ agree by induction, giving identical exchange trajectories by the exponential series. Applying this to all pairs gives the R388 classification. The converse follows by averaging the matching timed comparisons.

This replaces knowledge of elapsed time by a specified law for independent arrivals. A single shared irregular bell has different correlations. Rescaling all physical generators and the common rate together leaves every statistic here unchanged. Neither the Poisson law nor the resources to prepare, synchronize launch and retain a record follow from boundedness alone.
