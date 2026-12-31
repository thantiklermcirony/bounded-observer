# What can separated observers agree on without a trusted reference?

**Daniel John Murray · R483 · 31 December 2026 · Written classification with selected Lean proofs**

[Main paper](Main.md) · [Qubit witnesses](Calibration.md) · [Correcting local errors](Triangles.md) · [Linear test](Marks.lean) · [Walk proof](Switch.lean) · [Calculations](checks.py) · [Results](checks.txt)

A device can send the same sign to both ends without either end being able to read it alone. With local storage, the stations can compare two uses and learn its magnitude. With a third station they can compare the signs around a triangle. Which other unknowns could still be hidden? The answer in this model is exact. **One choice of transpose at each station accounts for every remaining ambiguity between physically allowed tables.** No independent choice per link is needed.

## The larger experiment

This section changes the storage rule of the [single-visit problem](Network.md). A finite set of stations can keep quantum carriers through any finite number of independent calls. Each station can mix its local carriers by permutations and projective swap measurements, add maximally mixed ones and discard. There is no free transmission between stations except classical messages. Each carrier has the same dimension $D\ge2$. A port is a specified collection of carriers at one station. Every carrier in the same station is available for joint swaps. Different incompatible types would require separate stations in this description.

A finite list of devices supplies quantum channels with named input and output ports. A state source has no inputs. Each call has the same channel, independently of other calls and any external records. Ports of a given device can be strongly correlated. Entire calls can be repeated, and protocols are finite and causally ordered. The channel of each device is unchanged by independent collective unitary averages at **every** input and output port. On a port of $m$ carriers the rotation is $U^{\otimes m}$. One implementation redraws these rotations independently on each port on each call and never reports them.

The condition concerns the averaged channels, not the laboratory's ability to rotate an individual carrier. It is essential. One qubit sent unchanged and one qubit replaced with a mixed state have the same independently averaged port table. Without frame averaging the sender can prepare a swap pair, send one member through the device and compare it to the other on return in the same laboratory. The unchanged and replaced cases can then differ.

## A finite list of real coordinates

At each port use the Hermitian matrices in the collective-unitary commutant. They are spanned over the reals by
$$
 \frac{P_\pi+P_{\pi^{-1}}}{2},\qquad
 \frac{P_\pi-P_{\pi^{-1}}}{2i}
$$
by [Schur–Weyl duality](https://arxiv.org/pdf/math-ph/0402073#page=4). The first are symmetric and real, the second skew under transpose and purely imaginary. These two spaces are orthogonal in the real trace pairing. Choose orthonormal bases in them separately, dropping dependencies. With $B$ a tensor product of selected input basis matrices and $Y$ a corresponding output product, record for each device

```math
                    c_j=\mathrm{Tr}\left[Y\,\Phi(B)\right].
```

For an empty tensor use the scalar one. Include all such choices. These coordinates are real and determine the entire averaged channel by expansion in the bases, because each port average projects onto the indicated space. Real linearity on Hermitian matrices suffices. The input convention uses direct operators. No extra transpose of $B$ is needed.

Mark a station for coefficient $j$ if it contains an **odd** number of skew factors, counting both inputs and outputs. Write $m_j$ for the resulting binary column. A change of convention at a station flips precisely the coordinates marking that station. For a set of changed stations $u$ the transformation is

```math
                   c'_j=(-1)^{u\cdot m_j}c_j .
```

Only compare physical candidates. The signed list so obtained need not describe a positive state or a valid channel for every $u$. For instance partial transpose can take an entangled state outside the positive cone. The theorem makes no assumption that a transpose itself is an available physical operation.

## Classification theorem

For two physical device lists in this model the following are equivalent.

1. Every allowed protocol gives identical classical transcript probabilities.
2. All squared coordinates agree and all products whose total mark is zero agree.
3. A single station sign list $u$ relates the two tables as above.

**Every transcript respects the signs.** Fix the complete transcript including every coin toss and intermediate measurement. Its probability is an unnormalized contraction of the device tables and the local branch tensors. Expand the device calls in the port bases. For any term in this expansion all remaining contractions are local, since a classical choice on this transcript is already fixed. At a station, transpose commutes with every local branch, including the Lüders update $X\mapsto PXP$ and every partial trace. Transposing all external factors there changes the contraction by the product of their transpose signs, while leaving its scalar value unchanged. Therefore a term with an odd count at any station vanishes. Every surviving term is invariant under the change in 3. Summing transcripts permits adaptation, discarded records and conditional experiments on events of positive probability.

**Every balanced product can be measured.** Use the [local synthesis proof](Bundle.md) that every real symmetric permutation combination has a signed preparation and effect. All known scalar factors are restored by classical weights. For a symmetric input factor prepare that factor in the signed sense. For a skew input factor $B_i$ prepare
$$
                 B_i\otimes L/\nu,\qquad
 L=(R-R^\dagger)/(2i),\qquad \nu=\mathrm{Tr}(L^2)=(D^3-D)/2
$$
where the last three carriers stay at the sending station. This product is real symmetric. Use a fresh call for each coefficient in the desired product. At each station take the tensor product of the desired output factors and one $L$ on each stored marker. It is real symmetric precisely when the local mark cancels. It is then available by the same synthesis. Each stored marker contracts to one. Independence of the calls gives exactly the product of the requested coefficients in expectation. Inputs can all be prepared in advance. This construction needs no cyclic signalling. Two uses of one coefficient always have total mark zero, giving its square. This proves 1 implies 2.

**There is no other ambiguity.** Remove the common zero coordinates. Set $M$ to the binary matrix of remaining columns and write the ratio of signs as $(-1)^{h_j}$. Agreement on every balanced product means $h\cdot x=0$ for every binary $x$ with $Mx=0$. The annihilator of this kernel is the row space of $M$, so $h=M^Tu$. This gives 3. [Marks483.exactClass](Marks.lean) checks the linear statement over the two-element field. The argument that relates the laboratory to the linear problem is on paper.

## How many comparisons are enough?

There is a shorter test than checking every product. Once the squares have identified $N$ nonzero coordinates, choose $r$ independent columns spanning their marks. For each of the other $N-r$ columns measure its product with the unique subset of the chosen columns whose sum equals it. These $N-r$ binary dependencies are independent since each has its own extra column. They span the kernel. Each product uses at most $r+1$ independent calls, in addition to the two-call square tests. An unmarked column needs just its own reading.

If all sign assignments with these magnitudes are physically possible, there are $2^{N-r}$ classes. In that case $N-r$ binary sign answers are also necessary in the worst case. This counts exact sign answers, with no implication about the number of experimental repetitions or the number of outcomes of a general measurement. In particular a product of tiny coefficients can be very difficult to estimate.

For known nonzero reference coefficients, their marks span a subspace $P$. An extra target marking $v$ can be read by multiplying with known references whenever $v\in P$. Otherwise a choice of station signs preserves every reference and flips that target. [Marks483.reference](Marks.lean) proves this separation. It obstructs identification whenever both alternatives are physical and the other available data respect that change.

## What this means for the six moving arms

Treat the three starts as three input ports of two carriers each and the two ends as output ports of three each. Use independent frame averages as in [R482](../Draft-R482/Five.md). The input factors are all symmetric and every skew output factor is proportional to $L$. These ports support an additional possibility beyond the two signs on an ordinary edge. A mixed symmetric–skew pair can mark just one station. Such entries need to be retained when present. They disappear for the conjugate mixtures in [the witness construction](../Draft-R482/MovingCost.md), and also for qubits because the only symmetric factors there are spanned by identity and swaps, each with an identity on at least one slot. The product-motion contraction with $L$ then has zero partial trace on that slot. Pair input swaps or identities suffice to prepare every input basis product at the starts.

For those qubit or conjugate-averaged experiments the remaining hidden sign is that of $\mathbb E\Delta$. Each such edge marks its two ends. The signed product of the three initial pair outcomes inserts the exchange divided by $D^6$. At the two stations the $L,L$ contraction gives $\mathbb E\Delta/(2D^6)$. Measuring two visits together with $L\otimes L$ at each end gives its square. The [qubit pair](Calibration.md) has the same squared readings and opposite signs, with mean memory scores $0$ and $1/4$. Even unlimited local storage leaves worst absolute error at least $1/8$ there. The [R482 pair-only estimator](../Draft-R482/Limit.md) attains that error, so it is sharp. A separately supplied calibrated reference changes the experiment.

With two-ended marks only, balanced products are closed walks and products of them. The [walk formalization](Switch.lean) proves the signed-weight statement directly, including zeros, repeated edges and disconnected graphs. This is the classical switching principle for signed graphs. [Zaslavsky, Proposition 4.1](https://people.math.binghamton.edu/zaslav/Tpapers/petersen.pdf#page=8) The physical contribution here is to specify which operations supply these products and when they exhaust the data. [Triangle reports](Triangles.md) give a robust version in a complete network.

In a single visit with a calibrated set of wires, there is a different resource count. The [three-transmission theorem](Network.md) assumes no coherent storage across trials. A second independent science call cannot be silently inserted into that proof. Conversely the larger model here charges for all repetitions. Both results describe known quantum operations and have no implication on their own for the geometry or motion law of the universe.
