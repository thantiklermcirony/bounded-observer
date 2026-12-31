# A relation visible when both of its signs are hidden

**Daniel John Murray · Bounded Observer · R480 · Research draft · 31 December 2026**

[Guide](README.md) · [Walk](Turn.md) · [Integer proof](invariant.py) · [Result](invariant.txt) · [Algebra](Invariant.lean)

## 1. The question changes when the clock law is unknown

In the [three-setting experiment](Short.md) the reader knows how ages are drawn and sees a display parity. Here allow an arbitrary measurement on the full device. Give the reader no timestamp and **no probability law for the age**. Each trial launches an identical fresh spin and source state, possibly a joint state. The apparatus, including the turn, is known. The goal is to identify whatever is guaranteed identifiable from the probability law of repeated readouts for every allowed timing law. Independent age draws from any common law are allowed, including the one constructed below. The reader cannot intervene during the evolution.

Use the right Bell display and step of [Turn](Turn.md). Let $J$ launch the two qubits, spin and source, into the active 20-dimensional space of that proof. The entire output is isometric to this one by [Cut](Cut.md). In this note $X,Y,Z$ denote ordinary Pauli matrices in the spin basis $e_0,e_1$ or source control basis as indicated. Set
$$
             H=(4X+3Z)/5,\qquad G=(3X-4Z)/5
$$
on the source. Write $K_0$ for coordinatewise conjugation in the input product basis, $T=(I\otimes H)K_0$. This antiunitary involution defines a real structure on the input space.

**Theorem.** A single measurement setting suffices to identify exactly the following part of the joint input $\rho$ under arbitrary age uncertainty,
$$
                \rho_{\rm vis}=(\rho+T\rho T^{-1})/2 .
$$
The reader measures the spectral projectors of the known step. The ten independent real expectations, including normalization, can be taken to be

```math
 \{I,X,Z\}_{\rm spin}\otimes\{I,Y,H\}_{\rm source}
                    \quad\text{and}\quad Y_{\rm spin}\otimes G_{\rm source}.
```

The other six directions cannot be recovered in general, even by collective measurements on many outputs. A **finite** distribution on ticks 0 through 9,630 makes all inputs with the same visible part give identical whole-device density matrices. The bound is sufficient. No minimality is claimed.

## 2. The symmetry comes from the step

Work first on the full 40-dimensional positive right sector in an orthonormal, real coordinate basis. With $R,S$ as in [Turn](Turn.md), write
$$
 A=(I-iR)/\sqrt2,\quad B=(I+iS)/\sqrt2,\quad U=MAB,\quad C=MAZ_s .
$$
Here $Z_s$ is the source sign, $M=(3I-4iY_s)/5$. Both $A,B$ are symmetric under transpose. The operator $A$ commutes with $M$. Both factors commute with $Z_s$, and $MZ_s=Z_s M^t=H_s$. Hence $C$ is symmetric and unitary and
$$
 U C=MABMAZ_s=MABZ_s A M^t=C U^t .
$$
Consequently $\Theta=C K_0$ on the output, using conjugation in its full basis, is an involution with $\Theta U\Theta^{-1}=U^\dagger$. Antilinearity implies $\Theta$ preserves each eigenspace of $U$. The launch is real, on route $v$ with $R=+1$, so $\Theta J=e^{-i\pi/4}JT$. Each input effect $J^\dagger P_k J$ of a spectral projector $P_k$ is therefore invariant under $T$. Equivalently one can work on the active space, which is invariant under $\Theta$ because the launched columns and all their iterates span it. The latter span follows already for one spin from [the rank calculation](Cut.md).

On the spin the even Pauli directions are $X,Z$ and the odd one is $Y$. On the source they are $Y,H$ and $G$ respectively. Multiplying parities gives the ten even products in Section 1. Real symmetric four-by-four matrices have dimension ten in a basis where $T$ is ordinary conjugation. Thus this is an upper bound on the real span of the effects.

## 3. The upper bound is attained

At tick $t$ the probability of eigenvalue $z_k$ is
$$
 \mathrm{Tr}(P_k U^t J\rho J^\dagger U^{-t})
    =\mathrm{Tr}(J^\dagger P_k J\rho).
$$
This holds for every tick separately. Moments of that distribution are linear combinations of the effects with coefficients $z_k^j$. The real and imaginary parts of moments zero through five already have rank ten on Hermitian inputs.

Here is a reproducible integer witness. [The code](invariant.py) takes the real and imaginary parts of the functional $`\mathrm{Tr}(J^\dagger U^jJ\,\cdot)`$ in consecutive pairs for $0\le j\le19$. Its spin columns correspond to the diagonal matrix units followed by $X,Y$, conjugated by $\mathrm{diag}(1,\sqrt5)$ on both sides. Each spin block uses source columns $I,X,Y,Z$. Omit the route normalization and step denominator, multiplying each row by $8\cdot120^j$. All these changes preserve rank. In zero-based notation the minor on rows
$$
             0,2,3,4,6,7,8,9,10,11
$$
and columns
$$
             0,1,2,4,5,6,8,9,10,13
$$
has determinant $58955$ modulo $65537$. [The transcript](invariant.txt) gives the full integer. The code also checks all six null directions through power nineteen. Thus the measurement determines every even expectation. This calculation is a property of the given step. Time reversal alone would only bound the dimension from above.

## 4. An exact erasure with a finite clock

The active spectrum has 20 distinct phases with pairwise chords greater than $0.019$ by [the moment bound](Turn.md). For each unordered pair let $\delta\in(0,\pi]$ be its shorter angular gap. Construct an independent nonnegative integer increment $L$ with $\mathbb E e^{i\delta L}=0$. For $\delta=\pi$ use equal weights at zero and one. Otherwise put $j=\lceil\pi/\delta\rceil$. Take atoms at $0,j-1,j$ with weights proportional to
$$
             \sin\delta,\quad -\sin(j\delta),\quad \sin((j-1)\delta).
$$
They are nonnegative and the first is positive. The sine subtraction formula makes their weighted phasor sum zero. This also kills the conjugate frequency.

Choose the age as the sum of these 190 increments. At each nonzero phase difference one factor of the characteristic function vanishes. The averaged channel on the active space is exactly
$$
              \sigma\longmapsto\sum_k P_k\sigma P_k .
$$
The crude maximum age is $190\cdot166=31540$. For a better bound order the phases on the circle. If the smaller cyclic index distance is $k$, both arcs contain at least $k$ gaps, each exceeding $0.019$ radians. Hence $\delta>0.019k$. For $k=1,\ldots,10$ the ceilings are bounded by
$$
        166,\ 83,\ 56,\ 42,\ 34,\ 28,\ 24,\ 21,\ 19,\ 17
$$
using $\pi<22/7$. There are 20 pairs of each distance below ten and ten opposite pairs. The maximum sum is therefore at most **9,630**. This law uses the spectrum alone, independently of the input.

The $P_k$ have rank one on the active space. Averaging therefore measures the spectrum and prepares the corresponding eigenvector, destroying entanglement with an outside reference. The entire resulting state is specified by the same ten expectations. Independent use of this law on each trial produces identical tensor powers for indistinguishable inputs. This proves the upper limit even for collective readers. It does not exclude a better reconstruction under the promise of one fixed common unknown age, a different known distribution, an accessible clock, or a different launch.

## 5. What an observer can infer

For independent spin and source inputs, write $s$ for the spin expectation of $Y$, and $g$ for the source expectation of $G$. The record fixes the other two coordinates of each system. Its remaining datum is **$sg$**.

* **One calibrated probe.** All source density matrices are identifiable if and only if $s\ne0$. Divide by $s$. As $|s|$ falls, the same error in the product gives a larger error in $g$. A pure $Y$ eigenstate maximizes the magnitude of this coefficient. This alone gives no optimal sampling theorem. The third spin in [Turn](Turn.md) has $s=-\sqrt5/3$ and works at every age. The first two each have $s=0$ and fail as universal probes under unknown timing.
* **Two unknown pure inputs.** Purity gives $|s|,|g|$ from the measured components. The product fixes the relative sign if both are nonzero. The remaining alternatives are simultaneous reversal of the hidden components, with the same conclusion if one vanishes. When both vanish there is only one possibility.
* **Two unknown mixed inputs.** The ambiguity can be continuous. With the measured local components fixed, replace $(s,g)$ by $(cs,g/c)$ wherever both vectors fit in their Bloch balls. If the product is zero the alternatives also include either axis.
* **An arbitrary joint pure state.** In a $T$-real basis write the state vector as $a+ib$. The visible density matrix is $aa^t+bb^t$. Any two real four-by-two factors with this Gram product differ by an orthogonal transformation of their columns, by singular value decomposition, also at rank one. A rotation is a global phase, and a reflection adds conjugation. Thus the whole pure state is determined up to $T$ and physically irrelevant phase.

A direct test uses the four independent combinations of eigenstates of spin $Y$ and source $G$. The two equal-sign preparations have identical spectral statistics, as do the two opposite-sign preparations. The two classes differ already in the real fourth moment. This prediction concerns ensembles. It does not promise discrimination with certainty on a single run.

The ten-dimensional space is familiar from real quantum theory and its extra two-system correlation. See [Hardy and Wootters, Limited Holism and Real-Vector-Space Quantum Theory](https://arxiv.org/abs/1005.4870). Here a complex quantum walk and restricted time information produce that observable subspace operationally. The derivation uses the specified dynamics, the initial route and vertex and full spectral access. It gives no preference between fundamental real and complex theories of nature.

[Invariant.lean](Invariant.lean) verifies the factor rearrangement, coordinate and sign implications, cancellation identities and the two length sums. The spectral argument, the construction of the distribution and the pure-state factorization are written proofs. [Integer arithmetic](invariant.py) supplies the rank witness.
