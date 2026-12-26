# A third preparation reveals what every pair can miss

**Daniel John Murray · The Bounded Observer · R204 · 26 December 2026**

[Lean](Triple.lean) · [Calculation](three.py) · [Output](three.txt) · [Guide](README.md)

A source supplies nine different pure states of a three-level system. They span the whole space of observables. Every pair is equally easy to tell apart, even as the source is adjusted. Has the observer learned everything about the arrangement? The answer changes if the observer hides the distinction between two of the labels before asking the question.

## 1 · A finite comparison theorem

Consider rank-one, trace-one projectors $P_i$ spanning all Hermitian matrices in a finite-dimensional complex Hilbert space. Suppose any binary effect can be used. For each pair let $p_{ij}$ be the highest probability of identifying $i$ versus $j$, with equal priors and one copy. For each distinct triple, choose one label $i$ and let $q_{i|jk}$ be the optimal probability for distinguishing $i$ from a fair random choice of $j$ or $k$, with the two **recipes** equally likely. Use classical randomization and discard the tag that would identify the choice inside the second recipe.

**Claim.** These real numbers determine the product $A\circ B=(AB+BA)/2$ in preparation coordinates. Two spanning pure families with the same scores are related by a unitary or antiunitary, with the given labels matched. In particular every other single-copy decision task with the same labels and arbitrary quantum effects has the same optimum. This statement is about the arrangement of preparations and effects. The static table alone leaves the Hamiltonian unspecified.

### Extracting the real triple trace

For two equal-prior states with difference $D$, the optimal success is $`(1+\mathrm{Tr}\,D_+)/2`$. Indeed maximizing $\mathrm{Tr}(A D)$ over $0\le A\le I$ selects the positive spectral subspace. For a pure pair the two possible nonzero eigenvalues are $\pm\sqrt{1-g_{ij}}$, by tracing the square, so

$$
 g_{ij}=\mathrm{Tr}(P_iP_j)=1-(2p_{ij}-1)^2 .
$$

For a mixture set $D=P_i-(P_j+P_k)/2$. It is traceless, has rank at most three, and is nonpositive on the complement of the first ray. Thus there is at most one strictly positive eigenvalue. Put $\lambda=2q_{i|jk}-1$ and pad the nonzero spectrum with zeros to three entries if needed. Write

```math
 a=g_{ij},\quad b=g_{ik},\quad c=g_{jk},\quad
 t=\mathrm{Re}\,\mathrm{Tr}(P_iP_jP_k).
```

The second moment $`\mathrm{Tr}\,D^2`$ is $m=3/2-a-b+c/2$. The product of the three entries is $(1-a-b-c+2t)/4$. In fact writing the states as columns of $V$ gives $`D=V\,\mathrm{diag}(1,-1/2,-1/2)V^*`$. The product is therefore one quarter of $`\det(V^*V)`$, also when the three columns are dependent. Expanding this determinant gives the formula. The cubic for the nonnegative root yields

$$
 \lambda^3-\tfrac12m\lambda=(1-a-b-c+2t)/4,\qquad
 \boxed{t=(4\lambda^3-2m\lambda-1+a+b+c)/2}.
$$

This works for rank drops and identically zero differences. The real triple trace is symmetric in all three indices by cyclicity and conjugation. Triples with repeated indices use just the pair data. Thus one mixed task per unordered distinct triple is enough. Related measurements of higher products of states are studied by [Oszmaniec, Brod and Galvão](https://arxiv.org/abs/2109.10006). Here the recovery uses the optimum of a binary decision on one copy, with no supplied complex phase or joint measurement of three copies. Knowing the optimum is a substantial requirement.

### From traces to multiplication

The positive definite trace inner product on Hermitian matrices gives the Gram matrix $G=(g_{ij})$. Select an independent spanning subfamily using this matrix and use its invertible principal Gram matrix. For each pair solve

$$
 \sum_l g_{kl} x_l=\mathrm{Tr}(P_k(P_i\circ P_j))=t_{ijk}.
$$

These $x_l$ are exactly the coordinates of $P_i\circ P_j$. Other preparations are recovered from their pairings with the basis. Bilinearity gives every product of this kind. Equivalently, the common real coordinate space now has identical trace form and identical Jordan product in both descriptions. [Triple.jordan](Triple.lean) verifies the inference given the pure pair and cubic identities in a common basis. For $d^2$ basis preparations, $\binom{d^2}2+\binom{d^2}3$ optimal success numbers suffice. This is a sufficient count, with no assertion of minimality.

The resulting onto product isomorphism preserves the Jordan identity element by uniqueness. Its complexification preserves adjoints. On full matrix algebras the [Jordan decomposition](Laboratory.md) has only one nonzero central part. A product-preserving star-isomorphism is unitary conjugation, as follows by transporting a complete set of matrix units. In the reversing case first compose with transpose. Restricted to Hermitian matrices this gives the antiunitary alternative. These transformations preserve the entire optimization problem when effects are transformed as well.

For stability of an individual reconstructed entry, if two valid tables differ by at most $\epsilon$ in each required score, each overlap changes by at most $4\epsilon$, $m$ by at most $10\epsilon$, and $\lambda$ by at most $2\epsilon$. Using $0\le\lambda\le1$ and $0\le m\le2$ in the boxed formula bounds the triple error by $32\epsilon$. Solving the Gram equations can amplify this further. [Precision](Precision.md) treats other measurement errors.

## 2 · A continuous failure for pairwise tests

Use the known family of symmetric informationally complete qutrit states as in [Tabia and Appleby](https://arxiv.org/abs/1304.8075). With $\zeta=e^{i\phi}$, $\omega=e^{2\pi i/3}$ and $k=0,1,2$, take the three cyclic permutations of

$$
 (0,1,-\zeta\omega^k)/\sqrt2 .
$$

Any two different projectors have overlap $1/4$. For matching zero positions this uses $|1+\omega|=1$, and for different positions only one component contributes. Their nine by nine trace Gram matrix is $3I/4+\mathbf1\mathbf1^T/4$, invertible. They span. Even varying the prior $p$ cannot reveal $\phi$ in any pair. Diagonalizing the weighted difference on its two-dimensional span gives best success $(1+\sqrt{1-p(1-p)})/2$, always **93.3013%** at equal priors.

Now take just the three cyclic rotations with $k=0$, call them $A,B,C$, and test $A$ versus the fair mixture of $B,C$. The cyclic product of inner products has real part $-\cos(3\phi)/8$. The optimum $q$ follows from

$$
 16\lambda^3-9\lambda=1-\cos(3\phi),\qquad
 \lambda=2q-1\in[3/4,1].
$$

The polynomial increases strictly there. As the phase runs from zero to $60^\circ$ the mixed score rises from $7/8$ to $(9+\sqrt{33})/16$, a difference of **4.6535 percentage points**. No pairwise score has changed. This is a comparison of two physically possible arrangements within ordinary quantum mechanics. [The calculation](three.txt) compares the formula to eigenvalue optimization and tests the reconstruction in dimensions two to five.

## 3 · A prospective one-sided test

Randomize independent trials with probabilities $1/2,1/4,1/4$ for $A,B,C$ and score whether the readout correctly identified $A$ versus either of the others. For the $60^\circ$ alternative the ideal yes effect is the projector onto the positive eigenvector of $A-(B+C)/2$, writing the letters for their projectors here. Fix and calibrate the detector before using the test sample. Exclude any side information and keep every trial, accounting for loss with a predetermined guess. Use the same one-copy measurement each time.

With the exact zero-phase null, no effect can exceed $7/8$. Observing at least **900 correct in 1,000** independent identically distributed held-out trials has probability at most $0.008152$ under that null. For the exact alternative with the optimal readout it has probability at least $0.993848$. The [replay](three.py) evaluates the binomial tails by integer arithmetic, rounding the alternative probability down to $0.9215$. The rejection tests the specified null arrangement and acquisition assumptions. It requires no claim that the detector was optimal. A lower observed score alone would not reject the alternative.

Replacing each ideal state by $vP+(1-v)I/3$ scales the advantage above one half by $v$. Even with ideal readout, the alternative needs $v>0.8896055$ approximately just to beat the original null ceiling in expectation. If the null states have additional preparation uncertainty, its ceiling must be enlarged before using the test. For example if each state's trace distance from its nominal value is at most $\eta$, any fixed effect's success changes by at most $\eta$. This is a proposed protocol. The [published qubit data](Data.md) test a related point about detector choices, not this qutrit prediction or a distinct physical prediction of the programme.
