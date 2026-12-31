# How sure is this particular answer?

**Daniel John Murray · Bounded Observer R543 · Finite comparison with abstention**

[Calculation](confidence.py) · [Transcript](confidence.txt)

Two earlier shared records can let three separated readers answer **37.81 percent** of trials at **95 percent accuracy**. Yet some of the answers produced by that optimal procedure are only **65.11 percent** reliable once the readers publish which energy totals they saw. If every disclosed answer must have at least 95 percent reliability, the best declaration rate falls to exactly one third. In the ideal model all those declarations can be right.

The difference matters for an observer passing evidence to another observer. An accuracy statement about a whole collection may cease to describe a particular result as soon as the recipient sees the underlying observations.

## 1. Physical inputs and two questions

There are three laboratories. Each mode label $i=0,1,2$ has energy $g_i$ in a fixed unit, where $g=(-3,1,2)$. Set $\omega=e^{2\pi i/3}$, use indices modulo three and write $d_i=(g_i,g_{i+1},g_{i+2})$. The target is

$$
 |A_r\rangle=\frac1{\sqrt3}\sum_i\omega^{ri}|i,i+1,i+2\rangle .
$$

The laboratories hold $n$ earlier triples, called the bank. Its preparation may depend on $q$, but conditional on $q$ it is independent of the uniform target label $r$. Its allowed product strings in the energy basis have bank energy vectors $v$ in a finite set $V$. Each coordinate of $v$ gives one laboratory's total bank energy. We optimize over superpositions and mixtures supported on those strings. The task is to name $r-q$ or declare undecided. All scheduled trials, including undecided ones, are counted.

Measurements commute with each of the three local total energies. Parties have local control within a fixed local energy, common mode and digit labels, and classical messages conveying no clock reference. This is the separated comparison model of R542. Rates assume those controls are available. They do not include a charge for preparing a bank, enacting the instruments or writing the messages.

Let $D$ be the probability of declaring a digit and $S$ the probability of declaring the correct digit. At a required accuracy $\tau$ there are two tasks.

* **Pooled.** Require $S\ge\tau D$. For $D>0$ this bounds the error probability conditional on any declaration having been made.
* **Disclosed.** The joint local total $t$ and the declared digit are visible. Require the posterior probability of correctness to be at least $\tau$ for each such record of positive probability. The ideal constructions below also meet their disclosed bound conditional on both Fourier messages used in the protocol.

The posterior here uses the stated uniform prior. A correlated source, an unreported timing signal or a recipient with further side information can change it.

## 2. Exact finite optimization for either task

Set $p_v\ge0$, $\sum_v p_v=1$, extended by zero off the bank. For every $t$ of the form $v+d_i$ choose three numbers

$$
 0\le x_{ti}\le p_{t-d_i},\qquad
 D_t=\frac13\sum_i x_{ti},\qquad
 S_t=\frac19\left(\sum_i\sqrt{x_{ti}}\right)^2 .
$$

The largest rate is obtained by maximizing $D=\sum_tD_t$ over these variables. Impose $\sum_t S_t\ge\tau D$ for pooling, or $S_t\ge\tau D_t$ separately for each total under disclosure. This is a convex optimization since all cross terms in $S_t$ are concave geometric means. Fixing $D$ and maximizing $\sum_t S_t$ gives the pooled frontier $S(D)$.

**Upper bound.** Resolve the three commuting totals. In a given $t$ sector there are at most three orthogonal branches $i$, with lengths $\sqrt{p_{t-d_i}/3}$ and target phases $\omega^{ri}$. For the bound we may condition on $q$ and purify the bank. In that sector let $M_j$ be the three declaration effects, $M=\sum_j M_j\le I$. Define $x_{ti}$ to be $p_{t-d_i}$ times the diagonal of $M$ in the normalized branch $i$. A missing branch gives zero. Uniform target averaging removes off-diagonal terms in the declaration probability, giving $D_t$. For the success probability apply the triangle inequality to the direct sum over guesses of the vectors obtained by applying $\sqrt{M_j}$ to each branch at the correct target label $r=q+j$. Each branch has direct-sum norm $\sqrt{x_{ti}/3}$ before the prior. The contribution is at most $S_t$. With multiple $q$ or preparations average the $p,x$ variables and use concavity. This step does not require the original accuracy constraint to hold separately on the hidden components. Under disclosure, averaging the stipulated posterior bounds over guesses within $t$ gives the necessary sector constraint.

**Attainment using separated readers.** For each $v$ choose one allowed product string with amplitude $`\sqrt{p_v}\,\omega^{qv_1}`$. The parties measure and exchange their totals. In sector $t$ the phase is a common factor times $\omega^{(r-q)i}$ since $g_i\equiv i\bmod3$. At each of the first two laboratories the surviving branch labels are orthogonal by their different target modes. Fourier-measure those labels within the local total and report the outcome. The third laboratory removes the known phases of the two Fourier measurements. The messages are conditionally uniform given $t$ and carry no further information about the relative digit.

At the third lab apply a diagonal filter with amplitude $\sqrt{x_{ti}/p_{t-d_i}}$ on each occupied branch. Failure outputs undecided. On success, measure the three Fourier effects with vectors $`(\omega^{ji}/\sqrt3)_i`$ restricted to the present branches. These effects sum to identity on the surviving space. Squaring the aligned amplitudes gives exactly $S_t$ and $D_t$. By cyclic symmetry each reported digit in that sector has posterior success $S_t/D_t$. This proves both optima. With several coherent strings per charge, the same performance at fixed masses holds for the independent cyclic copies of R542 because each laboratory can distinguish all the corresponding local strings. The first two labs erase the string indices by Fourier reads and the third collects them into one normalized branch per target symbol. An arbitrary bank with the same masses need not have that property.

**Two endpoints.** Setting $x_{ti}=p_{t-d_i}$ recovers the always-answer score. Zero error requires equality in $(\sum_i\sqrt{x_{ti}})^2\le3\sum_i x_{ti}$ for every total, so all three accepted masses there must agree. This gives the zero-error objective $\sum_t\min_i p_{t-d_i}$. More generally, at most $k$ occupied branches in a sector implies posterior success at most $k/3$ under the optimal symmetric read, and the same bound on the sector average for any read.

## 3. Pooled frontier through two prior triples

Allow even the largest family in R542, all bank strings with total energy zero across the three labs. The following optima are already achievable using only cyclic triples. Each bank charge of the cyclic family has the form $v=\sum_i k_i d_i$ with nonnegative integer counts summing to $n$. The joint totals are represented by the counts after adjoining the target. Each nonzero count provides one possible target symbol.

The [enumeration](confidence.py) generates every triple of local bank energies summing to zero for $n=0,1,2$. There are $1,6,21$ charges respectively. No sector contains both a cyclic charge and an outside charge. At $n=1$ outside sectors have only one branch. At $n=2$ they have at most two, and each outside charge belongs to at most two sectors of size two. These are small finite facts used below. The larger bank cannot improve the pooled curve by assigning mass outside the cyclic family. Indeed these separate contributions, normalized by their bank masses, have success at most $D/3$ and $2D/3$ respectively. The cyclic frontiers are concave by section 2, start at zero and reach at least those accuracies at full declaration. Concavity then bounds any weighted mixture.

With **no reference**, $S(D)=D/3$. With **one reference**,

$$
 S(D)=\frac{D+\min(D,2/3)}3.
$$

There are three sectors with two branches and three singletons. Each cyclic bank charge sends two thirds of its weight to pairs. Equal bank masses balance all pairs and achieve their $2/3$ accuracy. Use them first, then the singletons at accuracy $1/3$.

With **two references** define

$$
 a=\frac{3-\sqrt3}{6},\qquad b=\frac{5-\sqrt5}{10},\qquad
 L=\frac{1+2/(1+a)}3,\qquad H=1-b/3.
$$

The transition rates are approximately 0.883695 and 0.907869. The full joint success frontier is

```math
 \boxed{S(D)=
 \begin{cases}
 D & 0\le D\le1/3,\\
 1/3+(D-1/3)/\sqrt3 & 1/3\le D\le L,\\
 D/3+2(1-u+2\sqrt{u(1-u)})/9,\quad u=3(1-D) & L\le D\le H,\\
 D/3+(1+\sqrt5)/9 & H\le D\le1 .
 \end{cases}}
```

For any desired accuracy choose the largest $D$ with $S(D)\ge\tau D$. At full declaration this recovers $(4+\sqrt5)/9$. At $\tau=0.95$ the rate is $(1-1/\sqrt3)/(3(\tau-1/\sqrt3))=0.378058085\ldots$.

**Derivation.** Average the feasible masses over permutations of the count coordinates. The constraints are invariant and concavity can only help. Write $u$ for total mass on the three corners of type $(2,0,0)$ and $1-u$ for total mass on the three edges of type $(1,1,0)$. The ten joint sectors have just three types.

| Type | Count | Available probability |
|---|---:|---:|
| $(1,1,1)$ with three branches | 1 | $(1-u)/3$ |
| $(2,1,0)$ with two branches | 6 | $2(1-u)/3$ from edges and $2u/3$ from corners |
| $(3,0,0)$ with one branch | 3 | $u/3$ |

Write $T,E,C,J$ for the accepted masses in the triple, pair edge branches, pair corner branches and singletons. The exact success is $D/3+2(T+\sqrt{EC})/3$. At a fixed pair mass $P=E+C$, equalize its branches as far as the two capacities permit. Then $\sqrt{EC}=P/2$ until the smaller capacity $m$ is filled, and $\sqrt{m(P-m)}$ thereafter. Its marginal gain is between zero and $1/2$. Hence use the triple first, then pairs, then singletons. Reflecting $u>1/2$ to $1-u$ increases the triple capacity and swaps the two pair capacities, so $0\le u\le1/2$ suffices.

For $D\le1/3$ take $u=0$. Otherwise put $z=3D-1$. We have $3T=1-u$ and $3P=\min(z+u,2)$. Maximize $3(T+\sqrt{EC})$. In the balanced region $z+u\le2,\ u\ge z/3$ the expression $1-u+(z+u)/2$ decreases in $u$. On the remaining regions it is

```math
 \begin{cases}
 1-u+\sqrt{2u(z-u)} & z+u\le2,\ u\le z/3,\\
 1-u+2\sqrt{u(1-u)} & z+u\ge2.
 \end{cases}
```

The two individual maxima occur at $az$ and $b$ respectively by differentiation. The pieces meet continuously. If $2-z\ge az$ the first maximum applies, if $b\le2-z\le az$ use the boundary $2-z$, and otherwise take $b$. Here $2/(1+a)<2-b$. Substitution gives the formula.

## 4. Disclosed accuracy is different

Let $D_{\rm open}(\tau)$ be the largest declaration rate under the record-by-record constraint. For two references,

```math
 \boxed{D_{\rm open}(\tau)=
 \begin{cases}
 1 & 0\le\tau\le1/3,\\
 1-\ell/3,\quad \ell=(1-\sqrt{1-(3\tau-1)^2})/2 & 1/3<\tau\le2/3,\\
 1/3 & 2/3<\tau\le1.
 \end{cases}}
```

For $\tau>2/3$ only the three-branch sector qualifies. Its maximum probability is $1/3$, attained with equal edge masses. For $1/3<\tau\le2/3$ singletons cannot qualify. The two-branch accuracy is $(1+2\sqrt{EC}/(E+C))/3$, so each branch must supply at least a fraction $\ell$ of the accepted pair mass. As before use symmetry and $u\le1/2$. The rate is bounded by

$$
 (1-u)/3+\min(2/3,2u/(3\ell)).
$$

The maximum occurs at $u=\ell$, achieved by accepting all triple and pair branches. Outside cyclic support at most two thirds of the mass can enter pairs by the degree check, so no improvement is possible. For one reference the corresponding three rates are $1,2/3,0$. With no reference only $\tau\le1/3$ allows a declaration.

At exactly $2/3$ the two-reference disclosed rate is $5/6$. Raising that requirement by any positive amount cuts the rate to $1/3$. The pooled rule smooths over this discontinuity by mixing records of different qualities. In fact, at the pooled 95 percent optimum the pair branch ratio is $C/(E+C)=2a/(1+a)$, giving accuracy $0.651084740\ldots$ in every declared pair sector. The remaining declarations come from a perfect sector.

## 5. Two different noise promises

**Known phase visibility.** Suppose each target is left alone with probability $v$ and replaced by the equal incoherent mixture of its three branches with probability $1-v$, independently and with no flag. Averaged over the uniform target labels the input distribution is unchanged. Thus every declaration probability is unchanged. A replacement carries no information about the answer, giving

$$
 S_v(D)=vS(D)+(1-v)D/3 .
$$

The posterior for every disclosed record also changes from $s$ to $vs+(1-v)/3$. These identities hold for any fixed protocol. Consequently replace $\tau$ by $(\tau-(1-v)/3)/v$ in the ideal tests when $v>0$. A threshold above one after this replacement is infeasible for positive declaration rate. At $v=0$ the only possible accuracy is $1/3$. For a lower bound on $v$, the least allowed visibility gives the worst case for the optimal designs above. At 95 percent target accuracy no declaration is possible unless $v\ge0.925$.

**Unknown contamination.** Instead assume an ideal source and apparatus on fraction $1-\eta$ of trials, with the stipulated prior on those trials. The remaining fraction can have an arbitrary joint distribution of true digit and reported transcript. This is a mixture of trial distributions. It permits corruption after readout and is a stronger disturbance than phase noise. The following limits concern the existence of a positive honest declaration rate for two references and $\tau>2/3$.

For the pooled criterion the sharp tolerance is

$$
 \eta_{\rm pool}=\frac{1-\tau}{1+2\tau}.
$$

Indeed the worst contaminated trial declares a wrong digit. Robustness requires $(1-\eta)(S-\tau D)\ge\tau\eta$. By the frontier the largest honest surplus $S-\tau D$ is $(1-\tau)/3$, attained at $D=1/3$. This follows from the right derivative $1/\sqrt3$ and concavity.

If the public archive exposes the sector and digit, the sharp tolerance drops to

$$
 \eta_{\rm archive}=\frac{1-\tau}{1+8\tau}.
$$

Only the unique triple sector can qualify. On any honest trial its probability conditional on the target label and bank label is at most $1/3$. For any given declared digit the joint probability of that digit being correct and the sector occurring is thus at most $1/9$ under the uniform relative prior. An untrusted component can concentrate all its errors on that one plausible record. Replacing the previous surplus by $(1-\tau)/9$ proves necessity. Equal bank masses on the edges attain the bound, since every one of the three honest declaration records has probability $1/9$ and perfect accuracy. Here the reader refuses any record outside the honest declaration support. If arbitrary counterfeit records outside that support were automatically accepted, there would be no such guarantee.

At $\tau=0.95$ the two limits are $1/58$ and $1/172$. If the very same implementation also publishes both random Fourier messages separately, each honest declared transcript now has probability $1/81$ and the analogous tolerance for **that implementation** is $1/1540$. This last number depends on the format. It is no universal limit on communication protocols. These are alternative conditional reliability demands. Discarding metadata cannot improve the underlying evidence, and the answer recipient may have more information than the designer budgeted for.

## 6. Scope and replay

Run **python -B confidence.py** with Python 3.11 and NumPy. The program enumerates the zero-energy supports, checks a grid of accepted masses against the derived envelope, simulates the local Fourier measurements, filter, failures and posterior probabilities, and verifies the contamination thresholds by fractions. The analytic bounds above apply between the sampled points. This is an application of quantum state discrimination with an inconclusive outcome to a specific physical comparison model. No priority claim, experimental calibration or inference of a fundamental energy spectrum is made.
