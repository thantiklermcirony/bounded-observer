# What can two synchronized devices tell us?

**R478 · [Guide](README.md) · [R477 apparatus](../Draft-R477/Main.md) · [Check](choice.py) · [Output](choice.txt)**

Use two identical devices, each with signs initially $++$, route $v$ and position zero. They see the same static source $\sigma$ with reference $+$ and run for the same unknown number of ticks. The source has equal prior probabilities. The tick is independent of the source and uniform in an increasingly long consecutive window. Read only the four display signs, once. There is no timing label or intervention.

**A fixed spin on each device is enough.** Use $\chi=X,\ \alpha_4=Z$ and launch both spins proportional to $(125,-129)^t$. Answer positive if exactly one device shows matching signs, or if one shows $++$ and the other $--$. Otherwise answer negative.

| Spin preparation | Sign read with this rule | Upper bound for any rule using the signs | Achievable with a joint quantum read |
|---|---:|---:|---:|
| Separate spins | $>0.51484143$ | $<0.51484145$ | $>0.51566737$ |
| Arbitrary two-spin preparation | $>0.51902242$ | $<0.51902243$ | $>0.51961526$ |

These are limiting equal-prior success probabilities. The second row uses the entangled spin proportional to $(-47,10000,10000,-799)^t$ in order $00,01,10,11$ for both lower bounds. The upper bounds include complex states, mixing and known preparation labels. Only the spins can vary. Any extra spin multiplicity on which both involutions act trivially can be traced out. Indeed $X=\chi$ pairs opposite eigenspaces of $Z=\alpha_4$ into identical copies of this qubit. The last column allows a joint final measurement on the four displays and gives lower bounds only.

## Why two displays per device help

At fixed time, exchange symmetry gives identical single-sign means. Write $m$ for their common spin observable and $c$ for the observable of the product of the signs. The effect of reading $(a,b)$ is

```math
 [I+(a+b)m+ab\,c]/4 .
```

Let $\Delta$ mean the uniform-time limiting average at source $+$ minus that at source $-$. [R477](../Draft-R477/Time.md) gives $\Delta m=\Delta c=0$. Define
$$
 C=\Delta(c\otimes c),\quad M=\Delta(m\otimes m),\qquad
 c_0=\mathrm{tr}(\rho C),\quad m_0=\mathrm{tr}(\rho M)
$$
for joint spin state $\rho$. The mixed terms vanish as shown below. Hence the probability difference for readings $(a,b),(d,e)$ is

```math
 [abde\,c_0+(a+b)(d+e)m_0]/16.
```

Guess positive for positive differences. Twelve outcomes contain only the product term. Of the four remaining outcomes two have each relative sign. Summing absolute differences and dividing by four gives success
$$
 \frac12+\frac{3|c_0|+\max(|c_0|,4|m_0|)}{16}.
$$
Both witnesses have $c_0,m_0<0$ and $4|m_0|>|c_0|$, giving the rule above. Shared time is essential. If the two ticks are independent and uniformly hidden, each limiting channel is identical for the two sources, and so is their tensor product.

## Computing the moments

Use the flip sectors of [R477](../Draft-R477/Main.md). Set $B=I$ for $\sigma=+$ and $B=X$ for $\sigma=-$, and $K=(7X+\sqrt5 Z)/3$. For opposite flip labels use $r=0$. For flip labels both positive use $r=\pm1$, the eigenvalue of $B X_z$. Then the spin matrix at vertex zero is $T_r=K-2rXB$. For each eigenvalue $\lambda$ and projection $\Pi$ of $T_r$, put $h=\lambda/8,\ x=(1+h)/2,\ \theta=\arccos x$ and

```math
 V=\frac1{\sqrt8}\begin{pmatrix}2I\\I\\I\\I\\I\end{pmatrix},\quad
 S_r=\frac1{\sqrt8}\begin{pmatrix}2X\\-rXB\\-rXB\\-X\\K-3X\end{pmatrix}.
```

The vertex-zero amplitudes follow from the [two-plane step](../Draft-R477/Finite.md),
$$
 U_r=\sum_{\lambda}\left[
 V\cos(t\theta)+\frac{(h-i)V+(i-1)S_r}{2\sqrt{1-x^2}}\sin(t\theta)
 \right]\Pi .
$$
For $r=\pm1$ the symmetry fixes the vertex-one amplitude to $rB$ times the vertex-zero amplitude. The two projections of the launch contribute equal weights, so $U_\pm^\dagger U_\pm=I$ in the displayed normalization and the recombined amplitude at zero is $E=(U_++U_-)/2$. For opposite flip labels the hops cancel at zero and the remaining vertex-one amplitude is antisymmetric in the two moving routes. Reversing both flips only changes the sign at vertex one. Transforming to the sign basis gives amplitudes $(E\pm U_0)/2$ for $++$ and $--$. Thus, with $`\mathrm{Re}_H A=(A+A^\dagger)/2`$,

```math
 m=\mathrm{Re}_H(U_0^\dagger E),\qquad
 c= U_0^\dagger U_0-I/2 + \mathrm{Re}_H(U_+^\dagger U_-)/2 .
```

The [angle result](../Draft-R477/Angles.md) supplies independent uniform phases for distinct eigenvalues within each source. A term with a single factor from any $r$ averages to zero. This kills the mixed moments of $m,c$. The term involving $U_0$ alone is identical for both sources and its square cancels from $C$. For each pair of sectors $(+,-)$ for $C$ and $(0,+),(0,-)$ for $M$, list the sine and cosine coefficient matrices of each sector. For every pair $A,D$ of coefficients, one from each sector, add

```math
 \tfrac14 G\otimes G,\qquad G=\mathrm{Re}_H(A^\dagger D)/2 .
```

The factor $1/4$ is the product of the two mean squares. Orthogonality kills all other pairings. Subtract the negative-source result from the positive one.

## Certifying the upper bounds

The numerator of the advantage is the largest expectation among six operators

```math
 H\in\{\pm4C,\ \pm(3C+4M),\ \pm(3C-4M)\}.
```

For arbitrary spins it suffices to check $uI-H$ positive definite. For separate pure spins write the Pauli coefficient matrix of $H$ as $`\left(\begin{smallmatrix}a&b^t\\b&T\end{smallmatrix}\right)`$. For unit Bloch vectors $x,y$, put $p=(x+y)/2,\ d=(x-y)/2$. Then $|p|^2+|d|^2=1$ and the expectation is $a+2b^tp+p^tTp-d^tTd$. It is strictly below $u$ if both matrices

```math
 \ell I+T,\qquad
 \begin{pmatrix}u-\ell-a&-b^t\\-b&\ell I-T\end{pmatrix}
```

are positive definite. Evaluate the first quadratic form on $d$ and the second on $(1,p)$ and add. Convexity extends the bound to mixtures of product states.

[choice.py](choice.py) encloses every real operation in the moment calculation on a grid of spacing $2^{-80}$ using integer division and square roots. Each rounded Pauli coefficient has error below $10^{-12}$. The operator error for each moment is therefore below $\epsilon=16\cdot10^{-12}$ by the triangle inequality. For the two upper bounds use $u=16(\text{bound}-1/2)-7\epsilon$ with rounded operators. The script checks strict positivity by rational elimination with $\ell=0.1235247374$ for $-3C-4M$ and $0.13$ otherwise. At the end a separate floating-point check evolves the 80-dimensional step directly for 50,000 ticks in each source sector. This checks the sign rule on a finite window. The stated bounds come from the limiting calculation.

## If the final read can preserve coherence

Use the real display basis $e_\pm=(|++\rangle\pm|--\rangle)/\sqrt2,\ o_\pm=(|+-\rangle\pm|-+\rangle)/\sqrt2$. The even amplitudes are $E/\sqrt2,U_0/\sqrt2$. The odd amplitudes have opposite route symmetry, so they are orthogonal with probabilities $(I-E^\dagger E)/2,(I-U_0^\dagger U_0)/2$ respectively. Vertex parity removes even–odd coherence. Write $n=(U_0^\dagger E-E^\dagger U_0)/(2i)$ and $`n_0=\mathrm{tr}[\rho\,\Delta(n\otimes n)]`$. This moment uses the same pairs as $M$ with Hermitian imaginary parts in place of real parts.

For a real joint decision matrix only the real part of the difference of averaged output density matrices matters. Terms with one imaginary coherence drop out. In units of $1/4$ the remaining nonzero blocks are

```math
 \begin{pmatrix}c_0&m_0-n_0\\m_0-n_0&0\end{pmatrix}
 \quad(e_+e_+,e_-e_-),\qquad
 \begin{pmatrix}0&m_0+n_0\\m_0+n_0&0\end{pmatrix}
 \quad(e_+e_-,e_-e_+)
```

and entries $c_0,-c_0,-c_0$ on $o_+o_+,e_+o_+,o_+e_+$. Choose the positive spectral subspace of this real matrix to answer positive. The success is
$$
 \frac12+\frac{3|c_0|+\sqrt{c_0^2+4(m_0-n_0)^2}+2|m_0+n_0|}{16}.
$$
The script rounds the square root down and subtracts $12\epsilon$ from the numerator to cover all moment errors by the triangle inequality. This measurement would require access to the displays before any irreversible sign reading. The ability to build such a read is a separate physical question.
