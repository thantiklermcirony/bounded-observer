[All studies](../../ORDER.md) · [Original source](../../collection/Matter/Matter.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which charges can a single return distinguish?

**Bounded Observer · Matter · 20 December 2026 · Local research draft**

A group of labelled records is arranged so that the direction of a trip disappears from view if any one label is omitted. How reliably can one control bit distinguish the two directions when all the labels participate?

For the precise game below, **five binary labels win**. The winning design uses 16 distinct words, possibly repeated in identical copies. Three labels give the same charge increment, the other two give another, and the increments are in the ratio $-2:3$. The list of resulting charges is the hypercharge list of one left-handed Standard Model family with a neutral singlet, in conventional units.

This is a conditional extremum in an information problem. The claim that nature selects the optimum is speculative. In particular, an attempt to identify a second optimum with actual quark mixing fails a published measurement by a large margin.

## 1. Where this enters the project

The [One Law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/THE_ONE_LAW.md) supplies finite complex matrix representations for lawful trip tables. [The open list, kind 3](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/from-inside-2026-12-17/WHAT_IS_LEFT.md) leaves forces, particle types and masses open. [Paper 6, §§8–11](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/library-2026-10-12/papers/paper6.md) derives charges inside specified chiral and Yukawa families and gives a different four-doublet minimization. It also separates a response ratio from the couplings in an action. The present argument starts with neither a list of multiplets nor an assumed number of colours. It exchanges those inputs for quite strong selection and access hypotheses.

**The Euclidean issue.** The score uses the return seen by a participant with limited access. No location, distance between bodies, absolute frame or external synchronization enters. A quadratic normalization does enter. It is a variance read from the second derivative of a trace. Calling every such quadratic quantity a spatial assumption would lose a useful distinction. The finite matrix and controlled-trip operations are assumptions of this exercise.

**Marks.** [P] denotes a mathematical argument under its stated premises. The [Lean companion](../../collection/Matter/Matter.lean) checks selected algebra and one combinatorial lemma. [D] denotes a proposed identification, [H] a hypothesis about nature, and [F] an identification contradicted by observations. These marks describe this draft only. Earlier project failures and the [downgrade of the strong disconnected-region premise](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/PREDICTION.md) retain their earlier status.

## 2. The finite problem

A record space has an orthonormal basis with labels $s=(s_1,\ldots,s_L)$ in $`\{0,1\}^L`$ for some positive integer $L$. Labels may be absent or repeated. Write $p(s)$ for their fractions of the total dimension. This is the distribution in the normalized trace. Put $\sigma_j=2s_j-1$ and write $\bar s$ for bitwise complement.

The following are the restrictions. They need independent justification before physical use.

1. **One neutral reference and additive charges.** The label $0^L$ occurs and $Q(s)=\sum_j x_j s_j$ with real increments. An arbitrary neutral word can be relabelled to zero by coordinate flips. Mere invariance of its ray does not prescribe its phase.
2. **No directional difference after any deletion.** For every $j$, removing coordinate $j$ gives the same distribution from $p$ as from $s\mapsto p(\bar s)$. Equivalently all such reduced distributions are invariant under simultaneous reversal of their surviving signs. This is a restriction on the labels, stronger than failure of a single reading to resolve the direction.
3. **No pair correlation.** $\mathbb E(\sigma_i\sigma_j)=0$ for $i\ne j$ under the normalized trace. For $L\ge2$, the deletion rule already makes individual signs unbiased. Their pair correlations need their own restriction.
4. **First and third moments cancel.** $\mathbb E Q=\mathbb E Q^3=0$. These are the linear and cubic tests suggested by four-dimensional mixed gravitational and abelian gauge anomalies for left-handed Weyl fields, assuming no compensating sectors. They are explicit inputs here. See [Bilal, §§7 and 11.3.2](https://arxiv.org/pdf/0802.0634). The scale is fixed by $\mathbb E Q^2=1$.
5. **One control and uniform access.** The hidden carrier starts maximally mixed. With equal prior probabilities the controller gets one controlled call to $e^{itQ}$ or $e^{-itQ}$. Only the control qubit can be read. No independent carrier preparation or arbitrarily large reference phase is allowed. The pulse length obeys $`0<t\le\pi/2`$ in the chosen variance units.

The controller can prepare the control in an equal superposition. Its output has off-diagonal entry $\chi(\pm t)/2$ up to convention, with $\chi(t)=\mathbb E e^{itQ}$. The two outputs have difference with eigenvalues $`\pm|\mathrm{Im}\,\chi|`$. Measuring the sign of the imaginary coherence attains

```math
P_{\rm correct}=\frac{1+|\mathrm{Im}\,\chi(t)|}{2}.
```

Indeed the excess success for any binary effect is half the trace of the effect against the output difference, bounded by half its positive eigenvalue. Any other input reduces or preserves the absolute off-diagonal factor, which cannot exceed $1/2$. Normalized traces with one clean control have a long history in quantum information, including [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9802037). Here the task is a restricted design comparison.

## 3. Selection theorem [P]

For **each** allowed positive $t$, the unique optimal design up to permutations, overall sign and an arbitrary positive integer repetition has

```math
L=5,\qquad p(s)=\frac1{16}\mathbf 1_{\{|s|\ {\rm even}\}},\qquad
(x_1,\ldots,x_5)=\sqrt{\frac{2}{15}}\,(-2,-2,-2,3,3).
```

Here $|s|$ counts the ones in a word. Neither the number of labels nor the even-parity sector was specified. The optimal contrast $B=2P_{\rm correct}-1$ is

```math
B_*(t)=\sin^2\!\left(t\sqrt{3/10}\right)
       \sin^3\!\left(t\sqrt{2/15}\right).
```

At $t=1$ this gives only about 50.62% success on one trial. At $\pi/2$ the figure is about 54.59%. Selection by the best score among designs is quite different from identifying a direction with confidence on one run.

### Proof, step A. Why parity appears

Let $D(s)=p(s)-p(\bar s)$. The deletion condition says two values of $D$ differing in any one coordinate sum to zero. Therefore $D(s)=(-1)^{|s|}D(0)$. The Lean lemma **erased_alternates** checks this on arbitrary finite binary words. For even $L$, $D(\bar s)=D(s)=-D(s)$ and there is no directional difference. For odd $L$,

$$
D(s)=2^{1-L}\lambda(-1)^{|s|},\qquad
\lambda=\mathbb E(-1)^{|s|}\in[-1,1].
$$

If $L=1$, the first moment and neutral reference force either zero increments or all weight at zero, contrary to unit variance. For $L\ge2$ the first moment gives $\sum_j x_j=0$. Write $u_j=x_j/2$, so $Q=\sum_j u_j\sigma_j$, $\sum_j u_j=0$, and $\sum_j u_j^2=1$ by the correlation condition. Complementation negates $Q$. For even $L$ the return is real. For odd $L$, subtraction of the conjugate return gives

```math
i\,\mathrm{Im}\,\chi(t)=\tfrac12\sum_s D(s)e^{itQ(s)}
=\lambda(-i)^L\prod_{j=1}^L\sin(tu_j).
```

When $L=3$, vanishing of the cubic coefficient implies $\lambda u_1u_2u_3=0$. Its entire directional signal then vanishes. For all odd $L\ge5$ the cubic vanishes automatically. The first possible nonzero odd moment is precisely order $L$ if the product and $\lambda$ are nonzero.

### Step B. Which number of labels can win?

At any odd $L\ge7$, using $|\sin w|\le |w|$ and the arithmetic-geometric mean inequality gives

```math
B(t)\le(t/\sqrt L)^L\le(t/\sqrt7)^7<t^5/320.
```

The last comparison follows from $t^2\le\pi^2/4<5/2$. At $L=5$ a zero increment gives no signal. Otherwise let $k$ positive and $m=5-k$ negative increments have equal total absolute magnitude $s_+$ on each side. Reversing all signs lets us take $k=1$ or $2$. Cauchy–Schwarz gives

$$
1\ge s_+^2(1/k+1/m),\qquad s_+\le\sqrt{km/5}.
$$

Equality requires constant magnitudes within each side. For $k=1$, taking $|\sin w|\le|w|$ and maximizing the product separately on each side gives $`B\le t^5/\sqrt{200000}<t^5/320`$.

For $k=2$, the function $\log\sin(tz)$ on $`0<z\le1`$ is strictly concave and increasing for this pulse range. Jensen's inequality on the two sides gives

```math
B(t)\le|\lambda|\,\sin^2(ts_+/2)\sin^3(ts_+/3)\le B_*(t).
```

Equal magnitudes within each sign group and the variance constraint fix them to $\sqrt{3/10}$ and $\sqrt{2/15}$. At this design every squared angle is at most $3/4$. Using $\sin v\ge v(1-v^2/6)\ge7v/8$ on the positive magnitudes gives

```math
B_*(t)\ge(7/8)^5\sqrt{2/9375}\,t^5>t^5/140.
```

This strictly beats all the other dimensions and sign counts.

### Step C. Which labels occur?

Equality requires $|\lambda|=1$, so only one parity occurs. The neutral zero word is present and has even parity. Hence $\lambda=1$. For each even word its complement is odd and absent. The formula for $D$ gives each even word weight $1/16$. All are equally repeated. Conversely this uniform even distribution is uniform on deleting any one coordinate, so it satisfies all the premises. This proves the theorem.

### Stability, and a limit on what can be inferred [P]

A design exceeding $7/16$ of the optimum must already use five nonzero increments with the $3+2$ split. For relative score at least $1-\epsilon>7/16$, the less common parity has weight at most $\epsilon/2$. The more common parity need not be even if the zero word is rare. Put $a=\sqrt{3/10}$, $b=\sqrt{2/15}$ and $`u_*=(a,a,-b,-b,-b)`$ after aligning signs and permutations. Supporting tangents of $\log\sin(tz)$ give

```math
\log(B/B_*)\le\log|\lambda|-t[\cot(ta)+\cot(tb)](\sqrt{6/5}-s_+).
```

The last difference is $`\|u-u_*\|_2^2/[2(a+b)]`$ because $`u\cdot u_*=(a+b)s_+`$. For the two angles $v=ta,tb$ use $v\cot v\ge\cos v\ge1-v^2/2\ge5/8$. Since $ab=1/5$,

```math
\|u-u_*\|_2^2\le-\frac{16}{25}\log(1-\epsilon).
```

A near maximum allows unequal increments. Exact degeneracy and an exact continuous symmetry cannot be read off from finite precision alone.

## 4. Reading the winning charge list [P for the count, D for the interpretation]

Divide the primitive integer increments $(-2,-2,-2,3,3)$ by six to use the convention $Q_{\rm electric}=T_3+Y$. A common rescaling was free before normalizing the pulse. Let $c,w$ be the occupied counts in the groups of three and two. The even words yield the following weights.

| $c,w$ | Multiplicity | $6Y=-2c+3w$ | Exterior representation | Possible left-handed field |
|---|---:|---:|---|---|
| 0,0 | 1 | 0 | $(1,1)$ | $N^c$ |
| 1,1 | 6 | 1 | $(3,2)$ | $Q_L$ |
| 2,0 | 3 | −4 | $(\bar3,1)$ | $u^c$ |
| 2,2 | 3 | 2 | $(\bar3,1)$ | $d^c$ |
| 3,1 | 2 | −3 | $(1,2)$ | $L_L$ |
| 0,2 | 1 | 6 | $(1,1)$ | $e^c$ |

For one copy the first, second, third and fifth unnormalized traces of $6Y$ are $0,120,0,4320$. Thus the normalized fifth moment squared divided by the fifth power of the normalized second moment is $384/125$, independent of the scale and repetition. The mean-square normalization of a trace differs from taking its unnormalized value.

**What was added to get the last two columns?** Identify the five increments with eigenvalues of a Hermitian generator on a complex five-mode space. Take its special unitary changes of basis and give the words the exterior-power action on $\Lambda^{\rm even}(\mathbb C^3\oplus\mathbb C^2)$. A unitary commuting with the generator preserves both eigenspaces. Its determinant-one stabilizer is $S(U(3)\times U(2))$. Equivalently $(A,B,z)\mapsto(z^{-2}A,z^3B)$ from $SU(3)\times SU(2)\times U(1)$ is onto, since a sixth root of the weak determinant supplies $z$. Its kernel consists of $(z^2I_3,z^{-3}I_2,z)$ with $z^6=1$. The exterior action gives the displayed factors by antisymmetry. This representation and the quotient have classical precedents. See [Baez and Huerta, §§3–4](https://arxiv.org/pdf/0904.1556#page=33).

The bare words allow arbitrary bases inside degenerate word subspaces. They do not force changes of basis to arise from the five modes, unit determinant, the exterior action, local gauge fields, Lorentz chirality, or the identification of a neutral word with a sterile particle. The physical singlet in this interpretation is an extra degree of freedom relative to the minimal Standard Model. It would be circular to use the group classification as evidence for these assumptions. With the given Weyl interpretation, the mixed nonabelian anomaly sums reduce to $2(1)-4+2=0$ and $3(1)-3=0$, the colour cubic count to $2-1-1=0$, and the weak doublet count is even. These elementary checks do not prove a nonperturbative ultraviolet completion.

### One conditional numerical cross-check on the project

For one copy the trace of $Y^2$ is $120/36=10/3$. With fundamental generator normalization $1/2$, each of a colour generator and $T_3$ has squared trace norm $2$ in the displayed representation. The cross trace of $Y$ with $T_3$ vanishes by the doublet pairs. Thus the ratio of squared trace norms for $Q_{\rm electric}$ and a colour generator is $(10/3+2)/2=8/3$. Identifying these norms with inverse squared couplings by one common calibration at a shared scale would give $g_3^2/e^2=8/3$ and the usual trace value $\sin^2\theta_W=3/8$. That identification is an extra dynamical premise, with no matching scale selected by this argument.

The [conditional neutral-pair model in Paper 6, §11](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/library-2026-10-12/papers/paper6.md) gives $(28-3b)/(6+9b)$ for the first ratio, with $b$ the weight of a colour octet sector. Requiring the same coupling ratio from both constructions at the same scale forces $b=4/9$. Under that paper's additional uniform mixing rule $b=4n_8/(10n_1+4n_8)$, it forces edge multiplicities $n_8=2n_1$. The regular colour choice $n_8=8n_1$ gives 2 instead and cannot obey both identifications together. The earlier paper already notes that allowing all electric sectors can give $8/3$. The point is that different ways of selecting which records are accessible need not determine one common kinetic coefficient.

## 5. Does the repetition number follow? A second game [P]

It cannot follow from the normalized return above. Replacing every multiplicity by $g$ times itself leaves that return identical for all pulses and all integer $g>0$. For a different experiment, suppose there are $g$ equivalent copies with a reversible unitary mixing $U$ available on their multiplicity space. Choose distinct rows $i,j$ and columns $a,b$ uniformly in pairs. Score the magnitude of the imaginary part of the rephasing-invariant return

$$
J_{ij;ab}=\mathrm{Im}(U_{ia}\overline{U_{ja}}U_{jb}\overline{U_{ib}}).
$$

Take the mean of $|J_{ij;ab}|$ and optimize over $U$. For $g=1$ define the score as zero. This is a new objective, with a uniform distribution of questions and free choice of mixing.

**The maximum over all $g$ occurs only at $g=3$.** For a fixed pair of rows put $z_a=U_{ia}\overline{U_{ja}}$. Then $\sum z_a=0$ and $\sum|z_a|\le1$. Two columns give opposite $z$ values and zero area. For three columns they form a triangle of perimeter at most one. Every absolute quartet is twice its area. If the semiperimeter is $s$ and the sides $a,b,c$, its square is $4s(s-a)(s-b)(s-c)\le4s^4/27\le1/108$ by Heron's identity and arithmetic-geometric mean. A three-dimensional Fourier matrix has every entry of magnitude $1/\sqrt3$ with successive phases forming equilateral triangles for every row pair. It reaches $1/(6\sqrt3)$ for every quartet. The three-dimensional invariant itself is well known, see [Dunkl and Życzkowski](https://arxiv.org/abs/0909.0116).

For $g\ge4$, the mean over ordered distinct column pairs is bounded by

$$
\frac{(\sum|z_a|)^2-\sum|z_a|^2}{g(g-1)}
\le\frac1{g^2}\le\frac1{16}<\frac1{6\sqrt3}.
$$

The same bound survives averaging over row pairs. This proves the dimension claim. Switching the reward from the **mean** to the **sum** reverses the comparison between Fourier matrices of sizes three and five. The weighting of accessible questions matters.

**[F] Direct saturation by the physical quark mixing matrix fails.** With three copies the quartet magnitudes agree, so maximal score would require $|J|=1/(6\sqrt3)\simeq0.096225$. The [Particle Data Group 2025 CKM review, §12.4](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-ckm-matrix.pdf#page=13) reports the global-fit central value $3.12\times10^{-5}$. The gap exceeds a factor of 3,000. This is a retrospective comparison. Choosing the dimension for its attainable capacity while leaving the realized unitary unconstrained is a weaker hypothesis that requires its own mechanism. The capacity theorem cannot explain the actual mixing angles or the measured phase.

## 6. An independent check using running couplings [P within a second restricted model]

Replace optimal design by an explicitly different set of premises. Assume a full even exterior family on odd $L$ modes, at least three identical left-handed Weyl copies, and a partition of all modes into two or more nonabelian blocks of sizes $k_j\ge2$ with no leftover modes. Require a positive one-loop asymptotic-freedom coefficient for every $SU(k_j)$ in a common regime where all these fields are active. No assumption is made of asymptotic freedom in the abelian direction. The requirements use four-dimensional gauge field theory as additional input.

On a block choose a traceless fundamental generator $T$ with $`\mathrm{tr}\,T^2=1/2`$. Diagonalize it. Uniform even words on $L\ge5$ modes have uncorrelated individual occupations of variance $1/4$. Hence the trace of the squared induced generator is $2^{L-1}(1/4)(1/2)=2^{L-4}$. With $g$ copies and a nonnegative scalar contribution, the one-loop formula in [Luo, Wang and Xiao, equation 30](https://arxiv.org/pdf/hep-ph/0211440#page=3) requires $`11 k_j>2g\,2^{L-4}`$. Summing over at least two blocks gives $11L>12\cdot2^{L-4}$. At $L=7$ this reads $77>96$, already false. The right side doubles at each next integer while the left increases by 11. Thus $L=5$ and $3+2$ is the only partition. The smaller block gives $4g<22$, leaving $g=3,4,5$ before scalar constraints. Two copies instead allow $L=7$ with blocks $3+4$ and no scalars. At $L=5$, assuming a nonzero common block charge, a neutral empty state and zero total charge again fixes the ratio $-2:3$.

[Shrock's analysis, equations 13–15](https://arxiv.org/pdf/0704.3464#page=3), is an important antecedent using even exterior sets, three generations and colour running in distinct supersymmetric models. Here the count uses ordinary Weyl fields and imposes the one-loop sign on every nonabelian block. The universal forces, the running formula and the spectrum are not supplied by finite records. A sign at one loop gives no proof of the full ultraviolet behaviour.

## 7. Breaking the selection rule

The following calculated alternatives distinguish the premises. The examples can all be checked in [matter.py](../../collection/Matter/matter.py). At $t=1$ the restricted optimum has contrast $0.01234737$.

* **Allow a phase on the empty word.** Take five increments with equal sign, $Q=\sum\sigma_j/\sqrt5$ on uniform even words. The first and third moments vanish and the variance is one. The contrast $\sin^5(1/\sqrt5)=0.01512529$ is larger. The neutral reference has disappeared. A phase on an invariant ray matters in the controlled experiment.
* **Allow pair correlations.** Mix the optimal distribution half and half with equal weight on the all-zero and all-one labels. Both carry zero charge. Reversal after any deletion remains invisible. Restore unit variance by multiplying all increments by $\sqrt2$. Contrast becomes $`B_*(\sqrt2)/2=0.02944282`$.
* **Allow a direction to survive deletion.** The same improved contrast is possible while preserving decorrelation. Take the 16 optimal integer charges and add 16 zeroes. Index this list by five-bit words with zero charge assigned to the zero word. Expand the charge function in the 31 nonconstant sign characters of the five-bit cube. Their means and pair correlations vanish by orthogonality. Since the value at the origin is zero, the expansion becomes an additive function of the 31 binary character labels with no intercept. Its normalized variance and directional contrast are those of the preceding diluted example. The script checks the failed deletion condition explicitly.
* **Allow longer pulses.** At $t=\pi/\sqrt{3/10}$ one factor of the five-mode answer vanishes while the balanced seven-mode example has nonzero contrast. The pulse range matters.
* **Allow arbitrary repetitions.** Every positive integer copy count gives exactly the same normalized trip trace in §3. The second comparison supplies genuinely new access.

## 8. A test that would matter

**[H]** A physical application needs independent evidence of the available binary labels, a neutral reference, the deletion symmetry and the restricted comparison. If these can be established without fitting the charge list, first predict the normalized imaginary return for several small pulses from §3. A measured normalized fifth moment inconsistent with the predicted value at the claimed precision, or a detectable reversed direction after a single deletion, would reject the exact application. If the first four assumptions fail, the extremal theorem does not choose the particle list in that system. If they hold and the carrier scores well below the maximum, the selection hypothesis loses. No feasible controlled traversal of every elementary particle sector has been demonstrated here.

The familiar charge list was known before these games were formulated. Reproducing it algebraically is a constraint on candidate explanations and gives no independent evidence of cosmic optimization. Masses, gauge coupling strengths, the Higgs sector, the specific dynamics of generations, gravity and the observer's experience all remain outside this calculation.

**Verification.** [Matter.lean](../../collection/Matter/Matter.lean) contains 24 checked declarations, including the deletion alternation, numerical gaps, the fifth-moment identity, triangle arithmetic and the higher-copy comparison. Jensen's inequality as applied here, the pulse analysis, the interpretation of the representations and the field-theory inputs are written arguments. [matter.py](../../collection/Matter/matter.py) checks the charge list with exact rational arithmetic, interference samples, countermodels, Fourier examples and the finite portion of the running-coupling comparison. It uses only the Python standard library.
