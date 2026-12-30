# One signed bias can recover the whole visible spectrum

**Daniel John Murray · Bounded Observer R419 · 30 December 2026 · Written mathematics for review**

[Guide](README.md) · [Joining preparations](Main.md) · [Exact calculation](single.py) · [Transcript](single.txt)

An observer can make up for a missing control setting by changing the preparation. The [R418 reconstruction](../Draft-R418/Static.md) uses an unmodified return curve and a second curve with a known interaction. Here **one nonzero interaction strength** suffices if the mean energy varies across the available preparations. The interaction must follow the prepared ray. Holding a single projector fixed would be a different experiment.

## 1. What the observer supplies

Let $H$ be a finite Hermitian generator, with no given upper bound on dimension. Identify a known complex probe space with a subspace through an isometry $J$. For a unit vector $x$ in that space write $P_x=|Jx\rangle\langle Jx|$. At one calibrated real $g\ne0$, observe derivatives at zero of
$$
 C_x(\tau)=|\langle Jx,\exp(-i\tau(H+gP_x))Jx\rangle|^2 .
$$
The unmodified dynamics $H$ must be the same across preparations. We assume the ability to prepare the coherent rays below, apply the indicated signed bias and read the return probability with a common time calibration. The derivative data are exact.

**Theorem.** If $M=J^\dagger HJ$ is nonscalar, these measurements determine all compressed spectral weights $J^\dagger\Pi_E J$ with their energies up to one common translation. Only finitely many rays are needed. If each queried ray sees at most $r\ge2$ distinct energies of $H$, derivative order $2r+4$ suffices. Without such a bound an exact stopping test terminates for every finite device. If $M$ is scalar, even all rays and all durations can fail.

The key is a finite-order statement. On any of the circles below with nonconstant mean, for every odd $k\ge3$, derivatives through order $k+5$ recover the raw moments through order $k+1$ in a chosen energy origin. **The order $k+5$ for recovering moment $k$ is necessary in general** without a size restriction, even with every ray available. This sharpness statement concerns derivatives. It does not assert optimality of the bound with a prescribed number of levels.

## 2. Calibrating the first two moments

On a pair of basis vectors use the circle
$$
 x=\cos(\theta/2)e_i+\sin(\theta/2)e^{i\phi}e_j,\qquad
 \phi=0\ \text{or}\ \pi/2 .
$$
Take $t=\tan(\theta/2)$ at $0,\pm1,\pm2,\pm1/2$. For each fixed circle every raw moment $a_j=\langle Jx,H^jJx\rangle$ is affine in $\cos\theta,\sin\theta$. Write $a_0=1$, $m=a_1$, $n=a_2$. For a real trigonometric polynomial let $`[f]_h`$ be the coefficient of $e^{-ih\theta}$. For degree at most $h\le3$ this coefficient is obtained by interpolating $(1+t^2)^h f$ as an ordinary polynomial of degree at most $2h$, evaluating at $t=i$ and dividing by $4^h$. Indeed $e^{-i\theta}=(1-it)/(1+it)$. The affine part of a real function of degree one is recovered from its constant and $`[f]_1`$ by conjugate symmetry.

Let $b_j$ be the moments after applying the bias. With formal power series in $z$,
$$
 a(z)=\sum a_j z^j,\qquad
 b(z)=\sum b_j z^j=\frac{a(z)}{1-gza(z)}.
$$
Splitting a product at the first projection gives $b_j=a_j+g\sum_{i=0}^{j-1}a_i b_{j-1-i}$. At even orders define the measured quantity
$$
 L_s=(-1)^{s/2} C_x^{(s)}(0)
 =\sum_{j=0}^s(-1)^j\binom sj b_j b_{s-j}.
$$
This follows by multiplying the amplitude by its conjugate. Expansion gives
$$
 V=L_2/2=n-m^2,\qquad
 L_4/2=a_4-(4m+2g)a_3+3n^2+6gmn-4gm^3+g^2 V .
$$
Put $`u=[m]_1`$ and $`v=[n]_1`$. Then $`[V]_2=-u^2`$, $`[L_4/2]_3=-4gu^3`$. For $u\ne0$ their ratio divided by $4g$ gives $u$. A vanishing square identifies $u=0$ exactly.

Here $2u=(M_{ii}-M_{jj})/2+i\mathrm{Re}(e^{i\phi}M_{ij})$. The two phases on every pair therefore give $M$ up to an additive scalar, even if some circles are constant. Choose that scalar once. Now $n=V+m^2$ on every tested ray.

**Where to continue.** If needed, prepare a new basis whose diagonal means are all different. If all are equal and $M$ is nonscalar, mix two coordinates having a nonzero off-diagonal entry with a phase that splits the means. Whenever a diagonal value repeats, mix one of its coordinates with a coordinate of different value. Choose a phase killing their real cross term. A sufficiently small nonzero rotation splits the repeated value without causing new coincidences. The number of equal pairs decreases. In this basis both circles for every pair have $u\ne0$. Only the first calibration may need a separate basis.

## 3. The information hiding in the higher derivatives

Work on one circle with $u\ne0$. Compare two real affine moment lists $`a'_j,a_j`$ agreeing up to $k-1$, where $k\ge3$ is odd. One may be an algebraic trial list. Write $\Delta$ for primed minus unprimed and put
$$
 A=k+1,\qquad \ell=A+4,\qquad R_s=\Delta L_s/2 .
$$
The first residual is
$$
 R_A=\Delta a_{k+1}-(A m+(A-2)g)\Delta a_k . \tag{1}
$$
Indeed $\Delta b_k=\Delta a_k$ and $\Delta b_{k+1}=\Delta a_{k+1}+2g\Delta a_k$. If $R_A=0$, the second harmonic of (1) gives $`[\,\Delta a_k\,]_1=0`$. Consequently
$$
 \Delta a_k=c,\quad \Delta a_{k+1}=c(A m+(A-2)g),\quad
 \Delta b_{k+1}=Ac(m+g)
$$
for some real constant $c$. The missing information is now just one number.

### The next two residuals

Let $`x_*=[\Delta b_{k+2}]_1`$. The following entries are the coefficients at the stated degree bounds. Even when that coefficient vanishes, the bound holds.

| $j$ | Degree bound for $b_j$ | Top coefficient | Degree bound for $\Delta b_{k+j}$ | Top coefficient |
|---:|---:|---|---:|---|
| 0 | 0 | $1$ | 0 | $c$ |
| 1 | 1 | $u$ | 1 | $Acu$ |
| 2 | 1 | $v+2gu$ | 1 | $`x_*`$ |
| 3 | 2 | $gu^2$ | 2 | $2gAcu^2$ |
| 4 | 2 | $2guv+3g^2u^2$ | 2 | $`2gux_*+2gAcuv+(2A-1)g^2cu^2`$ |
| 5 | 3 | $g^2u^3$ | 3 | $3g^2Acu^3$ |

To check the table, expand $b=a+gza^2+\cdots$. Each positive-index $a_j$ has degree at most one and $a_0=1$. For the right columns use
$$
 \Delta b=\frac{\Delta a}{(1-gza)^2}
          +\frac{gz(\Delta a)^2}{(1-gza)^2(1-gza')}.
$$
The coefficients of $(1-gza)^{-2}$ at indices 0 through 3 are $1,2g,2gm+3g^2,2gn+6g^2m+4g^3$. At indices 4 and 5 their degrees are at most two, with second harmonic $3g^2u^2$ at index 4. Multiply by the first terms of $\Delta a$, using $`[\Delta a_{k+2}]_1=x_*-2g(A+1)cu`$. The term quadratic in $\Delta a$ starts at $2k+1$. For $k=3$ it can enter the last two rows at degrees zero and at most one respectively. For $k\ge5$ it starts beyond the table.

The exact residual at even $s$ is
$$
 R_s=\sum_{j=0}^{s-k}(-1)^j\binom sj b_j\Delta b_{s-j}
 +\frac12\sum_{j=k}^{s-k}(-1)^j\binom sj\Delta b_j\Delta b_{s-j}.
$$
The second sum is empty unless $2k\le s$. For $k=3$ it is constant at $s=6$ and has degree at most two at $s=8$. For $k=5$ it is constant at $s=10$. Thus it never affects the following top harmonics. In particular $R_{A+2}$ has degree at most two and $R_\ell$ has degree at most three. The separate observed derivatives can have higher degree. Subtraction at each sampled angle must precede interpolation.

The second harmonic at $s=A+2$ is

```math
 2gAcu^2-(A+2)ux_*+\binom{A+2}2 Acu(v+2gu)-\binom{A+2}3 gcu^2 .
```

Set this to zero. Since $u\ne0$ we get

```math
 x_*=c(pv+hgu),\qquad
 p=\frac{A(A+1)}2,\qquad
 h=\frac{2A}{A+2}+\frac{5A(A+1)}6 . \tag{2}
```

At $s=\ell$ multiply the top entries of the table in reversed order and insert (2). The coefficient of $gc u^2v$ is
$$
 -\ell(2p+2A)+2A\binom\ell2-p\binom\ell3+2A\binom\ell4=0 .
$$
The remaining term is

```math
 [R_\ell]_3=cg^2u^3 K,\qquad
 K=3A-\ell(2h+2A-1)+4A\binom\ell2-h\binom\ell3
     +3A\binom\ell4-\binom\ell5 . \tag{3}
```

It cannot vanish for nonzero $c$. Expanding with $y=A-2>0$ gives
$$
 -45(A+2)K=y^6+24y^5+235y^4+1140y^3+2644y^2+2436y .
$$
Consequently two lists giving the same data through order $k+5$ agree through $k+1$. Starting with $k=3$ and increasing by two proves the finite-order statement.

## 4. An explicit decoder and stopping rule

Use the true measured list as the primed side, with a trial list on the unprimed side. At odd $k$ start with recovered moments through $k-1$ and set the remaining trial moments to zero.

1. Evaluate $R_A$ at each angle. From (1) give the trial $a_k$ harmonic $`-[R_A]_2/(Au)`$ and constant zero. Use the original residual to set $a_{k+1}=R_A+(A m+(A-2)g)a_k$. This is affine since its second harmonic cancels. The recomputed $R_A$ vanishes.
2. Evaluate $R_{A+2}$ again using this trial. Give $a_{k+2}$ harmonic $`-[R_{A+2}]_2/((A+2)u)`$ and constant zero. Changing this trial moment by $f$ changes the residual by $((A+2)m+Ag)f$, by the same calculation as (1) with $k$ replaced by $k+2$. Thus (2) now holds.
3. Recompute $R_\ell$ and obtain the real $`c=[R_\ell]_3/(g^2u^3 K)`$. Add $c$ to $a_k$ and $c(A m+(A-2)g)$ to $a_{k+1}$. Discard the trial $a_{k+2}$. Advance to the next odd index.

Every harmonic in these instructions uses at most the seven prescribed angles. The decoder presumes valid data from one device. In checking proposed data, test the recovered forms on all supplied rays and compare the predicted observations with the inputs.

After $k=2r-1$ the raw moments are known through $2r$. At a given ray form the matrix $`(a_{i+j})_{0\le i,j\le r}`$. It is the Gram matrix of powers of energy. The first singular matrix gives a polynomial of degree $r$ with zero expected squared modulus, forcing every candidate's mass onto its real roots. With $r$ distinct visible atoms, smaller matrices are positive definite by the Vandermonde determinant. The roots are exactly those atoms and the first $r$ moments determine their weights. A deterministic energy is already detected at variance zero. This supplies both the claimed sufficient order and a stopping rule without an initial size bound.

On the union of recovered energies, assign zero weight to any missing atom at each ray. At each energy the weights are quadratic expectations of $J^\dagger\Pi_EJ$. The two circles on each pair recover its two diagonals and both components of the off-diagonal by ordinary first harmonics. A positive compression invisible on all these rays is zero. The [matrix reconstruction](Main.md) now applies. Levels completely outside the generated subspace remain inaccessible.

## 5. How long a difference can hide

Fix odd $k\ge3$ and use $k+4$ distinct energies with positive definite matrix weights on a two-dimensional probe. Choose the weights to sum to identity with nonscalar mean, for example a small opposite diagonal perturbation of two equal weights. Each array of such weights is realizable by embedding $x$ as the direct sum of their square roots applied to $x$, with the indicated energies on the summands.

Keep moments through $k-1$ and prescribe changes in the next three, written as expectations on any unit ray,
$$
 \Delta a_k=c,\qquad
 \Delta a_{k+1}=c(A m+(A-2)g),\qquad
 \Delta a_{k+2}=c\big[pn+(h-2(A+1))gm\big].
$$
All are Hermitian quadratic forms on the unit sphere. With $\Delta a_{k+3}$ provisionally zero, $R_{A+2}$ is affine in the raw expectations. Indeed, its only possible quadratic terms are the displayed second-harmonic calculation with $`u,v,x_*`$ replaced by the linear parts of $m,n,\Delta b_{k+2}$. The chosen changes cancel them identically, including for $k=3$ where the extra product is constant. Set $\Delta a_{k+3}$ equal to minus this residual. Its coefficient in $R_{A+2}$ is one. Now every ray agrees in biased derivatives through $k+3$, and odd derivatives vanish.

The $k+4$ moments numbered 0 through $k+3$ determine the changed matrix weights at the same nodes by an invertible Vandermonde system. For small nonzero $c$ the weights remain positive definite by continuity and still sum to identity. This gives actual finite devices. Their first moments agree so a translation cannot explain the change in moment $k$. Equation (3) separates them at order $k+5$ on any informative circle. This proves sharpness in the unrestricted-size class.

## 6. Where one setting fails

Take two copies of the probe space. Launch into the first and use

```math
 H_b=\begin{pmatrix}0&I\\ I&bI\end{pmatrix}.
```

Here $M=0$ and the third raw moment is $b$ on every ray. For any launch $x$ the biased dynamics stay in the plane spanned by its two copies, with matrix $`\left(\begin{smallmatrix}g&1\\1&b\end{smallmatrix}\right)`$. The return probability is

```math
 1-\frac{4}{4+(g-b)^2}\sin^2\!\left(\tfrac{\tau}{2}\sqrt{4+(g-b)^2}\right).
```

Replacing $b$ by $2g-b$ for $b\ne g$ preserves all these observations. The unmodified distributions have the same mean and different third moments. The extra setting in R418 resolves this example.

The [calculation](single.py) generates data by repeated biased matrix action and decodes by a separate series recurrence. It checks 84 circles, five sharpness constructions with positive weights, 50 algebraic comparisons including the overlapping low orders and a scalar obstruction. [Results](single.txt). All arithmetic in the comparisons is rational. The proof is written mathematics. Exact derivatives, coherent changes of basis and a known signed bias are substantive resources. Dividing by small harmonics and inverting moment matrices can amplify errors. No uniform noise guarantee or laboratory validation is claimed.
