# What can a pure device hide from a compulsory reader?

Daniel John Murray · Bounded Observer · R293 · 27 December 2026 UTC

[Guide](README.md) · [Mixed preparations](Rank.md) · [Finite samples](Rate.md)

Two devices give the same records for every allowed question. Could one lamp be certain to light and the other certain to stay dark if we left the signals alone?

**One unused level at every contact rules this out.** With exact probabilities we can then recover the untouched lamp probability even when a device remembers and changes everything between contacts. Once every level of a signal is populated, its spectrum matters. For a single contact we can give the entire region of possible pairs of answers. With two independent four-level pairs we can hide opposite certain answers even though neither pair alone could do so.

[Pair calculations](multi.py) · [Pair results](multi.txt) · [Rank witnesses](witness.py) · [Witness results](witness.txt)

## 1. The experiment and the rank being counted

At contact $i$ the signal has even dimension $m_i$. The reader privately chooses any complex orthogonal projector $P$ of rank $m_i/2$ and records $+$ for $P$ or $-$ for $I-P$. The unnormalized joint state returned on the positive branch is $PXP$, with identity on the private memory understood. The other branch uses $I-P$. A finer measurement that erases additional coherences would change the experiment.

The device starts pure with all purifying registers counted. Between contacts it can use fixed isometries and finite private memory, including clean ancillas. It receives only the returned signal. The setting and recorded sign have no separate path back. The reader has private coins and classical feedback. Compare the full laws of all signs and the final lamp under **every** compulsory policy. The target $p$ replaces every reading by the identity, leaving the preparation, intervening dynamics and lamp unchanged.

Let $\rho_i$ be the signal marginal just before contact $i$ on this untouched route. The rank of $\rho_i$ equals the Schmidt rank of the pure state across the signal and everything else. This is a different restriction from a bound on the Schmidt number of a mixed preparation. For example, a uniform mixture of the product vectors $|j\rangle|j\rangle$ has Schmidt number one. Retaining its coherent purification $\sum_j |j\rangle|j\rangle|j\rangle/\sqrt m$ gives Schmidt rank $m$ across the first register and the rest. The fractional weights in a classical ensemble cannot be treated as separate rank promises on the whole pure device.

## 2. Recovering a route with memory

Suppose every untouched marginal has rank $`k_i<m_i`$. We need no prior list of its supports for the following **exact probability** argument.

First, the probabilities $\mathrm{Tr}(P\rho)$ for all balanced $P$ determine the marginal. In an eigenbasis of the difference of two candidate matrices, every sum of $m/2$ eigenvalues is zero. Exchanging one index at a time makes all eigenvalues equal, hence zero. A finite spanning list suffices by finite dimensionality.

At a contact with known support $S$ of dimension $`k<m`$, put $b=m/2$. When $k\le b$ choose a projector containing $S$. When $k>b$ fix a basis of $S$ and choose a cyclic window of $b$ coordinates uniformly. Every coordinate then occurs with probability $b/k$. In either case $A=\mathbb E(2P-I)$ acts on $S$ as the scalar

```math
 \nu=\min\{1,(m-k)/k\}>0 .
```

For any joint input $X$ supported on $S$ tensored with the memory, the mean signed instrument is

$$
 \mathbb E\big[PXP-(I-P)X(I-P)\big]
 =\tfrac12(AX+XA)=\nu X .
$$

A positive joint state whose marginal is supported on $S$ has the required joint support. Indeed, if $Q$ projects onto the complementary signal subspace then $`\|\sqrt X Q\|_{\rm HS}^2=\mathrm{Tr}(QX)=0`$.

Now determine $\rho_1$ from first answers. With the orientation rule just found, weight each first answer by its sign divided by $\nu_1$. For any fixed later settings and any later event, the weighted **joint** probabilities equal the probabilities with the first contact omitted. This follows by applying the linear map for the later event to the signed identity. Keep those later settings independent of the removed answer. Such policies are available even when feedback is allowed.

The recovered marginal probabilities at contact two determine $\rho_2$ on the untouched prefix. Repeat the argument. At each induction step the support condition applies after taking the signed sum over the earlier contacts. No support bound is needed along any individual measured history. Once the settings are determined, fresh independent choices at each contact give

```math
 p=\frac{\mathbb E\big[\mathbf{1}_{\text{lamp on}}\prod_i \sigma_i\big]}
          {\prod_i\nu_i},\qquad \sigma_i\in\{-1,1\}.
```

If one of two indistinguishable devices has these singular marginals, the induction determines the same marginals and the same $p$ for the other. At dimension four and rank three, $\nu=1/3$. Two such contacts have a factor of nine in reconstruction, yet zero exact ambiguity.

The argument uses the marginal supports directly. Purity is needed to interpret them as Schmidt ranks. An estimated support from finitely many samples cannot silently replace an exact support. The reciprocal weights also expose a statistical cost. See [Finite samples](Rate.md).

## 3. One contact gives an exact region

For a fixed marginal $\rho$ define

$$
 c=\frac{m}{\sqrt{\mathrm{Tr}(\rho^{-1})}}
 \quad\text{for full rank},\qquad
 c=0\quad\text{otherwise},\qquad
 \theta(p)=\arcsin\sqrt p .
$$

For two devices with this input marginal, **some** common compulsory data law can conceal the pair $p_A,p_B$ exactly when

$$
 |\theta(p_B)-\theta(p_A)|\le \arcsin c .
$$

This is a worst case over common laws. A particular measured law may exclude some of these pairs. In particular the greatest absolute probability difference is $c$. If $p_A=0$ the largest possible $p_B$ is $c^2$. The harmonic mean of the eigenvalues, divided by their arithmetic mean, is exactly $c^2$ at full rank. Only the uniform spectrum gives $c=1$.

### Upper bound

The singular case follows from section 2. For full rank, first answers determine $\rho$. In its eigenbasis identify the private Schmidt vectors of both devices isometrically with one common basis. Unused registers enter only through the pullback of the final effects $E_A,E_B$ to this signal and purifier space. Write

$$
 \psi=\sum_j\sqrt{\lambda_j}|jj\rangle,\quad
 t=\sum_j\lambda_j^{-1},\quad
 \eta=\frac1{\sqrt t}\sum_j\lambda_j^{-1/2}|jj\rangle .
$$

These are unit vectors with $\langle\psi,\eta\rangle=c$. Put $H=E_B-E_A$. For every balanced $P$ the equality of joint branch and lamp probabilities gives $\langle P\psi,H P\psi\rangle=0$. Subtracting the complementary equation yields

```math
 \mathrm{Re}\,\langle\psi,H(2P-I)\psi\rangle=0 .
```

The signed projectors span all traceless Hermitian matrices over the reals. Swapping one coordinate in a balanced subset gives diagonal differences, and we may choose any eigenbasis. Use the traceless matrix $I-m\rho^{-1}/t$ in this equation. Since $(m\rho^{-1}/t)\psi=c\eta$, we have

```math
 p_B-p_A=c\,\mathrm{Re}\,\langle\psi,H\eta\rangle .
```

The contraction property $-I\le H\le I$ already bounds the absolute gap by $c$. To retain the endpoint information, order $p_A\le p_B$, take $c<1$ and write $\eta=c\psi+s\xi$ with $s=\sqrt{1-c^2}$ and $\xi$ a unit vector orthogonal to $\psi$. For any effect $E$ with mean $p$ on $\psi$,

```math
 |\langle\psi,E\xi\rangle|
 \le \|(E-pI)\psi\|\le\sqrt{p(1-p)}
```

by $E^2\le E$. Substitution and division by $s$ give

$$
 s(p_B-p_A)\le c\big(\sqrt{p_A(1-p_A)}+\sqrt{p_B(1-p_B)}\big).
$$

For $\alpha=\theta(p_A)$ and $\beta=\theta(p_B)$, the two sides contain the common factor $\sin(\alpha+\beta)$. When it vanishes the answers already coincide. Otherwise cancellation gives $s\sin(\beta-\alpha)\le c\cos(\beta-\alpha)$, which proves the claim. At $c=1$ the angular bound is automatic.

### Attainment

Consider the Hermitian contraction

$$
 D=|\psi\rangle\langle\eta|+|\eta\rangle\langle\psi|-cI .
$$

It swaps $\psi,\eta$ and acts as $-cI$ on their orthogonal complement. For every balanced $P$,

```math
 \langle\eta,P\psi\rangle=c/2,\qquad
 \langle\psi,P\psi\rangle=\|P\psi\|^2,\qquad
 \langle P\psi,D P\psi\rangle=0 .
```

Thus any difference of effects proportional to $D$ leaves the records identical. The opposite effects $(I\pm D)/2$ give a fair lamp on each observed branch of positive probability and the maximum untouched difference $c$. For $c=1$ these give the extreme pair zero and one.

For $`0<c<1`$ choose coordinates on the two-dimensional span in which

$$
 \psi=(\cos\gamma,\sin\gamma),\qquad
 \eta=(\sin\gamma,\cos\gamma),\qquad 2\gamma=\arcsin c .
$$

Their Gram matrix gives this identification and $D$ acts as the coordinate swap. For any boundary pair $\beta-\alpha=2\gamma$, take $u=(\alpha+\beta)/2$. On the span choose the projections onto $(\sin u,-\cos u)$ in A and $(\sin u,\cos u)$ in B. Their probabilities are $\sin^2(u-\gamma)$ and $\sin^2(u+\gamma)$. On the orthogonal complement use $I$ in A and $(1-c\sin(2u))I$ in B. The difference on the entire space is $\sin(2u)D$.

For completeness, if $\alpha+2\gamma>\pi/2$, the upper endpoint at fixed $\alpha$ is one. Interpolate the boundary pair $(1-c^2,1)$ with $(1,1)$ to reach $(p_A,1)$. For smaller $\alpha$ the boundary construction gives the upper endpoint directly. Interpolate that endpoint pair with $(p_A,p_A)$ for the interior, and exchange device names if needed. These are convex combinations of effects, implementable with a pure ancilla. The same interpolation works at $c=1$ starting from $(0,1)$. At $c=0$ identical effects suffice.

## 4. Several independent pairs and a joint decision

Here the input is a tensor product of pure signal and purifier pairs. Each signal is offered once. There is no processing that changes future pairs in response to earlier returns. Keep the returned registers for a joint terminal effect. This restriction matters for the upper bound. The examples themselves are also allowed in the larger class of devices with memory.

Use the single-contact values $c_i$ and define

```math
 \ell_i=\frac{1+\sqrt{1-c_i^2}}2,\qquad
 s_i=\begin{cases}
 \text{sum of the largest }m_i/2\text{ eigenvalues of }\rho_i & \rho_i\text{ full rank},\\
 1 & \rho_i\text{ singular},
 \end{cases}
 \qquad L=\prod_i\ell_i,\qquad S=\prod_i s_i .
```

Define $`\Delta(x)=\min\{\pi/2,2\arccos\sqrt x\}`$ and $G(x)=\sin\Delta(x)$. Thus $G(x)=1$ for $x\le1/2$ and $G(x)=2\sqrt{x(1-x)}$ otherwise. Every pair with angular difference at most $\Delta(L)$ can be concealed. Every concealed pair has angular difference at most $\Delta(S)$. The largest probability difference $g$ therefore satisfies

$$
 G(L)\le g\le G(S).
$$

Indeed $\sin^2\beta-\sin^2\alpha=\sin(\alpha+\beta)\sin(\beta-\alpha)$, and we can center the two angles around $\pi/4$.

For a full-rank pair, Cauchy–Schwarz on each half gives $t_i\ge(m_i/2)^2(1/s_i+1/(1-s_i))$. Hence $c_i^2\le4s_i(1-s_i)$ and $\ell_i\ge s_i$. Equality holds when the eigenvalues are constant separately within each half. This includes every full-rank qubit. The bounds also coincide whenever $L\le1/2$. If at most one full-rank pair remains, section 3 gives the exact answer. For other unequal spectra the bounds can differ.

### The branch that most resembles omission

Remove singular slots by the signed identity of section 2 with the other settings and branches fixed. It applies separately to each pair, regardless of its location in the list. The equality of the remaining records follows by linearity. Conversely the terminal device can ignore such pairs.

First-answer marginals on each remaining pair determine the individual input matrices. Identify purifications as in section 3. Write $\Psi$ for the product vector. Choose the upper half of each spectrum and obtain every positive answer. The branch probability is $S$ and its normalized vector $v$ obeys $|\langle v,\Psi\rangle|=\sqrt S$. The two terminal effects must have the same mean $r$ on $v$. For either effect $E$ with mean $p$ on $\Psi$, split the inner product using $E$ and $I-E$ and apply Cauchy–Schwarz to each part. Then

$$
 \sqrt S\le\sqrt{pr}+\sqrt{(1-p)(1-r)}
 =\cos\big(\theta(p)-\theta(r)\big).
$$

Each of the two angles is within $\arccos\sqrt S$ of $\theta(r)$. This proves the upper bound.

### A local decoding that hides phase

For each pair we will obtain a qubit diagonal on every measured branch. Without a reading that qubit is pure with amplitudes $(\sqrt{\ell_i},\sqrt{1-\ell_i})$.

Drop the index. For $`0<c<1`$ send the two coordinates of section 3 to the qubit with one common private flag. Send each remaining orthonormal basis vector $j$ to

```math
 \sqrt{(1-c)/2}\,|+\rangle|j,+\rangle+
 \sqrt{(1+c)/2}\,|-\rangle|j,-\rangle ,
```

where $|\pm\rangle$ are Pauli $X$ eigenvectors and the displayed private flags are all mutually orthogonal and orthogonal to the common flag. The pullback of $X$ is $D$. Its expectation on any measured branch vanishes. The expectation of Pauli $Y$ vanishes as well. In the common flag the two coordinates are real because the overlaps with $\psi,\eta$ are both real and their coordinate matrix is real and invertible. The other flags give mixtures of real $X$ eigenstates. These two zero expectations make the qubit diagonal.

At $c=1$ send $\psi$ to $|+\rangle$ and every complementary basis vector to $|-\rangle$ with distinct orthogonal flags. At $c=0$ always output $|0\rangle$, retaining the input in the flags. All these maps are isometries.

Conditioned on any fixed sequence of settings and answers, the returned pairs have product form even for adaptive policies. Consequently the measured qubits are jointly diagonal. With all readings omitted the output is the pure vector $z$ whose entries are the nonnegative square roots of the product weights $w_x$. The largest weight is $L$.

### A common terminal test

For $`1/2<L<1`$ use the largest coordinate basis vector and the normalized remainder of $z$ as two orthogonal axes. The untouched coordinates are $(\cos\gamma,\sin\gamma)$ with $\gamma=\arccos\sqrt L$. Use the two projections from section 3 on these axes, now taking identical effects on the complement. Their difference couples disjoint coordinate supports, so it has zero diagonal and all measured data agree. The same interpolation proves attainment up to $\Delta(L)$. To attain just the greatest gap, the swap $F$ of the two axes, zero elsewhere, gives effects $(I\pm F)/2$. At $L=1$ use $F=0$.

For $L\le1/2$, partition a circle of circumference one into consecutive arcs of lengths $w_x$. Let $h_{xy}$ be the length of intersection of arc $x$ with arc $y$ rotated by half a turn. This array is symmetric, has zero diagonal and has row sums $w_x$. On positive weights set

$$
 F_{xy}=\frac{h_{xy}}{\sqrt{w_xw_y}},
$$

with zero elsewhere. Then $Fz=z$. On its support $F$ is similar to the row-stochastic matrix with entries $h_{xy}/w_x$. Its eigenvalues have magnitude at most one by taking the largest coordinate of an eigenvector. Symmetry makes $F$ a Hermitian contraction. The opposite effects give identical fair measured lamps and untouched probabilities zero and one. Interpolation gives the entire square of probabilities.

### Size and example

A space of dimension $4m_i^2$ per pair suffices, counting the signal, its purifier and two clean qubits. One output qubit leaves $2m_i^2$ private flag levels, enough for the specified isometry on the blank input sector. Complete orthonormal bases to extend it to a unitary. A further lamp qubit realizes any effect $E$ by the isometry

```math
 x\longmapsto |1\rangle\sqrt E\,x+|0\rangle\sqrt{I-E}\,x .
```

The resulting dimension bound $2\prod_i(4m_i^2)$ excludes the reader. No claim of minimal size is needed.

Two four-level pairs with spectra $(1/3,1/3,1/6,1/6)$ give $c_i=2\sqrt2/3$ and $L=S=4/9$. Each pair alone has a gap strictly below one. Together they give opposite certain answers with total device dimension at most $8192$. Compare the exact recovery at two rank-three contacts in section 2.

## 5. A witness from compulsory data alone

Can the reader rule out a low untouched rank without an omission experiment? Fix the settings of $d$ earlier contacts in advance. Designate one reference string of their answers. Let $`P_*`$ be its probability and $\sigma$ the signal marginal at the target contact averaged over **all** measured prefixes. The terminal lamp is unnecessary.

If the untouched target has rank at most $k$, the sum of the largest $k$ eigenvalues of $\sigma$ is at least

```math
 f_d(P_*)=
 \begin{cases}
 1 & d=0,\\
 P_*^2+(1-P_*)^2 & d=1,\\
 P_*\max\{0,1-d(1-P_*)/(2P_*)\}^2 & d>1 .
 \end{cases}
```

Use zero in the last line if $`P_*=0`$. No earlier rank bound enters.

To prove it, project the measured target onto the support of the untouched target, tensored with all private memory. The weight there cannot exceed the sum of the largest $k$ eigenvalues of $\sigma$, since the diagonal weights of a rank-$`k`$ projection lie in $[0,1]$ and sum to $k$. For one earlier contact the two unnormalized branch vectors have overlaps $`P_*`$ and $`1-P_*`$ with the untouched vector. Subsequent common isometries preserve these overlaps. The two squared overlaps give the claimed lower bound on the support weight.

For more contacts keep just the reference path in the proof. Its conditional probabilities $p_i$ multiply to $`P_*`$. The normalized projection at step $i$ turns the vector through the angle $a_i=\arccos\sqrt{p_i}$, using the real part of the inner product. The angle to the untouched path grows by at most $a_i$ because common isometries preserve angles. The triangle bound follows by decomposing both unit vectors along the intermediate unit vector and bounding the remaining inner product by the product of the two perpendicular lengths. Since $-2\log\cos a\ge a^2$ by differentiation,

```math
 \sum_i a_i\le\sqrt{-d\log P_*}\le\sqrt{d(1-P_*)/P_*}.
```

When the positive part in $f_d$ is nonzero this bound is below $\pi/2$. Apply $\cos x\ge1-x^2/2$, square the resulting overlap and multiply by $`P_*`$. The proof used one path for a lower bound. The measured marginal still uses every run.

### Four finite qubit designs

For a target qubit with Bloch vector $r$, untouched rank one implies $`\|r\|\ge 2f_d(P_*)-1`$. In independent repetitions of a fixed process, predeclare one row of the table and the reference string. Give each Pauli axis $n$ runs in privately shuffled order, with identical earlier settings. Estimate the three components by their mean signs. Challenge rank one only when at most three prefixes differ from the reference and $`\|\widehat r\|\le t`$. With no prefix the first condition is automatic.

| Earlier contacts $d$ | Runs per axis $n$ | Total | Analysis cutoff $p_0$ | $t$ | Power for deterministic prefix and uniform target |
| --- | --- | --- | --- | --- | --- |
| 0 | 45 | 135 | 1 | 0.43 | 0.96249 |
| 1 | 75 | 225 | 0.943 | 0.34 | 0.96528 |
| 2 | 90 | 270 | 0.952 | 0.31 | 0.96615 |
| 4 | 120 | 360 | 0.960 | 0.26 | 0.95661 |

Each design has false challenge probability below $0.001$ under the stated null. If $`P_*<p_0`$, bound the probability of at most three misses by the corresponding binomial tail at $p_0$. Otherwise $R=2f_d(p_0)-1>t$ bounds the true length from below by monotonicity on this interval. Project the estimate along $`r/\|r\|`$. The independent contributions have sum of squared ranges $4/n$. The chance of a downward deviation of at least $R-t$ is at most $\exp(-n(R-t)^2/2)$.

For the last inequality, the log moment generating function of a centered bounded variable has second derivative equal to its variance under exponential reweighting. This variance is at most the squared range divided by four, by measuring deviations from the midpoint. Integrating twice, adding over independent terms and minimizing the exponential tail bound gives the displayed exponent. Independence of the prefix and length tests is unnecessary. In each parameter regime just one bound controls the conjunction. [The calculation](witness.py) checks both margins with rational arithmetic and sums three independent fair binomials for the stated power. Selecting the design or prefix on fresh pilot data requires excluding that pilot from the test.

### A binary test in any even dimension

When $`f=f_d(P_*)>k/m`$, the same rank hypothesis forces

```math
 \mathrm{Tr}(\sigma^2)\ge \frac{f^2}{k}+\frac{(1-f)^2}{m-k}
 \qquad (1\le k<m).
```

Split the spectrum at $k$ and apply Cauchy–Schwarz to each part. The right side increases with the weight in the first part above $k/m$.

On two independent runs choose the same fresh balanced observable $O$ at the target. With probability $1/(m+1)$ draw a uniform balanced diagonal sign pattern. Otherwise draw a uniform perfect matching of the levels and choose independently on every matched pair one of $X,-X,Y,-Y$ with equal probability. Implement the single binary Lüders reading of $O$. Then

$$
 \Pr(\text{signs agree})
 =\tfrac12\left(1+\frac{m\mathrm{Tr}(\sigma^2)-1}{m^2-1}\right).
$$

Indeed the conditional correlation is $\mathrm{Tr}(O\sigma)^2$. For diagonal signs the correlation between different entries of the pattern is $-1/(m-1)$. In the matching menu each pair occurs with probability $1/(m-1)$ and contributes mean square $2|\sigma_{ij}|^2$ when present. Independent signs kill cross terms. Weighting the two menus gives the formula. Independent pairs permit a lower-tail binomial test with a predeclared lower bound on $f$. Any uncertainty in that bound must also be covered.

With known earlier singular supports, independently multiply each run's target sign by all its earlier signs using section 2. The resulting correlation is $(\prod_i\nu_i)^2$ times the fraction inside the parentheses, with the untouched marginal in place of $\sigma$. The factor can be small.

## 6. A full-rank contact can conceal a later rank

Suppose the first signal has any fixed full-rank spectrum and the second untouched signal in device A lies in a given one-dimensional subspace. Let leakage mean probability outside this subspace. If all compulsory records match, the greatest possible untouched leakage in B is exactly $c^2$.

To see why the one-contact theorem applies, fix a first branch and sum over later outcomes. All second balanced settings determine the unnormalized second marginal on that branch, including its leakage. Pull back leakage through each device's isometry from the first returned pair. The resulting effects obey the branch equalities of section 3 with $p_A=0$. This proves the upper bound even when the second signal has more than two levels.

For equality take

$$
 E_A=I-|\psi\rangle\langle\psi|,\qquad E_B=E_A+cD .
$$

On the span of $\psi,\eta$, the second effect equals $|\eta\rangle\langle\eta|$, as one sees by applying it to both vectors. Off the span it is $(1-c^2)I$. This remains valid when the span is one-dimensional. Every measured first branch has equal leakage in both models. The untouched values are zero and $c^2$.

To implement the full second marginal, choose any $2\le r\le m_2$. For each device send the incoming vector $x$ to

```math
 |0\rangle|f_0\rangle\sqrt{I-E}\,x+
 \sum_{j=1}^{r-1}|j\rangle|f_j\rangle
 \frac{\sqrt E\,x}{\sqrt{r-1}}
```

with orthonormal private flags. The map is an isometry. On normalized input the visible diagonal is $1-e,e/(r-1),\ldots,e/(r-1)$ with $e=\langle x,E x\rangle$, followed by unused levels. Thus all measured first branches give identical second signals. Ignore subsequent returns, present fresh fixed signals if needed and hold the lamp fixed. This gives equality of every adaptive record law. To hide ranks one and $r$, choose any $`0<e<1`$ at or below $c^2$ on the untouched B input by interpolating $E_B$ towards $E_A$. At $c=1$ interpolation is essential if the first diagonal entry must remain positive.

For qubit eigenvalues $p,1-p$ this gives leakage $4p(1-p)$. A uniform second qubit can be hidden against a pure specified one exactly when $4p(1-p)\ge1/2$. The [witness checks](witness.py) include complex balanced branches. The sharp statement follows from the operator argument for all orientations.

These tests concern marginal rank under the specified interface. Inferring entanglement requires the additional purity assumption. No recorded statistic here verifies the global preparation, names a hidden partner, or supplies a physical realization of the controls. The calculations are finite checks of paper proofs.
