# From interchangeable records to interacting quantum bits

**R78 · Daniel John Murray · Bounded Observer programme · Working paper**  
[Guide](../README.md) · [Algebra in Lean](Record.lean) · [Compiler](Lean-log.txt) · [Control tolerances](Bounds.md) · [Check](check.py) · [Results](results.txt) · [Two meters](../Parity/README.md)

A detector records two signs. A colleague can keep either sign or their product. Suppose a reversible change to the system **before** the detector acts lets us exchange the roles of those three readings. What does that imply about the device? Would a record with three or four signs work as well?

In the model below, **two signs are the only width compatible with a reversible interaction**. Three independent means describe a ball. Their symmetry calibrates a signed response. The space describes preparations. A conclusion about physical space would need a further identification.

## 1. Operational assumptions

Use a fixed list of $m=2^k$ possible words. The width $k$ is initially unknown. These premises concern a proposed elementary device.

1. **One complete record.** Probabilities of the $m$ words for a fixed readout determine a state. Preparations mix affinely. Probabilities, unnormalized outcome maps and deterministic operations preserve mixtures. A reversible gate has a deterministic allowed inverse. At least two states differ. The readout may be noisy. Other tests include one binary test distinguishing two preparations with certainty.
2. **Reversible encoding.** All even permutations of the words are realizable by reversible changes of preparation probabilities. It suffices to lift generators such as three-cycles. A new name in a file is insufficient. The transformed device must be ready for any next operation. On the space of differences of preparations one further reversible operation $B$ satisfies
$$
0<(m-1)-\mathrm{tr}(B)<1/8 .
$$
This open interval tests a linear map. No continuous family, angles or distance between states has been stipulated.
3. **Composition.** Identical devices admit independent product preparations and local tests, no signalling by the remote test choice, and tomography by joint statistics of local tests. This tomography holds for every finite register. Operationally equivalent preparations, effects and transformations remain interchangeable in larger circuits. Each local operation, including an individual measurement outcome, acts by its linear extension tensored with identity on idle systems. The same gate is available on every ordered choice of input devices. Allow composition, randomization, conditioning and discarding. Use closures of attainable states and gates throughout.
4. **A meeting that matters.** Some reversible operation on two devices turns a product preparation into a nonproduct. The operation is reversible on the pair itself. It can be an isolated gate.

**Conclusion.** Four words, a three-dimensional ball of normalized states up to scale, and ordinary complex qubit dynamics on finite collections follow. The conclusion about continuous groups concerns arbitrary approximation. Global complex conjugation remains a convention. A particular Hamiltonian and the interpretation as a gravity response remain open.

## 2. Why a round state space appears

With two words the nondegenerate interval admits just identity and reflection, neither satisfying the trace window. One word cannot distinguish states. Hence $m=4$ or $m\ge8$.

Write $`V=\{v:\sum_i v_i=0\}`$. Average any state over even permutations to get the uniform word $u$. The centered record spans $V$. Indeed for any nonzero deviation $w$, the average of $\sigma ww^T\sigma^T$ over even permutations has constant diagonal and constant off-diagonal entries by double transitivity. It kills the constant vector and has positive trace. Hence it is positive definite on $V$. Convexity gives nonempty relative interior.

Reversible operations are affine by preservation of mixtures. By change of variables they preserve the centroid of the convex body, which is $u$ by symmetry. Its covariance for uniform volume is a positive multiple of the identity on $V$ by the same averaging argument. Reversible maps preserve this covariance, hence are orthogonal on differences in the standard word coordinates. Uniform volume is a proof device. No distribution over preparations was assumed.

### How one finite motion supplies all rotations

Represent a skew operator on $V$ by a skew matrix $A$ killing the constant vector. If all oriented sums $A_{ij}+A_{jl}+A_{li}$ vanish, the entries are potential differences. Zero row sums then force zero. Choose a triangle of nonzero sum. Average over the cyclic permutations of that triangle and independently over even permutations of its complement. The latter has size one or at least five. Its interior block vanishes by skew symmetry and double transitivity when nontrivial. The cross entries are constant and vanish by the row sums on the triangle. A nonzero triangle circulation remains. Its even-permutation conjugates span all such circulations, up to sign. Those involving a fixed vertex form a basis, as seen by matching the entries away from that vertex. Thus the conjugates of **any nonzero skew operator** span the full skew algebra.

The squared Frobenius distance of $B$ from the identity is $2((m-1)-\mathrm{tr}B)$. The operator distance $\delta$ is below $1/2$. Its skew part is nonzero since the only symmetric orthogonal map that close to identity is identity. Some conjugate $C=\sigma B\sigma^{-1}$ must fail to commute with $B$. Otherwise the conjugates commute pairwise, and so do their skew parts, since transposes are inverses. This contradicts the spanning fact in dimension at least three. The commutator gives a new nonidentity operation with

```math
\|BCB^{-1}C^{-1}-I\|=\|BC-CB\|\le2\delta^2<\delta .
```

Repeat. Distances go to zero at least as fast as the iterates of $x\mapsto2x^2$. A subsequence of the differences from identity divided by their distances converges to a nonzero skew generator $L$ by compactness and orthogonality. Taking powers with integer exponents nearest $t/\delta$ along that subsequence gives $\exp(tL)$ in the limit. This follows from the logarithm series near identity. The quadratic remainder times the exponent tends to zero.

Conjugation gives a spanning set of generators. Products of their small flows approximate the exponential of any linear combination by the matrix product formula. Thus the closure contains every rotation of $V$. A closed convex rotation-invariant body is a ball. There was no metric assumption about an external space.

**A measurable version.** Pick $m$ affinely independent preparations, repeat the readout before and after the gate, and solve for its matrix on differences. Use interval inversion if the preparation table is uncertain. At four words a rotation with cosine $24/25$ has trace deficit $2/25$. The trace bound can be widened to $1/4$ since the absence of eigenvalue $-1$ pairs every nonzero displacement with a conjugate of the same size, giving $\delta^2\le(m-1)-\mathrm{tr}(B)$. The structural premises still matter. A dissipative operation can have exactly that trace.

## 3. Why a single correlating gate is enough

Normalize the ball to radius one, $d=m-1$. A binary probability is $c+v\cdot x$ with $`\|v\|\le\min(c,1-c)`$. A perfect distinction forces $`c=\|v\|=1/2`$ and antipodal tested states. Rotations supply every sharp axis. By product tomography joint states have coordinates $(1,x,y,T)$ with product $(1,x,y,xy^T)$. Local sharp tests give
$$
p(++|a,b)=\tfrac14(1+a\cdot x+b\cdot y+a^TTb),\qquad |a|=|b|=1.
$$
This follows by expanding product effects in a spanning set of local tests. A unit marginal forces a product. Measuring an axis on the other side decomposes the extreme marginal into conditional states. All positive-weight states must coincide. Product tomography gives the claim.

The reversible pair group has compact closure by the same convex-body argument. Products span the affine space. The centroid is fixed by all independent rotations, so $x=y=T=0$ there. Suppose the identity component consisted just of independent rotations. Conjugation by any isolated gate would permute the two simple rotation Lie algebras. Here $d=3$ or $d\ge7$. To see simplicity directly, diagonal sign rotations with an even number of minus signs act by distinct characters on coordinate planes. Two subsets give the same character precisely when equal or complementary. Averaging a nonzero ideal with these characters isolates a plane, and rotations give all planes. Ideals are invariant under exponentials by the bracket series. In the direct sum each minimal nonzero ideal must be one factor, by bracketing with that factor.

After a possible swap, the gate preserves the subspace fixed by the second rotation group and the subspace fixed by the first. These are the two marginal spaces. The correlation block is the common kernel of the two group averages, so is also preserved. Each output marginal depends only on its own input marginal. Each marginal map and its inverse preserve the whole ball and so are orthogonal. Pure products go to products by the unit-marginal property. Since they span, that same product transformation acts on all products. This contradicts premise 4. A continuous interaction in the closure follows even from one correlating reversible gate.

## 4. The dimension test at a forbidden outcome

This is a two-device route to the ball-interaction restriction established in prior work below. Use the Lie algebra of the closed matrix group. At a pure product take the derivative $(X,Y,U)$ of $(x,y,T)$. The outcomes with first axis $-x$ have probability zero for every second axis. Their derivatives vanish since the flow exists in both directions. Repeat on the other side. This gives
$$
x\cdot X=y\cdot Y=0,\qquad X=Uy,\quad Y=U^Tx.
$$
In the block coordinates $x,y,T$ the generator is skew relative to positive scalar weights on each block. Indeed the covariance is block scalar by independent rotations. One can check this using sign flips and signed permutations. In particular the three diagonal blocks are skew in ordinary coordinates.

Write $X=A x+B y+\sum_j y_j L_j x$. Varying the signs of $x,y$ separately in $x\cdot X=0$ gives $B=0$ and skew $L_j$. Likewise $Y=C y+\sum_i x_i R_i y$ with skew $R_i$. Subtract the local generators $A,C$ including their action on $T$. In $X=Uy$ and $Y=U^Tx$ separate terms odd and even in each variable. The remaining action on arbitrary coordinates is

```math
X=\sum_j L_j T_{:j},\quad Y=\sum_i R_i (T_{i:})^T,\quad
U_{ij}=(L_j x)_i+(R_i y)_j+W(T)_{ij}.
```

The equations also require $W(xy^T)y=0$ and $W(xy^T)^T x=0$. Polarization makes $W_{ij,kl}$ antisymmetric in $j,l$ and in $i,k$. Thus it is symmetric under interchanging the pairs, contrary to skewness unless $W=0$.

**A one-sided generator is impossible.** If all $R_i$ vanish then $y$ is fixed throughout the flow. Choose pure $y=e_l$ and pure $x$ with $L_j x\ne0$ for some $j\ne l$. The unit marginal forces the product throughout. Its column $j$ must stay zero, while its derivative is $L_j x$. The same reasoning applies with sides reversed.

Conjugate by diagonal sign rotations on each side. A coefficient in plane $a,b$ of $L_c$ gets character $\epsilon_a\epsilon_b\eta_c$. In plane $p,q$ of $R_i$ it gets $\epsilon_i\eta_p\eta_q$. Average against the character of a nonzero coefficient. The result is again an allowed generator since the Lie algebra is a vector space. When $d\ge7$ a pair character can never equal a singleton character. This isolates a forbidden one-sided generator. **Only $d=3$, hence four words, survives.** In that dimension the character of a plane equals that of its complementary axis.

## 5. From the surviving pair to complex dynamics

Choose a common orientation in three dimensions. After character averaging and local rotations only $L_3=\alpha(e_3\times\cdot)$ and $R_3=\beta(e_3\times\cdot)$ need be present. The reversed ordered pair gives coefficients $(\beta,\alpha)$. Linear combinations isolate $(\alpha^2-\beta^2,0)$, so $\beta=\pm\alpha\ne0$. Different signs for different axis choices would also isolate a forbidden generator after rotating axes to match.

Use Pauli matrices as a coordinate basis, writing the normalized local state as $(I+x\cdot\sigma)/2$. On a pair expand in their products with coefficients $(1,x,y,T)/4$. This is a change of coordinates. Positivity of the joint **matrix** has yet to be proved. For equal coefficients the displayed generator is exactly the commutator action of $`\alpha\,\sigma_3\otimes\sigma_3/2`$ with the conventional factor $-i$, by multiplying Pauli matrices. Rotations give all axes. Opposite signs give the same group conjugated by partial transpose on one site, since a reflection reverses the cross product on that site. The conjugated group is identical whichever site is transposed, by global conjugation.

To exclude opposite signs, use three identical devices. Conjugate the description by transposition on site 1 only. Ordinary two-site unitary channels are then available on 12 and 13. They include swaps, so ordinary unitaries are also available on 23. But the opposite-sign generators on 23 survive this change of coordinates. Subtract to get a one-sided generator. The synthesized channel acts as identity on site 1 tensored with the desired unitary channel on 23. Prepare and discard site 1 to implement this pair channel and its inverse. This contradicts the product argument. Equivalently, the ordinary 23 action synthesized this way is unchanged when the coordinate change on site 1 is undone.

The surviving interactions with local rotations generate every traceless Pauli string. Extend a string by commuting with a two-site generator that overlaps it on one noncommuting axis and introduces the new site. Local rotations supply the desired axes. Exponentiation gives all unitary channels in the closure. Pure products and their unitary images give all pure states, hence all density matrices by mixing. A proposed additional state with a negative eigenvalue would assign negative probability to a sharp product test after rotating its eigenvector to a product. Effects must be positive and bounded by identity by testing on pure states. A map acting on part of arbitrary larger systems must be completely positive. Finite auxiliary systems, unitary dilations, projective tests and discarding realize the converse for quantum channels and measurements. These statements refer to finite registers and arbitrary approximation.

## 6. What becomes of the signed response?

Write the four words as $(s,t)$ with two signs. The three nonconstant balanced contrasts are the means of $s,t,st$, up to relabelling and sign. They form orthogonal linear coordinates of equal scale in probability space by the four-row Hadamard identity. The ball above therefore gives a common radius $q>0$ in these coordinates. With $Z$ along the first axis and $X$ along the second, set $Y=-iZX$. Up to $\eta=\pm1$ the four effects have to be

```math
E_{st}=\tfrac14(I+s q Z +t q X+st\,\eta q Y).
```

Positivity gives $q\le1/\sqrt3$. No optimality criterion or perfect contrast of the four-word detector was assumed. A sharper auxiliary binary test was required.

Suppose specifically that $s$ is the output of a binary instrument and $t$ a sharp final $X$ test. Write $`D^*`$ for the difference of the two adjoint outcome maps. Then $`D^*(I)=qZ`$ and $`D^*(X)=\eta qY`$. Thus the **terminal** phase-to-signal ratio has unit magnitude. In this argument reversible encodings replace the equal-priority optimization in [Terminal](../Terminal/README.md). Neither premise is a consequence of having little memory.

If the signed map also commutes with rotations about $Z$ on input and output, a quarter turn gives $`D^*(Y)=-\eta q X`$. If the same meter preserves the two sharp $Z$ preparations on average, each nonzero branch preserves them separately by extremality. In a Kraus representation every Kraus matrix must then be diagonal. This already implies the rotation covariance, so preservation alone suffices here. Consequently $`D^*(Z)=ZD^*(I)=q I`$ and on every Hermitian price

```math
D^*(H)=q\left(\frac{ZH+HZ}{2}-\frac{i\eta}{2}[Z,H]\right).
```

Those additional conditions suffice. A separate, less restrictive empirical route for the ideal three-level example is in [Reuse](../Reuse/README.md). Preserving sharp $Z$ can require a resource absent from a finite energy ladder with energy along $X$.

**Existence and failure.** On a degenerate logical doublet choose $q=1/\sqrt3$, $F_s=(I+s qZ)/2$, and Kraus operators
$$
K_s=\exp(i s\eta\pi Z/8)\sqrt{F_s}.
$$
Indeed $K_s^\dagger X K_s=\sqrt{1-q^2}(X+s\eta Y)/(2\sqrt2)$. The instrument realizes the four effects and the whole signed law. For smaller positive $q$ use the same formula for $F_s,K_s$ and follow the operation by dephasing in $Z$ with coherence multiplier $\sqrt2 q/\sqrt{1-q^2}$. The multiplier lies in $[0,1]$ and reduces the two transverse coefficients to $q$ while leaving the longitudinal one unchanged. Now consider a different test. Postcompose the original instrument with full dephasing in $X$. Every word probability survives for every preparation. The signed response on $Z$ vanishes. This is an exact counterexample to concluding the entire instrument from the terminal record.

**A check on the encodings themselves.** For a detector with contrasts $aZ,vX,bY$, unequal nonzero magnitudes cannot give the same ball in the three word coordinates. An operation cycling the three answers would stretch at least one accessible radius. Check which permutations can actually be performed on the specified hardware. An unrestricted change to the output labels gives no such constraint.

## 7. Relation to earlier work and what to try to break

The [earlier route via exchange](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/THE_ONE_LAW.md) starts with complex return weights and yields finite matrix records, allowing classical examples. The route here trades those inputs for operational assumptions on words, reversibility, perfect distinguishability and composition. A quantum register realizes both descriptions once its gates are assigned to journeys. This paper does not prove that the exchange rule forces the extra inputs.

The continuous ball-interaction restriction has established precedents. See [Masanes, Müller, Pérez-García and Augusiak](https://arxiv.org/abs/1111.4060) and [Krumm and Müller, Theorem 1](https://arxiv.org/abs/1804.05736). The composition step and exclusion of partial transpose on three devices closely follow the strategy of [de la Torre, Masanes, Short and Müller, Theorems 1 and 2](https://arxiv.org/abs/1110.5482). The point to check here is how **word permutations, one small gate and a discrete meeting** supply the geometry and continuous actions those arguments use. No priority claim is made.

- A classical simplex has all relabellings and classical reversible gates can correlate two mixed inputs. It fails the small reversible step.
- A ball in seven dimensions with the eight word coordinates scaled to fit the simplex allows all local rotations and sharp tests. Restricting joint gates to local rotations and swaps loses the meeting.
- Two ordinary qubits read with a product of two complete four-word detectors have sixteen words. They do not admit every even relabelling as a reversible preparation change. For example a three-cycle can change the overlap between effects. The elementary-device premise cannot be silently applied to a composite.
- A hidden memory might make the word probabilities incomplete. [Reuse](../Reuse/README.md) shows why even several accurate passes can miss a different physical carrier. The next practical test is to lift the three-cycle on the same apparatus and check it again after an intervention previously excluded from calibration.

[Lean](Record.lean) covers selected algebraic steps. Compactness, matrix group arguments, the dimension and composition proof, and the physical interpretation are written mathematics. [The checks](check.py) exercise the finite examples and obstruction. They do not prove the general theorem or the assumptions of nature.
