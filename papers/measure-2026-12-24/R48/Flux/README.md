# How fast can a local instrument read a phase between electric fluxes?

**R48 · Locality test of the R47 three-crossing instrument**  
[Reproducible checks](check.py) · [Numerical output](results.txt)

Coordinated charged devices can change the electric flux around a ring in two circuit layers. Turning an unknown relative phase between fluxes into a readable local bit takes at least **half a circuit of the ring** at the information speed. An explicit protocol reaches that travel time up to a constant number of local steps.

The result assumes a spatial completion with local dynamics. The homogeneous square root of R47 has no spatial locality theorem of its own. This argument tests proposed implementations.

## 1. What a bounded region can change

Use a periodic cubic lattice with integer electric labels $E_e$ on oriented links and integer charge $q_v$ at each vertex. Impose Gauss's law $`\mathrm{div}\, E=q`$ with outgoing flux positive. For one gauge field let $F_j$ sum the flux through a transverse cut at longitudinal coordinate $j$. With no charges, summing Gauss's law over a slab gives $F_j=F$ independent of $j$. A straight winding loop intersects each cut once.

A gauge-invariant operator supported on links containing no winding cycle has zero matrix element between distinct charge-free flux sectors. Indeed two electric configurations with a nonzero matrix element agree off the support. Their difference, if the vertex charges agree, is a divergence-free integer current there. Orient each nonzero difference along its sign and split into unit edges. Following edges until a vertex repeats removes a closed cycle. Iteration decomposes the current into cycles, each with zero net crossing of any cut by hypothesis. Thus $\Delta F=0$. This covers contractible support and also applies to the combined support of a sequence that returns temporary charges to their initial configuration.

If **each gate** maps the charge-free space to itself and has such support, any composition preserves the sector even when the combined support winds. This holds for a Hamiltonian preserving those blocks term by term and for spectral functions of the resulting block-diagonal operator. This electric selection rule underlies the pure-gauge discussion of [Beckman, Gottesman, Kitaev and Preskill, sections VII–VIII](https://arxiv.org/pdf/hep-th/0110205#page=13) and the higher-form symmetry viewpoint of [Gaiotto and colleagues](https://arxiv.org/abs/1412.5148).

**Charged auxiliaries change that conclusion.** On the link $e:v\to v'$ the shift
$$
 (E_e,q_v,q_{v'})\longmapsto(E_e+d,q_v+d,q_{v'}-d)
$$
is a unitary permutation with integer rotors and respects Gauss's law exactly. On an even ring apply it on alternating links, then on the others. All charges return to their initial values, while the flux changes by $d$. The prescription and $d$ were arranged everywhere beforehand. No observer at one site can choose the shift for a distant site at the last moment. In three dimensions a shift on one line produces a filament of changed field. The construction alone does not establish a transition between spatially uniform Maxwell states or pay its energy cost.

## 2. What a local readout can learn

Let orthogonal path states $|0\rangle,|1\rangle$ include any ancillary systems. Suppose a transverse cut distinguishes the paths by distinct exact flux labels $m_0,m_1$. The operator
$$
 Z=\exp\left[i\pi(F_j-m_0)/(m_1-m_0)\right]
$$
interchanges $(|0\rangle\pm|1\rangle)/\sqrt2$. It factors into single-link phase operations and a scalar. Its support is a transverse sheet, which may require many coordinated sites. The proof only needs its existence on that sheet. Nobody has to gather its value instantly.

Assume the adjoint of the evolution sends any output effect back to its initial causal neighbourhood. This is exact for a depth-$`h`$ local circuit with gates of spatial diameter at most $b$, including all classical communication, with radius at most $hb$. It is an explicit microcausality premise in a spacetime description. Fix an output region and an input cut outside that neighbourhood. For any output effect let $E$ be the pulled-back effect. It commutes with $Z$. Therefore its probabilities on the plus and minus inputs agree. Pre-existing entanglement cannot help if the same channel and auxiliary resources serve both inputs. Postselection requiring a distant success flag becomes a local record only once that flag reaches the reader.

* **Logical Hadamard.** The ideal gate maps the two signs to different flux sectors. Measuring the final flux on the opposite transverse cut would distinguish them perfectly. Even this joint sheet measurement has a pullback supported in the causal neighbourhood of that sheet. If propagation cannot cover half the longitudinal period, any physical implementation has at least $1/2$ worst-case error on the two sign inputs for this output test. The statement concerns a gate on a subspace. Mapping one known input to a chosen state does not certify a gate.
* **Coherence test.** A local tag has exactly the same distribution on a coherent superposition and its path-dephased mixture while a perfect distant flux label exists outside the tag's past at the start of the comparison. This also follows by inserting the flux spectral projections in $\langle0|E|1\rangle$. It holds for unequal path weights. A global parity recorded jointly around the ring need not satisfy a single-site deadline.

A continuous-time lattice Hamiltonian may have small tails outside an effective cone, as in [Bravyi, Hastings and Verstraete](https://arxiv.org/abs/quant-ph/0603121). For exact labels, if $`\|[2E-I,Z]\|\le\eta`$ the two sign probabilities differ by at most $\eta/2$. No sharp light cone is inferred from finite lattice spacing alone.

## 3. A quantitative test for imperfect labels

For balanced paths absorb the relative phase into $|1\rangle$. Write $p_\pm$ for the probabilities of a tag event on the two sign states and $p_{\rm mix}=(p_++p_-)/2$. For any flux readout with projectors $P_f$ on an inaccessible cut let $`a_f=\|P_f|0\rangle\|^2`$ and $`b_f=\|P_f|1\rangle\|^2`$. Define
$$
 V=2|p_+-p_{\rm mix}|,\qquad D=\tfrac12\sum_f|a_f-b_f|.
$$
The contraction $2E-I$ commutes with every $P_f$. Consequently

```math
 V=|\mathrm{Re}\,\langle0|(2E-I)|1\rangle|
 \le\sum_f\sqrt{a_f b_f}=J,\qquad
 D\le\tfrac12\sqrt{(2-2J)(2+2J)} .
```

The second step factors the difference of squares and applies Cauchy–Schwarz. Hence
$$
 \boxed{V^2+D^2\le1,\qquad
 P_{\rm guess,cut}=\tfrac12(1+D)\le\tfrac12(1+\sqrt{1-V^2}).}
$$
This is a spatial application of [which-path complementarity](https://doi.org/10.1103/PhysRevLett.77.2154). Here $V$ is the absolute difference of two event probabilities, without division by their sum. The bound is sharp for general bipartite states. Put an accessible qubit in label $i$ on path $i$. Take inaccessible amplitude vectors $(\sqrt t,\sqrt{1-t})$ and $(\sqrt{1-t},\sqrt t)$, measure them in that basis for the path guess, and measure the accessible qubit in the sign basis. Then $V=2\sqrt{t(1-t)}$ and $D=|2t-1|$. This equality example is independent of any particular gauge-field preparation.

**R47 consequence.** The target is $p_+\ge1-1.13\cdot10^{-10}$ and $|p_{\rm mix}-1/2|\le9.6\cdot10^{-6}$ for the same apparatus. It requires $V\ge0.999980799774$. Every cut outside the tag's causal reach at the comparison input must have path-guessing success **below 50.31%**. An exact electric label would give 100%.

For this inference the two experiments must differ only by dephasing those paths. In the ideal schedule the intermediate swap takes $C$ to $A$ without mixing it with $B$, so dephasing after the first split or immediately before recombination produces the same ideal mixture there. For a proposed replacement one must check that equivalence or apply the theorem starting at the actual dephasing point. The test can be run directly just before recombination. Two fitted tag frequencies with a different hidden preparation would not establish the required intervention.

## 4. A circuit that reaches the lower bound up to local steps

Consider a one-dimensional ring of $L=2h\ge4$ links. In the charge-free basis every link carries the same integer $m+db$ for logical bit $b$, with $d\ne0$. Allow the charged shifts of section 1, local neutral qubits, and one-link-per-round classical and quantum communication on separate wires. Classical measurements and all messages count. Initially the auxiliary registers are blank.

1. Copy the predicate $E_i=m+d$ to a neutral data bit on each link. Controlled on that local bit apply the shift $-d$ in two layers. All field labels now equal $m$, charges vanish, and an arbitrary logical input has become $\alpha|0^L\rangle+\beta|1^L\rangle$ on the data bits.
2. At site zero prepare a fresh qubit $|+\rangle$ and apply a controlled sign between that qubit and its data bit. Measure each data bit in the sign basis, obtaining bits $r_i$. For $a=\bigoplus_i r_i$ the unnormalized anchor state is
   $$
   2^{-L/2}\left(\alpha|+\rangle+(-1)^a\beta|-\rangle\right)
     =2^{-L/2}X^a H|\psi\rangle .
   $$
   Here $H$ is the one-qubit Hadamard. All strings of classical outcomes have probability $2^{-L}$.
3. In parallel broadcast the classical parity and encode the anchor into a fresh repetition block. For the former each site receives the bits from $h$ steps left and $h-1$ steps right, one further bit in each direction per round. Include the local bit. For the latter first apply CNOT from site 0 to 1. In subsequent rounds grow the two ends of this interval by one site each using disjoint CNOTs into blank neighbours. After $h$ rounds the logical amplitudes are encoded in the two uniform strings. No independent copies of an unknown qubit have been made.
4. Each site now applies $X$ if $a=1$, correcting the logical flip. Reverse the transfer of step 1 to return the amplitudes to the electric register. All charged auxiliaries return to zero.

Each corrected outcome matrix on the input is exactly $2^{-L/2}H$. The protocol preserves coherence even with an external reference. The travel cost is $h$ nearest-neighbour rounds plus a fixed number of local layers. No pre-shared cat state is used. The protocol has no bound on drive energy, assumes access to the charge shifts and local predicates, and does not implement the full three-dimensional field and rotor switches.

## 5. Timing and physical scale of the previous example

The R47 source notes are the *Crossing* guide, *Flux*, *Scale* and *Windows* in the *Inside-Time* package. The three labels $B,C,A$ carry electric triples $(m,m,m),(3m,3m,3m),(0,0,0)$, with $m>0$. A single field already distinguishes the paths. The first and third gates are Hadamards. The third and fourth together recombine the paths and transfer the result to a tag. R47's tag is a global rotor. A claim about a local memory has to specify where the bit can be recovered.

For a **conditional timing calculation**, assume the flat expanding reference metric with present scale factor one, light speed one, and

```math
 y=e^{-\alpha},\quad H_*^2=A_0+C y^3,\quad
 A_0=0.00080594,\quad C=0.00034124 .
```

The maximum comoving reach in an interval is $`\int y\,d\alpha/H_*`$. It is a classical metric input. The quantum moment estimate alone does not give a strict spacetime cone. On $1\le y\le2$, $`y/H_*`$ reaches its maximum at $y^3=2A_0/C$, below $34.2$. Every single gate of width $w=10^{-10}$ reaches less than $3.42\cdot10^{-9}$ in ruler units. The last two together reach less than $2w e^{2w}/\sqrt{A_0+C}<5.91\cdot10^{-9}$. The entire interval from $y=2$ to 1 supplies between $22.8104$ and $22.8107$ by monotone endpoint sums.

On a cubic torus of present side $\ell_0$, a pointlike tag has an opposite cut at distance $\ell_0/2$. A readout region extending longitudinally by radius $\rho$ reduces that distance by at most $\rho$. Therefore for a pointlike tag and exact path fluxes at the entrance to the final two windows, the R47 coherence test requires $\ell_0<1.182\cdot10^{-8}$ in ruler units. A full logical Hadamard in one window requires $\ell_0<6.84\cdot10^{-9}$. If $\ell_0>45.6214$, even the whole interval fails the pointlike test for a perfect path label present just after the first split. Passing any of these timing inequalities is only necessary.

**The volume cannot be silently fixed to a large value.** The original normalization imposes $\ell_0^3=P/(12K\sqrt C)$ with $P=10^{90}$. For illustration identify $K=1/(16\pi G)$ and measure lengths in $r_d$. Then $K=(r_d/\ell_P)^2/(16\pi)$ numerically. Using the [NIST Planck length](https://physics.nist.gov/cuu/Constants/Table/allascii.txt), the [IAU length conversion](https://arxiv.org/pdf/1510.06262#page=4) and the illustrative $r_d=147.09$ Mpc from the [Planck base cosmology fit](https://arxiv.org/pdf/1807.06209#page=16) gives $K\simeq1.569\cdot10^{117}$ and $\ell_0\simeq1.422\cdot10^{-9}$. This very small period escapes the timing exclusion. It cannot contain one full ruler along a coordinate axis without wrapping. A side of one ruler at that normalization would require $P\simeq3.48\cdot10^{116}$, changing the detector parameter relations. These physical identifications are illustrative and are not derived calibrations of R47.

The rescaled R47 family instead multiplies the side by $d^{2/3}$ while preserving the reduced readings within their stated errors. Here $d$ divides $N/2$ for $N=17393\cdot10^{42}$. At the same illustrative calibration, $d=10^{15}$ gives a side of $14.22$ rulers and $d=10^{16}$ gives $66.00$. Both fail the final windows. The latter fails even the full interval under the pointlike criterion. Thus the apparent freedom to trade angular momentum against volume has a measurable consequence once the experiment requires a localized output by a specified deadline.

The [density trigger](../Geometry/README.md) addresses how a switch could be timed. The [two-probe comparison](../Signal/README.md) replaces the winding label altogether. Other options include allowing time to gather information, or retaining a distributed result and accounting for the later readout. Adding charged matter alone settles none of these timing questions.
