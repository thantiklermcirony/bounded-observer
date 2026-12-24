# How much recovery follows from imperfect clock checks?

[Overview](../README.md) · [Exact recovery](../Recovery/README.md) · [Replay](check.py) · [Results](results.txt)

A finite set of approximate return probabilities controls recovery of **every input, including inputs entangled with another system**, provided the energy labels remain exactly distinguishable. The error in recovery is at most of order $\sqrt e$ for probability error $e$. If the launch reading is exact the order improves to $e$. Both powers are sharp for fixed depth $h\ge2$, even if every angle is checked.

The constants depend strongly on the weight of the rarest level. For the 16-step binomial clock, the explicit worst-case bound below with exact launch only improves on the trivial ceiling when $e<2.63\times10^{-10}$. This is a sufficient threshold for this bound, with no claim of optimal constants.

## 1. Hypotheses and guarantee

Use a finite trace-preserving channel $\mathcal N$ with Kraus operators $V_r$ on an input basis $|k\rangle$, $0\le k\le h$, $h\ge1$. Assume

```math
\langle k|V_r^\dagger V_s|\ell\rangle=\delta_{k\ell}(D_k)_{rs}.
```

Equivalently the output supports of distinct energy labels are orthogonal. The $D_k$ are positive matrices of trace one. Fix $b_k>0$ summing to one. Define

$$
\psi_z=\sum_k\sqrt{b_k}z^k|k\rangle,\qquad
w=\psi_1,\qquad a(z)=\langle w,\psi_z\rangle,\qquad |z|=1.
$$

A single fixed effect $0\le E\le I$ gives $q_z=\mathrm{Tr}[E\mathcal N(|\psi_z\rangle\langle\psi_z|)]$. Put $n=h+1$. Require $|q_z-|a(z)|^2|\le e$ for $z=\exp(2\pi i j/n)$, $0\le j\le\lfloor n/2\rfloor$. In particular $\delta=1-q_1\le e$.

Set

$$
\tau=\sqrt{e+\delta+\sqrt\delta},\quad
\lambda_k=\frac{h}{n b_k},\quad
u_k=\frac{\lambda_k\tau}{2},\quad v_k=\lambda_k\sqrt\delta,\quad
d_k=u_k+\sqrt{v_k+u_k^2}.
$$

There exists a decoding channel $\mathcal R$ with

```math
\|\mathcal R\mathcal N-\mathrm{id}\|_\diamond
\le\min\{2,2\max_k d_k^2\}.
```

We use the full diamond norm, with no factor of one half. If $\delta=0$ this becomes $`\min\{2,2e\max_k\lambda_k^2\}`$. The theorem is existential. Constructing the decoder from the proof uses knowledge of the channel beyond these binary observations.

## 2. From one effect to a factored Fourier estimate

Write $W,X$ for the matrices with columns $V_r w,V_r\psi_z$. Let $Y=X-aW$, $C=W^\dagger W=\sum b_kD_k$ and $F=I-E$. Trace preservation gives $`\mathrm{Tr}\,W^\dagger Y=0`$ and $`\|Y\|_2^2=1-|a|^2`$. Throughout, subscripts 1 and 2 denote trace and Hilbert–Schmidt norms.

Expanding $q_z$ and using $`\mathrm{Tr}\,W^\dagger E Y=-\mathrm{Tr}\,W^\dagger F Y`$ gives

```math
\|\sqrt E Y\|_2^2
\le e+|a|^2\delta+2|a|\sqrt\delta\sqrt{1-|a|^2}
\le \tau^2 .
```

For the polar decomposition $W=U\sqrt C$ use its partial isometry, which has norm at most one. Then

$$
M(z)=W^\dagger Y=\sum_k b_k z^k(D_k-C)=\sqrt C H_z+G_z,
\quad H_z=U^\dagger EY,\quad G_z=W^\dagger FY .
$$

On tested roots $`\|H_z\|_2\le\tau`$ since $E^2\le E$, and $`\|G_z\|_1\le\|\sqrt F W\|_2\|\sqrt F Y\|_2\le\sqrt\delta`$ by the trace-norm product inequality. This last inequality follows by taking the supremum of the trace pairing over unitary matrices and applying Hilbert–Schmidt Cauchy–Schwarz.

**Why half the roots suffice.** We know $M(\bar z)=M(z)^\dagger$, even though the probabilities at untested roots were never assumed close. Also $M(1)=0$. For each tested nonlaunch root let $m_z=2$ except $m_{-1}=1$ when present. Define

$$
H_k=\sum_z\frac{m_z\bar z^k H_z}{2 n b_k},\qquad
L_k=\sum_z\frac{m_z\bar z^k G_z}{2 n b_k},\quad G_k=L_k+L_k^\dagger .
$$

Fourier inversion by pairing conjugate roots gives

```math
D_k-C=\sqrt C H_k+H_k^\dagger\sqrt C+G_k,\qquad
\|H_k\|_2\le u_k,\quad \|G_k\|_1\le v_k .
```

At $-1$ the symmetrization is valid because the matrix there is Hermitian. The multiplicities sum to $h$. Keeping the factor $\sqrt C$ in this calculation avoids an unnecessary loss in the error exponent.

## 3. A decoder without a minimum eigenvalue assumption

For positive matrices $R,S$ we need $`\|\sqrt R-\sqrt S\|_2^2\le\|R-S\|_1`$. Here is a direct proof. Put $P=\sqrt R$, $Q=\sqrt S$, $T=P-Q$ and $J=\mathrm{sign}(T)$. Using $R-S=PT+TQ$ and cyclicity,

```math
\|R-S\|_1\ge\mathrm{Tr}\,J(R-S)
=\mathrm{Tr}|T|(P+Q)\ge\mathrm{Tr}\,T^2.
```

In an eigenbasis of $T$, the last inequality follows entry by entry from $P_{ii}+Q_{ii}\ge|P_{ii}-Q_{ii}|$.

Now $B_k=\sqrt C+H_k$ satisfies $`\|B_k^\dagger B_k-D_k\|_1\le v_k+u_k^2`$. Extend its polar factor to a unitary $U_k$ on the square matrix space. The inequality just proved and the triangle inequality give

```math
\|U_k\sqrt{D_k}-\sqrt C\|_2
\le \sqrt{v_k+u_k^2}+u_k=d_k .
```

Adjust the common phase of each $U_k$ so $`f_k=\mathrm{Tr}(\sqrt C\,U_k\sqrt{D_k})`$ is real nonnegative. This cannot increase the distance. Both Hilbert–Schmidt vectors have norm one, so $1-f_k\le d_k^2/2$.

The map on the output support

$$
V_s|k\rangle\longmapsto |k\rangle\otimes U_k\sqrt{D_k}|s\rangle
$$

preserves all Gram entries by the energy-label hypothesis, even for dependent columns. Apply this isometry and discard the ancillary space. Send any orthogonal complement to a fixed state after projecting onto support versus complement. This defines a decoder on the whole output.

The resulting channel has environmental vectors given by stacking the columns of $U_k\sqrt{D_k}$ alongside the Kraus index. Projecting those vectors onto the unit vector given by stacking $\sqrt C$ gives a diagonal Kraus operator $K=\mathrm{diag}(f_k)$. The residual completely positive map has effect $I-K^2$. Its diamond norm is $`\|I-K^2\|_\infty`$, since a Stinespring operator has squared norm equal to the effect norm, partial trace is contractive, and a maximizing positive input attains equality. Meanwhile $X\mapsto KXK-X$ has diamond norm at most $`2\|I-K\|_\infty`$ by telescoping, also after adjoining any reference. Adding these bounds gives $2\max_k d_k^2$ as claimed.

## 4. Sharp examples even with an entire continuum of tests

Take $h\ge2$ and write the coefficient lists of

$$
A=\frac{(1+z)^h}{2^h},\quad
B=\frac{(1-z)(1+z)^{h-1}}{2^h},\quad
J=\frac{(1-z)^2(1+z)^{h-2}}{2^h}
$$

as $b,\beta,j$. Both $|\beta_k|$ and $|j_k|$ are at most $b_k$ by the binomial expansion. For $`0<t<1`$ and $s=\pm1$ set $p_{s,k}=b_k+st\beta_k$. These are positive normalized distributions. Use two Kraus operators

```math
V_s|k\rangle=\sqrt{p_{s,k}/(2b_k)}\,|k,s\rangle .
```

The receiver has the classical tag $s$ and the energy label. The Kraus index holds another copy. Thus $C=I/2$ and $`\|D_0-C\|_1=t`$. Within each output tag block use a rank-one yes projection onto the normalized vector with components

$$
\frac{p_{s,k}+t^2j_k/2}{\sqrt{p_{s,k}}}.
$$

Its squared norm is $1+t^4G/4$ where $G=\sum j_k^2/p_{s,k}$ is independent of the sign by coefficient reversal. Since $(1-z)/(1+z)$ is purely imaginary on the circle away from $-1$, continuity gives $|B|^2+\mathrm{Re}(\bar A J)=0$ everywhere there. Summing the two probabilities therefore yields

$$
q_z=\frac{|A|^2+t^4|J|^2/4}{1+t^4G/4},
\qquad
e=\max_{|z|=1}|q_z-|A|^2|=\frac{t^4G}{4+t^4G}.
$$

Indeed $|J|^2\le G$ by weighted Cauchy–Schwarz, and equality in the error bound occurs at launch where $A=1,J=0$. As $t\to0$, $G$ tends to a finite strictly positive constant.

For the pair $(|0\rangle\pm|h\rangle)/\sqrt2$, the channel reduces the trace norm of the state difference from 2 to $2\sqrt{1-t^2}$. Each tag block multiplies the endpoint coherence by $\sqrt{1-t^2}/2$. A decoder cannot increase that distance. The triangle inequality therefore forces diamond error at least $1-\sqrt{1-t^2}\ge t^2/2$, of order at least $\sqrt e$.

**Exact launch.** Keep the channel and project onto the untilted vectors $\sqrt{p_{s,k}}$. Now $q_z=|A|^2+t^2|B|^2$ and $\delta=0$. Maximizing $x(1-x)^{h-1}$ for $x=\sin^2(\arg(z)/2)$ gives $e=t^2(1-1/h)^{h-1}/h$. The same lower bound has order $e$. These examples establish sharp powers for this class. They do not establish optimal dependence on $b_k$.

Run **python -B check.py** with NumPy. The replay uses exact rational polynomial identities and floating-point matrix examples including singular $C$, with odd and even grid sizes. The analytic inequalities above provide the bounds over all channels and angles.
