# Three copies can supply their own comparison

**Daniel John Murray · The Bounded Observer · R420 · 30 December 2026 · Written results for review**

[Guide](README.md) · [Numerical and exact checks](triangle.py) · [Transcript](triangle.txt) · [Finite stopping](cauchy.py) · [Four-clock trial](Trial.md)

[R419](../Draft-R419/Main.md) aligned the energy origins of many local observers. Its experiment required an interaction matched to each prepared state. Could the observer compare systems without knowing the state well enough to build that interaction?

Here a fixed permutation suffices. Its result is unchanged by rotating all three copies together in any basis. There is still a physical price. We need a repeatable pure source, a common identification of its copies, different amounts of evolution, a known ordering and a way to measure an oriented cycle. The same control can be used for every input.

## 1. The device

Prepare three copies of the same pure state $\psi$ by repeated preparation. This does not presume that an unknown specimen can be cloned. For a finite Hermitian generator $H$, let
$$
 \phi(t)=\langle\psi,e^{-itH}\psi\rangle=\sum_E p_E e^{-itE}.
$$
Let the copies evolve at constant rates $`a<b<c`$ over time $t$, and set $x=b-a$, $y=c-b$. Only $x,y$ will enter. Compare the outputs by the cyclic permutation $V|u,v,w\rangle=|v,w,u\rangle$. Its expectation is
$$
 B(t)=\phi(xt)\phi(yt)\overline{\phi((x+y)t)}.
$$
This is a third-order [Bargmann invariant](https://arxiv.org/abs/2109.10006). The measurement technique is established. Multiplying the three inner products proves the formula. Arbitrary phases of the three vectors cancel. The measurement commutes with every common $U^{\otimes3}$, including equal additional evolution, even if that common evolution varies across trials. An identically shared change of basis costs no calibration. A different independent basis on each copy generally spoils the comparison.

For $x=y=1$ this is the complex diagonal bispectrum behind [R417](../Draft-R417/Echo.md). Keeping the imaginary part distinguishes a spectrum from its mirror whenever its centered distribution is asymmetric. Reversing the order conjugates the reading. Forgetting the orientation can restore an ambiguity.

**One binary detector.** Choose fixed real $\alpha,\beta$ with both nonzero. Require $`1/2+\alpha\mathrm{Re}\,z+\beta\mathrm{Im}\,z\in[0,1]`$ on all three cube roots of unity. Measure the corresponding effect of $V$. The mean is

```math
 P(t)=1/2+\alpha\mathrm{Re}\,B(t)+\beta\mathrm{Im}\,B(t).
```

For example both coefficients can be $1/4$. The [trial design](Trial.md) chooses coefficients for a particular four-way comparison. The binary detector records one yes or no per run. Identifiability below concerns **exact probabilities**, not a single observation.

**Why two fail in this class.** Restrict a trial to independently prepared copies of one ray, free evolution to chosen durations, and a final comparison invariant under all common unitaries, with no other state-dependent interaction or retained quantum system. For two rays a simultaneous unitary and two irrelevant phases relate any two ordered pairs with the same overlap magnitude. Indeed the phases make the overlaps equal, after which equality of Gram matrices gives an isometry of their spans. Extend it to a unitary. Every permitted two-copy reading therefore depends only on $|\phi((b-a)t)|$. The four [clock examples](Trial.md) make every such protocol agree even with adaptive choices across trials and classical memory. One ray alone carries no invariant. The three-copy construction is minimal for uniform identification in this class. [Exchange during the wait](Exchange.md) changes the class.

## 2. Invert a single probability curve

For three independent energy draws from the visible law define
$$
 D=x E_1+y E_2-(x+y)E_3 .
$$
Then $B(t)=\mathbb E e^{-itD}$. The constant shift of the energies drops out. Write $d_k=\mathbb E D^k$. For even $k\ge2$ the measured derivative is $\alpha(-1)^{k/2}d_k$ and for odd $k\ge1$ it is $\beta(-1)^{(k+1)/2}d_k$. Exact right derivatives suffice.

Put $\mu_j=\mathbb E(E-\mathbb E E)^j$, so $\mu_0=1,\mu_1=0$. At every $k\ge2$ the multinomial expansion gives

```math
 d_k=S_k\mu_k+
 \sum_{\substack{r+s+u=k\\0\le r,s,u<k}}
 \frac{k!}{r!s!u!}\,x^ry^s(-x-y)^u\mu_r\mu_s\mu_u,\quad
 S_k=x^k+y^k+(-x-y)^k.
```

For even $k$ the coefficient is positive. For odd $k\ge3$ it is strictly negative since $(x+y)^k>x^k+y^k$. Hence all centered moments follow in order. Either repeated rate would instead erase the odd part. The values of $a,b,c$ may be positive throughout.

**Sharp derivative order for known size bound.** If there are at most $m\ge2$ visible energies, order $2m-1$ suffices. Two centered distributions differ on at most $2m$ points. Equality of moments from zero through $2m-1$ kills that difference by a Vandermonde system. To construct the distribution, find the largest nonsingular leading matrix $`(\mu_{i+j})_{0\le i,j<r}`$ with $r\le m$. Its rank equals the number of points. Solve the normal equations for the monic degree-$`r`$ polynomial orthogonal to $1,z,\ldots,z^{r-1}$. Its roots are the support by the same Vandermonde argument. Solve for weights. A deterministic energy has zero centered law except for its unit mass at zero.

For necessity, set $L=2m-1$. Put masses $\binom Lj/2^{L-1}$ on even $j$ from 0 to $L$ in one distribution and odd $j$ in the other. Both have $m$ atoms. Their difference annihilates polynomials of degree below $L$ by the finite difference formula, and gives a nonzero result on $j^L$. Their means agree. Thus the binary readings first differ at order $L$. The inverse problem can still be ill-conditioned from noisy probabilities.

With no size bound one can continue until the first singular leading moment matrix. Its null polynomial has zero expected square. Every compatible positive measure must be supported on its finite root set. The separate stopping rule in section 4 avoids estimating derivatives.

## 3. Can the device calibrate its own relative rates?

**Yes, to the extent observable, when a coherent preparation family has nonconstant mean energy.** Suppose the ordered rates are fixed across preparations and trials, but their spacings are unknown. Prepare the [R419 seven slopes](../Draft-R419/Main.md) on each of two circles per pair in the known probe space. Use the same permutation detector. Let $J$ embed that space and $M=J^\dagger HJ$. For clarity write $s$ for a real preparation slope and $d=1+s^2$. Physical time is still $t$.

For each ray the second and third measured moments of $D$ obey
$$
 d_2=S_2\mu_2,\qquad d_3=S_3\mu_3,\qquad S_3=-3xy(x+y).
$$
As polynomials in $s$, $d^2 d_2$ and $d^3 d_3$ have degrees at most four and six. This follows by writing the raw moments of the energy as real quadratics divided by $d$. Interpolate and evaluate **the polynomials** at $\mathrm i$. On the circle of phase $\varphi$ for basis indices $i,j$, put
$$
 w=M_{ii}-M_{jj}+2\mathrm i\mathrm{Re}(e^{i\varphi}M_{ij}).
$$
Then the two observed numbers

```math
 A=-[d^2 d_2]_{s=\mathrm i}=S_2 w^2,\qquad
 Z=\tfrac12[d^3 d_3]_{s=\mathrm i}=S_3 w^3
```

contain the same unknown matrix entry. If $M$ is nonscalar at least one such $A$ is nonzero. On that circle determine
$$
 \rho=-\sqrt{Z^2/A^3}=S_3/S_2^{3/2}.
$$
The ratio under the root is real and positive in the model. The sign is fixed by the ordering of the rates. **The unknown probe cancels.** Every informative circle must give the same ratio. Also $0<\rho^2\le1/6$, with equality at equal spacings, since
$$
 S_2^3-6S_3^2=2(x-y)^2(x+2y)^2(2x+y)^2 .
$$
The roots of $z^3-z/2-\rho/3$ are exactly $x,y,-x-y$ divided by $\sqrt{S_2}$. This follows from their sum, sum of squares and product. The two positive roots need only be known as an unordered pair, since swapping the spacings preserves $B$.

Use the normalized gaps in section 2. The recovered energy unit is then $\sqrt{S_2} H$. Each nonzero circle gives $\sqrt{S_2}w=Z/(\rho A)$ and zero circles give zero. The two phases recover the compressed generator up to one common scalar as in [R419](../Draft-R419/Main.md). Translate each centered distribution by its recovered mean, reconstruct the compressed spectral matrices by polarization, and impose positivity, normalization and full agreement on all probes. This determines the entire jointly accessible generator up to overall positive scale, shift and a unitary on the accessible space, for valid data. With a known bound $m$ use order $\max(3,2m-1)$ for the combined calibration and reconstruction.

Adding a common rate or scaling all rates and inversely scaling energies cannot be detected. Without a known ordering or detector orientation a simultaneous reflection is possible. When $M$ is scalar the calibration ratio above is unavailable. This argument makes no universal identification claim in that case. A single common time parameter and the repeatable rates remain assumptions. Nearly constant circles and nearly equal spacings make different parts of the inversion unstable.

## 4. A finite stopping test without observing any individual wait

Here keep all **three** outcomes of the same cyclic measurement. At each chosen positive rate $\lambda$, an independent exponential trigger of that rate ends a run after a common unobserved duration. The three systems have evolved at the prescribed relative rates. Average the complex labels of the outcomes to get $\lambda F(\lambda)$, with
$$
 F(\lambda)=\mathbb E[(\lambda+\mathrm i D)^{-1}] .
$$
Integration against the exponential density gives this formula. The following uses exact averages and trusted trigger statistics. The readout budget differs from the binary protocol.

For distinct positive trigger rates $\lambda_1,\ldots,\lambda_k$ use the constant 1 and functions $f_j=(\lambda_j+\mathrm i D)^{-1}$. Their Gram matrix is observable, since
$$
 \mathbb E\overline{f_i}f_j
 =\frac{\overline{F(\lambda_i)}+F(\lambda_j)}{\lambda_i+\lambda_j}.
$$
Stop at the first singular matrix. If $D$ has $s$ different values, this happens exactly at $k=s$. Indeed a nontrivial linear combination of these $k+1$ functions, over a common denominator, has a nonzero numerator polynomial of degree at most $k$ in $\mathrm i D$. It cannot vanish at more than $k$ points. The numerator cannot vanish identically by simple pole residues. At $k=s$ dimension forces dependence. The constant coefficient $c_0$ in the relation $c_0+\sum_j c_j f_j=0$ must be nonzero since otherwise the numerator has degree at most $k-1$.

This also certifies the support against all other positive candidate laws. No search for the roots is required to recover moments. Start with $v_{j,0}=F(\lambda_j)$ and iterate
$$
 m_r=-\sum_j c_j v_{j,r}/c_0,\qquad
 v_{j,r+1}=m_r-\lambda_j v_{j,r}.
$$
By induction $m_r=\mathbb E(\mathrm iD)^r$, $v_{j,r}=\mathbb E[(\mathrm iD)^r f_j]$. Divide by $\mathrm i^r$ and apply sections 2 and 3. The number of trigger settings is the support size of $D$, potentially far larger than the number of energies. A small singular value in noisy data is not an exact stop.

## 5. Checks and physical limits

[Weighted measures and rate recovery](triangle.py) · [Output](triangle.txt) · [Exact random-stop decoder](cauchy.py) · [Output](cauchy.txt) · [Lean algebra](Rates.lean) · [Compiler](Rates-log.txt).

The apparatus has no state-specific projector and no midpoint action. It still needs unequal evolution rates or equivalent delays, and a comparison with labelled orientation. The permutation commutes with the sum of equal-rate free generators but generally fails to commute with the unequal-rate generator. Switching to readout conditions, supplying the timing reference and paying for fresh preparations are physical operations. This proof cannot establish that a closed laboratory can perform them at zero cost.

The Lean checks cover scalar rate identities, the cubic, the ratio bound identity, the strict power inequality and two inversions. The identifiability, dimensional minimality, moment and Gram arguments are written derivations. No new experimental data are claimed.
