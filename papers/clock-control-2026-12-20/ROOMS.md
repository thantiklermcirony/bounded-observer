# Two neighbours, one face

[Illustrated guide](Two-Neighbours-One-Face.pdf) · [Formal algebra](Rooms.lean) · [Exact apparatus](rooms.py) · [Transcript](rooms.txt) · [Orders and curvature](Movers.md) · [Wave test](WAVES.md)

Two neighbours measure what passes through their common wall. They need not know what the other is doing inside. If one room has no change at any of its boundaries, can the other report a change on that same wall?

In the [previous proof](FACES.md) the geometric response could inspect only a local history of measured matter. That excludes a device that reads the whole program driving the experiment. Here the controller may be fully visible, and the response need not have a finite range. We use a stronger measurement comparison in exchange. We test cancellations of **mean readings on one room**, independently of what happens in the surrounding rooms.

## 1. What an observer actually tests

Use the signed convention of [the single-scale experiment](FaceMap.md). On an oriented lattice with one time and three space coordinates, each preparation gives two fine tables $U$ and $W$, measured relative to a common reference. One describes matter, the other an independent response. Both are symmetric and obey forward conservation in each column. A signed row sum on a lower face carries a minus sign, and on an upper face a plus sign. Each room reports eight four-component vectors $X_r$ from matter and $Y_r$ from the independent meter. Their respective sums over the eight faces are zero.

A face is sampled on the lower coordinate of the next cell, with the other three coordinates ranging over the room's half-open intervals. Neighbours use the same events with opposite signs. Different room sizes are sums of the *same fine records* on the same preparation. A meter that changes the underlying experiment when its grouping changes is outside this test.

**[H] The physical comparison.** Draw one of the specified preparations using fixed probabilities, reset the apparatus between runs, and do not give the meter a separate signal identifying the probability distribution. The program itself may reveal which preparation was drawn. If all eight mean matter vectors in one room return to the reference, every mean response vector in that room returns to the reference. Apply the comparison to the particular single preparations and mixtures in section 2, at all translated room starts. No distribution of microscopic variables is required to return to baseline.

Mean here means the expectation over independent trials, not a simultaneous superposition of histories. A convex mixture is implemented by selecting an entire run. The conclusion need not hold for a device that first receives the mixture probabilities and then chooses its response. The [quantum version](Quantum.md) distinguishes ordinary mixtures from coherent commands.

**[P] What it buys.** Assume these comparisons, shared faces, conservation, symmetry, the calibration pulses below, ten independent central tables as in [the preparation calculation](corners.py), and access to the same trials at different sizes. Either of the following designs suffices.

* Four cubic room sizes 4, 5, 7 and 9 steps on each axis.
* Eight rectangular shapes, each side 4 or 5 with an even number of sides equal to 5.

Then there is a single real $\kappa$ with $W(x)=\kappa U(x)$ at all sites for every preparation subjected to the tests. This covers all permitted microscopic realizations if all are tested. It needs no common rule at different sites, no assumed linearity in the fine preparation, no continuity in the inputs and no limit on what the meter remembers. The converse follows by taking sums and means. The sign and magnitude of the rate and any reference offset remain free.

This is an equivalence under experimental access assumptions. The crucial physical comparison still needs justification. Requiring that two independently measured records lose the same information is a substantial demand.

## 2. Thirty-two pulses and a positive mixture

**A. Isolate a pair of faces.** Order the faces by lower normals 0,1,2,3 then upper normals 0,1,2,3 and return to the start. Consecutive faces have distinct axes. For each of the eight directed pairs $r,r+1$ and each of the four load directions $j$, prepare one corner circulation with matter readings $+e_j$ and $-e_j$ on those faces. Units can be fixed by a common rescaling. Each of the six neighbours across the untouched faces sees zero on **all** of its faces. This is a property of the preparation, not an inference from the central room alone.

The [compact step construction](FACES.md) realizes the inputs. Put the two active cuts at the corresponding corner, put the transverse coordinates three sites inside the remaining sides and reverse the sign if necessary. Each transverse support is within offsets 1 to 3. The active changes stay between two sites before and one after a cut. Side lengths of at least four therefore keep the circulation on its four edges. The other six neighbouring rooms are disjoint from the four vertices of this square. The [checker](rooms.py) verifies the signs and the six empty rooms directly.

Apply the single-preparation comparison in each of these six empty rooms. Their shared response faces are zero too. Conservation in the central room leaves only $+b_{rj}$ and $-b_{rj}$ in the two active positions for an unknown vector $b_{rj}$. This step would fail if the neighbours had different readings for the same face.

**B. Compare the pairs.** Mix the eight pulses of column $j$ equally. The mean matter reading cancels at every face of the central room. The response there is $(b_{rj}-b_{r-1,j})/8$, hence $b_{rj}=b_{r-1,j}$. The common vectors define a linear map $M$ by $M(e_j)=b_{rj}$. There is one such map for this room so far.

**C. Cancel an arbitrary trial.** Give that trial weight one before normalization. In each column form
$$
s_{rj}=\sum_{t=0}^r X_{tj},\qquad
c_{rj}=\max_t s_{tj}-s_{rj}.
$$
The last partial sum is zero by conservation. Every $c_{rj}$ is nonnegative and at least one in each column vanishes. Give the corresponding pulses weights $c_{rj}$ and divide all weights by $1+\sum_{r,j}c_{rj}$. The resulting mixture has at most 29 distinct preparations, including the original trial. Its matter sum at face $r$ is zero since $X_{rj}+c_{rj}-c_{r-1,j}=0$. Applying the comparison and multiplying back by the normalization gives
$$
Y_r+\sum_j(c_{rj}-c_{r-1,j})M(e_j)=0,
\qquad Y_r=M(X_r).
$$

Only one compensation mixture per trial per room is needed once the calibration tests are fixed. In this directed dictionary a column with a unique maximum needs seven nonzero weights, since the only freedom is to add a common constant. The replay includes a case using all 28 corrections. This counts preparation types, with no claim of a bound on repeated shots.

## 3. From one room to the whole grid

At fixed size, adjacent rooms assign the same map to their shared face. Their signs are opposite on both meters and the calibration pulses span its four input directions. Thus a map at a given origin repeats when the origin moves by any one of the four side lengths along its axis.

For two shapes at the same origin, tile a common lower time face with each of the two shapes. In each spatial direction take the least common multiple of the lengths. All subfaces in a tiling have the same map by the preceding paragraph. The total readings from the two tilings are identical by additivity of the fine records. Each of the four input directions on that large face can be prepared by the lower 0,1 corner pulse at the origin. The enlarged face still sees exactly the intended load. Assume space for this comparison with no other copies of the pulse in the area. For these choices the largest required side is 63. Thus both maps agree on a basis, hence agree at each origin.

The common map repeats under shifts of four and five along each coordinate, hence under shifts of one. This proves independence of location and shape. It does not posit translation symmetry of an unknown physical response.

Subtract $M$ applied row by row from the measured response. All translated face sums of the difference vanish. With rectangular rooms, deleting the normal coordinate from the eight even-parity choices leaves every triple of tangential lengths. In each direction the length-five sum minus the length-four sum starting one step later isolates the first entry. In three directions this takes eight sums. The [appendix on inversion](Quantum.md) proves the sharp error multiplier eight for these **face residuals**. If a spatial triple is absent, the static density given by a product of three zero-mean periodic factors, one per axis with the length opposite the missing choice in that axis, is invisible. Every retained spatial triple matches at least one of those periods.

For cubes, four pairwise coprime widths suffice. The same [appendix](Quantum.md) proves that any three widths admit a persistent invisible geometric signal on unrestricted histories. This lower bound concerns recovery of arbitrary fields from face data. It need not hold for compact support or on a specified finite torus.

**An explicit cubic inverse.** Put $S_w=1+z+\cdots+z^{w-1}$ for widths in $`L=\{4,5,7,9\}`$. For each $w$ form a polynomial $A_w$ of degree below $w-1$ inverse to $\prod_{v\ne w}S_v$ modulo $S_w$. Indeed, if $mv=1\bmod w$, then $S_v\sum_{j=0}^{m-1}z^{jv}=S_{mv}$ equals one modulo $S_w$. Reduce the product of these inverses. It follows by degree and divisibility that
$$
1=\sum_{w\in L} A_w\prod_{v\ne w} S_v .
$$
Use this identity in all three tangential axes. Each product omits at most three different widths, leaving at least one common cube factor. The [exact expansion](rooms.txt) picks the largest such factor. It reconstructs a value using 16,314 translated sums in a 21-site footprint per axis. Its absolute coefficient sum is 65,141,479. This particular inverse is badly conditioned. The number is an upper bound on error amplification for that construction, with no assertion of optimality. The rectangular design is preferable when available.

Now $`W_{i*}(x)=M(U_{i*}(x))`$. On each diagonal central basis input, symmetry of the output forces $M(e_i)$ to point along $e_i$. A symmetric off-diagonal input equates the corresponding two coefficients. The ten inputs can be nonzero multiples of the basis tables and can have other changes away from the centre. Thus $M$ is scalar. This completes the proof.

## 4. Counting the controller

The [earlier test](FACES.md) used local commands. The new [apparatus](rooms.py) has one fixed reversible update. A logical bit is a single excitation on one of two stationary rails with the same four-charge. A symbol stores two 40-lane configurations with 13 bits per lane. Each symbol therefore carries 1,040 stationary excitations whether it requests a swap or does nothing. A 72-position tape contains 74,880 at each site. All of these contribute to the baseline. Their contribution to the **change** is zero, since only rail choice changes. Equal operational charge of the rails, no charge transport in a local rotation and the absence of additional switching costs are model choices. They are not consequences of reversibility.

Stream the lanes, transpose the two encoded states if their charges agree and rotate the tape. For unequal charges, identical states or an unaddressed lane pattern, leave the arrivals alone. Undo the rotation, the transposition and the stream in that order to reverse. The program is part of the preparation. The meter may inspect all of it.

The exact replay uses ten distinct shapes across the two designs. It verifies 320 forward calibration histories and twenty additional timing and full-correction cases. All 10,632 nontrivial swaps and 571,320 local tape rotations were reversed. The other 1,600 central placement checks exercise the arithmetic of the compensation mixtures. The controller exercise and the existence of the input histories supply no measurements of an independent physical response.

**A failure at one size.** An unused transposition changes no material record even when its two rails are counted. Yet an allowed geometry can respond to its position on the tape. In the [counterexample](Scope.md) a periodic geometric change gives a point reading of $-2$, zero when summed over 36 ticks and $-2$ over 37 ticks. One size can miss it at every position. The [two-command test](Quantum.md) shows how a coherent phase can also escape all tests restricted to ordinary mixtures.

## 5. Where the conclusion can be lost

The [Lean file](Rooms.lean) verifies eight algebraic statements. They cover cumulative weights, nonnegativity and an unused pulse per column, equality around the cycle, inference for a compensated trial, basis agreement, scalar reduction and interval extraction. The existence of the preparations, neighbour comparisons, common tiling, cubic inverse and interpretation of a physical meter are written or computational arguments. A [separate derivation](Movers.md) uses a different set of conditions, and its original wave update has a [stability failure](WAVES.md).

A practical test fixes the shapes, signs, timing, reference, pulse amplitudes and admissible errors first. Estimate the weights from a separate calibration sample and freeze them. Randomize complete reset trials. Measure both sets of faces in held-out data. A nonzero mean response on a verified material null beyond the combined error rejects the joint assumptions. If the input is only approximately null, the protocol needs an independent bound on response to that leakage. With a separately calibrated bound $|\kappa|\le K$, a material error of at most $u$ and response error at most $v$, the proposed proportional model gives a residual bound $Ku+v$ on a nominal null. It says nothing about an arbitrary nonlinear competitor near zero. The factor eight above applies after the face residual errors are established. An independently identified clock, detector and range of validity are still missing. No hardware data are claimed.
