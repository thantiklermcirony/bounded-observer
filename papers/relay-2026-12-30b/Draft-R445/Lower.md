# How one finite laboratory constrains a mixed starting state

**Daniel John Murray · Bounded Observer R445 · Written lower bound for review**

[Main theorem](Main.md) · [One laboratory in R443](../Draft-R443/Code.md) · [The orthogonal case in R444](../Draft-R444/Entropy.md)

If two inputs leave partly overlapping records, counting distinct input histories can overstate the memory needed to imitate them. The useful quantity is how much probability a small subspace can capture. Different stopping times constrain different parts of the same starting spectrum.

## 1 · The experiment and the lower bounds

At horizon $N$ a quiet visit has the dilation

```math
 |i\rangle\longmapsto\sqrt{p_i}\,|i\rangle |e_{i,N}\rangle,
 \qquad p_i=2^{-d_i/N},\quad i=0,1 .
```

The costs $d_i$ are fixed, finite, nonnegative and may differ. The target supplies a fresh environment at each visit. The two unit vectors have overlap $c_N=\langle e_{1,N},e_{0,N}\rangle$ with $|c_N|\to c\in[0,1]$. Their span has dimension at most two. No convergence of their phases is needed. A warning sets the visible time flag and stops the examiner. Only the terminal quiet block is used below. All probabilities include the chance of reaching that block.

Use the [closed laboratory](../Draft-R443/Room.md). One fixed laboratory unitary acts before each active visit. Preparations, the terminal tick through $N$ and the final effect on laboratory and flag may vary. The simulator acts unitarily with private dimension $m=m_N$ and starting state $\sigma_N$ independent of the laboratory and common to all tests. There is no disposal, fresh private input or accessible purifier. Let $\epsilon_N$ be the worst absolute error in an event probability.

Write $h_2$ for binary entropy in bits. For $z\in[0,1]$ put

```math
 H(z)=h_2\!\left(\frac{1-\sqrt{1-4z(1-z)(1-c^2)}}{2}\right),
 \qquad d(z)=(1-z)d_0+zd_1 .
```

The entropy comes from a mixture of two unit vectors with weights $1-z,z$. Its trace is one and its determinant in a two-dimensional realization is $z(1-z)(1-c^2)$. Define

```math
 R_u=\max_{0\le x,z\le1,\;2^{-xd(z)}\ge u} x H(z),
 \qquad g(u)=\min(b,R_u),\qquad 0<u<1 .
```

Here $b$ limits the laboratory log dimension per visit. All logarithms are to base two.

**Claim.** One sequence of laboratory designs of rate at most $b$ forces, for every simulator with $\limsup_N\epsilon_N\le\epsilon\in(0,1)$ and $\limsup_N(\log_2 m_N)/N\le a$,

```math
 \boxed{\displaystyle
 \liminf_N \frac{\log_2(m_N\mathrm{rank}\,\sigma_N)}{N}\ge g(\epsilon),
 \qquad
 \liminf_N \frac{S(\sigma_N)}{N}\ge
 \int_\epsilon^1 [g(u)-a]_+\,du .}
```

In particular $2a\ge g(\epsilon)$ since $`\mathrm{rank}\,\sigma_N\le m_N`$. For a pure launch $a\ge g(\epsilon)$. Here $`[t]_+=\max(t,0)`$. The design can be fixed before seeing the simulator. The terminal effect may depend on it. This is a worst-case laboratory bound.

## 2 · A finite test of the entire eigenvalue list

Use a program for each $1\le n\le N$ and $`z\in\{0,1/N,\ldots,1\}`$. Each program specifies $L$ binary words $w_a$ of length $n$, possibly repeated. The choice of words is made below. Start the program in a basis state, the clock and port at zero and the labels in $L^{-1/2}\sum_a|a\rangle$. At clock position $j-1$ flip the port by $w_{a,j}\mathbin{\mathrm{xor}}w_{a,j-1}$ for $j\le n$, with $w_{a,0}=0$. Do nothing to the port at later positions. Advance the clock modulo $N$. This is a single permutation on every input, controlled by program and label.

With $J=N(N+1)$ programs the dimension including even the visible flag is $2(N+1)NJL$. For $b>0$ use $L=\lfloor2^{bN}/(2(N+1)NJ)\rfloor$ at sufficiently large $N$, so $(\log_2 L)/N\to b$. The lists define the gate. Description length and synthesis cost are outside this model.

Stop at $n$. Write $p_w=\prod_j p_{w_j}$ and $e_w=\bigotimes_j e_{w_j,N}$. The target quiet vector is a sum of $`\sqrt{p_{w_a}/L}\,|a,\mathrm{rest}_a\rangle |e_{w_a}\rangle`$ with orthogonal laboratory labels. By Schmidt decomposition the unnormalized quiet laboratory block has the same nonzero spectrum as
$$
 Y=\frac1L\sum_a p_{w_a}|e_{w_a}\rangle\langle e_{w_a}| .
$$
Let $`\mathrm{tail}_r(Y)`$ be its trace minus the largest $r$ eigenvalues, padding with zeros. Any rank-at-most-$`r`$ projection captures at most those $r$ eigenvalues in sum, by taking its diagonal in the eigenbasis.

Order the private launch eigenvalues $\lambda_1\ge\cdots\ge\lambda_m\ge0$. For each of the first $K$ launch eigenvectors the joint state after terminal projection onto quiet is a single possibly unnormalized vector. The span of its laboratory supports over these $K$ vectors has dimension at most $mK$. Test for quiet and the complement of that span. Only the remaining eigenvectors can contribute to this event for the simulator. Hence for every $0\le K\le m$,

```math
 \sum_{j>K}\lambda_j\ \ge\
 \big[\mathrm{tail}_{mK}(Y)-\epsilon_N\big]_+ . \tag{1}
```

No eigenvector is selected during the experiment. The decomposition uses linearity in the initial state. The flag is projected only at the terminal tick, allowing even coherent flag amplitudes in a rival device.

## 3 · Spread over many dimensions with overlapping records

For a program $(n,z)$ put $z_0=1-z,z_1=z$ and

```math
 T=\sum_i z_i p_i|e_{i,N}\rangle\langle e_{i,N}|,\quad
 M=T^{\otimes n},\quad q=\mathrm{Tr}\,M,\quad
 V=2\left(\sum_i z_i p_i^2\right)^n-q^2-\mathrm{Tr}(M^2).
```

Draw $L$ independent words from the product distribution with one-letter weights $z_i$. For $X=p_w|e_w\rangle\langle e_w|$ we have $\mathbb E X=M$ and $`\mathrm{Tr}(X^2)=(\mathrm{Tr}\,X)^2=p_w^2`$. Independence gives

```math
 \mathbb E\left[(\mathrm{Tr}(Y-M))^2+\|Y-M\|_F^2\right]=V/L ,
```

where the Frobenius norm uses the ordinary trace. Fix a list no worse than the mean for each program. The same list works for all ranks. Indeed on a projection onto the leading at most $r$ directions of $Y$, the trace discrepancy is at most $`\sqrt r\,\|Y-M\|_F`$. Including the total trace discrepancy costs at most $\sqrt{(r+1)V/L}$ by Cauchy–Schwarz. Thus (1) gives the simultaneous finite certificate

```math
 \boxed{\displaystyle
 \sum_{j>K}\lambda_j\ \ge\
 \max_{n,z}\left[\mathrm{tail}_{mK}(M)
 -\sqrt{(mK+1)V/L}-\epsilon_N\right]_+ .} \tag{2}
```

The right side uses just the two eigenvalues of $T$, their products with binomial multiplicities, and scalar inputs. The random choice establishes existence at design time. There is no random resampling by the examiner.

**Finite entropy check.** Write the right side of (2) as $f(K)$. If $f(m)>0$ this dimension is impossible. Otherwise set $f(0)=1$. The resulting sequence is decreasing in the weak sense and convex on the integer grid. Indeed removing successive blocks of $m$ eigenvalues removes decreasing masses, the negative square root is convex, and taking a maximum and raising the left endpoint preserve convexity. Thus $\nu_j=f(j-1)-f(j)$ is a decreasing probability list. Its first $K$ entries sum to $1-f(K)$, at least the mass of the first $K$ launch eigenvalues. The [finite entropy argument in R444](../Draft-R444/Entropy.md) gives $S(\sigma_N)\ge-\sum_j\nu_j\log_2\nu_j$ with zero entries omitted.

To control the leading eigenvalues, put $`H_N=S(T/\mathrm{Tr}\,T)`$. Draw a positive eigenvalue $y$ of this normalized matrix with probability $y$, counting multiplicities. Write $v_N$ for the variance of $-\log_2 y$. It is uniformly bounded since $y(\log_2 y)^2$ extends continuously to zero and there are at most two terms. For any $\eta>0$ the spectral mass of $M/q$ above $2^{-n(H_N-\eta)}$ is at most $v_N/(n\eta^2)$ by Chebyshev on the sum of $n$ independent self-informations. Removing that exceptional mass leaves at most $2^{-n(H_N-\eta)}$ per direction. In particular

```math
 \mathrm{tail}_r(M)\ \ge\
 q\left(1-\frac{v_N}{n\eta^2}-r\,2^{-n(H_N-\eta)}\right). \tag{3}
```

This smoothing is a bound on a spectrum. No physical filtering or reading of the environment is needed.

Choose grid programs with $n/N\to x>0$ and weights tending to $z$. Then $q=(\sum_i z_i p_i)^n\to 2^{-xd(z)}$ by the first-order expansion of $p_i$, and $H_N\to H(z)$ by the two eigenvalues above with the finite weights proportional to $z_i p_i$. Taking $\eta=n^{-1/4}$ and using $0\le V\le2$, (2) and (3) imply

```math
 \liminf_N \sum_{j>K_N}\lambda_j\ \ge\
 [2^{-xd(z)}-\epsilon]_+
 \quad\text{if}\quad
 \limsup_N\frac{\log_2\max(1,m_N K_N)}N<\min(b,xH(z)). \tag{4}
```

This holds on every subsequence with the indicated strict gap.

## 4 · Rank, probability tails and entropy

Take $`K_N=\mathrm{rank}\,\sigma_N`$. If the claimed rank bound failed, a subsequence would have rate strictly below $g(\epsilon)$. Choose an optimizer for $R_\epsilon$ and shorten its prefix slightly. The strict rate gap persists and $2^{-xd(z)}>\epsilon$, including when the cost vanishes. Equation (4) would force a positive mass beyond the rank. This proves the first bound.

For $v\ge0$ count in $K_N$ the eigenvalues strictly greater than $2^{-Nv}$. Then $K_N\le 2^{Nv}$. Ties remain in the tail
$$
 T_N(v)=\sum_{\lambda_j\le 2^{-Nv}}\lambda_j .
$$
For any $u\in(\epsilon,1)$ with $g(u)>a+v$, an optimizer for $R_u$ satisfies the strict gap in (4). Consequently $\liminf_N T_N(v)\ge u-\epsilon$. The same designs work for every such $u$ and $v$. Since $g$ is nonincreasing, these $u$ form an initial interval in $(\epsilon,1)$, possibly empty. Taking the supremum with zero included yields

```math
 \liminf_N T_N(v)\ \ge\
 \int_\epsilon^1 \mathbf 1_{\{g(u)>a+v\}}\,du . \tag{5}
```

The strict inequality respects plateaus at the laboratory cap. No continuity of an inverse cost curve or control at equality of exponential rates is required.

Each positive eigenvalue contributes $\lambda_j$ up to height $-\log_2(\lambda_j)/N$ in $T_N$. Therefore $`S(\sigma_N)/N=\int_0^\infty T_N(v)\,dv`$. Fatou's lemma, (5) and exchange of the two nonnegative integrals give the second bound,

```math
 \liminf_N\frac{S(\sigma_N)}N
 \ \ge\ \int_\epsilon^1\int_0^\infty
 \mathbf 1_{\{v<g(u)-a\}}\,dv\,du
 \ =\ \int_\epsilon^1[g(u)-a]_+\,du .
```

When $b=0$ or $c=1$, both rate lower bounds are zero. For $c=0$ the limiting entropy is $h_2(z)$ as in R444, even if finite overlaps are nonzero. If both warning costs vanish, $g(u)$ is constant at $`\min\{b,h_2((1-c)/2)\}`$, since the maximum occurs at $z=1/2$. In every case the claim concerns the memory needed to reproduce the specified observations. It uses no assumption that the simulator carries a classical history of the input.
