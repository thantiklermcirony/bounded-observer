# What a moving boundary can measure

**Supplement to [What an energy record misses](BALANCE.md) · 20 December 2026**
[Illustrated summary](Moving-Boundaries.pdf) · [Eight Lean results](Fronts.lean) · [Audit](Proof-audit.txt) · [Run the checks](verify.py)

Imagine a meter crossing a boundary between two uniform regions. It may combine earlier readings with what it sees nearby. Far from the boundary, it reads just as it would in a uniform world. A conserved flow through the boundary must agree from both sides. Moving the boundary lets that comparison reach components a stationary boundary misses.

**Result.** On twelve preparations of a finite reversible gas, any common finite-window rule giving a symmetric conserved output on the test histories has one multiplier for **changes between uniform readings**. It may read the entire local microscopic history in its window. Linearity, continuity and dependence on a stress table alone are unnecessary. Two rules nevertheless pass every uniform comparison and disagree on every moving front. Both can be realized by the project's linear geometric operator on an open box.

We assume four oriented lattice directions, a time sign, the prepared histories, a common response, conservation and symmetry. Bounded observation by itself supplies no specific dynamics. The result leaves open the number of dimensions, the continuum metric, a nonzero rate, Newton's constant and the physical interaction.

## 1. Why a measurement with memory is constrained

Write $\Delta_a f(z)=f(z+e_a)-f(z)$, $s=(-1,1,1,1)$. Each input table $S$ and output table $G$ obeys

$$
\sum_{a=0}^3 s_a\Delta_a S_{aj}=0,\qquad
\sum_{a=0}^3 s_a\Delta_a G_{aj}=0 .
$$

Use the phase $r=\tau t+k\cdot x$ modulo $2L$ with $`\tau,k_i\in\{0,1\}`$ and $k\ne0$. Here $x$ denotes the three spatial coordinates. Every microscopic variable, including any controller, is a function of $r$. Each of two plateaus occupies $L$ layers. Define $n=(-\tau,k)$, a covector used in a component sum. No metric distance to the boundary is needed.

Let the same deterministic function of finitely many translated microscopic records produce $G$ everywhere. Its output is a profile $g(r)$, including inside the changing layers. Each forward difference either vanishes or advances the profile one place. Hence

$$
n^{\mathsf T}[g(r+1)-g(r)]=0 .
$$

Adding these equations carries the normal reading unchanged through the whole transition. For a window within $R$ ticks and $R$ sites in each coordinate, $L>2R(\tau+\sum_i k_i)+2$ leaves an interior on both sides with the same local history as a uniform run. There the rule gives the two stand-alone uniform outputs. Thus each available front enforces

$$
n^{\mathsf T}(S_A-S_B)=0\quad\Longrightarrow\quad n^{\mathsf T}(G_A-G_B)=0.
$$

Hidden initialization, access to absolute location or an indefinitely retained initial record may invalidate the premise. Fading memory also suffices if agreement on a radius $R$ window changes each output entry by at most $\delta(R)\to0$ relative to the uniform history, the same rule works on arbitrarily wide bands and conservation holds throughout. Each normal discrepancy is then at most $2(\tau+\sum_i k_i)\delta(R)$. Take the limit. A finite number of internal states alone does not imply fading memory.

For context, the [conservation jump condition](https://www.clawpack.org/riemann_book/html/Approximate_solvers.html) is standard. Here the forward-difference equation holds exactly on specified finite profiles.

## 2. Eight orientations and twelve states

In order, the four rows of $N$ are $-e_0+e_1,e_2,e_1,e_3$. Take each row as a normal and also the sums of rows $01,12,23,30$. Each normal has the required form. In these coordinates set

```math
X=N(S-S_*)N^{\mathsf T}/4,\qquad F(X)=N(G_X-G_*)N^{\mathsf T}/4.
```

The star is a positive uniform reference. $G_X$ names the output on a particular prepared history. No equivalence of different microscopic realizations of the same $S$ is assumed. For two copies of the gas use the mean of their tables as $S$. The coordinate change organizes comparisons and does not assert a symmetry of spacetime.

Take zero, the identity $I$, and ten symmetric units $E_{ij}$ for $0\le i\le j\le3$. A unit has ones at $(i,j)$ and $(j,i)$, counting a diagonal only once. The front tests require equal input rows to give equal output rows, and equal sums of adjacent rows to give equal sums of those output rows.

**Proof.** Compare $E_{ik}$ with zero. All output rows and columns outside $`\{i,k\}`$ vanish by the single-row tests and symmetry. For distinct $i,j,k$ with $i,j$ adjacent, compare $E_{ik}$ and $E_{jk}$ on the sum of rows $i,j$. Row $i$ of the first output equals row $j$ of the second. Its entry in column $i$ vanishes, so the diagonal of each off-diagonal response vanishes. A suitable neighbour $j$ exists for each choice of $i,k$.

Column $k$ in that equality identifies the two off-diagonal values. Moving one index around the cycle connects all six unordered pairs. They therefore have a common value $\kappa$. Row $i$ of the identity response equals row $i$ of the response to $E_{ii}$, so the identity response is diagonal. Comparing $I$ to $E_{ij}$ on each adjacent row sum forces both corresponding diagonal entries to be $\kappa$. This also determines all four single-diagonal responses. Undoing the invertible coordinate change gives

```math
\boxed{G_X-G_*=\kappa(S_X-S_*)\quad\text{on the twelve uniform inputs}.}
```

[Fronts.lean](Fronts.lean) formalizes equality of swapped units, the twelve-state deduction, propagation through a strip, translation of the tests and comparison around one square. The physical preparation, finite-window argument and subsequent estimates are written mathematics with separate computations.

[Exact elimination](fronts.py) gives 109 independent scalar constraints on 120 symmetric output entries. Ten background entries and one multiplier remain. Retaining only stationary faces gives rank 90. Removing any one orientation gives 107. These counts concern this specific design. [Results](fronts.txt).

## 3. Can a finite system make the inputs?

Two local calculations explain the issue. With a centre held fixed, four neighbouring symmetric tables have forty entries and four conservation equations. [Twelve freely transported populations](Streams.md) span all 36 allowed differences in expectation on a finite patch near positive backgrounds. [Three diagonal geometric fields](Reach.md) span all 36 differences on the geometric side. Neither calculation alone makes a response local. The following construction prepares entire fronts.

Use ten three-component labels $u=0,e_i,2e_i,e_i+e_j$ with spatial indices and $`i<j`$ for mixed terms. Each label has four lanes, each unit carrying $q_u=(1,u/4)^{\mathsf T}$. A fixed permutation moves $u_i$ lanes one step along $-e_i$ and leaves the rest in place. Row zero records total charge. Row $i$ records the charges moving in that direction. For equal counts $w_u$ in the four lanes of each label this gives a symmetric table

$$
S=4\sum_u w_u q_u q_u^{\mathsf T}.
$$

Charge conservation holds for the update. Symmetry is required on the prepared trajectories. General unequal populations may give a nonsymmetric current.

Let $Y=N^{-1}X N^{-\mathsf T}$ and $w_u=512+d_u$. Matching the entries gives

```math
\begin{aligned}
d_{e_i+e_j}&=16Y_{ij}, & d_{2e_i}&=8Y_{ii}-2Y_{0i},\\
d_{e_i}&=8Y_{0i}-16\sum_{j=1}^3Y_{ij},\\
d_0&=Y_{00}-6\sum_iY_{0i}+8\sum_iY_{ii}+16\sum_{i<j}Y_{ij}.
\end{aligned}
```

All sums in this display are spatial. Substitution gives $\sum d_u q_u q_u^{\mathsf T}=Y$. For the twelve tests the smallest lane count is 496 and the largest is 532. The code multiplies the charges by four to use only integers.

At layer $r$, arrivals along selected axes come from $r+1$. The other lanes come from $r$. The desired new state is that of layer $r+\tau$. Subtracting desired charge from arriving charge gives exactly

$$
\sum_u (k\cdot u-4\tau)[w_u(r+1)-w_u(r)]q_u
=[S(r+1)-S(r)]n .
$$

It vanishes at both jumps of every compatible experiment. A swap of the whole arriving pattern with the desired one preserves charge and is its own inverse.

**Controlled experiment.** A tag selects the swap at the predecessor of each jump. A stationary tag stays still. A moving tag travels one negative step along a selected axis after the swap. Blank tags fill the interiors. Four tracks use a fixed order, reversed for undoing. A single permutation therefore suffices, with initial tags as part of the input. This version assumes equal charge cost for different controller symbols. [The checker](fronts.py) reverses all 124 tests both in a reduced profile and on full three-dimensional periodic grids.

**Removing the controller.** Identical initial spatial data can sometimes request two different speeds. A deterministic rule cannot do both. Removing both versions in eight such conflicts leaves 108 experiments. Every omitted comparison follows by going through a third preparation with the same required row or row sum. [The paths](twins.txt) use only these twelve states.

Use [two active copies of the gas](twins.py) initially identical. Stream the first and read the second. If a site and its three forward neighbours contain two different patterns, use the set of changed directions as the mask $k$. Compare the arriving charge with the endpoint charges. Choose the stationary endpoint if possible, otherwise the moving endpoint if possible. Swap the predicted mixture and chosen endpoint, doing nothing if no choice is possible. The controls remain fixed during this substep.

Then stream the second gas. The advanced first copy now shows stationary jumps on a forward comparison and moving jumps on a backward comparison at the original site. Apply the forward swap only for inferred speed zero and the backward swap only for speed one. Width at least two separates the jumps. Even on unprepared data with both swaps, undoing in reverse order works. Finally undo the first substep. Both copies carry charge. Their mean table reproduces the test input. This fixed rule realizes 116 fronts including the stationary ties, of which 108 suffice. It provides an explicit model of preparation. Its occurrence in nature is open.

## 4. Size and accuracy of the inference

**Finite extension.** Suppose symmetry, conservation and the same measurement premise hold on all such two-copy fronts for integer symmetric $X$ with each entry in $[-7,7]$. This premise is stronger than testing twelve states. The largest absolute coefficient sum in any $d_u$ is 72 by [direct enumeration](twins.txt), so every lane stays between 8 and 1016. All these inputs fit the same finite rule.

A matched stationary comparison is available directly. A moving comparison fails the speed selection only if both endpoint charges coincide. Every moving selection includes row 0 and excludes row 2 in the transformed coordinates. Change entry $X_{22}$ of one endpoint to another allowed value to obtain an intermediate state. This keeps the matching rows and changes the physical time charge because $`(N^{-1})_{02}=1`$. Both new comparisons therefore have unique speed. This recovers every required row equality.

Single rows imply $F_{ii}$ depends only on row $i$. Symmetry makes $F_{ij}$ for $i\ne j$ a function only of $X_{ij}$, since two independent rows can be combined whenever they agree at that one shared entry. To remove dependence of $F_{ii}$ on $X_{ik}$, choose a neighbour $j$ of $i$ distinct from $k$. Exchange $X_{ik}$ with $X_{jk}$ and their mirrors. The sum of rows $i,j$ is unchanged, as is $F_{ji}$. Thus $F_{ii}$ is unchanged. The exchanged value can be chosen freely.

For adjacent $i,j$, compare triples $(X_{ii},X_{ij},X_{jj})$ of the form $(a,b+1,c)$ and $(a+1,b,c+1)$ within bounds. The same row sum fixes the first differences of both diagonal functions and the shared off-diagonal function to a common constant. The cycle connects all indices. Exchanging $X_{ik}$ with $X_{jk}$ again, now reading column $k$, gives the same slope for the remaining pairs. Subtract the reference. This proves the uniform scalar law on the whole $15^{10}$ grid under the enlarged premise, without enumerating the grid or assuming a continuum.

**Finite errors.** Assume symmetry and a maximum discrepancy $\varepsilon$ in each transformed row comparison after taking differences of uniform readings. On the twelve states the best single multiplier has maximum entry error at most $8\varepsilon$ for the 124 comparisons and $9\varepsilon$ for the 108. Fixing the multiplier by the $02$ entry of $F(E_{02})$ gives $10\varepsilon$ in either design. [Integer certificates](stability.json), [verifier](stability.py) and [proof](STABILITY.md) show sharpness for those inequalities. [Results](stability.txt). These bounds require a separate conversion from errors in actual instruments. A conservation error per layer can accumulate across layers.

## 5. Putting the same fronts into geometry

[Open-box reconstruction](Box.md) gives a symmetric step field $h$ producing any specified symmetric conserved output on any finite box if the target extends as a conserved field on the full lattice. It solves the time row by spatial sums, then propagates the spatial entries and uses conservation to keep the time row correct. [The check](box.txt) compares 5,760 entries against the original gap, turn, face and contraction formulas. The step field may extend beyond the box and grow with it.

An exact obstruction explains why this freedom matters. At one time let the geometric component $G_{00}=g$ throughout a spatial cube of side $2m-1$. Let $M$ bound all absolute spatial step entries there and within two forward increments. Then

$$
\boxed{M\ \ge\ |g|m^2/48.}
$$

To see this, expand the signed contraction. The time components cancel from $G_{00}$, leaving $\sum_{i,j=1}^3\Delta_i\Delta_j B_{ij}$ with $B_{ij}=h_{ij}-\delta_{ij}\sum_{a=1}^3 h_{aa}$ for symmetric $h$. Weight the cube by the product of three tents $p(r)=\max(0,m-|r|)$ about its centre. One tent has sum $m^2$, first difference of absolute sum $2m$ and second difference of absolute sum 4. Moving both forward differences onto the weight by index shifts gives a backward second difference of absolute sum $4m^4$, for either equal or distinct directions. Three diagonal entries of $B$ are bounded by $2M$ apiece and six others by $M$. Thus $|g|m^6\le48Mm^4$. The proof also bounds the absolute weighted mean in place of $|g|$.

The power of $m$ is necessary. The spatial diagonal $h=(1,-1,-1)x_1(x_1-1)$ with other entries zero gives $G_{00}=4$. [Direct check](growth.py) · [Numbers](growth.txt). The constant 48 is a sufficient estimate. This is a bound on this linear representation. A finite record does not imply a uniform bound on all step derivatives. No statement about physical singularities follows.

In particular, on a homogeneous input a translation-invariant finite-window rule for the **steps themselves** gives constant steps and zero curvature in the interior. A nonzero uniform curvature response needs more structure, such as boundary or initial data. A periodic material input also does not imply a periodic step field. A periodic second difference has zero mean. We use open geometric boxes throughout.

## 6. A test the uniform calculation cannot settle

Use scaled input difference $`D=4(S-S_*)`$ as in the integer checker. Compare two hypotheses for the geometric table in the same units,

$$
G_{\rm now}(t,x)=D(t,x),\qquad G_{\rm lag}(t,x)=D(t-1,x).
$$

A shift commutes with every forward difference. Both are symmetric, conserve, and have exactly the same uniform calibration. The [joint test](joint.py) constructs steps separately for each hypothesis, then evaluates the original geometric operator on the sixteen sites of $[0,1]^4$. It matches **34,816 ordered entries per hypothesis** over 124 fronts and twelve uniform runs. The [results](joint.txt) distinguish all forty moving fronts, with differences on 284 sites across those tests. All 84 stationary fronts agree. These counts refer to the controlled design. The 108 unambiguous fronts retain 32 moving comparisons.

A further ambiguity affects every record. Recording the immediate output one tick late gives exactly the same history as recording the delayed output promptly. Repeating the crossing with the same unknown meter cannot resolve this. An independently timed calibration signal through the same measurement chain would test the delay in that chain.

For example, on the unambiguous moving face $n=(-1,1,0,0)$ choose $X=0$ up to phase zero and $X=E_{22}$ from phase one. At time 1 and the spatial origin, $D_{00}=16$. The immediate rule gives 16 and the delayed rule gives 0. A model test can calibrate the two uniform readings first, record the crossing time independently, then inspect the same component at that tick. It must exclude a delay in the meter itself. A physical test would also need an independent clock, a causal preparation and a physical scale for one tick. These calculations supply no measured departure from general relativity.

## 7. Separating an instrument delay from a response delay

Drive a reference with the specified immediate waveform through the same measurement chain, aligned to the same independent trigger. Let $c_t$ be its unknown clean output. Assume a stable channel that commutes with a shift of one tick, including the history before the measurement. Its delay, gain and memory may be unknown. A nonlinear channel is allowed. The reference and the two candidate inputs must be matched at the channel entrance. This is an additional experimental capability.

Let $r_t$ and $y_t$ be observed reference and sample, each with absolute error at most $e$ per reading. Under hypothesis $`h\in\{0,1\}`$ the clean sample is $c_{t-h}$. Compare only ticks with both reference values available. Keep $h$ if every comparison satisfies

$$
|y_t-r_{t-h}|\le 2e .
$$

The true hypothesis passes by the triangle inequality when the assumptions hold. If both pass, the same inequality gives $|r_t-r_{t-1}|\le4e$ at every compared tick. Thus **one observed reference change larger than four times the error budget separates the two candidates**, conditional on one being correct. Neither passing rejects the pair or the instrument assumptions. Both passing leaves the test unresolved.

The strict threshold is sharp as a guarantee. Take a reference switching between 0 and $4e$, with clean values $e$ and $3e$, and a sample always recorded as $2e$. Both delays fit the whole record with the same clean reference and allowed errors. Individual records can be decisive below the threshold. If the channel differs between runs by a further known maximum $d$ in output units, use $2e+d$ per comparison and $4e+2d$ for separation. Unbounded drift or a reference introduced after the unknown delay defeats the interpretation.

[Three Lean inequalities](Fronts.lean) check the matched bound, separation and the centred tie. The [synthetic replay](timing.py) takes all forty moving fronts, five fixed instrument delays, nonlinear filtering, both response choices and 27 integer error triples at a decisive sample. [All 10,800 cases](timing.txt) separate, and the tie and rejection controls behave as required. These are deterministic computations. They supply no independent observations. The protocol presupposes access to an independently driven reference. No such calibration of a gravitational instrument is claimed.

**Conclusion.** A common factor for changes in uniform readings survives a substantial weakening of [the pointwise assumption](Locality.lean). The output baseline, the sign and size of that factor, response at a transition, and the rule producing the geometric field remain independent questions. [The ruler implication](Pressure.lean) requires the corresponding exact relation. It cannot be applied across a moving boundary on the strength of uniform data.

## 8. What happens at different resolutions?

[The grouped stream](RESOLUTION.md) needs additional history when the observer loses the internal position of each population. The [tensor calculation](Coarse.md) shows why keeping conservation across resolutions puts extra requirements on the measurement. The [matched inhomogeneous example](Match.md) passes the planar tests while changing a spatial mean. The [quantum memory protocol](MEMORY.md) asks how large a record must be if the reader chooses the observable later.

## Reproduction

Use Python 3.10 or newer with assertions enabled. Run each of [streams.py](streams.py), [reach.py](reach.py), [fronts.py](fronts.py), [twins.py](twins.py), [stability.py](stability.py), [box.py](box.py), [growth.py](growth.py), [joint.py](joint.py) and [timing.py](timing.py) in this folder, or run [verify.py](verify.py) with the full option. The nine calculations use the standard library. The older oscillator replay in the full check also needs NumPy and SciPy. See the [proof guide](../../proofs/control.md) for compilation. The numbers above are mathematical tests in finite models. Independent physical validation is open.
