# Can a short-range lattice give exactly the same three-tone readings?

**R159 · A finite exclusion test using synthetic energy ratios**

[Main paper](README.md) · [Exact arithmetic](witness.py) · [Saved result](witness.txt) · [Earlier ratio test](https://github.com/thantiklermcirony/bounded-observer/blob/fe50a754a60faf9ef3d9f058de240fd18efdd2d6/papers/relay-2026-12-25/Inside-R157/Motion.md)

Suppose a laboratory can distinguish three energy levels at a time. It knows the phase acquired on translation by one cell. Its clock might run at a different rate in every measurement. It may even have lost track of which level is which.

**There is a finite test of a restricted physical model.** With three internal states per cell and hopping only to adjacent cells, one fixed translation-invariant Hamiltonian cannot reproduce the 26 readings in [this table](witness.txt). That conclusion survives a separate error of 0.000003 in every reported gap ratio and 0.000000001 radians in every phase. It requires no clock-rate transfer between experiments. The readings were calculated from a continuum square-root law. No instrument has supplied them here.

More generally, for any fixed finite hopping range and finite number of states per cell, exact agreement with that law on even a small open interval of translation phases is impossible under the assumptions below. A finite subset already distinguishes the two descriptions. This statement allows the lattice to choose a different triple of bands at every phase.

## 1. What the comparison assumes

Use a one-dimensional translation label $\theta$ in radians. Take one Hermitian matrix family of size $d\ge3$ with a fixed integer range $r\ge0$,

$$
H(\theta)=\sum_{j=-r}^r H_j e^{ij\theta},\qquad H_{-j}=H_j^\dagger.
$$

A hop by $j$ cells multiplies a translation wave by its $`j`$th phase, giving this finite Fourier form. The sign convention for the phase is immaterial. The same coefficients must govern all settings. On a ring we can evaluate the same expression at the allowed phases. The continuous extension of the finite sum is a mathematical device. Only accessible phases can actually be measured. For background on this matrix representation see the [MEGA 2024 abstract on dispersion polynomials](https://www.mis.mpg.de/events/event/irreducibility-of-the-dispersion-polynomial-for-periodic-graphs).

Compare with a fixed positive triple

```math
E_i(\theta)=\sqrt{m_i^2+\rho\theta^2},\quad 0<m_0<m_1<m_2,\quad \rho>0.
```

Here $\theta$ is an **unwrapped additive coordinate** on the selected arc. This assumes a calibrated phase origin and the stated linear relation between phase and continuum momentum. Replacing $\theta$ by a nonlinear function such as $2\sin(\theta/2)$ changes the question. The continuum expression does not define a single-valued law on a phase circle. The proof below compares it on one arc and uses analytic continuation only as a mathematical argument.

The three readings must arise at a common phase in each run. They must be differences of actual eigenvalues, with a common scale and zero within that run. A frequency-dependent readout distortion, a varying background interaction, an uncounted band or an alias in the momentum calibration can invalidate the comparison. If the translation acts on a composite system, its entire relevant internal dimension and hopping range enter the bound.

## 2. Remove the labels and the clock

For distinct levels $a,b,c$ form the ratio $x=(c-a)/(b-a)$, using increasing order when reporting numbers. Write

$$
A=\tfrac12((a-b)^2+(b-c)^2+(c-a)^2),\qquad
D=(a-b)^2(b-c)^2(c-a)^2 .
$$

The observable we use is

$$
y=\frac{27D}{4A^3}=\frac{27x^2(x-1)^2}{4(x^2-x+1)^3}.
$$

It is invariant under all permutations of the three levels, common shifts and common nonzero rescalings. We give up information by doing this. Failure of the test is still conclusive for the model. For sorted levels, $w=x(x-1)>0$ and $y=27w^2/(4(w+1)^3)$ peaks at 1 when $w=2$, or $x=2$. In particular $y$ decreases strictly for $x>2$.

## 3. A finite matrix that must lose rank

Let $M=\binom d3$ and $L=6rM$. From each observed pair $(\theta,y)$ create one row

```math
\left(e^{ij\theta}y^s\right)_{-L\le j\le L,\;0\le s\le M}.
```

Equivalently use real sines and cosines in place of conjugate exponentials. There are $N=(2L+1)(M+1)$ columns. **Every allowed lattice produces a matrix of rank strictly less than $N$.**

To prove it, take all unordered triples $T$ of eigenvalue indices, including indices of repeated levels, and form

$$
\prod_T \big(t+4A_T^3 Y-27D_T\big).
$$

The coefficient of each power of the auxiliary variable $t$ is symmetric in the eigenvalues. The coefficient of $t^g$ is homogeneous of degree $6(M-g)$ in those eigenvalues. Expressing it in elementary symmetric polynomials preserves this weighted degree, with the $`k`$th elementary polynomial of weight $k$. This follows also by removing the largest ordered monomial at each step using a product of elementary polynomials of the same degree. The elementary polynomials are sums of principal minors of the matrix, so the $`k`$th has Fourier degree at most $rk$. Every coefficient therefore has Fourier degree at most $L$ and degree in $Y$ at most $M$.

Choose the lowest power of $t$ whose coefficient $P(\theta,Y)$ is not identically zero. At each phase a factor contributes just $t$ precisely when all three of its levels coincide. The chosen power counts the minimum number of such collapses. At any phase with more collapses its coefficient vanishes for all $Y$. With the minimum number, it is the product of the remaining factors evaluated at $t=0$. One of them vanishes at the observed $Y=y$, irrespective of the choice of distinct triple. Consequently $P(\theta,y)=0$ at every reading. Its nonzero coefficient vector lies in the kernel of our data matrix. This argument also covers permanent multiplicities.

## 4. Why the continuum curve escapes every such relation

For the positive square-root triple the function $y(\theta)$ is real analytic on the entire real line. The sorted ratio obeys

$$
x(\theta)=\frac{m_2^2-m_0^2}{m_1^2-m_0^2}
\frac{E_1+E_0}{E_2+E_0}.
$$

Its logarithmic derivative with respect to $\rho\theta^2$ equals $(1/E_1-1/E_2)/(2E_0)>0$. Hence $x$ increases strictly for positive phase. The rational map from $x$ to $y$ is nonconstant and takes any fixed value only finitely often.

Suppose a nonzero coefficient vector gave a relation on any open arc. By real analyticity the relation would hold on the entire line. Fix any $\theta_0$ and substitute $\theta=\theta_0+2\pi n$ for positive integers $n$. All Fourier factors are unchanged, while $y$ takes infinitely many different values. A polynomial in $Y$ with infinitely many roots must vanish identically. Thus every Fourier coefficient function multiplying a power of $Y$ vanishes at every $\theta_0$. Fourier independence forces the original coefficient vector to be zero, a contradiction.

The rows from any open arc therefore span the full column space in the sense that their span has dimension $N$. A basis can be chosen with $N$ settings. The resulting determinant remains nonzero in a neighborhood of those readings. Its analytic dependence on the settings also implies that full rank is generic among $N$ freely chosen settings on the arc. This existence statement gives no useful accuracy guarantee by itself.

## 5. A uniform grid bound

There is a larger sufficient number that does not require choosing independent rows by trial. Take

$$
K=(8L+1)(12M+1)
$$

consecutive settings $\theta_0+n\delta$ with the $8L+1$ numbers $e^{ij\delta}$ distinct for $|j|\le4L$. Such a grid of sufficiently small nonzero spacing fits in any open arc with continuous access. **Every positive target triple gives full column rank on that grid.** For $d=3,r=1$ this sufficient count is 637. It is deliberately conservative.

Take any nonzero polynomial relation candidate $\sum_{s=0}^M p_s(\theta)Y^s$ with Fourier degrees at most $L$. Evaluate its homogeneous form

$$
B(\theta;a,b,c)=\sum_s p_s(\theta)(27D)^s(4A^3)^{M-s}
$$

on $(E_0,\pm E_1,\pm E_2)$ and multiply the four resulting expressions. Global negation preserves $B$, so the product is invariant under all three independent sign flips. Treating the Fourier variable as a separate symbol, each coefficient is therefore polynomial in the three squared energies and hence polynomial in $\theta$. The frequencies are bounded by $4L$.

Each coefficient of the positive-sign factor is $O(\theta^{-6M})$ as $\theta\to+\infty$, since the three positive gaps are $O(1/\theta)$. Each coefficient of every other factor is $O(\theta^{6M})$. Hence the polynomial coefficients of the product have degree at most $12M$. The product is not identically zero. The all-positive factor cannot vanish identically by section 4. On each mixed-sign triple $y$ is positive and tends to zero because two gaps grow linearly and one shrinks inversely. It therefore takes infinitely many values along any sequence $\theta_0+2\pi n$ tending to infinity. The same periodic-coefficient proof excludes an identically vanishing factor. A finite product of nonzero real analytic functions cannot vanish identically.

On the grid the resulting sequence has the form $\sum_j \lambda_j^n q_j(n)$ with distinct nonzero $\lambda_j=e^{ij\delta}$ and polynomials of degree at most $12M$. With $S$ the forward shift, the product of $(S-\lambda_j)^{12M+1}$ annihilates it. This recurrence has order $K$ and nonzero end coefficients. Any $K$ consecutive zeros would force all terms to vanish. Applying the factors for all but one frequency would then leave only that frequency. Each of those factors preserves the degree of a nonzero polynomial at the remaining frequency because the roots are distinct. This forces each $q_j$ to be zero, contradicting the nonzero product. A column dependence on the grid would have supplied precisely these $K$ consecutive zeros, since the positive-sign factor vanishes at each reading.

## 6. Twenty-six particular readings with room for error

Use $d=3,r=1$, so $M=1,L=6$. Consider a 128-site ring with nominal phases $\theta=2\pi k/128$ and use the 26 signed labels

```math
k\in\{0,62,\pm1,\pm4,\pm9,\pm19,\pm22,\pm26,\pm35,\pm42,\pm47,\pm55,\pm57,\pm63\}.
```

The target masses are $1,40,93$ with $\rho=(128/(2\pi))^2$, so the nominal energies are $\sqrt{m_i^2+k^2}$. The target parameters and labels were chosen after numerical exploration for a useful separation. The final test uses exact rational inequalities. Each signed label counts separately, even though the nominal ratios at opposite labels coincide. No equality of opposite readings is imposed on the lattice.

Let $V$ have 13 columns, a constant and the six sine and cosine pairs. The data matrix is $[V,\mathrm{diag}(y)V]$. In [witness.py](witness.py) we enclose square roots by integer arithmetic and bound every nominal sine and cosine using the half-angle formula. The rational central matrix $V_0$ has entry errors at most $10^{-14}$ at nominal phase. Each measured phase may differ by $10^{-9}$ radians, so the entry error is at most

$$
\eta=10^{-14}+6\cdot10^{-9}.
$$

For the printed ratios rounded to eight decimals let $y_0$ be their rational invariants. Allow $0.000003$ of absolute error **around each printed ratio**. On these intervals $x>2$ and $y$ decreases, so evaluating both endpoints gives $`\|y-y_0\|_\infty<0.0000011`$.

Set $B_0=[V_0,\mathrm{diag}(y_0)V_0]$ and let $C$ be the bottom 13 rows of $B_0^{-1}$. Exact multiplication verifies the inverse, and the maximum absolute row sums give

```math
\|B_0^{-1}\|_\infty<301000,\qquad \|V_0C\|_\infty<630000 .
```

If an allowed perturbed matrix had a nonzero null vector $(u,v)$, put $e=B_0(u,v)^T$, interpreting the pair as stacked columns. Then $v=Ce$. Subtract the perturbed zero equation. Since $0\le y\le1$ and each row of $V_0-V$ has absolute sum at most $13\eta$,

```math
\|e\|_\infty
\le\left(26\eta\cdot301000+0.0000011\cdot630000\right)\|e\|_\infty
<\tfrac34\|e\|_\infty .
```

This contradicts invertibility of $B_0$. Thus **every** table inside the stated boxes rules out the indicated lattice model. The boxes are deterministic allowances. A real experiment must justify simultaneous coverage, including errors in tracking the individual levels and mapping settings to phase.

## 7. What could still imitate the readings?

This excludes a particular combination of range, dimension and fixed calibration. A larger model has its own bound. With no bound on the range a finite ring can reproduce any real table of diagonal energies by discrete Fourier inversion. Even with zero hopping, if arbitrarily many internal levels are available and relabelling is unrestricted, assign a separate constant triple to each measured ratio and select that triple on its designated run. Both examples defeat any finite test without further restrictions.

Exact agreement on an arc also differs from agreement to a given low-energy accuracy. A common replacement $\theta\mapsto\sin\theta$ inside the square root can be realized by three independent two-level blocks $m_j Z+\sqrt{\rho}\sin(\theta)X$ using Pauli matrices. Each has range one. On a shrinking arc the positive energies approach the desired ones because $\theta^2-\sin^2\theta=O(\theta^4)$. This uses six bands and a nonlinear effective momentum. No result above establishes a minimum length, a continuous fundamental space or a particular matter spectrum. The observed quantities would test an explicit constraint on the degrees of freedom and couplings of the candidate carrier.
