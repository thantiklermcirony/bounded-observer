# Twelve labels, three quantum levels

**Daniel John Murray · Bounded Observer R535 · Mathematical draft for independent review**  
[Model and exact ceiling](Tags.md) · [Integer certificate in Lean](Witness.lean) · [Exact construction](qutrit.py) · [Transcript](qutrit.txt)

How small a reliable record can protect a comparison from a later attempt to rewrite the past? The answer changes if we ask for enough separation to run the experiment instead of the exact original ceiling.

**Theorem.** In the single-round protected-tag model of [Tags](Tags.md), with a fixed unit tag for each deterministic programme, arbitrary coherent launches and question-dependent contractions on all remaining work, the least complex dimension of the tag that allows strict separation from the specified clean return for some miss amplitude $0\le b<1$ is **three**. If tags are restricted to deterministic orthogonal labels, the least number of labels is **twelve**. The three-level record cannot preserve the original one-bit ceiling exactly.

The unit charged here is the dimension of the *protected record*. The message remains one classical bit. Both comparisons use coherent controls. These numbers are not the total dimensions of a device. The comparison concerns a known programme interface. No general lower bound on an arbitrary classical laboratory, randomized record, or black-box test follows.

## 1. What counts as separation

Number the eight questions in cyclic order $0,2,5,1,6,4,3,7$ of the original numbering. Henceforth an index $i$ refers to a **position** in this list. The twelve optimal miss pairs form an eight-cycle with its four opposite chords. Call this graph $G$. Each programme misses both endpoints of at least one of these edges. Assign it one such edge. The twelve best hit patterns occur as actual programmes. These statements are verified for the four encoder bits and four decoder bits, or 256 choices.

Let $g_{it}$ be one on a hit and $b$ on a miss. A protected tag is a unit vector $e_t$ appended coherently from a known orthogonal programme register. The tags need not be readable without disturbance. Immediately after the score, all remaining work can undergo a contraction $V_i$ depending on the question. It cannot alter the tag or mix the arms. At the equal exit the accepted map on the incoming basis is

$$
A|i,t\rangle=\frac{g_{it}}{\sqrt8}\ e_t\otimes V_i |t\rangle .
$$

Unrestricted normalized input makes the largest possible return $`\|A\|^2`$. Taking every $V_i$ separately is intentional. Any auxiliary work degeneracies can be included as repeated programme labels.

The specified clean two-level writer of R534 has hit weight $29/36$ and uncomputes correctly. A constant tag on its programme leaves its return
$Q(b)=((29+7b)/36)^2$ unchanged. One possible common control is a fixed interpreter acting on orthogonal codes for the deterministic programmes and on a dedicated code for the clean rotations. The classical comparison restricts the input to deterministic codes and their coherent superpositions. The reference runs the dedicated code. This tests a property of specified resources. The observer cannot enforce a faithful programme interface simply by asking a box to name its code.

With twelve orthogonal labels, $b=3/4$ gives the original bound $`57/64<Q(3/4)`$. For fewer labels two optimal programmes must share one. Their combined winners cover at least seven questions. On each arm choose the better one and rotate its remaining work to a common state. Amplitudes proportional to the selected gains give return at least $(7+b^2)/8$. The difference from $Q(b)$ is $(1-b)(293-113b)/1296>0$. This proves the ordinary-label result.

## 2. Why a two-level tag can always be fooled

Allow the twelve edge programmes any unit tags in $\mathbb C^2$, even all different. Write $E_t=|e_t\rangle\langle e_t|$. At question $i$ take the convex hull $K_i$ of the projectors of the edge programmes that **win** there. These are sets in the real three-dimensional affine space of Hermitian two-by-two matrices of trace one.

Every four questions admit a common winner. Otherwise the other four vertices would contain no edge. Four independent vertices in an eight-cycle would have to alternate, and opposite chords join vertices of the same parity. Thus any four of the eight hulls intersect. By the finite Helly theorem they all intersect.

For completeness, take a smallest subfamily with empty intersection, if any. Its size would be at least five. For each member choose a point belonging to all the others. These points in at most three dimensions are affinely dependent. Split a dependence into positive and negative coefficients, normalizing both sides to sum to one. The same point is then a convex combination on each of two disjoint sets of indices. For every member at least one combination avoids its excluded point. The resulting point belongs to all members, a contradiction.

Take a common density $\rho$. On each question choose a decomposition $\rho=\sum_{t\ {\rm winning}}\pi_{it}E_t$. The unrestricted launch can have amplitudes $\sqrt{\pi_{it}/8}$. The tags and work on arm $i$, rescaled to unit length, are now

```math
|\psi_i\rangle=\sum_t\sqrt{\pi_{it}}\,e_t\otimes |t\rangle .
```

All terms are hits. Every arm has the same tag density. Therefore work-only unitaries can carry these vectors to one common vector. To see this directly, expand each vector in a fixed eigenbasis of $\rho$ on the tag side. The work coefficients are orthogonal with lengths given by the square roots of the same eigenvalues. Align the normalized nonzero coefficients and extend to a unitary. The equal exit now passes with probability **one**. This construction even has a uniform question marginal.

The argument uses the usual freedom of purification, related to [Hughston, Jozsa and Wootters on ensembles](https://doi.org/10.1016/0375-9601(93)90880-9). It requires coherent programme control. It is stronger than the observation that two nearly identical tags could cause a small error.

## 3. The general criterion for a protected record

The common density also answers a more general question. Which fixed records permit separation at **any** choice of miss attenuation? Keep the finite programme and question sets, positive weights $\mu_i$ summing to one, coherent control, and a binary hit score. Let $m_{it}$ be one for a miss and zero for a hit. For the proposed tags define the minimum

$$
L=\min\ \sum_{i,t}\mu_i\pi_{it}m_{it},\qquad
\pi_{it}\ge0,\quad\sum_t\pi_{it}=1,\quad
\sum_t\pi_{it}E_t=\rho\quad\text{for every }i .
$$

Here $\rho$ varies too. It can be eliminated by requiring equality of the averages for all pairs of questions. This is a finite linear programme over ordinary probabilities, even for nonorthogonal pure records. A feasible choice always exists by using one fixed programme. Let $R(\delta)$ be the largest return with $b=1-\delta$. For an ideal design with miss probability $h$ and clean return $(1-h\delta)^2$, the following criterion is exact.

```math
\boxed{\quad\exists\,0<\delta\le1:\ R(\delta)<(1-h\delta)^2
\quad\Longleftrightarrow\quad L>h.\quad}
```

In fact $R(\delta)=1-2L\delta+o(\delta)$ and $R(\delta)\ge(1-L\delta)^2$.

**Proof.** Include the arm weights in the exit by replacing $1/\sqrt8$ with $\sqrt{\mu_i}$. For a given choice of contractions write the unscored return as $A_0$. It is a contraction. The miss projection $M$ is diagonal in the question and programme basis. The scored map is $A_0(I-\delta M)$.

For $`\|A_0 x\|=1`$ on a unit launch, the norms of the incoming arms must be $\sqrt{\mu_i}$, each contraction must preserve the norm on that arm, and all normalized output vectors must coincide. These are precisely the equality conditions in the triangle and Cauchy–Schwarz inequalities. Norm preservation for a contraction on a tagged vector implies that the tag density is unchanged. Indeed the positive defect $I-V_i^\dagger V_i$ vanishes on all occupied work components in a Schmidt expansion. Thus the conditional probabilities $|x_{it}|^2/\mu_i$ give a feasible common density. Conversely, alignment of purifications as in Section 2 realizes every such family with unit unscored return. Consequently $L$ is the minimum of $\langle x,Mx\rangle$ over all perfect unscored choices.

For a minimizing choice, $A_0^\dagger A_0 x=x$. Project the scored output onto the unit direction $A_0 x$. The amplitude is $1-\delta L$, proving the lower bound at every strength. In particular $L\le h$ precludes strict separation. Also $L=0$ is equivalent to a perfect false return at any positive attenuation. A perfect scored return can have no weight on misses.

For the reverse implication, the maximizations can be restricted to a compact finite set of parameters. For each arm one normalized input work direction per programme suffices, since the projection of the actual launch onto that programme is a single vector. Absorb its direction into the arm contraction. All output work vectors together span at most the number of arm–programme pairs. A common isometry puts their span in a fixed space of that size. These reductions keep the tag untouched. Closed contraction balls and the unit sphere are compact in these finite dimensions.

Take maximizing choices along any positive sequence $\delta\to0$ and a convergent subsequence. Their limit must have perfect unscored return by the lower bound and continuity. Expanding the squared norm gives

```math
\frac{1-R(\delta)}{2\delta}
=\frac{1-\|A_0x\|^2}{2\delta}
+\mathrm{Re}\,\langle A_0x,A_0Mx\rangle
-\frac\delta2\|A_0Mx\|^2 .
```

The first term is nonnegative. At the limit the middle term is at least $L$, while the last tends to zero. The lower bound on $R$ gives the matching upper limit on this ratio. Thus if $L>h$ every sufficiently weak positive attenuation separates. This proves the criterion without assuming a differentiable maximizing strategy.

For orthogonal deterministic tags the programme reduces to the best fixed label with the best available rule on each arm. For the two-level case Section 2 gives $L=0$. Below we obtain $L=1/4$ with only three levels. This preserves the **first-order** cost of the original observation, even though it cannot preserve the exact ceiling at any nonzero attenuation.

## 4. A three-level construction

Here is how the construction was found. The four chords $R_j$ have endpoints $j,j+4$ with $0\le j<4$. Opposite pairs of cycle edges join neighbouring chords. The sum of their two incidence vectors equals the sum of the incidence vectors of those chords. We ask the record projectors to obey the same linear relations. Superposing the two chord records with opposite phases gives exactly that identity.

Give the chords the real unit column vectors

$$
r_0=(1,0,0),\quad r_1=(0,1,0),\quad
r_2=(1,2,2)/3,\quad r_3=(2,1,-2)/3.
$$

For the cycle edge from $j$ to $j+1$ modulo eight, $j=0,1,2,3$, use
$(r_j+\xi_j r_{j+1\bmod4})/\sqrt2$ with $\xi_0=1$ and $\xi_1=\xi_2=\xi_3=\mathrm i$. For its opposite edge use the minus sign. These are normalized since the first pair is orthogonal and the other real pairs have imaginary relative phase. Write $E_e$ for each projector.

For each position $i$ there is a Hermitian matrix $F_i$ with

$$
\mathrm{tr}(F_i E_e)=\mathbf1_{i\in e},
\qquad \sum_{i=0}^7 F_i=2I_3 .
$$

These are signed matrices used in the proof. They need not be positive measurement effects. The rows below encode $20F_i$ in order. The columns are the diagonal, real upper entries $01,02,12$, then imaginary upper entries in the same order.

~~~
20   0 -17    10   8  -3    -10  10  -5
 0  20 -17    10   3  -8     10   5 -10
 0   0  19     0   4  11     20  10  -5
 0   0  19     0 -11  -4     20  -5  10
20   0  -1   -10   4   1     10 -10   5
 0  20  -1   -10  -1  -4    -10  -5  10
 0   0  19     0   4  11    -20 -10   5
 0   0  19     0 -11  -4    -20   5 -10
~~~

All programmes assigned to edge $e$ miss at least that pair, so for any common density the mean miss is at least $\sum_i\mathrm{tr}(F_i\rho)/8=1/4$. A fixed six-hit programme attains one quarter. The ideal miss is $7/36$, strictly smaller. The criterion proves strict separation for some weak score. We can also give an exact finite value without taking a limit.

## 5. Integer certificate of a finite gap

Choose $b=124/125$, $\eta=1/2250$ and $H_i=(1+\eta)I-(1-b^2)F_i$. For an edge programme let $d_{ie}=b^2$ on its endpoints and one elsewhere. Every one of the **96** matrices $H_i-d_{ie}E_e$ is positive definite. To check this, multiply by 2,812,500. Each resulting matrix is

```math
2813750 I -2241(20F_i)-k(18E_e),\qquad
k=\begin{cases}153760&i\in e,\\156250&i\notin e.\end{cases}
```

All entries are Gaussian integers. All seven nonempty principal minors are positive in every case. The [Lean certificate](Witness.lean) checks the signs by kernel reduction, the count, the sum of the eight frames, the final gap and the label-merging inequality. It operates on the listed integer rows. The [Python verification](qutrit.py) constructs the records from the vectors, solves the linear systems, verifies every interpolation and repeats the minor checks in exact fractions. The link from the vectors and circuit to the integer test, the convex hull argument and the general criterion remain paper mathematics.

For programme $t$ tagged by $e$, $g_{it}^2 E_e\preceq H_i$. Put $v_{it}=V_i|t\rangle$. Using orthogonal input labels and the fact that $V_i$ is a contraction gives

$$
AA^\dagger
=\tfrac18\sum_{i,t}g_{it}^2 E_t\otimes |v_{it}\rangle\langle v_{it}|
\preceq\tfrac18\sum_i H_i\otimes V_i V_i^\dagger
\preceq\left(1+\eta-\tfrac{1-b^2}{4}\right)I .
$$

The certified one-bit upper bound is $560509/562500$. The ideal return is $20187049/20250000$. Their difference is $349/810000$, about **0.04309 percentage points**. The bound is sufficient and need not be optimal. It is a model difference, unmeasured and small enough that implementation errors matter.

## What this answers

An observer may need a record to prevent an exact common explanation of the data. The record need not identify the programme that produced it. Here the three-level record leaves twelve possible origins partly indistinguishable. What it prevents is arranging a common density of protected evidence entirely from correct answers at each question.

The clean design, the protected tag, the restricted message, the coherent comparison and the definition of a permitted rewrite were all supplied. This is a dimension result for a particular observer task. It does not fix the dimension of space or of ordinary matter. An [independent numerical implementation](ensembles.py) solves the common-density linear programme, constructs the actual work rotations on 64 sampled complex two-level codes, and checks the three-level spectra directly. Its [results](ensembles.txt) corroborate the calculation. The proof for every two-level code is in Section 2. Neither this replay nor the formal checks constitute outside peer review. No priority claim is made.
