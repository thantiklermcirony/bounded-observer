# R520 · A sharp three-step return bound for a quantum channel

An almost perfect three-step return constrains a **single repeated channel** even on inputs entangled with an untouched reference. The worst small-error example already uses a unitary. This result assumes complete positivity on a calibrated complex four-level system. It leaves the weaker positive-map question separate.

[NumPy checks](kraus.py) · [Results](kraus.txt)

## Statement

Let $M$ be a completely positive trace-preserving map on $M_4(\mathbb C)$. Use $`r(M)=\mathrm{Tr}_{\rm super}(M)/16`$ and the same-preparation average $s(M)=(1+4r(M))/5$. Use the diamond norm **without** a factor of one half. Suppose

$$
1-s(M^3)\le\delta\le1/80 .
$$

There is a unitary conjugation $G$ with $G^3=\mathrm{Id}$ and

```math
\boxed{\ \|M-G\|_\diamond\le B(\delta)
=2\sin\left(\frac13\arccos\left(2\sqrt{1-5\delta/4}-1\right)\right).\ }
```

The leading term is $\sqrt{10\delta}/3$. At $\delta=0.001$ the bound is $0.033341$ rounded upward. At $1/80$ it is below $0.11817$. The bound is sharp on this interval, including for examples with a balanced rounded clock. The cutoff is sufficient for the proof.

**Selecting the balanced class.** The rounded map has $`r(G)\in\{1,7/16,1/4,1/16\}`$ by the possible multiplicities of the three cube roots in a rephased unitary lift. If

$$
|r(M)-1/4|+B(\delta)/2<3/16 ,
$$

only the balanced multiplicities $(2,2,0)$ remain. The proof uses $`|r(M)-r(G)|\le\|M-G\|_\diamond/2`$ since $r$ is the maximally entangled return probability. A full cube return alone admits the identity. A single-step score of $1/4$ alone admits a reflection with multiplicities $(3,1)$.

**Converse and word errors.** Distance at most $D$ from a cubic conjugation implies $1-s(M^3)\le6D/5$ by a three-term telescoping bound and the same probability test. In a word of independently rounded operations, sum their distance bounds with repetitions and divide by two for a bound on the change in $r$. These conclusions require the calibrated operations to stay the same across uses.

## 1. A large Kraus operator from a return

Write $\tau=\mathrm{Tr}/4$, $`\|X\|_2^2=\tau(X^\dagger X)`$ and $X_0=X-\tau(X)I$. Unadorned matrix norms are operator norms. For any channel with Kraus family $L_j$,

```math
r=\sum_j|\tau(L_j)|^2,\qquad 1-r=\sum_j\|(L_j)_0\|_2^2 .
```

The identities follow by taking the superoperator trace and using trace preservation. Put $e=1-r(M^3)\le5\delta/4\le1/64$.

Choose orthogonal Kraus operators $K_i$ for $M$ by diagonalizing its normalized Choi matrix. Their squared normalized norms sum to one. Let $K$ have the largest squared norm $p$. If $L_j$ are Kraus operators for $M^2$, Bessel's inequality applied to the orthogonal family $K_i^\dagger$ gives

```math
1-e=\sum_{ij}|\tau(K_iL_j)|^2\le p\sum_j\|L_j\|_2^2=p .
```

In particular $h=\mathrm{Tr}(I-K^\dagger K)=4(1-p)\le4e\le1/16$. Use the polar decomposition $K=US$, with $`S\ge\sqrt{1-h}\,I`$ and $U$ unitary. Put $D=I-S$ and $x=1-\sqrt{1-h}$. Then $`\mathrm{Tr}\,D\le h/(1+\sqrt{1-h})=x`$, hence $`\|D\|\le x`$ and $`\|D\|_2\le x/2`$.

## 2. Cost of discarding the other Kraus operators

Let $\mathcal U$ denote conjugation by $U$. Then

```math
\|M-\mathcal U\|_\diamond\le 2h .
```

Undo $U$ on the output. On a joint unit vector $\psi$ let $\phi=(S\otimes I)\psi$, $`z=1-\|\phi\|^2\le h`$ and $l=\sqrt{1-h}$. The remaining outputs are positive with total trace $z$. The inequality $S^2\le(1+l)S-lI$ gives $\langle\psi,\phi\rangle\ge1-z/(1+l)$. Diagonalizing the difference of the two rank-one matrices bounds the output trace-norm error by

$$
z+\sqrt{(2-z)^2-4(1-z/(1+l))^2}\le2h.
$$

The square of $2h-z$ minus the radicand is $4(h-z)(h-z/(1+l)^2)\ge0$. The bound holds with arbitrary reference dimension. Pure tests suffice by decomposing Hermitian inputs into signed sums of projectors and placing any other input and its adjoint in opposite off-diagonal blocks of a Hermitian matrix.

## 3. The cube pays separately for noise and phase

Write $`a=\|(U^3)_0\|_2`$ and $b=3x/2$. We prove

$$
e\ \ge\ a^2+\tfrac58 h .
$$

The Kraus words for $M^3$ contribute nonnegative squared traceless norms. The word $K^3$ alone gives $a\le\sqrt e+b$ by telescoping $K^3-U^3$. For a stronger estimate expand

$$
K^3=U^3(I-D^{[2]})(I-D^{[1]})(I-D^{[0]}),\qquad D^{[j]}=U^{-j}D U^j .
$$

Terms of degree at least two inside the product have combined normalized norm at most $(3x^2+x^3)/2$. Put $\alpha=\tau(U^3)$. Each first-order loss in the real inner product with $`(U^3)_0`$ is bounded by

```math
\mathrm{Re}\,\tau(((U^3)_0)^\dagger U^3 D^{[j]})
=\tau((I-\mathrm{Re}(\bar\alpha U^3))D^{[j]})\le x a^2 ,
```

because the first factor is positive with normalized trace $a^2$. Expanding the squared norm and dropping the nonnegative squared perturbation gives

```math
\|(K^3)_0\|_2^2\ge a^2-6xa^2-a(3x^2+x^3).
```

For a different Kraus operator $L$, each word with two copies of $K$ and one $L$ has squared norm at least $`(1-h)^2\|L\|_2^2`$. Their traces agree by cyclicity. Orthogonality gives $\tau(K^\dagger L)=0$ and

```math
|\tau(K^2L)|\le \|K^2-\alpha K^\dagger\|_2\|L\|_2
\le(a+b)\|L\|_2 .
```

For the last step replace $K$ by $U$ in the three places, at cost at most $3x/2$, and use $`\|U^2-\alpha U^\dagger\|_2=a`$. Since the other Kraus operators have total squared norm $h/4$, for $h>0$ we obtain

$$
e\ge a^2+h\left[
\tfrac34\big((1-h)^2-(a+b)^2\big)
-\frac{x}{h}\big(6a^2+(3x+x^2)a\big)\right] .
$$

The two substitutions below use $x/h\le0.51$. The displayed decimals are outward rational bounds.

| Upper bound on $h$ | Upper bound on $x$ | Upper bound on $a$ | Lower bound on the bracket |
|---|---|---|---|
| $1/16$ | $0.032$ | $0.173$ | $0.52$ |
| $1/32$ | $0.016$ | $0.125$ | $0.63$ |

The first line uses $a\le\sqrt e+b$. It gives $h\le2e$ and $a\le\sqrt e$, permitting the second line. This proves the claim, including $h=0$ by direct equality.

## 4. Rounding the phases

Define $F(t)=2\sin(\arccos(2\sqrt{1-t^2}-1)/3)$. The eigenvalues of $U^3$ have sum of modulus $4\sqrt{1-a^2}>3$. Rotate their mean onto the positive real axis. Every rotated eigenvalue has positive real part. If their angular span is $2\theta<\pi$, the two endpoints sum to a vector of length $2\cos\theta$. Hence

$$
4\sqrt{1-a^2}\le2+2\cos\theta .
$$

In the eigenbasis of $U$, subtract one third of each cubed phase's signed displacement from the arc midpoint. Call the resulting unitary $V$. Its cube is scalar, and $U^\dagger V$ has phases in $[-\theta/3,\theta/3]$. For $W=U^\dagger V$, subtracting $\cos(\theta/3)I$ in the commutator $WX-XW$ bounds its trace norm by $`2\sin(\theta/3)\|X\|_1`$, also with an untouched reference. Therefore $`\|\mathcal U-G\|_\diamond\le F(a)`$ for conjugation $G$ by $V$.

On $[0,1/8]$ the derivative of $F$ is at least $4/5$. Indeed the inner angle is $2\arcsin(t/\sqrt{1+\sqrt{1-t^2}})$, with derivative at least $\sqrt2$ and angle below $\pi/2$. Unless $e=0$, when the result is immediate,

```math
F(\sqrt e)-F(a)\ge\tfrac45\,\frac{e-a^2}{\sqrt e+a}
\ge\tfrac45\,\frac{5h/8}{1/4}=2h .
```

Thus the phase estimate and the noise estimate together cost at most $F(\sqrt e)\le B(\delta)$.

For larger errors a coarser option follows from steps 1, 2 and 4. Set $u=5\delta/4<1/4$ and $t=\sqrt u+\tfrac32(1-\sqrt{1-4u})$. If $t<\sqrt7/4$, the same arc argument gives $\min(2,8u+F(t))$. This extension carries no sharpness claim.

## 5. Equality and checks

Take $\theta=\arccos(2\sqrt{1-5\delta/4}-1)$ and $z=1$ or $e^{2\pi i/3}$. Conjugation by

$$
U=\mathrm{diag}(e^{i\theta/3},e^{-i\theta/3},z,z)
$$

has the prescribed cubic return. Its distance to conjugation by $\mathrm{diag}(1,1,z,z)$ equals $2\sin(\theta/3)$, attained on the equal superposition of the first two coordinates.

No other cubic conjugation is closer. For $\theta>0$, a closer lift $V$ would force every chord between eigenvalues of $U^\dagger V$ to have length below $2\sin(\theta/3)$ by testing two-eigenvector superpositions. These phases therefore fit in an arc of width strictly below $2\theta/3$. To see this, put one phase at zero. All others lie within $2\theta/3$ of zero and the total possible span is below $\pi$, so the extreme pair obeys the same bound. After rephasing, $`\|U-V\|<2\sin(\theta/6)`$. Applying $V-\lambda I$ to a unit eigenvector of $U$ shows every eigenvalue $\lambda$ of $U$ must be within angle strictly below $\theta/3$ of some eigenvalue of $V$. The first two cannot both fit around one root, and distinct roots of the same scalar are $2\pi/3$ apart, too far to fit them separately.

The script checks these examples, amplitude damping, all four multiplicity classes and 256 random noisy channels. Random entangled inputs supply lower bounds on diamond distances. The upper bounds come from the proof. No measured hardware or hidden changes between steps are covered.

The relation between average fidelity and entanglement fidelity is standard. [Nielsen, 2002](https://arxiv.org/abs/quant-ph/0205035). Leading Kraus operators and their polar factors have been used to study errors in circuits. [Carignan-Dugas, Alexander and Emerson, 2019](https://arxiv.org/abs/1904.08897). The calculation above gives the return-specific bounds directly.
