# Can local constraints hide the compulsory fluctuation?

[Illustrated guide](Before-the-Pulse.pdf) · [First-tick proof](LocalTensor.md) · [Prepared and encoded states](Range.md) · [Finite checks](Sector.py) · [Output](Sector.txt)

A code can represent the same observable on opposite sides of the system. Could that freedom let a physical subspace reproduce the vacuum measurements? A Pauli observable represented far apart cannot fail to commute with a small probe confined near just one of those locations. This observation lets us factor the part of the controls which can carry the first response.

## 1. Precise claim

**[P]** Consider a periodic cube of side $L$ with finitely many qubits per cell. The physical space is the entire nonempty common $+1$ eigenspace of commuting signed Pauli strings. The strings can be long. A Pauli string is a tensor product of the identity and the three Pauli matrices. Use the six spatial ports, gradient $G$ and double difference $D$ of [LocalTensor](LocalTensor.md). Assume the following.

1. Each Hermitian probe $B_{ij}(x)$ is supported in a cube of radius $r$ at $x$ and preserves the space. A unitary tick maps the space onto itself. On the full array the Heisenberg tick enlarges support by at most $l$ cells per coordinate. Neither the tick nor the probes have to be Pauli operations.
2. For each elementary gradient, $B(G\xi)$ restricts to a scalar on the physical space. Outside that space the identity may fail. The stationary state is supported on the physical space.
3. The matched first-tick response **averaged over the origin** at each displacement in the 11-to-11 channel along axis 2 is $(2-2\cos\kappa)^2/8$. Translation symmetry suffices to replace the average by a single origin. No symmetry of the stabilizer generators is required.

Put $R=2r+l$. For the actual trace $T(x)=\sum_i B_{ii}(x)$ the conclusion is

```math
 L>\max(4R,4)\quad\Longrightarrow\quad
 \frac1{L^3}\sum_x \mathrm{Var}_\rho T(x)>0 .
```

The two-polarization vacuum of [Quiet](Quiet.md) has zero variance in this channel at every cell. No circuit preparing or decoding the allowed states is assumed here. For example, in a cube of side 128 with probe radius two, a zero-variance implementation of this kind must allow the tick to enlarge support by at least 28 cells. This is a necessary bound on range. It supplies no numerical lower bound on a nonzero variance.

## 2. Independent classes on the physical space

Write $P$ for the physical projector. It is the average over the signed stabilizer group, by expanding the product of commuting projectors for independent generators. If a Pauli anticommutes with some stabilizer, its compression $PXP$ is zero. All remaining Paulis preserve the space. Two such Hermitian Paulis represent the same class when their restrictions coincide up to sign. Distinct classes are linearly independent. Indeed $\mathrm{Tr}(PXY)=0$ unless $XY$ is a stabilizer up to phase, by the expansion of $P$ and the vanishing trace of every nonidentity Pauli. In the exceptional case the restrictions are proportional, and Hermiticity makes the proportionality real.

Expand each restricted input in these classes. Pick a signed representative $P_\alpha$ on the space for each nonscalar class. Let $f_{\alpha,i}(x)$ be its real coefficient in the input port $i$ at $x$. Write $Y_j(y)$ for the restriction of the evolved output at $y$, and put
$$
 g_{\alpha,j}(y)=i\langle[Y_j(y),P_\alpha]\rangle,\qquad
 \chi_{ji}(y,x)=\sum_\alpha g_{\alpha,j}(y) f_{\alpha,i}(x).
$$
Preserving the space makes the compressed commutator exact. The scalar class has zero commutator. The gradient conditions give zero coefficients on each nonscalar input class for a gradient. Suppose all trace variances vanish. By stationarity, each evolved trace also has zero variance, hence zero expected commutator against any physical operator by Cauchy–Schwarz. Thus each output profile $g$ annihilates gradients and has zero diagonal sum at each cell.

**Locality survives the constraint.** Whenever $f_{\alpha,i}(x)\ne0$ there is a representative of this class supported in the radius $r$ cube about $x$. It is one of the terms in the original Pauli expansion there, possibly with a sign. When $g_{\alpha,j}(y)\ne0$, the evolved output must fail to commute with that representative on the physical space. Its support lies within $r+l$ of $y$. Disjoint full operators preserving the space still commute on it. Thus for every pair of nonzero input and output entries in a single term,

```math
 \mathrm{dist}_\infty(x,y)\le R.
```

A class represented at widely separated sites drops out of the response if no output site lies within range of both. Its idle variance need not vanish.

## 3. Why the finite torus matters

Discard identically zero products and choose any nonzero input and output locations $x_0,y_0$ in each remaining term. Lift them to integer coordinates with separation at most $R$. Lift all input centres within $R$ of $y_0$ and all output centres within $R$ of $x_0$. Each individual gradient identity unwraps without collisions because $L>2(R+1)$. Every lifted difference $y-x$ has magnitude at most $3R$ per coordinate. Modulo $L$ its magnitude is at most $R$. Since $L>4R$, these are the same difference. This last step rules out a concealed shift of a full period when multiplying two profiles.

Now apply [Range, section 2](Range.md) to these finite profiles. On axis 2 the 11 input Fourier coefficient vanishes to at least second order. The zero diagonal sum gives the output a zero of at least third order. After averaging over origins the product sum is a Laurent polynomial of radius at most $R$ by the displacement bound. It vanishes through fourth order. The specified response is a polynomial of radius two with fourth coefficient $1/8$. They cannot agree at all $L$ samples since $L>2\max(R,2)$. This proves the claim.

## 4. Scope and checks

The proof applies more generally when the restricted input operators admit independent basis elements modulo scalars, each with a radius $r$ physical representative at **every** probe centre where its coefficient is nonzero. A general constraint can impose relations among many operators without identifying any pair. This basis property then needs a separate proof. If gradients vanish only on one prepared vector, or the kick is followed by a global projection, the assumptions may fail. The [passive energy bound](Passive.md) does not follow from the class argument.

[The finite calculation](Sector.py) checks signed representatives in repetition subspaces, first commutators and the unwrapping step. The small examples check ingredients. The general result is a written proof.

**More general constraints.** [QuietSpace](QuietSpace.md) treats commuting and interfering tests for the quiet controls. [Tolerance](Tolerance.md) allows uncertainty for bounded preparations. [Curl](Curl.md) distinguishes copying an effective observable from applying the same time weights to a local raw sensor. [Tides](Tides.md) gives the tidal interpretation.
