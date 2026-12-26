# What does turning the same clock tell us?

**Daniel John Murray · The Bounded Observer · R196 · Spectral test**

[Guide](README.md) · [Formal inequalities](Window.lean) · [Calculations](window.py) · [Results](window.txt) · [Measured comparison](Bench.md)

A single frequency can last indefinitely even with other states at the very same energy. Test an entire range of frequencies by changing one local term while leaving its coupling to the rest fixed. Under that restriction, a persistently visible sharp line can sweep through an open interval **if and only if the rest of the apparatus has zero coupling weight in that interval**. The rest may contain states there. It is their access to this particular reading that matters.

We also give a finite bound, a test for which knob actually changed and an exact example with two ways to tune the same clock. These arguments concern spectral lines under stated dynamics. A human observer or a working digital memory need not be a sharp spectral line.

## 1 · A physical response

Fix total momentum, conserved labels and preparation of all supplies. Pick a normalized state $b$ that the experiment prepares and compares with itself. Call it the port. Split off this one direction. In its orthogonal complement let $K$ be self-adjoint, $v$ a finite-norm coupling and $`\nu(J)=\|\mathbf 1_J(K)v\|^2`$. Consider

```math
 H_e=\begin{pmatrix}e&v^\dagger\\v&K\end{pmatrix},\qquad
 G_e(z)=\langle b,(z-H_e)^{-1} b\rangle ,\qquad z=E+i\eta,\quad\eta>0 .
```

Only the real port energy $e$ is adjustable here. Each setting is a separate static Hamiltonian. Neither a time-dependent sweep under one Hamiltonian nor costless switching is implied. In each closed run the **total** energy is conserved. The complement includes any clock, recoil, battery, memory and measuring interaction still present. A changing background is a different hypothesis.

The [R191 time-return construction](https://github.com/thantiklermcirony/bounded-observer/blob/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/relay-2026-12-25/Inside-R191/Clock.md) yields this response with the overall sign reversed from its $H-z$ convention. Here $`G_e=-i\int_0^\infty e^{izt}\langle b,e^{-itH_e}b\rangle\,dt`$. It presumes coherent evolution, phase-sensitive comparison, an identified port and a reference for time. An infinite bath requires an extension beyond a finite matrix return law. Use finite truncations for finite apparatus claims.

This is a regular Friedrichs–Lee model. The coupling measure, inverse-square condition for a visible eigenvalue and resolvent theory have established precedents. See [Facchi, Ligabò and Lonigro, theorem 4.3](https://arxiv.org/pdf/1910.05957#page=14). We use these ideas to ask how much of a moving record can remain tunable and to separate single protected settings from ranges of settings.

## 2 · The observable ceiling

Write $`A=-\eta\,\mathrm{Im}\,G_e`$. It is the spectral average of $\eta^2/((E-x)^2+\eta^2)$ in $b$, between zero and one. A point mass at $E$ with port weight $p$ implies $A\ge p$ at every width. Large $A$ at a single width alone cannot establish a point mass.

Eliminating the complement gives

```math
 G_e(z)^{-1}=z-e-\int\frac{d\nu(x)}{z-x},\qquad
 X=\int\frac{d\nu(x)}{(x-E)^2+\eta^2}
   =\frac{\mathrm{Im}\,G_e(z)^{-1}}{\eta}-1 .
```

With $Y=\mathrm{Re}(G_e^{-1})/\eta$,

$$
 A=\frac{1+X}{Y^2+(1+X)^2}\le\frac{1}{1+X}.
$$

The right side is **independent of the knob**. It is attained when $e$ can be set to cancel the real part of the inverse response. One complex measurement therefore predicts the maximum at that frequency over all independent port detunings. It does not predict what a knob that also changes $K$ or $v$ will do.

A record stopping at time $T$ has complex truncation error at most $e^{-\eta T}/\eta$. If the total complex error including sampling is at most $\epsilon<|\widehat G|$, the inverse error is at most $\epsilon/(|\widehat G|(|\widehat G|-\epsilon))$. Divide that by $\eta$ for an error in $X$. Small measured amplitudes can destroy the inference. All quoted frequency factors use $\hbar=1$.

## 3 · A bound for a finite number of settings

Partition an interval $I$ of width $W$ into $N$ equal cells. Use each cell center $E_j$ and take $\eta=W/(2N)$. Assume measurements at the centers, possibly at **different** knob settings, have lower scores $p_j>0$ after errors. Each cell contributes at least its coupling mass divided by $2\eta^2$ to $X_j$. Thus

$$
 \nu(I)\le 2\eta^2\sum_{j=1}^N(1/p_j-1).
$$

If every $p_j\ge p>0$, this gives

```math
 2N p\,\nu(I)\le W^2(1-p).
```

A common lower bound on the scores at arbitrarily fine resolutions implies $\nu(I)=0$. Even a singular measure or a single accessible atom inside the interval is covered. A finite count puts a bound on mass. It cannot certify an exactly empty interval. Use only the covered cells if the design has holes.

Conversely suppose $\nu$ vanishes on an open interval. For each $E$ there choose

$$
 e(E)=E+\int\frac{d\nu(x)}{x-E}.
$$

The vector $(1,(E-K)^{-1}v)$ is an unnormalized eigenvector. The inverse is taken on the subspace generated by $v$, using the gap in its spectral measure. Extra states orthogonal to that subspace are immaterial. Its normalized port weight and slope are

$$
 p(E)=\left(1+\int\frac{d\nu(x)}{(x-E)^2}\right)^{-1}=\frac{dE}{de}>0 .
$$

The function $e(E)$ is strictly increasing. On every compact subinterval the weight has a positive lower bound. This proves the stated equivalence for a tunable line with uniform visibility on compact subintervals and enough range of the real control. It also shows why the hypothesis has content when the control interval is specified in bare units. For a normalized norm-continuous family of eigenvectors $\psi_e$ with nonzero port overlap, subtract the two eigenvalue equations at $e$ and $e'$ to get

$$
 (E'-E)\langle\psi_e,\psi_{e'}\rangle
 =(e'-e)\langle\psi_e,b\rangle\langle b,\psi_{e'}\rangle .
$$

The local slope is the port weight even at an embedded point. An open interval of such settings covers an open interval of energies. No differentiability assumption on the vectors is needed.

[Window.lean](Window.lean) checks the scalar ceiling, finite cover and its implication for the threshold of an open channel. Its **Readable** condition uses only tests approaching a specified energy from below. It requires the measured lower bound at every resolution in every sufficiently short left interval. **OpenAbove** requires nonzero coupling weight in every open subinterval above a threshold. Their conjunction forces the specified energy to be at or below that threshold. These two premises are independently interpretable. The physical reduction to the scalar quantities is the argument above.

## 4 · An internal check on the knob

Here is an independent test for a hidden change of the coupling. For detuning $\delta$ the predicted difference $G_{e+\delta}^{-1}-G_e^{-1}$ is the real constant $-\delta$. An imaginary difference detects a change in $X$. A real difference varying with frequency also rejects the fixed environment. To accept approximate agreement, include errors on both inverses and on the change in bare energy.

Suppose each complement has at most $n$ distinct frequencies of nonzero coupling weight. With **known detuning**, agreement at $n$ distinct points in the upper half plane implies equality of the visible coupling measures. To see this, subtract the constant and put the difference of the two transforms over their common denominator of at most $2n$ distinct real poles. Its real numerator has degree at most $2n-1$. Each upper-half-plane zero brings its complex conjugate. Thus the numerator vanishes and the residues coincide. If the constant is fitted from these same data, use $n+1$ points since the degree bound is then $2n$. This identifies only the part reached by $v$. Entire unseen systems and unitary changes of coordinates remain possible.


These counts are sharp even with positive weights. Put

$$
 D(z)=\prod_{k=1}^{2n}(z-k),\qquad P(z)=\prod_{j=1}^{m}(z^2+j^2).
$$

The residues $P(k)/D'(k)$ alternate in sign. Split them into two positive measures of $n$ atoms each. For $m=n-1$ the difference of their transforms is $P/D$ and vanishes at all $m$ probes $ij$. For $m=n$ the difference is $P/D-1$ and is the same real constant at all $n$ probes. An unknown detuning can absorb it. In both cases the next probe distinguishes the two. [Exact arithmetic](window.py) checks these constructions through ten atoms per measure.

The count is an exact identification result for a finite visible spectrum. Extrapolation can be ill-conditioned in noise. Agreement at a finite list of frequencies cannot certify the same claim for an unrestricted continuum. A rejection can be informative even when acceptance cannot.

## 5 · Use in the programme

[Carrier](Carrier.md) constructs a clock with two ways of changing the reading. One changes the visible coupling measure and protects the sharp line. The other exposes the surrounding continuum. [Transport](Transport.md) asks when the second kind of adjustment can force different species to share a limiting speed. [The laboratory comparison](Bench.md) gives a scale for the change of a peak under a local frequency adjustment and identifies missing measurements.
