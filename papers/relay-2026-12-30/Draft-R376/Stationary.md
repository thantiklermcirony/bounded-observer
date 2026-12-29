# Nonuniform equilibrium and the role of the inner product

**R376 · Extension of [the sign theorem](Sharing.md) · Written proof for review**

Can the three-ring comparison work in a nonuniform stationary state? This question matters if the hidden clock is cold, biased or only partly occupied. Here is one sufficient set of physical hypotheses. The derivation permits noncommuting motion and rate operators. It requires separate balance and two compatibility conditions involving the state. The word equilibrium in the title refers to stationarity. No thermal distribution is imposed.

## Premises and conclusion

In finite dimension suppose $\rho>0$ is a density matrix preserved by the unobserved unital quantum Markov semigroup with generator $D$. For every marked stream take $J_i,K_i,k_i$ as in [Sharing](Sharing.md), replacing the tracial balance condition by

```math
 [\rho,k_i]=0,\qquad J_{i*}(\rho)=\rho k_i .
```

Each jump map is completely positive and the subscript star denotes the Schrödinger dual. Every stream separately preserves the state when its generator $J_i-K_i$ is used. The sign $A$ commutes with every physical marked jump operator. In each tested setting require the post-event state to commute with $A$, that is $[\rho k_r,A]=0$. Since $[k_r,A]=0$, this asks that the sign be compatible with $\rho$ on the event support, and imposes no extra requirement on its dark part. Keep transience, typical-event sampling and the readout rule of the tracial theorem.

Under these conditions the same lower bound, equality characterization, history predictions and multiple-label conclusions hold. In particular we do not require the jump operators to be normal, the unmarked semigroup to be self-adjoint, or a division into two independent subsystems. This is a statement within a quantum model assumed at the outset.

## 1. A useful norm and what zero loss means

Use the real restriction to Hermitian matrices of the KMS inner product
$$
 \langle X,Y\rangle_\rho=\mathrm{Tr}(\rho^{1/2}X^\dagger\rho^{1/2}Y).
$$
For background on this inner product and related operator theory see [Vernooij and Wirth](https://arxiv.org/abs/2303.15949). We give the needed finite argument since no symmetry of the dynamics in this inner product is assumed.

Let $L$ and $R$ be left and right multiplication by $\rho$ on the Hilbert–Schmidt space. They are commuting positive definite operators. Any unital completely positive map preserving the state is a contraction for both quadratic forms by the Schwarz inequality applied to $X$ and $X^\dagger$. It also contracts
$$
 W_s=((1-s)R^{-1}+s L^{-1})^{-1},\qquad 0\le s\le1.
$$
For interior $s$ the associated form at $X$ is the minimum over $X_1+X_2=X$ of the $R$ form at $X_1$ divided by $1-s$ plus the $L$ form at $X_2$ divided by $s$. This follows by completing the square. Apply the map to both parts of an optimal split. The endpoint cases follow by continuity. Finally
$$
 \int_0^1 W_s\frac{ds}{\pi\sqrt{s(1-s)}}=(LR)^{1/2}.
$$
Diagonalize the commuting pair and use $s=\sin^2\theta$ followed by the tangent substitution in the scalar integral. The right side is the metric operator of the KMS norm.

For a stationary unital semigroup with generator $F$, each squared norm therefore has nonpositive derivative at zero. If the KMS derivative is zero, continuity and nonnegativity of the corresponding losses make every $W_s$ derivative zero, including that of $R$. In finite dimension all differentiations here are of bounded operators under a finite measure. At a Hermitian $X$ the $R$ loss is

```math
 -2\mathrm{Re}\,\mathrm{Tr}(\rho X FX)
 =\mathrm{Tr}\!\left(\rho\,[F(X^2)-F(X)X-XF(X)]\right)
 =\sum_a\mathrm{Tr}\!\left(\rho[M_a,X]^\dagger[M_a,X]\right).
```

The $M_a$ are the Lindblad noise operators. Faithfulness implies that all commute with $X$ at zero loss. This is the required bridge from the chosen norm to ordinary operator commutation.

## 2. Why normalizing a jump gives a contraction

Suppress the setting index. Since $[\rho,k]=0$, $KX=(kX+Xk)/2$ is self-adjoint and nonnegative in the KMS metric. Write $S=K^{1/2}$. The KMS adjoint

```math
 J^\sharp X=\rho^{-1/2}J_*(\rho^{1/2}X\rho^{1/2})\rho^{-1/2}
```

is completely positive and satisfies $J^\sharp I=k$, $`J^\sharp_*(\rho)=\rho k`$. These identities use both balance conditions.

On the direct sum of two copies of the matrix algebra form the generator
$$
 F(X,Y)=(JY-KX,\ J^\sharp X-KY).
$$
This is a stationary unital quantum Markov generator for the state assigning half weight to each copy of $\rho$. The off-diagonal gain maps are completely positive on the direct sum, and their common loss is the anticommutator with their value at the identity. Equivalently one can use jump matrices with just one nonzero off-diagonal block on a doubled Hilbert space and restrict to the diagonal blocks. State preservation follows by tracing each term.

Applying the first part to this generator gives

```math
 2\langle X,JY\rangle_\rho\le \|SX\|_\rho^2+\|SY\|_\rho^2 .
```

Scale $X,Y$ reciprocally and allow either sign to obtain $`|\langle X,JY\rangle_\rho|\le\|SX\|_\rho\|SY\|_\rho`$. Consequently $J=SVS$ for a contraction on the range, $V=S^+JS^+$. This argument includes singular intensity. For example any dark-block input annihilated by $S$ is annihilated by $J$ and by its adjoint.

## 3. Applying the same real theorem

Let $b=\mathrm{Tr}(\rho k)$, $u=SA/\sqrt b$. Then $`\|u\|_\rho=1`$, since $A^2=I$, $A$ commutes with $k$ and it commutes with $\rho$ on the support. Also $J A=K A=kA$ gives $Vu=u$, so $V^\sharp u=u$. The stationary state just after the event is $\rho k/b$. Its signed Lüders update gives for any subsequent observable $X$
$$
 \frac{\mathrm{Tr}(\rho k A X)}{b}
 =\frac{\langle S A,S X\rangle_\rho}{b}.
$$
The compatibility assumption is used here. Replacing a physical expectation by a convenient norm without this identity could change the experiment.

The unobserved generator including any discarded events preserves $\rho$. Its KMS dissipativity proves that $2S(K-D_r)^{-1}S-I$ is a contraction by the same calculation as in [Sharing](Sharing.md). Thus the real [Lean theorem](Force.md) applies. Its saturated pair lifts by the same resolvent formulas. In the proof of commutation apply part 1 here separately to $D_r$ and $J_r-K_r$. The sharpness proof, compression onto the common event support, and the conditional sign predictions then use only operator equalities, so no remaining step requires a trace state.

## 4. A test with a nonuniform state

[The numerical calculation](weighted.py) checks the direct sum and physical reductions in independently generated matrices including nontracial equilibrium, unequal hazards, relaxation and coherent motion. [The saved results](weighted.txt) also show why the stationary metric matters. Numerical comparisons cannot certify the physical implementation or the global theorem. [The order comparison](Order.md) needs no sign and allows the weaker balance $`J_*(\rho)=\{\rho,k\}/2`$.
