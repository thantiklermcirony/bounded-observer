# How a small laboratory can force a large private record

**Daniel John Murray · Bounded Observer R443 · Written theorem for review**

[Guide](README.md) · [Main result](Main.md) · [Closed room](Room.md) · [Earlier finite examiner](../Draft-R439/Witness.md) · [Warning budget](../Draft-R442/Dual.md)

An observer can put a finite list of proposed input sequences in superposition. Each quiet visit leaves a partial record of the chosen input in the environment. Even when two such records overlap, the cumulative loss of coherence can force a large private dimension. The observer never needs to read the environment.

## 1 · Access and claim

Use the [closed laboratory](Room.md) with a port of fixed dimension $h$. Count the port, sequence label, clock, program selector and all other working registers. The visible time flag has a further $N+1$ states, initially quiet. The laboratory applies a single fixed unitary before each quiet visit. The final effect may test quiet and any subspace of the laboratory. There is no external storage. The replacement starts pure and independent, with private dimension $m$ and no internal disposal.

For a basis letter $i$ the target's quiet dilation on visit $j$ is

```math
 |i\rangle\longmapsto\sqrt{p_i}\,|i\rangle|e_{i,N}\rangle_j,\qquad
 p_i=2^{-d_i/N},\qquad d_i\ge0 .
```

The target uses a fresh environment at each visit. The unit vectors $e_{i,N}$ converge to $e_i$ in a common finite space and need not be orthogonal. The warning effect is $\mathrm{diag}(1-p_i)$. The proof uses just the quiet terminal block.

For a distribution $z$ on the letters define, in bits,

```math
 H(z)=S\!\left(\sum_i z_i |e_i\rangle\langle e_i|\right),\qquad
 d(z)=\sum_i z_i d_i,\qquad
 R_\epsilon=\max_{0\le x\le1,\,z:\,x d(z)\le-\log_2\epsilon} x H(z).
```

These are the [R442](../Draft-R442/Main.md) quantities because tracing over the orthogonal output letters removes every off-diagonal input term from the complementary state.

At tolerance $0<\epsilon<1$ and laboratory log dimension rate at most $b$, **one sequence of laboratory designs forces private rate at least $\min(b,R_\epsilon)$**. The controls can be selected before seeing any proposed replacement. The final support test can depend on that proposal. This lower bound applies to every displayed dilation. Upper constructions based on mixtures of unitaries have their own hypotheses.

## 2 · A finite test for all private dimensions at once

Fix $1\le n\le N$ and an integer $L\ge1$. Take $L$ words $w_a$ of length $n$, allowing repetitions. Start the label register in $L^{-1/2}\sum_a |a\rangle$, the cyclic clock at zero and the port at basis letter zero. Number letters modulo $h$ and put $w_{a,0}=0$. On clock position $j-1$ apply
$$
 |a,j-1,r\rangle\longmapsto
 |a,j\bmod n,(r+w_{a,j}-w_{a,j-1})\bmod h\rangle,\qquad 1\le j\le n .
$$
This is a single permutation, including on unexpected port inputs. Under the target the port reaches $w_{a,j}$ on each quiet branch. There is no erasure. The working dimension is $hnL$, or $(N+1)hnL$ including the visible flag. The word list specifies the fixed gate. This charges all physical registers, with no gate description or synthesis cost as in the laboratory model.

Write $p_w=\prod_{j=1}^n p_{w_j}$ and $e_w=\bigotimes_{j=1}^n e_{w_j,N}$. The target quiet vector is

```math
 L^{-1/2}\sum_a |a,0,w_{a,n}\rangle\otimes\sqrt{p_{w_a}}\,|e_{w_a}\rangle .
```

The labels are orthogonal even if words repeat. By the Schmidt decomposition the unnormalized laboratory output has the same nonzero eigenvalues as the environment matrix
$$
 Y=L^{-1}\sum_a p_{w_a}|e_{w_a}\rangle\langle e_{w_a}|.
$$
For the replacement, project onto quiet **only at the terminal tick**. The resulting joint vector is pure, so its quiet laboratory support has rank at most $m$. Testing quiet and the complement of that support gives a probability difference at least

```math
 \mathrm{tail}_m(Y)=\mathrm{Tr}\,Y-\sum_{j=1}^m\lambda_j^\downarrow(Y),
```

padding the decreasing eigenvalue list with zeros. Indeed any rank-$`m`$ projection captures at most the first $m$ eigenvalues, by taking its diagonal in an eigenbasis. The test is valid even if the replacement creates coherence between flag values.

**Finite bound.** For each distribution $z$ put

```math
 T=\sum_i z_i p_i |e_{i,N}\rangle\langle e_{i,N}|,\qquad
 M=T^{\otimes n},\qquad s=\mathrm{Tr}\,M,\qquad
 V=2\left(\sum_i z_i p_i^2\right)^n-s^2-\mathrm{Tr}(M^2).
```

One list gives, simultaneously for all $m$, worst event error at least

```math
 \boxed{\displaystyle
 \left[\mathrm{tail}_m(M)-\sqrt{(m+1)V/L}\right]_+.} \tag{1}
```

Thus when $`\mathrm{tail}_m(M)>\epsilon`$, taking $`L>(m+1)V/(\mathrm{tail}_m(M)-\epsilon)^2`$ excludes every replacement of dimension at most $m$ at that tolerance.

Draw the words independently from $z^{\otimes n}$ at design time. For $X=p_w|e_w\rangle\langle e_w|$, $\mathbb E X=M$ and $`\mathrm{Tr}(X^2)=(\mathrm{Tr}\,X)^2=p_w^2`$. Independence gives

```math
 \mathbb E\!\left[(\mathrm{Tr}(Y-M))^2+\|Y-M\|_F^2\right]=V/L
```

in unnormalized Frobenius norm. The [finite mean identity](Sample.lean) applies to the real inner product space of pairs $`(\mathrm{Tr}\,X,X)`$ with the sum of squared norms. Fix a list no worse than this mean. For a projection $P$ onto the first at most $m$ eigendirections of $Y$, the discrepancy on $I-P$ is bounded by

```math
 |\mathrm{Tr}(Y-M)|+\sqrt m\,\|Y-M\|_F\le\sqrt{(m+1)V/L}.
```

This Cauchy–Schwarz estimate proves (1). It also gives $`|\mathrm{Tr}\,Y-s|\le\sqrt{V/L}`$. No resampling or intermediate query is used.

**Small example.** Set $N=n=2$, $d_0=d_1=1$, $z=(1/2,1/2)$ and $|\langle e_{0,N},e_{1,N}\rangle|=3/5$. Use all four binary words once. Here $Y=M$, and the one-letter normalized eigenvalues are $4/5,1/5$. The all-quiet mass is $1/2$, with spectrum $(0.32,0.08,0.08,0.02)$. A private dimension of one therefore gives a gap of at least $0.18$ on the full flagged experiment. The working laboratory has 16 dimensions.

## 3 · The accessible entropy rate

Take $n/N\to x>0$, $\log_2 L/N\to b>0$ and allow the sampling distributions to converge to $z$. Then

```math
 s=\left(\sum_i z_i p_i\right)^n\longrightarrow 2^{-xd(z)},\qquad
 H_N=S(T/\mathrm{Tr}\,T)\longrightarrow H(z)
```

where the finite expressions use the current distributions. The first limit follows by expanding $2^{-d_i/N}$ uniformly over the finite alphabet. The second follows by continuity. In particular the survival factor remains in the answer.

For any $\eta>0$, split the spectrum of $M/s$ at $\lambda=2^{-n(H_N-\eta)}$. Its mass above $\lambda$ is at most $v_N/(n\eta^2)$ by Chebyshev applied to the sum of independent single-letter self-informations. Here $v_N$ is the variance of $-\log_2 y$ when an eigenvalue $y$ of $`T/\mathrm{Tr}\,T`$ is drawn with its own weight. Zero eigenvalues are omitted. The variances are uniformly bounded since $y(\log_2 y)^2$ extends continuously to zero and the dimension is fixed. The largest $m$ remaining terms have total mass at most $m\lambda$. Hence (1) gives

```math
 \epsilon_N\ge
 s\left(1-\frac{v_N}{n\eta^2}-m\,2^{-n(H_N-\eta)}\right)
 -\sqrt{(m+1)V/L}. \tag{2}
```

Take $\eta=n^{-1/4}$. Since $0\le V\le2$, every replacement with upper private rate $R<\min(b,xH(z))$ has limiting lower error at least $2^{-xd(z)}$. One list sequence works for every strict rate gap.

## 4 · One design for all budgets

For each horizon include a program register for every $1\le n\le N$ and every letter distribution with denominator $N$. There are $J\le N(N+1)^h$ choices. Fix a successful list separately for each. Use an $N$-position clock, performing the prescribed additions through the selected $n$ and zero additions afterwards. The terminal clock position is known and replaces the zero in the quiet-vector formula. This remains one fixed reversible control, with the initial program selected in a basis state. Counting even the flag, the dimension is $(N+1)hNJL$. For $b>0$ take $L=\lfloor 2^{bN}/((N+1)hNJ)\rfloor$ at sufficiently large horizons. Then $\log_2 L/N\to b$. Rounding the desired prefix and distribution to this grid preserves both limits in (2).

For any $R<\min(b,R_\epsilon)$ choose $x,z$ with $xH(z)>R$ and $xd(z)<-\log_2\epsilon$. Such a choice follows by slightly shortening a maximizing prefix. The resulting limiting lower error strictly exceeds $\epsilon$. This proves the claimed obstruction, also on any subsequence of dimensions with that smaller upper rate. If $b=0$ or $R_\epsilon=0$ the rate lower bound is immediate.

**Error constant.** For $`0<R<\min(b,\max_z H(z))`$, define

```math
 C(R)=\min\{x d(z):0\le x\le1,\ xH(z)\ge R\}.
```

With private budget $\lfloor2^{NR}\rfloor$, the same design forces
$$
 \liminf_{N\to\infty}\epsilon_N\ge 2^{-C(R)}.
$$
Indeed choose a minimizer at $R'>R$ still in the indicated interval and use its grid approximations. Equation (2) gives $2^{-C(R')}$ in the limit inferior. Let $R'$ decrease to $R$ by [interior continuity](../Draft-R442/Dual.md). The initial program and terminal effect are among the allowed variable preparations and measurements. See [Main](Main.md) for the matching bound and its scope. At a storage boundary an exponential rate alone may leave the finite error undetermined.

## Related methods

The entropy of a pure signal ensemble and coding across many uses appear in [Hausladen, Jozsa, Schumacher, Westmoreland and Wootters](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.54.1869). Independent word sampling and spectral typicality also appear in [Holevo, sections 2 and 6](https://arxiv.org/pdf/quant-ph/9611023#page=6). Here a code supplies an examiner's reversible control. The observer tests the spectrum left on the accessible side of a purification. No decoding of inaccessible signals is assumed.
