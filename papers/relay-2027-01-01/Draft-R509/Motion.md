# From comparison records to joint physics and motion

[Reconstruction](Reconstruction.md) · [Experiment](Experiment.md) · [Formal scope](Kernels.md)

We identify exactly which conclusions survive when the coordinates of the observer's records are changed. The conclusions below concern a reconstructed sector with the full closed quantum state cone. For a two-level sector this needs its own check, such as four available pure directions surrounding the center.

## 1. A trace law and what it leaves ambiguous

On the record space the signed overlap is the trace pairing. A change of matrix representation preserving the weight and the product preserves squares in both directions. Squares of Hermitian matrices are precisely the positive matrices. Hence the change permutes pure states and preserves their transition probabilities. By [Wigner's theorem](https://arxiv.org/abs/1407.0527) it is unitary conjugation or unitary conjugation after a transpose. Linear extension from pure projectors suffices.

In one such representation attach its Hermitian matrix to each record letter. Multiply matrices in order for concatenated histories, use adjoints for reversal, and take
$$
W(x_1\cdots x_s)=\mathrm{Tr}(X_1\cdots X_s).
$$
This satisfies the [founding One Law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) by its finite trace equivalence. The empty return is $m$. A change of representation leaves every return unchanged or complex conjugates every return together. For three Hermitian letters the sign data give the real part by $\mathrm{Tr}((X_1\circ X_2)X_3)$. A non-real ordered return has no absolute handedness in the comparison data.

This construction runs in the opposite direction to the starting equivalence. Comparison data satisfying the algebra tests yield a trace law on **constructed record words**. It does not prove that a historical physical loop is a product of state matrices, or that positivity of the traveller counts follows from the mere existence of observers. In particular a normalized state-weighted return should not be substituted for this whole trace.

## 2. Motion as a further measurement

Insert a repeatable trace-preserving linear operation $T$ before the final comparison with a probe $v_j$. The entries $B_{ij}=G(Tv_i,v_j)$ determine the coefficients of $Tv_i$ by the same Gram inversion as before. This also works with signed trees because the operation is applied uniformly to the branch outputs. A device with access to the physical preparation history may fail to descend to that linear map. Agreement on a basis cannot establish history independence.

Suppose a reversible family preserves the measured overlap and acts bijectively on the closed state set. Then by the same pure-ray argument each operation is unitary or antiunitary on rays. A continuous path from identity cannot change type for $m\ge2$. The two sets of transformations are disjoint compact sets, distinguished for instance by a non-real triple product. For a differentiable one-parameter group the generator on Hermitian matrices is therefore
$$
L(X)=-i[H,X]
$$
for a Hermitian $H$. Here the unit of the parameter is specified separately. To see the generator form, extend the unitary actions complex-linearly to matrix automorphisms. Differentiation gives a star derivation. With matrix units $E_{ij}$ set $K=\sum_i L(E_{i1})E_{1i}$. The product rule applied to $E_{ab}E_{i1}$ gives $[K,E_{ab}]=L(E_{ab})$. Preservation of adjoints makes $K+K^\dagger$ central, so subtract its half and write the remainder as $-iH$.

If $L$ is measured, $H$ is determined up to a scalar matrix in this representation. Transposing the chart changes $H$ to $-H^T$ up to that scalar. A single time step need not determine a unique continuous generator. The comparison law admits both static and nontrivial dynamics. No measured Hamiltonian, universal time scale or preferred motion has been derived here.

## 3. One test for composing two record spaces

Assume two reconstructed local sectors of sizes $m,n\ge2$ and a reconstructed joint complex matrix sector. Assume independent product preparation gives a bilinear map $B(X,Y)$ to joint records, takes densities to densities, and is well-defined on the local operational equivalence classes. Require the observed **factorization of one comparison** on independent pairs,
$$
G_{AB}(B(X,Y), B(X',Y'))=G_A(X,X')G_B(Y,Y').
$$
Each factor is a mean sign. It suffices to check the identity on bases under the above bilinearity assumption. This tests probabilities. It does not equate the retained operations.

The products of two orthonormal lists of pure axis labels go to mutually orthogonal rank-one projectors, since their trace and squared Hilbert–Schmidt norm are one and all cross pairings vanish. Write $Q$ for their sum. Every pure product also gives a ray with expectation one against $Q$ by summing over the axis labels. Thus **all products occupy a sector of size $mn$**, even if the joint carrier is larger. The product span has exactly $(mn)^2$ real dimensions by the Gram identity, filling the Hermitian matrices on $Q$.

In suitable joint coordinates the product map is $X\otimes Y$ up to a separate choice of transpose for each input. This is the isometric step of the project's [composite argument](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/COMPOSITES.md). For completeness, fix either input pure. The other pure rays map into the span of the corresponding orthogonal axis outputs by the same sum argument. Wigner's theorem identifies the slice. Its orientation varies continuously on the connected space of fixed input rays, so cannot switch between the two types. Choose transposes to make both types unitary.

A joint unitary can now put all slices for first-coordinate basis labels in the form $D_i\otimes Y$, since their ranges are orthogonal. For fixed second pure ray $P$ the first slice must then send $E_{ij}$ to $c_{ij}(P) E_{ij}\otimes P$ after complex extension, with coefficients coming from diagonal phases. In the second slot we have a linear map taking each pure $P$ to $c_{ij}(P)P$. Each coefficient is therefore an eigenvalue of one fixed finite linear map and varies continuously on a connected set. It is constant. One diagonal unitary absorbs the phases. This proves the assertion without requiring three mutually perpendicular vectors in a two-level space.

The joint comparison formula preserves support on $Q$. With the ability to mix, to condition and to reuse this comparison, the product inputs already span that sector. The [two-plane argument](Reconstruction.md#4-which-matrices-can-actually-be-prepared) gives **every density on that sector in closure**, including entangled inputs. Merely reading both local signs separately does not implement this rule. The experiment below isolates precisely that distinction.

## 4. When positivity must be complete

Consider a local map $T$ with positive trace-preserving joint implementation that agrees on the spanning product records with $B(X,Y)\mapsto B(TX,Y)$. Then it acts as $`T'\otimes\mathrm{id}_n`$ throughout the generated sector, where $T'$ is $T$ or transpose composed with $T$ on both sides. If $n\ge m$, test the projector of $\sum_{j=1}^m e_j\otimes e_j$ up to normalization. Its positive image has blocks $T'(E_{ij})$. Factoring this block matrix as a sum of outer products and reshaping the vectors gives a Kraus representation. Conjugating every Kraus matrix undoes the local transpose convention. Thus $T$ is completely positive.

This route derives the needed joint states from products and an effective comparison rule. It still assumes an actual local operation alongside an undisturbed spectator, enough spectator dimension, compatible product preparation and continuity on the closed sector. The [two procedures with the same sign](Experiment.md) show why an equality of probabilities cannot replace an assumption about returned systems.
