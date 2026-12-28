# Which follow-up channels can pass every turn?

**Daniel John Murray · R310 · Paper argument**

[Guide](README.md) · [Why there is one channel](Origin.md) · [Projection proofs](Instrument.lean) · [Calculations](channel.py)

Suppose the three displacement questions reach the R300 optimum and [the common preparation experiment](Origin.md) is available. The spin is the entire four-state carrier between readings. Each fresh recorded flight has operations $T(P_{is}\rho P_{is})$ with one common quantum channel $T$. This leaves room for outright erasure. Two operational ways of checking a further premise allow the direction records to exclude **every** nonunitary channel in this class.

## First check the blank transport

**Delayed question.** In another run, send the written spin through one all-uniform flight with no question. Only after the flight, choose one letter uniformly and try to recover it from this spin alone. Allow a different final reader. Reaching the original optimum again forces $T(I)=I$.

Let $D_i$ be the three Hermitian answer contractions after the delay. The effective answers on the original writer are $`T^*(D_i)`$. With the calibrated output states $\rho_x=(I+\sum x_i A_i/\sqrt3)/4$, each bias is $`\tau(A_i T^*(D_i))/\sqrt3`$ where $\tau=\mathrm{Tr}/4$. Each trace is at most one. At equality $`T^*(D_i)=A_i`$ by equality in Cauchy–Schwarz and contraction. Write $J$ for a Stinespring isometry of $T$. On either sign space the expectation of the corresponding contraction is extremal. Thus

$$
 (D_i\otimes I)J=J A_i,\qquad D_i K_\ell=K_\ell A_i
$$

for every Kraus block $K_\ell$. Each nonzero restriction of $K_\ell$ to a sector of $\Omega=iA_1A_2A_3$ identifies an irreducible two-dimensional representation on its range. Indeed $K_\ell^\dagger K_\ell$ commutes with all three readers, hence is scalar on each sector. Each sector must appear, since $\sum_\ell K_\ell^\dagger K_\ell=I$. The two ranges are orthogonal because they reduce the Hermitian $D_i$ and are inequivalent. There are only four dimensions. In suitable output frames the only intertwiners are therefore scalar on each sector. With $Q_\pm=(I\pm\Omega)/2$,

$$
 K_\ell=U(c_{\ell+}Q_+ + c_{\ell-}Q_-),\qquad
 \sum_\ell |c_{\ell\pm}|^2=1 .
$$

This gives $T(I)=I$. It identifies the remaining possible loss as dephasing between the two sectors, with arbitrary complex multiplier of modulus at most one, followed by a unitary $U$. Complete loss of that coherence passes this delayed memory test exactly. The permission to change the reader matters. Forcing the very same answers on the next tick would preclude the rotation we seek.

**Exchange alternative.** Two independent outputs $\sigma=T(I/4)$ have mean swap $\mathrm{Tr}(\sigma^2)$. Its minimum $1/4$ occurs only for $I/4$, since the excess equals $\mathrm{Tr}[(\sigma-I/4)^2]$. This is invariant under a common change of basis. Independence of the copies and implementation of the swap are real requirements. The rest of the proof needs only unitality, however obtained.

## Straight readings, turns and loss

Start with the uniformly mixed spin. Let $a_i$ be the mean product of two signs for $i,i$. For $i,j,i$ record the middle sign but omit it from the product. Call the mean $C_{ij}$. Define

```math
 F_i=T(A_i),\quad B_i=T^*(A_i),\quad
 D_j^{\rm pin}(X)=\tfrac12(X+A_j X A_j).
```

Denote this last orthogonal projection by $D$ for the chosen $j$. In normalized Hilbert–Schmidt inner product the signed first state is $F_i/4$. Summing recorded middle outcomes acts by $TD$. The final measurement has signed effect $A_i$. Consequently for $j\ne i$,

$$
 a_i=\langle F_i,A_i\rangle=\langle A_i,B_i\rangle,\qquad
 C_{ij}=\langle D f_i,D b_i\rangle,\qquad
 f_i=F_i-a_i A_i,\quad b_i=B_i-a_i A_i .
$$

Here $D A_i=0$. Unitality and positivity make both $F_i$ and $B_i$ Hermitian contractions. Both residuals have squared norm at most $L_i=1-a_i^2$. Expanding squares gives

```math
 \begin{aligned}
 2(L_i+C_{ij})={}&(1-\|F_i\|_2^2)+(1-\|B_i\|_2^2)\\
 &+\|f_i-Df_i\|_2^2+\|b_i-Db_i\|_2^2+\|Df_i+Db_i\|_2^2.
 \end{aligned}
```

The first two nonnegative terms are losses invisible in a model that assumes a unitary from the outset. Equality at the lower bound forces both to vanish. [Lean](Instrument.lean) proves the abstract splitting, lower bound, equality and finite-error estimates. It leaves the identification of a physical channel with those hypotheses to the argument here.

## A common rotation follows even without assuming equal straight scores

Suppose all six turns reach their lower bounds. Suppose $`0<a_i<1`$ for all three axes. The signs here describe persistence at short times. **Neither equality of the three measured straight correlations nor a noiseless spin update is required as an input.**

By faithfulness of the trace all $F_i,B_i$ square to identity. For a unital completely positive map $S$ taking a Hermitian involution $M$ to another involution, $S$ preserves products with $M$ on either side. Indeed for an isometry $J$ with $S(X)=J^\dagger(X\otimes I)J$, the squared defect of $(M\otimes I)J-J S(M)$ is $I-S(M)^2=0$. This proves the product rule directly. Thus the $F_i$ anticommute in pairs, as do the $B_i$.

Equality gives $F_i=a_i A_i+s_i X_i$ and $B_i=a_i A_i-s_i X_i$, where $s_i=\sqrt{1-a_i^2}$ and $X_i$ commutes with every other $A_j$. Subtract and add the two square identities to find $`\{X_i,A_i\}=0`$ and $X_i^2=I$. Put $H_i=X_i A_i$. Each is an anti-Hermitian unitary anticommuting with all three readers. Subtract the two anticommutator equations for $i,j$ and multiply on the right by $A_j A_i$. This gives

$$
 s_i a_j H_i=a_i s_j H_j.
$$

Taking norms and using strict positivity forces $a_i=a_j$ since $a/\sqrt{1-a^2}$ is strictly increasing. All $H_i$ coincide. Call the common values $a,s,H$. The same reasoning works if all $a_i$ are negative and strictly greater than $-1$. If the signs differ, only equality of magnitudes follows from this step.

## Why no unobserved dephasing survives

The map $T$ also sends $B_i$ to $A_i$. The trace pairing $`\langle A_i,T(B_i)\rangle=\|B_i\|_2^2=1`$ and the norm cap imply equality. Choose $`0<t<\pi/2`$ by $a=\cos(2t)$ and let $V=\exp(tH)$. Then

$$
 V A_i V^\dagger=F_i,\qquad V B_i V^\dagger=A_i .
$$

Thus $`S=\mathrm{Ad}_{V^\dagger}\circ T`$ fixes all $A_i$ and $B_i$. By the product rule it fixes their algebra, which contains $H=(aA_i-B_i)A_i/s$. The $A_i$ generate the two full two-dimensional blocks, with their separate projectors supplied by $\Omega$. Since $H$ exchanges those blocks unitarily, the algebra includes all cross-block matrix units too. Hence $S$ is identity on the full matrix space. This conclusion is valid on entangled inputs. The only freedom in the generator for a fixed orientation of the readers is a change of relative frame between the two sectors. Indeed two such exchanges differ by scalar phases on each irreducible block and their anti-Hermitian squares fix the product of the phases.

Conversely $`T=\mathrm{Ad}_V`$ of that form gives $F_i-a A_i=s H A_i=-(B_i-a A_i)$. This matrix commutes with the other two readers. Each of the five losses vanishes. It passes the delayed question test with a rotated final reader.

## Boundary cases

* **No change of sign.** The identity and total dephasing between the two $\Omega$ blocks have the same straight score $a_i=1$ and the same turn scores. Both retain perfect access to the writer's best answer, yet they disagree about a superposition across the blocks. The nonzero mixing premise cannot be dropped.
* **Zero straight correlation.** If all $a_i=0$, ordinary equality gives $B_i=-F_i$, $T(F_i)=-A_i$ and $[F_i,A_j]=0$ for $j\ne i$. Both $F_i$ and $A_i$ belong to the product-preserving algebra of $T$. Use the additional four-sign checks of R309 (reproduced here) as follows. Write $H_i=[F_i,A_i]/2$. For axes $i,j,j,i$, multiply all four signs. Weighting an outcome by sign before $T$ acts as $`Y\mapsto \{A_j,Y\}/2`$ on a $j$ flight. After the first flight the signed input in trace units is $F_i$. After the second it is $T(A_j F_i)=-F_j A_i$. Before the third application of $T$ it is $H_j A_i$. Pairing with $B_i$ for the final sign gives $`-\mathrm{Re}\,\tau(H_i^\dagger H_j)`$. Each $H_i$ has norm at most one since it is the anti-Hermitian part of $F_i A_i$. Means $-1$ for $(1,2)$ and $(2,3)$ force $H_i=F_i A_i$ with the same $H$ throughout. The full-algebra proof applies at $t=\pi/4$.
* **Arbitrary dynamics pass the first test.** Local controlled shifts followed by the same on-site channel realize the first sharp questions for any $T$. The replacement $`T(\rho)=I\,\mathrm{Tr}(\rho)/4`$ is unital yet loses every nontrivial answer. Choosing a twist after a coherent rotation can retain answers and still miss the lower bound. The equality of the turn tests is extra information about the world.

**Scope of the evidence.** A measured deficit upper bound controls each of the five nonnegative terms. It is not a bound on the distance of an uncalibrated real instrument to a common unitary. Applying the exact classification needs the sharp preparation, the fixed carrier and fresh environments, as well as the added checks. [The propagation argument](Waves.md) makes the remaining spatial requirement explicit.
