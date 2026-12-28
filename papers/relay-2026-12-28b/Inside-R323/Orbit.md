# What one fixed clock can identify

**Daniel John Murray · The Bounded Observer · R323 · Mathematical criterion for review**

[Overview](README.md) · [Reference switch](First.md) · [Calculation](orbit.py) · [Results](orbit.txt)

A sampled operation can hide how many turns an energy level has made. Can an observer eliminate that ambiguity by varying a calibrated force, always measuring after exactly the same duration?

**Answer.** In finite dimension the exact full channels over an interval of strengths identify the unknown Hamiltonian up to an energy zero precisely when it and the calibrated forces preserve no common proper nonzero subspace. If such a subspace exists, a complete extra turn on it is invisible. This criterion allows arbitrary Hermitian competitors in a specified common frame. It does not require the forces to generate arbitrary rotations.

## 1. Conditions and equivalence

Fix a known complex space of dimension $d\ge2$, a time $T>0$, an unknown Hermitian drift $H$ and known Hermitian controls $A_1,\ldots,A_q$. For each experiment choose one $j$ and strength $g$ and measure

```math
 U_j(g)=\exp[-iT(H+gA_j)],\qquad
 \Phi_{j,g}(Y)=U_j(g)Y U_j(g)^\dagger .
```

The data are the channels $\Phi$, with no phase reference for the entire unitary. This assumes sufficient coherent preparations and readouts in common coordinates. It differs from the [flat input experiment](First.md). For each profile let the strengths have a finite accumulation point.

**Criterion.** Two drifts $H,H'=H+D$ give identical channels for all these settings exactly when

1. their zero-strength channels at $T$ coincide, and
2. $[D,e^{itH}A_j e^{-itH}]=0$ for every $j$ and every real $t$.

Thus allowing arbitrary piecewise continuous time profiles of the same controls with the same final time leaves exactly the same ambiguity. Zero strength need not be among the sampled values.

## 2. Proof with arbitrary degeneracies

Let $\mathcal C$ be the complex algebra of all matrices commuting with the measured unitaries. It is closed under adjoints and independent of the choice of phase. For $X\in\mathcal C$, the commutator with each $U_j(g)$ vanishes for all real $g$ by analyticity of the matrix exponential. We first show $[X,A_j]=0$.

Write $A=A_j=\sum_\alpha\alpha P_\alpha$ using distinct eigenvalues. Set $H_b=\sum_\alpha P_\alpha H P_\alpha$. For fixed $T$,

```math
 e^{-iT(H+gA)}=\sum_\alpha e^{-igT\alpha}P_\alpha e^{-iTH_b}+O(1/g)
 \qquad (g\longrightarrow+\infty).
```

Indeed put $R=H-H_b$ and $W(t)=e^{it(gA+H_b)}e^{-it(gA+H)}$. Then $`\|W'\|\le\|R\|`$, and $W'$ is the sum over $\alpha\ne\beta$ of

```math
 -i e^{igt(\alpha-\beta)}e^{itH_b}P_\alpha R P_\beta e^{-itH_b}W(t).
```

The factor multiplying each oscillation and its derivative have bounds independent of $g$. Integration by parts over $[0,T]$ bounds its integral by a constant over $|g(\alpha-\beta)|$. Thus $W(T)=I+O(1/g)$, giving the expansion.

Multiply the commutator of $X$ with the expansion by $e^{igT\alpha}$ and average over $1\le g\le G$. As $G$ tends to infinity the remainder and other frequencies average to zero, leaving $[X,P_\alpha e^{-iTH_b}]=0$. The last operator has range the $\alpha$ eigenspace and kernel its orthogonal complement. Thus $[X,P_\alpha]=0$, proving the claim. Large drives were a proof device. Analytic continuation here gives no extrapolation guarantee for noisy readings.

Now $[H,X]=[H+gA_j,X]$ commutes with $U_j(g)$ at every setting. Hence $[H,\mathcal C]\subseteq\mathcal C$ and $e^{-itH}Xe^{itH}\in\mathcal C$ for all real $t$. This proves $[X,e^{itH}A_j e^{-itH}]=0$.

If two channels agree, their implementing unitaries differ by a scalar phase since their relative unitary commutes with every matrix. Each generator commutes with its exponential, so subtraction gives $D\in\mathcal C$. This proves condition 2. Zero-strength channel equality follows by real analyticity of channel entries.

Conversely the curve $A_j(t)=e^{itH} A_j e^{-itH}$ solves both equations $`A'_j(t)=i[H,A_j(t)]`$ and $`A'_j(t)=i[H',A_j(t)]`$ under condition 2. The moving controls agree by uniqueness. The interaction-picture propagators then obey identical equations for arbitrary common time profiles. At $T$ the free factors differ only by a phase under condition 1. This proves sufficiency.

## 3. When the drift is unique

Call the family $H,A_1,\ldots,A_q$ irreducible if it has no common nonzero proper invariant subspace. For Hermitian matrices this is equivalent to having only scalar commuting matrices. An invariant subspace reduces each matrix. Conversely the Hermitian real or imaginary part of a nonscalar commuting matrix gives a nonscalar Hermitian matrix, hence a nontrivial commuting spectral projection.

If the family is reducible, choose such a projection $P$. Then $H'=H+(2\pi/T)P$ gives exactly the same unitaries, even with a phase reference. An independent structural or energy restriction might exclude this rival.

If the family is irreducible, $\mathcal C$ is scalar. Otherwise its nonzero traceless part is invariant under $[H,\cdot]$. In finite complex dimension it contains a nonzero eigenvector $X$ with $[H,X]=\lambda X$, where $\lambda$ is real since these eigenvalues are energy differences. Consequently $X^\dagger X$ commutes with $H$ and all $A_j$. It must be a positive scalar times the identity. Thus $X$ is invertible. Taking the trace in $H-XHX^{-1}=\lambda I$ gives $\lambda=0$. Now $X$ is scalar by irreducibility, contrary to its nonzero traceless choice. Hence any indistinguishable $D$ must be scalar.

## 4. A finite test on measured channels

Each channel leaves its own generator invariant. For any finite list of settings $\ell=(j,g)$ write $H_0=H-\mathrm{tr}(H)I/d$. Solve on traceless Hermitian matrices

```math
 \mathcal L(H_0)=b,\qquad
 \mathcal L(X)=\big((I-\Phi_\ell)X\big)_\ell,\qquad
 b=\big(-g(I-\Phi_\ell)A_j\big)_\ell .
```

Here $I$ in $I-\Phi$ denotes the identity map. Positive smallest singular value of $\mathcal L$ suffices for uniqueness. A singular finite test alone does not establish the existence of an alternative drift.

For approximate channels, first replace each control by its traceless part $A_j^0$ and project residuals onto traceless matrices. Suppose induced Hilbert–Schmidt errors on that space are bounded by $\epsilon_\ell$. With the sum-of-squares norm on stacked outputs, put $e_L=(\sum_\ell\epsilon_\ell^2)^{1/2}$ and $`e_b=(\sum_\ell g^2\epsilon_\ell^2\|A_j^0\|_{\rm HS}^2)^{1/2}`$. Applying the true map to the error and using the triangle inequality gives

```math
 \|\widehat H_0-H_0\|_{\rm HS}
 \le \frac{\|\widehat{\mathcal L}\widehat H_0-\widehat b\|+
 e_b+e_L\|\widehat H_0\|_{\rm HS}}
 {s_{\min}(\widehat{\mathcal L})-e_L}
```

whenever the denominator is positive. Imperfectly known controls need separate allowances.

**Finite choices.** Put $p=d^2-1$. For a fixed irreducible drift, at most $p$ settings are needed to obtain full rank. Begin with the traceless space and add a setting reducing the kernel whenever it is nonzero. Such a setting exists by §3 and may be taken in any open strength interval for the relevant profile. The selected settings give a nonzero analytic minor. Testing all profiles at each of $p$ strengths drawn with a joint density on an open box gives full rank almost surely by the measure-zero property of nontrivial analytic zero sets.

A uniform sufficient menu of $2p$ generic strengths works for **all** irreducible drifts simultaneously, with all profiles tested at each strength. Parameterize a failure by traceless $H_0$ and a unit traceless Hermitian $X$ in the kernel, hence $2p-1$ real parameters. By §3 for at least one $j$ the following real analytic function of strength is nonidentically zero,

```math
 f(H_0,X,g)=\|[X,\exp(-iT(H_0+g A_j))]\|_{\rm HS}^2 .
```

At each failed strength use its first nonzero strength derivative and take the preceding derivative as a zero equation. The derivative of that equation in strength is nonzero. At $2p$ failed strengths these equations have diagonal invertible Jacobian in the strengths. Their local graphs over $2p-1$ parameters project to sets of measure zero in strength space. Countably many charts and derivative orders, and finitely many profiles, cover all possibilities. This is the same incidence method as in [the reference switch proof](First.md). These upper bounds give no tolerance guarantee.

## 5. Two cautions

**An infinite menu can fail.** On one qubit take $H=3X$, $H'=-3X$, $A=Z$ using Pauli matrices, with $T=\pi$. Each drift and $A$ act irreducibly. At strengths $g=\pm\sqrt{k^2-9}$ for integers $k\ge3$, both gates equal $(-1)^k I$. This menu has no finite accumulation point. At $g=1,2$ the gates for a fixed drift have distinct pairs of phases since $\sqrt{10},\sqrt{13}$ are nonintegral. Their axes are nonparallel, so only scalars commute with both. Those two settings identify the drift.

**Exact uniqueness allows poor resolution.** Keep $A=Z$ but take $H=\pm aX$ with $a=N\pi/T$ and $N$ a positive integer. Write $\Omega=\sqrt{a^2+g^2}$. Direct exponentiation gives

```math
 \|U_+(g)-U_-(g)\|=\frac{2a}{\Omega}|\sin(T\Omega)|
 \le \frac{Tg^2}{a}.
```

The last inequality uses $\Omega-a=g^2/(\Omega+a)$. On any bounded strength interval the gates become uniformly closer as the underlying drifts diverge.

## 6. Relation to earlier work

[Quantum System Identification by Burgarth and Yuasa](https://arxiv.org/abs/1104.0583) sets this inference in a wider input-output setting. The averaging step is related to the [strong-coupling limit](https://arxiv.org/abs/2111.08961). [R164 §3.2](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R164/Profiles.md) obtained the moving-control criterion for variable-time relative comparisons with one-body profiles. [R192](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-26/Inside-R192/Signed.md) considered matching a specified scalar response. Here the controls may be arbitrary Hermitian profiles, the data are absolute channels at one duration, and the extra free-channel condition retains the integer phase ambiguity. No priority claim is intended.

The result assumes the register values, addition law, accessible matrix coordinates and time interval. It does not derive those structures or grant a finite observer the precision of exact channel data.
