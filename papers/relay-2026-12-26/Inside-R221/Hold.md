# How long can an autonomous quantum record last?

**Daniel John Murray · The Bounded Observer · R221 · Analytical draft for review**

[Guide](README.md) · [Finite checks](hold.py)

A bit reaches a recorder. No one switches the apparatus off at the right moment. One local Hamiltonian must write the bit into an initially blank register, copy it into more blanks and leave the copies available. Require a reliable answer at **every possible inspection time in an interval**. This is stronger than success at one chosen instant. The distinction changes the fastest allowed clock and the distribution of energies that can make one.

R172 addressed exact arrival at an instant, where the fastest record subsequently unwrites itself. R80 also considered directed capture by a reservoir. Here the dynamics remain finite, closed and reversible. The cost of holding the record enters even before noise or heat dissipation is added.

## 1 · Contract and results

Let $H$ be time independent on a finite-dimensional space, $\psi$ a unit launch and $Q$ the projection onto a correct finished record. Its complement includes every unfinished state. Require

```math
 QH^j\psi=0\quad (0\le j<d),\qquad
 \|(I-Q)e^{-itH/\hbar}\psi\|^2\le\epsilon\quad(\tau\le t\le T).
```

Here $d\ge1$ is fixed. The first condition holds if reaching the record requires at least $d$ transitions. It must be checked if shortcuts are allowed. A reliable record can be read locally in the construction below. The lower bounds allow arbitrary $Q$. All probabilities refer to undisturbed evolution up to one inspection. A guarantee for any one inspection differs from a joint probability for a monitored trajectory.

Let $W$ bound the energy range occupied at launch. Subtract the midpoint of the chosen interval and use half-width frequency $\Omega=W/(2\hbar)$ to define

$$
 X=(H-E_{\rm mid} I)/(\hbar\Omega),\qquad
 r=\Omega\tau,\quad R=\Omega T,\quad k=d-1,\quad \delta=\sqrt\epsilon.
$$

On the occupied spectrum $|X|\le1$. Let $E_d(r,R)$ denote the infimum of the worst failure probability on this dimensionless interval, over all permitted finite machines with this band restriction and transition condition.

**Long holding theorem.** For fixed $d$, uniformly over all finite $R\ge r^2$ as $r\to\infty$,

$$
 E_d(r,R)\asymp_d r^{d-1}e^{-2r}. \tag{1}
$$

The lower bound is universal. A nearest-neighbour chain with a single marker, one source bit and $d$ separately readable copies attains the upper order. The comparison constants depend only on $d$. Longer holding can require more levels. At the accuracy threshold (1) gives the write cost

$$
 W\tau/\hbar=\log(1/\epsilon)+(d-1)\log\log(1/\epsilon)+O_d(1).
$$

The logarithms are natural. In this inversion the horizon must still be at least the square of the dimensionless write time. No sharp transition at that particular horizon is claimed.

**Forced spectrum.** Any sequence meeting the upper order of (1) must satisfy

```math
 \sqrt r\,X\quad\Longrightarrow\quad \mathcal N(0,1)
 \quad\text{in its launch spectral law}. \tag{2}
```

Even the local moment generating functions converge. In physical units the launch energy variance is asymptotically $W\hbar/(2\tau)$. The spectrum can be discrete at every step. A Gaussian rescaled envelope is forced by fast durable writing under this contract. No unique arrangement of microscopic levels or spatial geometry follows.

**One blank.** For $d=1$ there is a sharp limiting constant. For all $R>r>0$,

```math
 \mathrm{sech}^2\!\left(\frac{r}{1-r/R}\right)
 \le E_1(r,R)\le \mathrm{sech}^2 r . \tag{3}
```

In particular the ratio to $\mathrm{sech}^2 r$ tends to one if $r^2/R\to0$.

## 2 · The return amplitude constrains all writers

Let $\mu$ be the spectral law of $X$ at launch and $`F(t)=\int e^{-itx}\,d\mu(x)`$ in dimensionless time. Since each $X^j\psi$ for $j\le k$ is orthogonal to the completed record, Cauchy–Schwarz gives

$$
 |F^{(j)}(t)|\le \delta\left(\int x^{2j}d\mu\right)^{1/2}
 \quad (r\le |t|\le R,\ 0\le j\le k). \tag{4}
$$

The negative interval follows by reflection. Without the interval restriction the inequality holds with 1 in place of $\delta$. At zero, $F(0)=1$. An exactly completed interval of positive length with zero error would contradict analyticity.

If $A$ is even entire with $|A(z)|\le C e^{b|\Im z|}$ then

$$
 G(z)=A(\sqrt{r^2+z^2})
$$

is entire by the even power series and obeys the same growth bound since $|\Im\sqrt{r^2+z^2}|\le|\Im z|$. Its real axis sees only the desired holding region $|t|\ge r$. Its value at $ir$ is $A(0)$. If $|G(t)|\le D$ on the real axis then $|G(iy)|\le D\cosh(by)$ for $y\ge0$. For completeness, rescale to $b=1$ and $y>0$. Integrate $G(z)/[(z^2+y^2)\sin z]$ around squares with sides at real and imaginary coordinates $\pm(N+1/2)\pi$. The growth estimate and the sine on these sides make the integral $O(1/N)$. The residues give

$$
 G(iy)=y\sinh y\sum_{m\in\mathbb Z}\frac{(-1)^mG(m\pi)}{m^2\pi^2+y^2}.
$$

Taking $G=\cos$ evaluates the sum of absolute weights as $\cosh y$.

For (3), put $a=\mathrm{arcosh}(1/\delta)$, $0<\delta<1$, and multiply the even part of $F$ by

$$
 D(t)=\frac{\cos((a/R)\sqrt{t^2-R^2})}{\cosh a}.
$$

This is entire, has $D(0)=1$, is bounded by one on the real line and by $\delta$ for $|t|\ge R$. It has growth at most $C e^{(a/R)|\Im t|}$ by $|\Im\sqrt{t^2-R^2}|\le\sqrt{(\Im t)^2+R^2}$. The product now obeys the desired small bound for all $|t|\ge r$. Applying the change of variable and the cosine bound gives $1\le\delta\cosh[(1+a/R)r]$, so $a(1-r/R)\le r$. This proves the lower part of (3) for every writer.

## 3 · Why each extra transition costs a logarithm of a logarithm

Take $R\ge r^2$, $r$ large, and suppose $\delta\le D_k r^{k/2}e^{-r}$. Larger errors already satisfy the sought lower order. By (3), $\log(1/\delta)=O(r)$. Use the even multiplier

$$
 M(t)=\left[\frac{\sin(\pi t/R)}{\pi t/R}\right]^m,
 \qquad m=\lceil\log(1/\delta)/\log\pi\rceil+k+1,\qquad b=1+\pi m/R .
$$

Here $b=1+O_k(1/r)$ and $M(0)=1$. Each factor is the characteristic function of the uniform law on $[-\pi/R,\pi/R]$. Hence $|M^{(j)}|\le(\pi m/R)^j$ on the real line. For $|t|\ge R$ and $j\le k$ the bound gains a factor $\delta$ since at least $m-j$ factors in each differentiated product are untouched and bounded by $1/\pi$.

For $k>0$ put $`s=(\int x^{2k}\,d\mu)^{1/(2k)}`$ and for $k=0$ put $s=1$. Let $a_0=s+1/r$. Apply the change of variable in section 2 to

$$
 A(t)=M(t)[F(t)+F(-t)]/2 .
$$

For real $|t|\ge r$ and $0\le j\le k$, equation (4), monotonicity of moment norms and the multiplier bounds give $|A^{(j)}(t)|\le C_k\delta a_0^j$. The $`l`$th derivative of $\sqrt{r^2+x^2}$ on the real line is $O_l(r^{1-l})$ for $l\ge1$ by scaling. Consequently

$$
 |G^{(j)}(x)|\le C_k\delta a_0^j\quad(x\in\mathbb R),\qquad
 |G^{(j)}(z)|\le C_k\delta a_0^j e^{b\Im z}\quad(\Im z\ge0). \tag{5}
$$

For the second inequality the growth bound for $G$ passes to derivatives by Cauchy's formula on unit circles. Thus $e^{ibz}G^{(j)}(z)$ is bounded in the upper half-plane. Divide by $1-i\eta z$, apply the maximum modulus principle on growing upper half-disks, then take $\eta\downarrow0$. Constants in the real-axis estimate are uniform in $r,R$.

For $q=r+O(1)$, integrate the $`k`$th derivative from zero along the imaginary axis using the Taylor integral formula. The Taylor polynomial contributes at most $C_k\delta(1+q)^k$. The remaining integral is bounded by $C_k\delta a_0^k e^{bq}$ because $\int_0^\infty u^{k-1}e^{-bu}du/(k-1)!=b^{-k}$. For $k=0$ use (5) directly. Thus

$$
 |G(iq)|\le C_k\delta a_0^k e^r.
$$

At $q=\sqrt{r^2+r}$ the same expression equals $`M(i\sqrt r)\int\cosh(\sqrt r x)\,d\mu`$. The multiplier is at least one. For $k\ge1$ this gives

$$
 1+\frac{r^k s^{2k}}{(2k)!}\le C_k\delta e^r(s+1/r)^k . \tag{6}
$$

Writing $`v=\sqrt r\,s`$ shows that $\delta e^r/r^{k/2}$ is bounded below by a positive constant, since $(1+v^{2k})/(1+v)^k$ is bounded away from zero. Moreover under the postulated upper bound $v$ stays bounded. This proves the lower part of (1), including $k=0$ by (3).

## 4 · Why a Gaussian envelope is forced

Under the upper order of (1), (5) and (6) imply that

$$
 B(z)=e^{r+ibz}G^{(k)}(z)
$$

is uniformly bounded in the upper half-plane. At heights at least $r/2$ its derivative is $O_k(1/r)$ by Cauchy's estimate. For $q=r+O(1)$ the same Taylor integral gives

$$
 e^{r-bq}G(iq)=i^k b^{-k} B(ir)+O_k(1/r).
$$

Indeed replace $B(i(q-u))$ in the integral by $B(ir)$ at cost $O_k((1+u)/r)$ for $0\le u\le r/3$, with an exponentially small integrated tail. The Taylor polynomial has exponentially small rescaled size. For $k=0$ the identity follows from the derivative estimate. Since $G(ir)=1$ and $br-r$ stays bounded, $G(iq)=e^{b(q-r)}+O_k(1/r)$.

To cover asymmetric spectra, repeat (5) with the even entire function $M(t)[F(t)-F(-t)]/(2t)$, extended at zero. On $|t|\ge r$ the derivative bounds gain $1/r$ by the product rule. The growth estimate persists by removability at zero. Thus its transformed value at $iq$ is $O_k(1/r)$. Returning to $t=i u\sqrt r$ with fixed real $u$ gives $q=\sqrt{r^2+ru^2}=r+u^2/2+O_u(1/r)$. The odd component after undoing the division is $O_{k,u}(1/\sqrt r)$. Also $M(iu\sqrt r)\to1$ by $mr/R^2\to0$. We conclude

```math
 \int e^{u\sqrt r x}\,d\mu(x)\to e^{u^2/2}.
```

The exponential bounds at both signs of arbitrarily large fixed $u$ give tightness and uniform integrability of all fixed moments. Every subsequential limit has that Gaussian moment generating function, proving (2).

## 5 · A spectrum that attains the order

First build an auxiliary probability measure with continuous support. Then replace it with finitely many lines. Take $r>k\pi/2$, $\beta=1-k\pi/(2r)$, and

$$
 F_r(t)=
 \frac{\cos(\beta\sqrt{t^2-r^2})}{\cosh(\beta r)}
 \left[\cos\left(\frac{\pi t}{2r}\right)\right]^k . \tag{7}
$$

This is a characteristic function on $[-1,1]$. Here is a derivation of positivity. For $a=\beta r$ let $S$ exchange two basis states and $Z$ be diagonal with entries $1,-1$. The first factor is $`\mathrm{tr}\,\exp(aS+i\beta tZ)/(2\cosh a)`$ by squaring the exponent. In the limit of $l$ products of $\exp(aS/l)\exp(i\beta t Z/l)$ every term in the trace expansion has a nonnegative real weight multiplying a phase with frequency in $[-\beta,\beta]$. At zero the weights sum to one after normalization. The limit follows by a first-order matrix expansion with step error $O(l^{-2})$ and telescoping. Weak compactness on this bounded interval yields the claimed law. The remaining factors add $k$ independent fair signs with magnitude $\pi/(2r)$.

For $|t|\ge r$, $|F_r^{(j)}(t)|\le C_k e^{-r}$ for $j\le k$. The zeros at the edges from the extra cosines are crucial. In detail, set $y=\beta^2(t^2-r^2)$. The $`l`$th derivative of $\cos\sqrt y$ in $y$ is bounded by $C_l(1+y)^{-l/2}$ by its power series near zero and direct differentiation for $y\ge1$. Hence a derivative of order $p$ in $t$ of the numerator of the first factor is bounded by

$$
 C_p\left(1+\frac{|t|}{\sqrt{1+t^2-r^2}}\right)^p
$$

for large $r$. The derivative of order $j-p$ of the cosine power is at most $C_k r^{p-j}\min(1,(|t|-r)/r)^{k-j+p}$. For $r<|t|<2r$ the first bound grows at most as $C_p(r/(|t|-r))^{p/2}$. The product stays bounded there, at the endpoints by continuity and beyond $2r$ by the direct bounds. The denominator supplies the factor $O_k(e^{-r})$.

The spectral law for $Y=\sqrt r X$ in (7) tends in moments to the standard Gaussian by evaluating $F_r(iu\sqrt r)$, just as at the end of section 4. Thus the Gram matrix of $1,Y,\ldots,Y^k$ tends to a positive definite limit. Let $P_j$ be the orthonormal polynomials in $Y$, degrees $0$ through $k$. Their coefficients stay bounded for fixed $k$ by Gram–Schmidt. Consequently on the whole interval $|t|\ge r$,

$$
 \sum_{j=0}^{k}\left|\int P_j(\sqrt r x)e^{-itx}d\mu_r(x)\right|^2
 \le C_k r^k e^{-2r}. \tag{8}
$$

Each term expands into powers $r^{l/2}$ times derivatives of (7). For $k=0$ the bound is simply $\mathrm{sech}^2 r$ with no large-$`r`$ qualification.

For any fixed finite $R$, a finite probability measure approximates all these integrals and Gram entries arbitrarily closely and uniformly on $[r,R]$. Partition the frequency interval finely and move each mass to a distinct representative of its cell. Uniform continuity and continuity of the finite Gram–Schmidt calculation suffice. Allow at least $d+1$ occupied lines, adding arbitrarily small masses if necessary. This proves the bounds on the infimum once we realize (8) as the actual error.

## 6 · A local autonomous copier

For a finite measure with $m$ distinct lines and positive weights, multiplication by $x$ in its orthonormal polynomial basis is a real symmetric tridiagonal matrix $J$. Entries more than one step away vanish by degree and symmetry. The norm is at most one. The initial vector at index zero represents the constant polynomial. After dimensionless time $t$, the sum of squared magnitudes of its first $d$ components equals the left side of (8) for this measure.

Use $m$ neighbouring cells. The clock is a single marker hopping between adjacent cells with coefficients $J_{j,j-1}$ and on-site energies $J_{jj}$. A source at cell 0 contains a classical symbol 0 or 1, and registers at cells 1 through $d$ begin blank. On hop $j-1\to j$ for $1\le j\le d$, also act on the registers at those two cells with the following permutation $U_j$.

* If the preceding register contains symbol $b$, swap blank and $b$ in the next one.
* If the preceding register is blank, leave the next one unchanged.

On later edges use the identity. The reverse hop carries $U_j^\dagger$. The Hamiltonian in single-marker notation is

$$
 X_{\rm lab}=\sum_{j=0}^{m-1} J_{jj}|j\rangle\langle j|\otimes I+
 \sum_{j=1}^{m-1} J_{j,j-1}
 (|j\rangle\langle j-1|\otimes U_j+|j-1\rangle\langle j|\otimes U_j^\dagger).
$$

Each edge term acts on two adjacent cells, each of bounded dimension, with norm at most one. Marker hopping is expressible by adjacent raising and lowering operators with no marker on the target cell. Occupation of one marker is conserved. The blank, 0 and 1 may be three degenerate modes containing one excitation per register, with the swaps preserving that number. A uniform shift of one energy unit per marker makes the one-marker Hamiltonian nonnegative. Even if hard-core multi-marker sectors are included, adding three units per marker suffices since there are at most two available hops per marker and each diagonal entry per marker is at least $-1$.

On basis inputs, conditioned on marker position $j$, the first $\min(j,d)$ registers contain the input and the others remain blank. The prefix permutations $U_j\cdots U_1$ conjugate the entire single-marker Hamiltonian to $J\otimes I$. Thus this is exact autonomous Schrödinger evolution. The source is preserved. The last register being written is a local completion flag. The probability that any register is still blank equals the sum on the left of (8). Each individual register can be inspected in its local symbol basis. An arbitrary input superposition generally becomes entangled with the copies. This copies distinguishable classical alternatives.

The construction requires a prepared source symbol and blank registers. It does not decide which hidden law produced the source, erase a previous run, or protect against unspecified perturbations. In a longer chain one may replace the first $d$ permutations by a prescribed sequence of local unitary gates. The same tail bound then applies to completion of that sequence provided it is implemented exactly on the path, with its own locality and energy accounting.

## 7 · Duration, dimension and recurrence

A finite machine eventually loses the record. We can say how many active spectral lines are needed to postpone this. Let $N=\lfloor R/r\rfloor+1$ and let $m$ count distinct occupied energies. For every positive integer $l$,

$$
 \binom{m+l-1}{l}\ \ge\
 \frac{N}{1+(N-1)\epsilon^l}. \tag{9}
$$

Indeed, sample the orbit at spacing $r$, beginning at zero. Every pair of distinct samples has overlap at most $\delta$ by (4). The $`l`$th tensor powers lie in the symmetric power of an $m$-dimensional space since a single vector contributes at most one direction per energy. Their Gram matrix has trace $N$, squared Hilbert–Schmidt norm $\mathrm{tr}(G^2)$ at most $N+N(N-1)\epsilon^l$, and rank at least the squared trace divided by this last bound. The dimension of that symmetric power is the number of monomials of degree $l$ in $m$ variables, giving (9).

For $N\le1/\epsilon$, (9) with $l=1$ gives $m\ge N/2$. For $N\ge1/\epsilon$, choose $l=\lfloor\log N/\log(1/\epsilon)\rfloor$. The right side is at least $\epsilon^{-l}/2$. Using $l!\ge(l/e)^l$ yields

$$
 m\ge 1+l\left(\frac{2^{-1/l}}{e\epsilon}-1\right).
$$

Here $e$ is the base of natural logarithms. In particular at fixed sufficiently small error the horizon can grow at most exponentially in $m$. This bound addresses all writers, without assuming periodic dynamics.

### A logarithmic-size spectrum in the duration

The continuous trial can be sparsified. For sufficiently small $\epsilon$, fixed $d$ and

$$
 2r=\log(1/\epsilon)+k\log\log(1/\epsilon)+C_k'
$$

with $C_k'$ chosen sufficiently large, a finite local copier with failure at most $\epsilon$ throughout $[r,R]$ exists with

$$
 m\le C_k''\epsilon^{-1}\log\big(2+(R+1)/\epsilon\big). \tag{10}
$$

To prove it, draw independent frequencies from (7) and use equal weights, merging repeated lines. Use the monomial column $p=(1,Y,\ldots,Y^k)^T$, $`Y=\sqrt r\,x`$. Choose a fixed $c>0$ below half the limiting least Gram eigenvalue. Write $K=E[pp^T]$, $v(t)=E[p e^{-itx}]$ and put hats on sample averages. For a positive Gram matrix the incomplete probability is $v^\dagger K^{-1}v$. By the derivative estimates, increasing $C_k'$ ensures $`\sup_{|t|\ge r}\|v(t)\|\le\delta\sqrt c/3`$. It suffices that $`\|\widehat K-K\|\le c`$ and $`\sup_{[r,R]}\|\widehat v-v\|\le\delta\sqrt c/3`$.

All individual real and imaginary entries in these averages have uniformly bounded variance by moment convergence through order $4k$. Their absolute values are bounded by $C_k r^k$. For a centered variable $U$ with those bounds, Taylor's formula gives $E e^{sU}\le e^{C s^2}$ when $`|s|\|U\|_\infty\le1`$, using the bounded second moment. Take $s$ of order $\delta$ with sufficiently small constant. This is allowed since $\delta r^k\to0$. Exponential Markov bounds for the sum and its negative give probability at most $2e^{-c_1 m\epsilon}$ of an entry error above any fixed small multiple of $\delta$, with $c_1$ depending on that multiple and $k$.

Each entry of both time-dependent averages has derivative bounded by $C_k r^{k/2}$ for real times. A grid of mesh a sufficiently small multiple of $\delta/r^{k/2}$ covers the interval with $O_k(1+Rr^{k/2}/\delta)$ points. A union bound and interpolation give the two desired estimates with positive probability at the sample count (10). A spectrum on only $d$ or fewer lines cannot pass them, as the whole state would then be in the incomplete subspace. This proves existence, without requiring random changes of the device during use.

For fixed small $\epsilon$ at the displayed write time the logarithmic dependence on $R$ is tight up to constants. When $\epsilon$ also decreases the bounds (9) and (10) need not match. The count $m$ measures occupied lines, not bits of control precision. The local construction uses $m$ cells and a single-marker sector with $m$ clock positions.

## 8 · What a precision budget changes

On the closed space of operation, a dimensionless perturbation of operator norm $\zeta$ changes any evolved unit vector by at most $t\zeta$ by integrating the difference of the propagators. Thus a machine designed for failure amplitude $\delta/2$ tolerates $\zeta\le\delta/(2R)$ for the stated contract. For a single-marker chain with per-entry diagonal and hopping errors at most $\alpha$, unchanged gates and initial state, $\zeta\le3\alpha$ by row sums.

Conversely, under **arbitrary** Hamiltonian perturbations an adversary of norm $\pi/R$ can round every eigenvalue to the nearest multiple of $2\pi/R$. At $R$ the original blank state returns exactly. That perturbation may be spatially nonlocal or change the band. It proves a limit for unrestricted perturbations only. The tolerance necessary against local fabrication errors remains open.

A direct diagnostic is to measure the energy law at preparation and test (2) and the variance scaling along machines approaching (1). It is important to verify the actual range, the minimum transition count and the whole holding requirement. The choice of initialization is a resource. Holding a record for a long time by dephasing leaves the information needed to reverse it in the finite clock. No permanent irreversible erasure or spontaneous supply of fresh blanks has been derived.

## 9 · An explicit finite case with a known return

The [script](hold.py) implements both a positive spectrum and the local copier. The following construction makes the continuous-interval guarantee independent of the time grid in that script.

Take $d=1$ or 2, $k=d-1$, positive integer $s$ and integer $M\ge3$. Set

$$
 r=(s+k)\pi/2,\quad \beta=s/(s+k),\quad l=Ms,\quad
 \theta_0=\beta r/l=\pi/(2M),\quad a=l\mathrm{arcosh}(\sec\theta_0).
$$

Use the finite characteristic function

$$
 F(t)=
 \frac{T_l(\cosh(a/l)\cos(\beta t/l))}{\cosh a}
 \cos^k\left(\frac{\pi t}{2r}\right),
$$

where $T_l(\cos u)=\cos(lu)$ is the Chebyshev polynomial. This is the finite matrix product in section 5 with the adjusted parameter $a$. The product of one pair of exponentials has determinant one and half-trace $\cosh(a/l)\cos(\beta t/l)$. The half-trace of its $`l`$th power follows the Chebyshev recursion. Expanding the matrix entries gives positive weights, supported before the extra signs at $-\beta+2\beta j/l$ for $0\le j\le l$. After the optional sign the occupied grid runs from $-1$ to 1 in steps $2/[M(s+k)]$. At $t=2Mr$ every phase is identical, so the bits are blank again with certainty.

On $r\le t\le Mr$, the Chebyshev argument lies in $[0,1]$. Thus the one-copy error is at most $\mathrm{sech}^2 a$. For two copies the incomplete probability equals

$$
 |F(t)|^2+\frac{|F'(t)|^2}{V},\qquad
 V=-F''(0)=\frac{\beta^2\tanh a}{l\tanh(a/l)}+k\left(\frac{\pi}{2r}\right)^2
$$

by symmetry and the first two orthogonal polynomials. Put $\theta=\beta t/l$. Differentiating the Chebyshev numerator gives an absolute bound $\beta\sin\theta/\sqrt{\sin^2\theta-\sin^2\theta_0}$. For $2\theta_0\le\theta\le\pi/2$ this is at most $\sqrt2$. For $\theta_0<\theta<2\theta_0$, the radicand equals $\sin(\theta+\theta_0)\sin(\theta-\theta_0)\ge4(\theta^2-\theta_0^2)/\pi^2$. Multiply the derivative bound by the extra cosine, of absolute value at most $\pi(\theta-\theta_0)/(2\theta_0)$. The product is at most $\pi^2/2$, also at the endpoint by continuity. Including the derivative of that extra cosine, the two-copy error throughout the interval is at most

$$
 \mathrm{sech}^2 a\left[1+
 \frac{(\pi^2/2+\pi/(2r))^2}{V}\right].
$$

For $M=24,s=5,d=2$, the 145-line circuit has failure probability below **0.000135** at every inspection from $3\pi$ through $72\pi$ in dimensionless time. At $144\pi$ it has unwritten both copies. A 1,601-time sample gives a smaller maximum near $0.00000464$ and is only a numerical comparison. The script also diagonalizes the whole single-marker, two-register Hamiltonian in each source sector for a smaller machine. In particular it checks the copied symbols and the late return using the actual gate couplings, independently of evaluating the Chebyshev polynomial.

These examples are constructed spectra. The powers in (1), the distribution in (2) and the line count in (9) are possible checks on other designs subject to the same hypotheses. They leave the microscopic origin of the Hamiltonian and the stabilization of a record in a noisy observer unresolved.

## 10 · What may be connected to this copier?

Suppose a physical device has output projectors $P_0,P_1$ summing to the identity, and its generator $D$ commutes with both, in the same dimensionless units. Replace the source control of the first permutation by these two projectors. Then $D$ commutes with the whole copier. For an arbitrary incoming device state including hidden correlations, the probability of a fully written correct string at time $t$ is exactly the original weight of the correct sector times the clock probability of completion. This follows by block decomposition, since the two sectors remain orthogonal and both use the same $J$. If the device error is at most $\eta$, the joint error is at most $\eta+\epsilon$. The controlled edge is local only if the source symbol can be controlled locally. To use the cost theorem, the bandwidth of the entire commuting combination must include the device as well.

For a moving source during the copying stage, replace $D$ by $D_0=P_0 D P_0+P_1 D P_1$ for comparison. At time $t$ the probability discrepancy is at most $`\min(1,t\|D-D_0\|)`$ by the propagator estimate and the pure-state trace-distance bound, purifying the initial state if necessary. This supplies a sufficient criterion for copying a slowly changing symbol and a warning about taking a late reading. If the initial sector weights did not distinguish the proposed laws and the source projectors commuted with the full dynamics under both laws from launch, those probabilities would be unchanged forever. A completed pointer obtained only by measuring a time-dependent signal cannot simply be substituted as an initial conserved symbol. Producing that interface autonomously still costs dynamics.

