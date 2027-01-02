# Can the same records supply a clock and test it?

**R581 · Conditional reconstruction · Written proof**  
[Lean matrix steps](Balance.lean) · [Lean log](Balance-log.txt) · [Discrete comparison](Events.md) · [Finite history](History.md)

Start inside one finite complex matrix block with dimension $n>1$. A setting $r$ supplies a labelled resolution of the identity $P_x(r)$ into orthogonal projections. Start with a continuous ordering on an interval. No duration, velocity, spatial distance or Hamiltonian is specified. Suppose the common commutant of every open piece consists only of scalars. This mixing assumption eliminates constant segments. It can be witnessed on any such piece by at most $n^2-1$ settings, each reducing the dimension of the current commutant by at least one until it is scalar.

## Free choice of starting setting

Assume that any two interior settings have neighborhoods related by an increasing homeomorphism carrying one setting to the other. A single nonzero trace-nonincreasing completely positive operation transfers all labels perfectly throughout these neighborhoods. That is, no basis preparation in a given input label ever yields a different output label on acceptance. The same operation must cover the neighborhood, although different neighborhoods may use different operations.

For each Kraus matrix $K$ and corresponding projections $P,Q$, zero wrong-label probability implies $KP=QK$, by positivity and the exhaustive partition. Thus $KR^\dagger$ commutes with all target projections for every pair of Kraus matrices. It is scalar. Taking $R=K\ne0$ makes $K$ a nonzero multiple of a unitary. The other Kraus matrices are proportional to it. The operation is a unitary change of coordinates with a constant success probability. Its implementing unitary is unique modulo scalar phase on any open overlap.

Assume the ordered path has locally finite variation in the following distance. The distance itself is available from an experiment. Choose an input basis vector uniformly among all $n$ vectors at one setting and read its label at the other. Then

```math
 d(r,t)^2=\sum_x\|P_x(r)-P_x(t)\|_F^2
 = 2n\,\Pr(\text{wrong label}) .
```

This can be zero for repeated settings. Accumulate length by the supremum of sums of $d$ over ordered subdivisions. The resulting coordinate $s$, measured from an arbitrary origin, is continuous by continuity and local rectifiability, strictly increasing by mixing, and additive on adjacent arcs. Every transfer preserves all these lengths. Its change of setting is therefore a translation in $s$.

For a displacement $h$ such that $s,s+h$ lie in the coordinate interval, the starting settings form a connected interval. Overlapping neighborhoods agree on the implementing unitary up to phase, so the same projective $U_h$ works throughout. Products obey $U_{h+k}\sim U_h U_k$ whenever the three settings fit. At zero compactness gives continuity. Every subsequential unitary limit as $h\to0$ fixes every projection on an interior interval, hence is scalar. The local law then gives continuity nearby.

Take conjugation on matrices to remove phase. Extend the local one-parameter law to real parameters by dividing any displacement into sufficiently small equal increments and composing. Two choices agree by common refinement, and the group law follows by taking the same subdivision for both displacements. These are commuting unitary maps on the Hilbert–Schmidt space. Simultaneous diagonalization gives continuous scalar characters $e^{i\omega s}$ and thus a differentiable group. Differentiating products and adjoints gives a star derivation $D$. With matrix units put $B=\sum_j D(E_{j1}) E_{1j}$. Applying the product rule to $E_{ab}E_{j1}$ gives $[B,E_{ab}]=D(E_{ab})$. Hence $B+B^\dagger$ is central. Removing a scalar gives $B=iH$ with $H$ Hermitian and traceless.

Consequently $P_x(s)=e^{isH}P_x(0)e^{-isH}$ and $`\sum_x\|[H,P_x]\|_F^2=1`$ by length normalization. Mixing gives uniqueness of this traceless generator. Conversely such an orbit with mixing admits the required transfers locally. The result reconstructs one law of translation of a family of questions. The assumption that starting points are interchangeable carries physical content. A finite list of measurements alone cannot verify continuous homogeneity.

## Does the record weight give this same flow?

Take a faithful normalized record weight $W(A)=\mathrm{tr}(\rho A)$ on the block. The cyclic twist is conjugation by $\rho$, since $W(P C)=W(C\rho P\rho^{-1})$. Its unitary flow uses $\rho^{iu}$. This is the finite version of a question in [Connes and Rovelli](https://arxiv.org/abs/gr-qc/9406019). For discussion of the interpretation of such a time parameter see [Chua](https://arxiv.org/abs/2407.18948).

Here is a finite test once $H$ and the block have been identified. Choose any finite mixing witness, write $P_j$ for all its labelled projections and let $G=e^{bH}$ for one real candidate rate $b$. Test

$$
 W(P_j C)= W(C G P_j G^{-1})
$$

for each $j$ and a linear basis of $n^2$ matrices $C$. These are complex return values. Access to them or equivalent tomography is extra information.

**The test passes exactly when** $\rho=G/\mathrm{tr}(G)$. Indeed by linearity and trace separation $\rho P_j=(G P_j G^{-1})\rho$, so $G^{-1}\rho$ commutes with the entire witness and is scalar. Normalization fixes it. The converse follows by cycling. Equivalently check $[\log\rho,P_j]=b[H,P_j]$ on this same set. The record flow then shifts the questions by $bu$. A flat weight gives $b=0$, which supplies no moving clock. The matrix implications, including separation by the trace pairing, are checked in Lean.

A single question can mislead. For Pauli matrices take $H=X/2$ and $\rho$ proportional to $\exp(H+0.4Z)$. At the starting $Z$ measurement the extra term commutes with both projections. The tangents agree there with $b=1$. At $s=\pi/2$ the projections measure $Y$ up to sign, and the extra term no longer commutes. No common rate works. Thus the positive record law and a freely movable family alone leave the clock identification open. A global physical flow or a universal speed would require more.
