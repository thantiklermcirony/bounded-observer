[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Atlas/Mixer.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One tilted setting can reveal every shared qubit

[How the controls are certified](Reconstruction.md) · [Calculation](../../collection/Inside-Atlas/calibrate.py) · [Transcript](../../collection/Inside-Atlas/calibrate.txt)

Two Pauli strings can share a site and still commute. For instance $X\otimes X$ commutes with $Z\otimes Z$ because the two local minus signs cancel. How many settings does it take to expose every pair with shared support?

Here a setting is one fixed product of single-qubit rotations applied to the first string by conjugation. Both strings are unknown to the setting designer. The same menu must work for all pairs. A setting succeeds on a given pair if the rotated first string fails to commute with the second. We count the number of **axis settings**, ignoring harmless Pauli signs on individual strings. This count does not include preparations, repetitions, feedback, or trials over different pairs.

## 1. One setting with a sharp uniform guarantee

For $m$ qubits take the same rotation at every site. Up to an irrelevant phase its unitary is
$$
V=\frac{X+Y+Z}{\sqrt3}.
$$
It is a half-turn about the body diagonal of the Pauli axes. The axes here are coordinates for qubit controls. They carry no assumption about the geometry of physical space.

Let $A,B$ be two Pauli strings and write $V_m=V^{\otimes m}$. Use normalized trace and define

```math
p=\frac14\|[V_m A V_m^\dagger,B]\|_2^2,\qquad
\|C\|_2^2=2^{-m}\mathrm{Tr}(C^\dagger C).
```

Then disjoint strings give $p=0$, and for **every** pair sharing one or more sites,
$$
\boxed{p\ge16/81.}
$$
For $m\ge2$ no single product setting has a larger worst-pair guarantee.

**Lower bound.** The real rotation matrix has diagonal entries $-1/3$ and off-diagonal entries $2/3$. For a single shared site with input axis $a$ and comparison axis $b$, the normalized trace of the squared product of the two resulting Paulis is $2R_{ba}^2-1$. This follows from $(u\cdot\sigma)(v\cdot\sigma)=(u\cdot v)I+i(u\times v)\cdot\sigma$. Thus the trace factor is $-7/9$ or $-1/9$. Each unshared site contributes one. The full trace $F$ is their product and $p=(1-F)/2$. An odd positive number of overlaps gives $p>1/2$. For an even positive number, $F\le49/81$. Two matching axes on exactly two shared sites attain $p=16/81$.

**Optimality.** Any real orthogonal three by three matrix has an entry of modulus at most $1/3$. Here is a short argument. If an entry is zero the claim holds. Otherwise flip columns so that the first row is positive. Flip the other two rows as necessary so that each has exactly one negative entry, possible by orthogonality to the first row. Their negatives must be in different columns, since identical sign patterns have strictly positive inner product. Flip the remaining all-positive column and both lower rows. Every row and column now has a single negative. Permute to put the negatives on the diagonal. Write the diagonal as $-a,-b,-c$ and every other entry as positive. The cofactor of entry $(1,2)$ is positive. Since the cofactor matrix of an orthogonal matrix equals the matrix times its determinant, that determinant is $+1$. A real three-dimensional rotation has trace at least $-1$. Thus $a+b+c\le1$, proving the claim.

Now allow different rotations on every site. At two chosen sites use axes giving entries of modulus at most $1/3$ for their respective rotations. The corresponding trace factors are each at most $-7/9$. All other sites can be empty. Their product gives $p\le16/81$ as required. For background on the matrix extremum see [Jaming and Matolcsi](https://arxiv.org/abs/1505.03668). The two-site argument concerns a specific product-control test.

## 2. Exactly $2m$ settings if only axis permutations are allowed

Suppose every local rotation sends each Pauli axis to a signed Pauli axis, as for single-qubit Cliffords. At least $2m$ product settings are necessary and sufficient.

Ignore signs and represent each string by $2m$ binary labels, with the local identity at $(0,0)$ and the three axes the other three vectors. Two strings anticommute when their alternating pairing $`\sum_i(x_i z'_i+z_i x'_i)`$ is one modulo two. This pairing is nondegenerate.

For necessity fix a string acting at every site. Fewer than $2m$ images leave a nonzero string orthogonal to all of them for this pairing. It shares at least one site with the original string, yet escapes every test.

For sufficiency use the two cyclic axis permutations at each site in turn, fixing all other sites. For a given string the two images obtained at an occupied site add modulo two to just the original single-site label there, with all other sites zero. The span therefore contains those single-site labels and their sum, the original string. Adding the original string to a rotated image supplies a second independent label at its changed site. Hence the images span every label supported inside the original support. A string touching this support must anticommute with at least one image. To include identity among the $2m$ settings, compose every output with the inverse of one chosen setting. This preserves each supported subspace and the argument still holds.

The [calculation](../../collection/Inside-Atlas/calibrate.txt) checks these spans on all 21,844 input strings for one through seven sites. With the tilted gate, adding identity as a separate setting gives the idle option needed in the graph theorem. The optimality claims concern detecting overlaps, with no idle requirement on the one-setting optimum.

## 3. Beyond Pauli strings

A coherent sum of many strings can have cancellations. Expand arbitrary operators $A=\sum_j a_j P_j$, $B=\sum_k b_k P_k$. Independently choose uniform Pauli strings $S,T$. Use the change $C=T^\dagger V_m S$ on $A$. Then

```math
\mathbb E_{S,T}\frac14\|[C A C^\dagger,B]\|_2^2
=\sum_{j,k}|a_j|^2|b_k|^2 p_{jk}
\ \ge\ \frac{16}{81}
\sum_{j,k:\,\mathrm{supp}(P_j)\cap\mathrm{supp}(P_k)\ne\varnothing}|a_j|^2|b_k|^2 .
```

Move $T$ to the other side by conjugating the entire commutator. The two independent Pauli changes multiply coefficients by signs. Distinct labels have zero mean sign product, since on any differing site exactly half the local signs agree. All cross terms thus vanish in expectation. This proves the estimate. In particular, a shared site with positive coefficient weight forces **some** permitted setting to reveal a conflict. The expectation can be arbitrarily small for a pair whose overlap weight is tiny.

The [Lean proof](../../collection/Inside-Atlas/CrossTest.lean#L36) establishes the existence statement for any kit passing the finite calibration, including other bases with suitable phases. The $16/81$ bound, the menu sizes and the averaged formula are analytical. The numerical check tests 32 pairs of dense two-qubit operators over all 256 pairs of signs. One tilted axis setting still allows many possible sign choices.

## 4. Recovering the same map in different coordinates

The simulation conjugates every word, the mixer and the tick by a common dense unitary, shuffles the 64 basis labels and independently permutes the nine primitive labels. Only the identities of the primitive operations within that shuffled list are retained. It computes conflicts, components, phase tests, the full Gram table and the arrows in both time directions. The known site ordering is used only to score the result, up to relabelling.

All twelve runs recovered the three sites and the nine directed entries including self-influence. A sign-only menu failed calibration. These are generated examples testing the mathematical construction. The invariance of all loop values under simultaneous conjugation already follows by cyclicity of trace.
