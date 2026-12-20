# Which question comes later?

[Illustrated result](Which-Question-Comes-Later.pdf) · [Exact checks](Question.py) · [Output](Question.txt) · [Selected Lean proofs](Question.lean) · [Project map](../../docs/reading-order.md) · [Assumptions](../../docs/assumptions.md)

**21 December 2026.** An observer must decide what to keep before knowing which comparison someone else will make. If a different measuring device is designed for each answer, the designer can quietly supply part of the answer. Here we make one device serve every question in a declared family. We also let its scales change and calculate which distinctions survive.

**Main finding.** On the existing 26-site path a single continuously varying score suffices through tick two for all three region probabilities. At tick three there is a sharp worst-case error of $3/(16\sqrt{689})$, about 0.714 percentage points. A single bit, obtained by a phase-sensitive measurement on one copy, attains the same error in output probabilities. A single bit obtained from the region label alone must miss by more than 1.009 percentage points. The order of measuring and discarding has a price even at exactly the same final storage size. This is an exact model comparison. The test assumes coherent access and quantum probabilities.

## 1. The common mistake

Let $h$ range over possible preparations. Fix the questions $q$ allowed after the record is made and their answers $A_q(h)$. A noise-free record $r(h)$ works exactly when every pair with the same record agrees on all those answers. This is the [earlier criterion](../../docs/assumptions.md). Its sufficiency is mathematical. A physical implementation still needs a way to acquire, keep and use the record.

Four different tasks arise from changing the order of the words “for each” and “there exists”.

1. For each pair, can *some* experiment distinguish it?
2. For each question, can *some* record give its answer?
3. Can a *single* record, made before the question, serve every question?
4. Can the system realize that record with its actual clock, inputs, noise, calibration and resources?

The first two do not imply the third. Pick any three distinct numbers and ask only whether the number equals a specified one. Every pair can be separated and each question can be answered with one bit. A single deterministic bit cannot answer all three later questions exactly. Two numbers must share it. The fourth task imposes a further constraint on the third. Sections 3–5 put actual numbers on this distinction.

Several branches of the project already exhibit this pattern.

| What seemed sufficient | What broke the inference | What an observer can try |
| --- | --- | --- |
| A population or energy table | [Opposite phases](BALANCE.md) can have identical energy histories. The [area correction](../inside-2026-12-20/CORRECTION.md) requires phase information. | Keep a phase-sensitive comparison before the phase is lost. |
| Total energy and momentum | [Energy transport](EnergyTransport.md) can differ at the same totals. | Compare how the centre moves under balanced, independently specified exchanges. |
| One expansion history | [Two skies](SkyWaves.md) fit it in a restricted model. A common calibration can remain free. | Ask about propagation on the same geometry. Check whether the [actual instrument uncertainty](SirenData.md) is small enough. |
| A field value and its first four orders of change | [Material readings](MaterialRead.md) can miss a change in the curvature gradient. | A fifth order works under specified wave laws. [Keeping one sign](OneSign.md) also requires a calibrated reference. |
| The reward on a trial | At equal zero payoff, [31 of 40 eligible participants](../inside-2026-12-20/02-emotion/README.md) rated the two contexts differently in the stated direction on average. | Record the alternative the person faced. This association does not explain subjective experience. |
| A trace correlated with persistence | [A stored trace](../inside-2026-12-20/05-reader/README.md) may be incidental. | Compare erasure and restoration at matched cost before a deadline. The emergence of the reader remains open. |

These are examples of a question to ask in several disciplines. They are not independent confirmations of a universal physical law. The [claims ledger](../../docs/claims.md) includes failed extensions, and the [tide](../inside-2026-12-20/03-tide/README.md) and [matter](../inside-2026-12-20/04-matter/README.md) studies retain unsuccessful predictions. A rule protected by changing the question after every miss would never be at risk.

## 2. A shortcut for testing a proposed state

**[P] Exact cost of dropping one continuous coordinate from a mixture.** Suppose a laboratory can mix $d+1$ preparations, $d\ge1$, hiding the selector. Their answer lists are the columns of $A$. On a probability vector $p$ of mixture weights the answers are $Ap$. This linearity applies to probabilities of a fixed set of subsequent tests. It need not hold for an entropy, a ratio with a selection-dependent denominator, or a laboratory which changes the preparations when mixing.

Use any declared norm on differences of answers. Its units and weighting are part of the question. No spatial distance is assumed. Allow any continuous record of the weights in $d-1$ real numbers with an arbitrary decoded answer list. The optimal uniform error is

```math
 E_*=\frac12 \min_{u,v\ \mathrm{probabilities},\ u_i v_i=0\ \forall i}\|A(u-v)\|.
```

Here the encoder may know the mixture weights. The lower bound therefore applies also to weaker continuous records available from the answers. The upper bound concerns an information budget, with no automatic physical access to the encoder.

**Lower bound.** The [topological Radon theorem, Proposition 2 of Bárány, Shlosman and Szűcs](https://www.renyi.hu/~barany/cikkek/5.pdf#page=1) ensures that the images of two disjoint faces intersect under any such continuous record. For $d=1$ this just says both endpoints have the same empty code. In the case of three preparations this is just the intermediate value theorem. Order the three scalar codes at the vertices. The middle value is reached along the segment joining the other two. The same decoder output at those two mixtures must be wrong by at least half their answer separation on one of them.

**Upper bound.** Choose a minimizing pair on the compact set of disjoint supports. Put $w=u-v$ and let $s_i$ be the sign of $w_i$, using zero at zero. Then $s\cdot w=2$. Store coordinates of

$$
 p'=p-\tfrac12(s\cdot p)w .
$$

The sum is one and $s\cdot p'=0$, leaving $d-1$ free coordinates. Output $Ap'$. Its error is at most $`\|Aw\|/2`$ because $|s\cdot p|\le1$. These reconstructed coordinates may be signed. For a guarantee that the answer is itself attainable, project the simplex parallel to $w$ and use the midpoint of each resulting segment in the simplex. Its length in parameter units of $w$ is at most one, since the total variation of $w$ is one. No two points on it can differ by more than $`\|Aw\|`$ in the answers. This also covers a zero minimum. The coordinate hyperplane used above provides that projection.

This argument builds on a classical topological result. The practical shortcut is to find **two disjoint mixtures** instead of searching over every nonlinear encoder. The chosen norm may be the largest probability difference over allowed yes-or-no tests. If all tests are too coarse the minimum can vanish. A positive minimum identifies a missing distinction without naming an unseen particle or spatial dimension.

**An example using just the three already tabulated phases.** Use [the tick-three rows](BALANCE.md) and divide by 2080. As a question allow any union of left, gap and right. For distributions on three outcomes, the maximum difference over those questions is the largest absolute coordinate difference. With the reference as one vertex the nearest opposite mixture puts $57/80$ on the negative sine and $23/80$ on the positive sine. Its gap probability matches the reference exactly. The left and right differences have magnitude $39/(5\cdot2080)$. The other two opposite distances are $46/2080$ and $114/2080$. Thus even these three settings, when mixtures are included, have a one-score floor of $3/1600$. The [exact calculation](Question.py) searches endpoints and intersections of the six affine error lines on each segment. A lookup table of three unmixed settings would miss the obstruction.

## 3. When does a second coordinate become necessary?

Use [the same tick and uniform initial state](BALANCE.md) and allow *any* single-site phase $z=x+iy$ at site 17, $|z|=1$. The observer must be ready for any later question about a region or union of regions at the selected final tick. Require a consistent probability distribution on the three regions. Compare probabilities over repetitions. A bit stored in one trial is not a real number measured to arbitrary precision.

Linearity of the propagation makes each amplitude affine in $z$. The squared magnitude on the unit circle therefore contains only a constant, $x$ and $y$. Random phases fill the disk of mean pairs $(x,y)$ by ordinary mixing. In units of $1/4160$ the answers are $c_i+r_i\cdot (x,y)$.

| Tick | Constants for left, gap, right | Left row | Gap row | Right row |
| ---: | --- | --- | --- | --- |
| 0 and 1 | 1920, 320, 1920 | (0,0) | (0,0) | (0,0) |
| 2 | 1920, 420, 1820 | (0,0) | (−100,0) | (100,0) |
| 3 | 1925, 490, 1745 | (−5,−40) | (−170,200) | (175,−160) |

The [script](Question.py) runs the path at four quadrature phases and checks 25 further rational circle settings at each tick. Through tick one the answers are fixed. At tick two one coordinate determines everything. At tick three the determinant of the first two rows has magnitude 7800. The question is no longer just whether a particular choice of energy loses information.

**[P] Lower bound for every continuous scalar.** On a semicircle compare the score at $v$ and $-v$. Their difference changes sign between the endpoints, so for some unit pair $v=(x,y)$ they coincide. This holds even if the score is supplied by an observer who knows the phase. Let $l,g,r$ be the three row products with $v$. The same answer for that pair has worst-case error at least $\max(|l|,|g|,|r|)/4160$. The identity

$$
 61750l^2-5525g^2+7150r^2=7800^2(x^2+y^2)
$$

shows that even the maximum of $|l|$ and $|r|$ is at least $7800/\sqrt{68900}$. The proof of the collision and this inequality are in [Question.lean](Question.lean). The phase circle comes from the assumed complex phase of the experiment. It is not an assumed Euclidean geometry of physical space.

**Upper bound.** Write $n=(-170,200)/\sqrt{68900}$, the unit gap direction. Keep $n\cdot v$ and use the distribution at $n(n\cdot v)$. That point belongs to the disk, so the distribution is valid. The gap error is zero. The other two errors have magnitude at most $7800/(4160\sqrt{68900})$ by the determinants with the gap row. Thus the sharp worst-case error is

$$
 \boxed{\frac{3}{16\sqrt{689}}=0.007143181\ldots}.
$$

For ideal population frequencies the gap alone gives this optimal score after calibration. This statement concerns an ensemble. The single-copy question below is stricter.

## 4. One bit can attain the limit if it is made in time

**[P]** Assume one copy of the pure input, no side information, a calibrated phase reference and freedom to make a coherent measurement in its two-dimensional support. The stored output is one classical bit. Decode by sampling a region from the distribution assigned to that bit. The eventual question asks about the distribution of a region measurement on an identically prepared system. This does not predict a particular random outcome.

In the basis of the uniform state off site 17 and the state on site 17 the prepared vector is $(5,z)/\sqrt{26}$. Measure the projection onto $(1,2(n_x+i n_y))/\sqrt5$ and its complement. Equivalently transport this projection by the known unitary to just before reading the final region. The first probability is

$$
 q=\frac{29+20(n\cdot v)}{130}.
$$

For bit zero or one output the respective probability tables

$$
 D_i(0)=\frac{c_i-(29/20)r_i\cdot n}{4160},\qquad
 D_i(1)=\frac{c_i+(101/20)r_i\cdot n}{4160}.
$$

Both tables sum to one because the rows sum to zero. The script verifies all six bounds by squaring rational inequalities. Their average with weights $1-q,q$ is exactly the optimal projected answer in section 3. The lower bound applies to any single binary outcome of a fixed quantum measurement, since its probability is continuous and the decoder only knows the bit. Independent private randomness is allowed. A shared random setting also known to the decoder is an extra record and is excluded. For tick two choose $n=(-1,0)$ with its own constants and rows. The reconstruction is then exact. This assumes access to the whole relevant subspace. The clock, reference and implementation cost are not included in the bit count.

### 4.1 Can the phase reference itself be bounded?

**[P] Three levels suffice and two cannot reach the optimum under the following rules.** Replace the external phase convention by a single quantum reference supplied before each measurement. This is an additional comparison with its own assumptions. It applies at the input port. Give the two input basis states number labels 0 and 1. Under a common change of phase $\phi$ the second state is multiplied by $e^{i\phi}$. The token carries number labels $j$ with phases $e^{ij\phi}$. Only measurements commuting with the sum of the two numbers are allowed. The reference is prepared independently of the chosen relative phase $z$ but shares the unknown frame of the input. The joint state is a product in that frame, or its average over the shared rotation. A separately randomized token would be useless.

The target probability tables are the ones in section 3, relative to the preparation convention. This restriction on the recorder is a chosen model of access. It is not a claim that the site label is a fundamental conserved charge of the path. For general background on quantum phase references see [Bartlett, Rudolph and Spekkens, section IV A](https://arxiv.org/pdf/quant-ph/0610030#page=21). The token may be consumed. Only the bit reaches the decoder. No second system, shared seed, hidden label, additional coherent reference or repeated input is available.

**Construction.** Supply $(|0\rangle+|1\rangle+|2\rangle)/\sqrt3$ in the common frame. Let $\nu=n_x+i n_y$. In each sector of total number $j=1,2$ use the projector onto

```math
 \sqrt{3/10}\,|0,j\rangle+\sqrt{7/10}\,\nu\,|1,j-1\rangle .
```

The sum of those projectors is the yes effect, zero in the two outer sectors. The unknown phase is common to both components inside each sector and cancels. The yes probability is

$$
 q=\alpha+\beta n\cdot v,\qquad
 \alpha=41/195,\qquad \beta=\sqrt{21}/39.
$$

Use the decoder of section 4 with the coefficients $-29/20,101/20$ replaced by $-\alpha/\beta,(1-\alpha)/\beta$, respectively. Every entry remains a probability, checked by rational squared inequalities in the script. The output is again exactly the optimal projection.

**Why a smaller reference cannot tie.** Every one-bit response in this product experiment is affine in $v$, say $q=\alpha+b\cdot v$, with affine stochastic decoding. At the optimum the effect cannot be constant. A unit vector perpendicular to $b$ gives equal scores on the two antipodes. Equality in the lower bound in section 3 forces the gap product there to vanish, because its squared coefficient is strictly negative in the displayed identity. Hence $b$ is parallel to the gap row. Relabel the bit so $b=\beta n$ with $\beta>0$.

For left and right the error along the unrecorded direction already saturates the bound. Each row error is affine. Its maximum absolute value on the disk is the absolute intercept plus the length of its linear coefficient. Both the intercept and error along $n$ must therefore vanish. The gap row then follows from normalization. Thus every optimal binary channel has precisely the projected decoded distribution. Nonnegativity of the gap entry at zero and right entry at one implies

$$
 \frac{1}{\beta}=\frac{\alpha}{\beta}+\frac{1-\alpha}{\beta}
 \le \frac{490}{\sqrt{68900}}+
 \frac{1745\sqrt{68900}}{61750}
 <\frac{52}{5}.
$$

Here $r_R\cdot r_G=-61750$. Consequently $\beta>5/52$.

With a two-dimensional token, unequal labels separated by one give the only possible overlapping total sector. Otherwise there is no sensitivity. In that two-dimensional sector the off-diagonal entry of any yes effect has magnitude at most $1/2$, since subtracting half the identity leaves operator norm at most $1/2$. The token density matrix has off-diagonal magnitude at most $1/2$ by positivity and trace one. Thus the induced off-diagonal on the input has magnitude at most $1/4$. The resulting probability amplitude is at most $(10/26)(1/4)=5/52$. Incoherent auxiliary systems simply induce another invariant effect. One or two levels cannot tie the three-level result.

This counts a reference for one task and one run. The three levels do not imply three spatial dimensions or a universal minimum memory for an observer. Preparing the token, implementing a phase comparison within each sector, and keeping the final record are distinct physical resources.

## 5. What changes if the region was already read?

**[P]** Suppose the only input to the one-bit encoder is a single classical sample of left, gap or right. Even allowing randomized encoding and decoding, the decoded distribution at tick three must have some probability error larger than $42/4160$, about 1.010 percentage points. The bound is sufficient to separate the two interfaces. Its sharpness is open.

The composite channel $T$ has stochastic columns lying on a line, since they are mixtures of the same two decoder distributions. Suppose every error is at most 42 in table units. Along the diameter $v=\pm n$, half the difference of the true distributions in table units is $(l,D,r)$ with $D=\sqrt{68900}>262$, $`-28<l<0`$ and $r<0$. The half difference at the output is $T(l,D,r)^t$. Each coordinate changes by at most 42 from its target. In particular the output gap half difference is at least $D-42$ and at most $T_{GG}D$. Hence $T_{GG}\ge 1-42/262$, and the left component of the gap column is at most $42/262$.

On the output line, take the absolute slope of the left probability against the gap probability. From the two endpoints it is less than $(28+42)/(262-42)=0.318182\ldots$. But the midpoint has left probability at least $(1925-42)/4160$ and gap probability at least $(490-42)/4160$. Its gap probability is also at most $(490+42)/4160$, below that of the gap column. Comparing the midpoint with that column makes the absolute slope at least

$$
 \frac{(1925-42)/4160-42/262}{1-(490-42)/4160}=0.327621\ldots .
$$

This is incompatible with the first slope. The argument uses one normalized output distribution and no hidden common seed. It does not apply to an observer who sees the full distribution on many copies before encoding. The gap *frequency* in section 3 and one *outcome* here are different resources.

**A measurement to attempt.** Fix the channel, phase calibration and decoder in advance. Randomize phase assignments across time blocks. Estimate the three output frequencies of both the coherent recorder and a separately fixed late recorder, comparing each with the direct region probabilities. Four phases determine the constant and first harmonic under the supplied input model. Additional interleaved settings test the harmonic assumption and drift. For row error $a+b\cos\theta+c\sin\theta$ the supremum is $|a|+\sqrt{b^2+c^2}$. Include calibration uncertainty and joint uncertainty across all fitted rows. The narrow gap between the two bounds is about 0.295 percentage points. An unresolved comparison is not a victory. A late recorder below the bound with the stated interface and verified inputs would contradict the calculation. Failure of a built coherent recorder to attain the ideal number could instead reflect implementation error. No such hardware experiment has been run here.

## 6. Take away even the calibration

In a different problem we have two observed columns $x_i,y_i$ on the same finite list of histories. The gauges, units and even the direction of the two displays may differ. Can one ordered scalar explain both columns by monotone functions, allowing either display to run backwards? With only two histories the answer is always yes. We need at least three. An arbitrary nonmonotone function or a new calibration for each *row* destroys the test.

**[P] An exact two-column test.** Use a common absolute error $e$ per entry after choosing the displayed units. For each pair take half the smaller of the two absolute column gaps. Let $S$ be the maximum of these numbers among pairs ordered the same way and $O$ the maximum among pairs ordered oppositely. Empty maxima are zero. The least tolerance allowing a fit is

$$
 E_{\rm order}=\min(S,O).
$$

With nonzero error the metric of measurement matters. Divide each column by its own declared positive resolution first when appropriate. At zero error only order matters, even under unknown strictly monotone rescalings.

For a proof fix the second column's orientation so that both displays should increase. A gap larger than $2e$ forces a strict order on its pair. An opposite pair of forced orders is impossible. Conversely if the resulting directed graph contains a shortest cycle, two consecutive edges of one colour would give a shortcut by transitivity. A cycle of length at least three must therefore alternate. Take two edges of the first colour with tails $i,k$ and heads $j,l$. If $x_i\le x_k$, then $x_l-x_i>2e$ so $i$ points to $l$. Otherwise $k$ points to $j$. Either edge shortens the cycle. Thus a two-cycle is the only minimal obstruction. In a topological order assign each display the running maximum of the preceding and current lower endpoints. It never exceeds the current upper endpoint, as that would force a reverse edge. This proves sufficiency including equality. Undoing the orientation choice takes the smaller of the two thresholds. The [script](Question.py) compares this formula with exhaustive orders on 729 small tables.

The positive result can be witnessed with just two pairs, hence at most four histories, even when a large table was searched. **The cost of finding the pairs is extra.** If each display can independently reverse, one paired comparison alone can never rule out the model. This is an ordinal claim, weaker in its assumptions about the scale and stronger in its requirement of monotonicity than the continuous coding question. The two tests are not interchangeable.

### Recorded currents

Use the existing [channel table and licence](../../experiments/2026-12-18-records/biofinal/channels/README.md), protocol 4 only. Each of nine cells has 16 returns to the same nominal voltage. The columns are two five-millisecond means of negative current. Sweep numbers start at one. No raw recordings are included here. The observations and the choice of analysis are retrospective. The first five cells select a comparison and the last four illustrate transfer within an already explored archive.

* Among 703 pairs of bin times, select a fixed same-order pair and a fixed opposite-order pair to maximize the smallest signed margin across cells 1–5. A reversed expected sign counts negatively. Ties use the earliest times and first maximal pairs. The chosen bins start at 10 and 190 ms. The pairs are sweeps 2 and 7, then 6 and 9. The minimum training margin is 2.676 pA.
* **[F] Those nominated comparisons keep their directions in all four remaining cells.** Only cell 6 passes. Its margin is 0.4795 pA. Cells 7, 8 and 9 give signed margins of −12.458, −9.495 and −1.227 pA. The claim concerns those pairs in the archive.
* At the same times, allowing any two pairs within each cell, every cell has a strictly positive threshold. Across all 16 returns the nine values range from 3.6715 to 20.4200 pA. A local obstruction exists even where its training witness failed to travel.
* Searching all nine cells **after seeing this failure**, no one set of three sweeps out of 560 works across the nine at those times. Of 1,820 four-sweep sets, 118 work. The best common group is 5, 10, 12, 14 with a minimum threshold of 2.0005 pA. This means each cell has a witness within those four. The two pairs need not be the same in each cell.
* If the times may also change, 238 of 393,680 time-pair and triple combinations work retrospectively across the nine. The largest common threshold is only 0.762 pA at 40 and 185 ms for sweeps 8, 9 and 10. The best triple and times on the first five alone give a zero threshold on every remaining cell.

These are exact required adjustments to the tabulated means. There is no supplied bound proving that instrumental noise, history, drift or preparation variation is smaller. No biological state dimension has been measured.

### Quantum processor archives

Use the previously released [Kingston counts and provenance](../../experiments/2026-12-19-measurements/reset/source/README.md). For each qubit, histories are the four preparation and first-readout labels. Displays are the conditional frequencies of a positive later readout in campaigns 0 and 1. Pool the 40 jobs within each campaign by counts. This asks only whether the two tables can share one monotone ranking. It uses neither a new device run nor a guess about the physical mechanism.

| Digitization cut | Qubit 48 | Qubit 49 | Qubit 50 |
| --- | ---: | ---: | ---: |
| 0.45 | 0 | 0 | 0.019544 |
| 0.50 | 0.021985 | 0 | 0.258858 |
| 0.55 | 0.021985 | 0 | 0.204973 |

Units are percentage points of allowed adjustment per conditional rate. Zero means that the observed table admits the ranking. The positive values are small and calibration-sensitive. Rare histories can have large uncertainty. Without an independent noise analysis these are descriptive distances from a model, not detections of a new memory in a processor.

## 7. What the larger theory would have to explain

A candidate principle is to start from the comparisons that can be **prepared, transmitted and preserved by the same dynamics**. Require predictions to survive changes of convention that no such comparison can detect. Keep the resources used to control the comparison in the description. This removes the privilege of a designer who knows the hidden preparation, the later question or a perfect reference in advance. It leaves real physical inputs, including which comparisons nature permits.

One shortcut follows. Before trying to derive a whole field equation, exhibit two preparations on which the competing laws disagree and two disjoint mixtures that a proposed record confuses. Try to implement the distinguishing measurement with one common apparatus. Count where phase, direction, time and precision entered. If no such comparison survives at the available resolution, keep the laws together as unresolved alternatives at that resolution. Do not declare the first law true by default.

**[H] A transfer test.** On an untouched collection with the same sixteen sweep labels and sampling, freeze sweeps 5, 10, 12 and 14 and the bins beginning at 10 and 190 ms. Independently obtain absolute error allowances for the binned means before opening the outcomes. The proposed strong transfer is that every eligible cell retains a positive order obstruction beyond its stated allowance. One eligible cell admitting the order at that allowance defeats this claim. The rule selecting eligible cells and the treatment of simultaneous uncertainty must be specified before the trial. The historical nine cannot count toward it.

The physical target is a single process that supplies the measurement, its phase reference, its clock, and the protected record. The [finite clock and store](OneSign.md) solve a transfer problem for two oscillators. The coherent projection above assumes its own apparatus. Showing that one bounded system can do both at the stated precision, or proving that this combination is impossible, would narrow the gap between the two constructions. None of these steps selects a particle spectrum, a cosmological history, or the presence of subjective experience.
