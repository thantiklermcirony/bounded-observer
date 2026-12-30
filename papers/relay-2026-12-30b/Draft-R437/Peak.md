# A law that fails at the centre of the window

**Daniel John Murray · Bounded Observer R437 · Written theorem for review**

[Guide](README.md) · [Experiment](Bell.md) · [Spectral test](Clock.md) · [Calculations](peak.py) · [Results](peak.txt)

An observer may care about a particular hidden state, including one left after a long sequence of quiet outcomes. This changes the question from the averaged trace errors in [R433](../Draft-R433/Paths.md). Can an arbitrary state hide a large error at a chosen intermediate time among many harmless waits?

## An energy-independent bound

For the lifted generator $G$ write $r$ for its number of distinct energies and $F(t)=R_0e^{-itG}J$ for the escaping amplitude. Put $D(t)=F(t)^\dagger F(t)$ and $`\bar D=T^{-1}\int_0^T D(t)\,dt`$ for $T>0$. For $`0<s<T`$ we have the **operator inequality**
$$
 D(s)\preceq\frac{rT}{\min(s,T-s)}\bar D .
$$
In particular, at the midpoint the mean detection probability is at least the midpoint probability divided by $2r$, in every hidden state. No frequency separation enters.

The scalar estimate is the finite Fourier leverage bound in [Avron et al., Theorem 13](https://arxiv.org/pdf/1812.08723#page=21). We include its short finite-space proof and a physical family showing the scale persists in repeated Bell measurements.

**Proof.** Let $a=\min(s,T-s)$ and choose an orthonormal basis $f_j$ for the scalar exponential span of the $r$ frequencies in ordinary $L^2([0,a],dt)$. With $k(u)=\sum_j |f_j(u)|^2$ we have $`\int_0^a k(u)\,du=r`$. For any hidden vector $x$ and any $u\in[0,a]$, the function $v\mapsto F(s-u+v)x$ has coordinates in this same span. Evaluation at $v=u$, followed by Cauchy–Schwarz on the coefficients, gives

```math
 \|F(s)x\|^2\le k(u)\int_{s-u}^{s-u+a}\|F(t)x\|^2dt
 \le k(u)\int_0^T\|F(t)x\|^2dt .
```

Average over $u$. This argument uses the trace of the orthogonal projection onto a translation-invariant family of functions on sliding intervals. It applies to any finite vector exponential sum, including repeated frequencies after combining coefficients. A bound $r\le d^2h$ follows from the lifted dimension.

**Consequence.** If the midpoint red effect dominates $\eta I$ on the complement of the permanent spectator sector, independent uniform redraws have excess miss probability at most $(1-\eta/(2r))^n$ after $n$ visits. The inequality applies to the state left by previous quiet visits, and the two sectors do not couple. A single input with a large midpoint error is insufficient for this particular rate guarantee.

## Linear dependence is necessary

Let $h$ be even, $`L=\mathrm{diag}(2\pi j/T)_{0\le j<h}`$, $U(t)=e^{-itL}$, $v$ the uniform unit vector, $Q=vv^\dagger$ and $V=I-2Q$. For a qubit with $K=0$ let $H$ have the two conditional blocks $L,VLV$. There are only $r=h$ distinct lifted energies. Take $x=U(T/2)^\dagger v$, orthogonal to $v$ by the alternating signs.

The hidden quiet contraction is
$$
 M(t)=\tfrac12[U(t)+VU(t)V]=QU(t)Q+(I-Q)U(t)(I-Q).
$$
From $x$ the red probability is $|v^\dagger U(t)x|^2$. It is one at the midpoint and zero at both endpoints. Yet $\mathbb E_t U(t)^\dagger Q U(t)=I/h$ by integrating the distinct Fourier modes. The uniform mean is **exactly $1/h$**. Every quiet result keeps the hidden state in $v^\perp$, and the same average holds for every normalized state in that subspace. On $v$ the mean red probability is $1-1/h$. Consequently
$$
 \ker\bar D=0,\qquad s_n(|x\rangle\langle x|)=(1-1/h)^n .
$$
The mean waiting time is $h$. No constant independent of the number of modes can replace the linear factor in the midpoint bound. These statements leave at most a factor of two in the worst possible ratio of midpoint to mean.

The preparation $x$ is a particular internal state. Under uniform hidden launch on this example the average red probability is $2(h-1)/h^2$ and the midpoint probability is $2/h$. The dramatic loss concerns state-specific prediction. It does not contradict an averaged guarantee. All claims in this note use finite-dimensional unitary dynamics and ideal timing.
