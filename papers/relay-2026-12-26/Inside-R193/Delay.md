# Can the record itself tell us whether energy balances?

**Daniel John Murray · R193 · From the original comparison law to common geometry**

[Guide](README.md) · [Combined theorem](FromEcho.lean) · [Kernel report](FromEcho-log.txt) · [Energy argument](Energy.md) · [Replay](delay.py)

An event changes a record. Let the record wait, then let the event occur. Compare this with performing the same operations in the other order. An isolated stationary interaction should not reveal an absolute time origin in this test. A switch driven by an unrecorded clock may do so. The claim here is conditional on the measured order comparison, not a general assertion of stationarity.

## 1 · Inputs that the original law can express

Start with the project's [echo law on composable routes](https://github.com/thantiklermcirony/bounded-observer/blob/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean). Its representation theorem supplies a finite-dimensional matrix map $Q$, preserving products and reversal, with $`W(a)=\mathrm{tr}\,Q(a)`$. Define a dark comparison by zero of

```math
 W(a^*a)-W(a^*b)-W(b^*a)+W(b^*b)
 =\mathrm{tr}[(Q(a)-Q(b))^\dagger(Q(a)-Q(b))].
```

Darkness is equality of the two matrices. If both orders of a route $r$ with its reversal are dark against the identity, then $U=Q(r)$ is unitary. This requires access to the comparisons. A generally irreversible update to a visible subsystem is not such a route. A larger record including all outputs might be.

Choose joint mode labels $j$ for this full closed table. For each sector $s$ supply free input and output energy labels $K_{js}$ on the same basis. The asymptotic energy weights are additive, $H_j=\sum_s K_{js}$. Sets of sectors can include particle registers, a mediator with nonzero final occupation, a pointer, recoil or a clock. The basis, additivity of the free energies, and completeness of this account are inputs. In particular, unresolved interaction energy that persists at readout must be dealt with before applying the theorem.

## 2 · A test using a single comparison per setting in the ideal case

Let another route $a$ have a diagonal matrix $D$ in that basis. Independently calibrate it so that $D_{ii}=D_{jj}$ implies $H_i=H_j$. A free delay with $D_{jj}=\exp(-itH_j)$ suffices if the energy range times $|t|$ is below $2\pi$. A strictly monotone real filter on the measured energies also separates them, if such an operation is available. Observing only a common phase modulo an unknown number of cycles can fail.

Compare the two routes $ar$ and $ra$. Darkness implies

$$
 DU=UD,\qquad (D_{ii}-D_{jj})U_{ij}=0.
$$

Every supported transition $j\to i$ therefore has total change zero. A rare transition is included in the exact result. Its detection at finite resolution is correspondingly expensive.

Define the table of sector changes on the support by $e_{ij,s}=K_{is}-K_{js}$. If its supported pairwise exchanges connect the sectors, the only weights $f_s$ satisfying $\sum_s f_s e_{ij,s}=0$ on every supported transition are constants. Indeed a transition with just two active sectors equates those two weights and equality propagates along any path. This is the rank condition in [the energy theorem](Energy.md).

## 3 · The single Lean implication

For each sector and each direction $a$ assign projected momentum readings $P_{a,js}$ and frame coefficients $c_{as},g_{ab,s}$. Use the linear energy rows for one and two successive changes of frame from equation (1) in [the energy argument](Energy.md). Use the same connected event table and apply the dark test above for the starting labels and for every prescribed transformed label table. The filters or delays may be different. Which joint states and processes correspond must stay fixed.

The theorem **FromEcho.lawToSharedGeometry** in [FromEcho.lean](FromEcho.lean) imports the original law and combines [Delay](Delay.lean), [Energy](Energy.lean) and [OneRecord](OneRecord.lean). It constructs a representation in which every calibrated comparison satisfying its hypotheses gives

$$
 c_{as}=c_{at},\qquad g_{ab,s}=g_{ab,t},\qquad
 \sum_s(P_{a,is}-P_{a,js})=0\quad\text{on every supported transition.}
$$

The statement is quantified over every choice of the supplied tables. It does **not** assert that the routes realizing those tables exist. In the proof the diagonal $g_{aa,s}=c_{as}^2-1$ and symmetry are explicit. Interpreting the resulting table as a geometry also needs independent directions, positive spatial forms and the free-sector interpretation of the frame change. The argument that equal Gram matrices yield an isometry is on paper. Another proof could start with finite unitary matrices directly. The original law provides that representation here.

The 13 count in three dimensions is for the frame settings. Initial reversibility tests, support and meter calibration, replication and uncertainty estimates are additional. A finite list of comparisons does not require the finite set of momentum levels to be closed under the full Lorentz group. In this formulation the frame changes act on measured phase labels. They are not a finite-dimensional unitary representation of all boosts on the mode list.

## 4 · What if the detector loses the overall phase?

With a full unitary table put $w_{ij}=|U_{ij}|^2/n$ where $n>0$ is the joint dimension, and $\Delta_{ij}=H_i-H_j$. Both marginals of $w$ are uniform. In particular $\sum w_{ij}\Delta_{ij}=0$. The normalized interference return is

$$
 C(t)=\mathrm{tr}(U^\dagger D U D^\dagger)/n
      =\sum_{ij} w_{ij}e^{-it\Delta_{ij}},\qquad
 F(t)=1-|C(t)|^2 .
$$

Here $D$ is a delay. If $F=0$, all supported phases agree. If distinct changes have distinct phases, every supported change is the same. The zero mean makes that common change zero. The required unwrapping condition is now on **differences of changes**. [Delay.phaseFree](Delay.lean) checks the common-phase implication. The complex return formula and its conversion from unit magnitude to a common phase use elementary finite averages.

Let $V=\sum w_{ij}\Delta_{ij}^2$ and suppose $|\Delta_{ij}|\le B$. For two independent draws $X,Y$ from the changes, $F(t)$ is the mean of $1-\cos(t(X-Y))$. Thus

$$
 0\le V-\frac{F(t)}{t^2}
 \le\frac{t^2}{24}\mathbb E[(X-Y)^4]
 \le\frac{t^2B^2}{3}V.
$$

This follows from the quadratic and fourth-order cosine bounds, $(X-Y)^2\le4B^2$ and $\mathbb E[(X-Y)^2]=2V$. A measured upper bound $F(t)\le f$ with $0<|t|B<\sqrt3$ gives $V\le f/[t^2(1-t^2B^2/3)]$. For an individual supported transition $|\Delta_{ij}|\le\sqrt{V/w_{ij}}$. Weighting the rows of the energy table by $\sqrt{w_{ij}}$ instead gives total imbalance norm $\sqrt V$ for use in the [stability calculation](Energy.md). The weights must correspond to the same support in every setting.

**Failure controls.** A two-level swap changes energy by opposite amounts $+1,-1$. At $t=\pi$ the phase-free return is perfect even though the two orderings differ by a sign. At $2\pi$ even the phase-sensitive test fails to distinguish them. A selected one-way transition can have a nonzero common shift and a perfect normalized return at all times. Its table does not have both marginals uniform. A detector that misses the other output has lost precisely the evidence needed to use the zero-mean argument.

## 5 · A three-register example

Use the one-excitation subspace of three registers. In basis mode $j$ only register $j$ carries one unit of rest energy. Supply zero momentum there. Let $U$ be the normalized three-point Fourier matrix, so every ordered pair has weight $1/9$. All pairs exchange energy. In each direction each register's frame vector has length $3/4$ and $c=5/4$. Give the first two registers orthogonal directions. In the third register let the cosine between directions 1 and 2 be $1/2$, leaving direction 3 orthogonal.

Every rest and single-step comparison passes. After changes along 1 and 2, the energy gap between the third mode and the other two is $\Delta=9/32$. The phase-free deficit becomes

$$
 F(t)=1-\left(\frac{5+4\cos(t\Delta)}9\right)^2 .
$$

It reaches $80/81$ at $t=\pi/\Delta$. The short-time coefficient is $4\Delta^2/9=9/256$. With a common Gram matrix the deficit is identically zero. If $U$ acts only on the first two registers, the discrepancy is invisible. If the coupling to the third is weak, its influence shrinks quadratically in a small mixing angle. [The code](delay.py) directly multiplies all the matrices.

This example is a conditional finite mode experiment. A Fourier gate supplied by an external controller can exchange energy with that controller. Claiming it is a closed interaction requires the controller and any reference to be accounted for. A mismatched gate can instead be evidence that only the original laboratory had the assumed stationary interaction.

Physical reference dependence has substantial precedent. [Loveridge, Miyadera and Busch](https://arxiv.org/abs/1703.10434) study invariant observables and the cost of localizing a reference. [Amelino-Camelia and collaborators](https://arxiv.org/abs/1101.0931) explore a different framework in which the relation between locality and momentum space is itself nontrivial. Our linear translation labels and additive asymptotic energies narrow the class under consideration.
