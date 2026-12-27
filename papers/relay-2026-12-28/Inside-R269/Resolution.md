# How much can a finite table of gap counts resolve?

[Guide](README.md) · [Calculation](resolution.py) · [Output](resolution.txt)

At a fixed deadline, let $P$ be the law of two durations $(a,b)\in[0,D]^2$, with a separate outcome $`*`$ for no hit. The observation model for this paper is the ideal mean of the gap sign, scored zero on a miss,

```math
C(h,k)=\int_{[0,D]^2}\cos(ha)\cos(kb)\,dP .
```

The setting $(0,0)$ measures the hit mass. Ask how well the law can be recovered **without a model for its shape**. Use the largest expectation error $W$ over all real tests that change by at most $|\Delta a|+|\Delta b|$ on hits and by at most $D$ between any hit and a miss. This is the dual first Wasserstein distance with that cost. Subtract the value at $`*`$ so tests are bounded by $D$.

## 1 · Two sharp resource laws

The following are worst-case results over **all** laws, including atoms. Constants in $\asymp$ are numerical.

| Resource | Smallest worst-case error in $W$ |
|---|---|
| $N$ deterministic mean queries, each with arbitrary absolute error at most $\epsilon\le1/4$ | $\asymp D\big[N^{-1/2}+\epsilon\sqrt{\log(2/\epsilon)}\big]$ |
| $S$ independent launches, one gap sign or miss per launch | $\asymp D S^{-1/4}$ in expectation |

At $\epsilon=0$ omit the second term. Both lower bounds allow the next setting to depend on earlier data. For launches the experimenter may also randomize. No coherent reuse between launches is allowed. The upper bounds only need a square harmonic grid. With $m+1$ settings per axis, the largest control is $\pi m/D$. Roughly doubling linear resolution requires four times the settings or sixteen times the launches in these respective worst-case models.

The launch result assumes the probabilities per launch of a hit of each sign are $(C(0,0)\pm C(h,k))/2$. The accuracy of this model at finite carrier separation is a separate issue. Any uniform bound on errors in the means can be included below. Section 6 also covers a restricted class containing a square of possible durations with a common hit mass. A specified physical family with few free parameters might be much easier.

## 2 · A finite error certificate

Scale the square to $[0,1]^2$. Write $C_{ij}=C(i\pi/D,j\pi/D)$ for $0\le i,j\le m$. Put $b_0=1$, $b_i=\sqrt2$ for $i>0$ and

```math
w_{ij}=\frac{b_i b_j}{\max(1,\sqrt{i^2+j^2})},\qquad
\|e\|_w^2=\sum w_{ij}^2 e_{ij}^2,\qquad \ell=\lfloor m/2\rfloor+1.
```

For any candidate law $Q$ with table $C_Q$, measured table $Y$ and true table $C_P$,

```math
\frac{W(P,Q)}D \le
\frac{6}{\ell}+\sqrt{1+2/\pi^2}
\big(\|C_Q-Y\|_w+\|Y-C_P\|_w\big).
```

**Proof.** After scaling the test by $D$, reflect it evenly in each variable with period two. It stays bounded by one and has separate Lipschitz constants at most one. Convolve in each variable with the probability kernel proportional to

$$
\left|\sum_{j=0}^{\ell-1}e^{i\pi jt}\right|^4.
$$

Its integral against $dt/2$ on $[-1,1]$ is $\ell(2\ell^2+1)/3$ before normalization, by summing the squares of the triangular Fourier coefficients. The unnormalized kernel is bounded by $\min(\ell^4,|t|^{-4})$. Integrating $|t|$ times this bound gives at most $\ell^2$, so the normalized first absolute moment is at most $3/(2\ell)$. The two-variable approximation error is at most $3/\ell$ per law. The miss score remains zero.

The resulting polynomial has degree at most $m$ in each variable. In the orthonormal basis $b_i b_j\cos(i\pi x)\cos(j\pi y)$ its coefficients $u_{ij}$ satisfy $|u_{00}|\le1$ and $\pi^2\sum(i^2+j^2)u_{ij}^2\le2$ by integrating the two squared derivatives. The convolution preserves both Lipschitz bounds. Cauchy–Schwarz and the triangle inequality now give the certificate.

**Fitting.** Minimize the weighted residual over laws. A minimizer exists since attainable tables form the convex hull of a compact subset of finite-dimensional space, including the zero table for a miss. Its residual is at most the true noise norm. Grouping modes by $\max(i,j)$ gives

$$
\sum w_{ij}^2\le1+12(1+\log m),\qquad
\sum w_{ij}\le1+6m .
$$

For bounded errors take $m$ of order $\min(\sqrt N,1/\epsilon)$ with $(m+1)^2\le N$, dropping the precision cap for exact data. This proves the first upper bound. Bounded small budgets can use the trivial error $2D$.

**Finite representation.** Any such table uses at most $(m+1)^2+1$ atoms by removing affine dependencies among the points of a finite convex combination. Rounding their coordinates on a mesh of spacing at most $1/(2\pi m^3)$ changes each mean by at most $m^{-2}$. Round weights to a common denominator at least $2m^2((m+1)^2+1)$, rounding down and assigning the shortfall to one atom. This costs at most another $m^{-2}$. The same error order suffices for rounding measured means. Thus finite search with $O(m^2\log(2m))$ bits for a candidate and table preserves the rate. This storage bound does not imply fast search.

**Independent launches.** Let $`n=(m+1)^2<S`$. Allocate $\lceil(S-n)w_{ij}/\sum w\rceil$ launches to entry $ij$. This fits the budget and each empirical mean has variance at most the reciprocal of its allocation. Consequently

```math
\mathbb E\|Y-C_P\|_w^2\le\frac{(\sum w)^2}{S-n}.
```

Taking $m$ of order $S^{1/4}$ proves the second upper bound. A uniform systematic error $\epsilon$ would add at most $\epsilon\sqrt{\sum w^2}$ to the expected noise norm. A control offset $(\Delta h,\Delta k)$ costs at most $D(|\Delta h|+|\Delta k|)$ per mean if the duration law itself stays fixed.

## 3 · What a finite table cannot see

For any deterministic scheme with $N$ mean queries use $J=2(N+1)$ distinct square-grid sites separated by at least $s=1/\lceil\sqrt J\rceil$ in scaled units. Answer every query with its exact mean under the uniform law on these sites. Choose $v\in[-1,1]^J$ orthogonal to the resulting query vectors and to the constant vector, at an extreme point of that intersection. At least $J-(N+1)$ coordinates have magnitude one, since otherwise a nonzero perturbation supported on the unsaturated coordinates would preserve every constraint in both directions.

The laws with weights $(1\pm v_i)/J$ therefore return the same transcript, including in an adaptive scheme. Their distance is at least $Ds/2$. A scaled test assigning $`s\,\mathrm{sgn}(v_i)/2`$ at the sites witnesses this. Such an assignment extends by taking the minimum of each assigned value plus distance from its site, including the zero at the miss. One of the two reconstruction errors is at least half their distance.

For the square harmonic grid a simple pair already hides a full spacing. Set $n=m+1$, use sites $(i/n,0.4)$ for $0\le i\le n$, and take the positive and negative parts of $2(-1)^i/n$ with endpoint weights halved. Each is a probability law. The trapezoid cosine sum vanishes at every measured mode by summing geometric series, while the two supports are $1/n$ apart. Sending each endpoint mass to its neighbour and splitting interior masses equally shows $W=D/n$ exactly.

A separate bandwidth check works even with a continuum of controls $0\le h\le H$. Use the same sites with signed weights $2(-1)^i\binom ni/2^n$. The two laws are still separated by at least $D/n$, while the difference of means at any allowed setting is at most $2\min(1,HD/(2n))^n$ by the binomial formula. If this is at most $2\epsilon$, even infinitely many such noisy settings cannot separate them in the worst case.

## 4 · Why the square root of the logarithm is necessary

Here the controls can be arbitrary real numbers. The construction produces two laws whose means differ by at most $2\epsilon$ **everywhere**. The midpoint table is then a valid answer for both. Work on the unit square and put $m=\lfloor1/\epsilon\rfloor$. Numerical constants below are independent of $m$.

**A Lipschitz test with many Fourier coefficients.** For large $m$ there is a test $f$ supported in $[1/4,3/4]^2$ such that

```math
\sum_{1\le i,j\le m}\left|\int f(x,y)\cos(i\pi x)\cos(j\pi y)\,dx\,dy\right|
\ \gtrsim\ \sqrt{\log m}.
```

To see this, take the $R$ powers of two $n$ between $\sqrt m$ and $m$. Give each scale its own equal vertical strip of the central square. In every complete cell of the $1/n$ grid inside the strip, place an independently signed cone $`\pm(1/(4n)-\text{distance to centre})_+`$ using the sum of the two absolute coordinate differences. Their sum is one-Lipschitz since the supports are disjoint and each linear piece has both partial derivatives bounded by one in magnitude.

For $`n/4\le i,j<n/2`$ a single cone contributes its sign times

$$
L_{ij,n}\cos(i\pi x_{\rm centre})\cos(j\pi y_{\rm centre}),\qquad
L_{ij,n}\gtrsim n^{-3}.
$$

Reflection cancels the sine terms and both centred cosines are at least $\cos(\pi/8)$ on the cone. There are at least $n/(4R)$ consecutive columns and $n/2$ rows for sufficiently large $m$. In either direction the sum of squared centre cosines over $q$ consecutive cells differs from $q/2$ by at most $1/(2\sin(\pi i/n))$ or its $j$ counterpart, by a geometric sum. Thus the variance of the full coefficient is at least a constant times $n^{-4}/R$. Other scales only increase variance. For an independent random sign sum $Z$, expansion gives $\mathbb E Z^4\le3(\mathbb E Z^2)^2$, hence $\mathbb E|Z|\ge\sqrt{\mathbb E Z^2/3}$ by Hölder. The disjoint frequency squares contribute order at least $1/\sqrt R$ each in expectation. Some choice of signs achieves the displayed bound.

**Hide all the coefficients at once.** Form the cosine sum $F$ over those $m^2$ modes, using the signs of the corresponding integrals as coefficients. Let $\psi$ equal one on $[1/4,3/4]$ and taper linearly to zero at 0 and 1. Write $g=\psi(x)\psi(y)F$. Its integral against **any** product of two real-frequency cosines is bounded by a numerical constant $K$. Indeed two integrations on the linear pieces give

```math
\left|\int_0^1\psi(x)e^{iux}\,dx\right|\le\min(1,16/u^2).
```

At any real offset the sum of this bound over translates by $\pi\mathbb Z$ is uniformly bounded, by comparison to the sum of reciprocal squares away from the nearest translate. Expand the two cosine products into exponentials and sum separately in each coordinate. This proves the claim, including $|\int g|\le K$.

Take the zero-mass signed measure

```math
\Delta=c_0\epsilon\left[g\,dx\,dy-\left(\int g\right)\delta_{(0,0)}\right].
```

Because $`\|g\|_1\le\|F\|_2\le m/2`$, a fixed sufficiently small $c_0>0$ gives total variation norm at most two and all cosine integrals at most $2\epsilon$ in magnitude. Complete the two Jordan parts to probabilities with common added mass. Testing their difference against $f$ yields at least a constant times $\epsilon\sqrt{\log m}$, since the taper equals one on its support and $f(0,0)=0$. For the remaining bounded values of $m$, moving mass $\epsilon$ between two sites a unit apart suffices. Restoring $D$ proves the precision lower bound. Together with §3 this matches the first rate up to numerical factors.

## 5 · Why arbitrary choices of launch settings cannot beat the second rate

Choose $2M$ sites spaced by at least $s=1/\lceil\sqrt{2M}\rceil$ in the scaled square, grouped in pairs. A bit vector $`\theta\in\{-1,1\}^M`$ sets the two masses of pair $i$ to $(1\pm\theta_i/2)/(2M)$. There are no misses. The proof allows **any** binary query whose success probability at a site lies in $[0,1]$, including the specified gap observation.

For a chosen query write $g_i^+,g_i^-$ for those probabilities and $\bar g$ for their uniform mean over sites. Write $u$ for the success probability under $\theta$, and $v_i$ for its value after flipping bit $i$. Then

$$
|u-v_i|=\frac{|g_i^+-g_i^-|}{2M},\qquad
v_i\ge\bar g/2,\qquad 1-v_i\ge(1-\bar g)/2 .
$$

The sum of the squared site differences is at most $2M\min(\bar g,1-\bar g)\le4M\bar g(1-\bar g)$. For binary laws the relative entropy satisfies $`\mathrm{KL}(u\|v)\le(u-v)^2/[v(1-v)]`$ by $\log x\le x-1$. Hence $`\sum_i\mathrm{KL}(u\|v_i)\le4/M`$, with constant queries contributing zero.

On any history the rule uses the same next query when evaluating the two likelihoods. Writing the log likelihood ratio as a sum over launches and taking expectations bounds the sum of the $M$ neighbouring transcript divergences by $4S/M$ for each $\theta$. Include independent strategy randomness in the transcript. Total variation distance is at most the square root of relative entropy, by Cauchy–Schwarz on the difference of square roots and $-\log x\ge1-x$ applied to the square-root likelihood ratio. Averaging over uniform bits and neighbours thus gives average distance at most $2\sqrt S/M$.

Take $M=\lceil4\sqrt S\rceil$. For two neighbouring laws the sum of the two errors in deciding the changed bit is at least one minus their transcript distance. Pairing neighbours and averaging, any bit decoder makes at least $M/4$ errors on average. Decode a proposed distribution by its nearest law in this finite family. Two laws differing on $k$ bits have $W\ge Dsk/(2M)$ by the same signed site test as in §3. The original reconstruction error is at least half that by the triangle inequality. Mean error is therefore at least $Ds/16$, proving the second lower bound.

## 6 · A restricted duration region

Suppose a class contains $`(1-\kappa)\delta_*+\kappa R`$ for **every** probability law $R$ on some square of side $\lambda D$ within the domain, with fixed $\kappa,\lambda>0$. Both orders in §1 still hold, now with lower constants depending on $\kappa,\lambda$. In particular this applies to a constraint $`\int K^{-1}\,dP\le1`$ on the hit part if $K\ge\kappa$ throughout that square and there are no other restrictions there.

Indeed embed the constructions by translation and rescaling. The Lipschitz witnesses scale by $\lambda$ and the signed differences of measures by $\kappa$. The exact-query construction still uses the actual query vectors. The taper estimate in §4 holds equally for cosines with arbitrary phase offsets, since these only add factors of modulus one in the exponential expansion. For launches, erasing an independent fraction $1-\kappa$ of binary observations to produce misses cannot help a decoder. This extension does not cover a low-dimensional family that fails the stated inclusion.

## 7 · Replay

The [NumPy calculation](resolution.py) generates synthetic sign counts and misses, uses a finite nonnegative fit and reports the certificate with the simulated noise known. It does not assume the numerical fit reached the optimum. The test lower column uses the miss frequency and distance to the true support. The final column checks the exactly invisible pair in §3. The [output](resolution.txt) also includes 600 checks of the one-launch information inequality. These are idealized model calculations. The measurement resolves Lipschitz averages of the duration law. Discontinuous bins, individual events and reconstruction of other coordinates require separate control.
