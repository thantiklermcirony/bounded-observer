# Counting spin with finitely many rotations

**Daniel John Murray · The Bounded Observer · R205 · 26 December 2026**

[Guide](README.md) · [Uniform approximation](Rotations.md) · [Replay](spin.py) · [Results](spin.txt)

Nine rotations suffice for exact spin matrix elements if the only spins present are zero and one half. Without that bound, the same nine readings can be identical for one source with **2/11** of its weight at spin one half and another with **zero** there. The distinction survives noiseless measurements and knowledge of the sign under a full turn.

## 1 · What is being rotated

Work in a massive representation with a fixed rest frame convention. In the transformation law

```math
 (U(g)\psi)(u)=D^t(B(u)^{-1}gB(g^{-1}u))\psi(g^{-1}u)
```

write $B(u)$ for the chosen map from rest to velocity $u$. For fixed output $u$ and input $v$, the choice $g=B(u)k B(v)^{-1}$ leaves $k\in\mathrm{SU}(2)$ as the internal rotation. This note treats that rotation variable alone. A laboratory rotation applied to an arbitrary moving packet can also act on orbital motion. Sampling the rotation integral here gives no quadrature for the velocity or boost variables.

Let $D^t$ denote the spin $t$ unitary irreducible representation, $d_t=2t+1$. Allow a multiplicity space for each spin. With probability Haar measure, Schur orthogonality gives

```math
 d_s\int \overline{D^s_{ab}(k)}\,D^t_{ij}(k)\,dk
 =\delta_{st}\delta_{ai}\delta_{bj}.
```

Indeed the average of $`D^t(k) X D^s(k)^*`$ intertwines the representations. It vanishes for distinct spins and equals $\mathrm{tr}(X)I/d_s$ for equal spins. Apply this to $X=|j\rangle\langle b|$. The filtered operator therefore acts as the matrix unit $|a\rangle\langle b|$ on the chosen spin and the identity on its copies. For $a=b$ it keeps one polarization per copy. Multiplicity itself still has to be inferred from source overlaps.

## 2 · A finite exact rule under a spin bound

Assume $2s,2t\le N$ for a known nonnegative integer $N$. This includes half-integer spins. A common grid works for all the matrix units. For background on bandlimited sampling on the ordinary rotation group see [Khalid et al.](https://arxiv.org/abs/1508.03353). Here we give the argument directly on the double cover.

Write

```math
 k=\begin{pmatrix}z&-\bar v\\v&\bar z\end{pmatrix},\quad
 z=\sqrt{x}\,e^{i\alpha},\quad v=\sqrt{1-x}\,e^{i\beta}.
```

The uniform sphere measure on the unit sphere of $\mathbb C^2$ is left invariant. Its probability form is $`dx\,d\alpha\,d\beta/(2\pi)^2`$ for $`0<x<1`$ and both angles modulo $2\pi$. One derivation divides two independent circular complex standard Gaussians by their joint norm. Their phases are independent uniforms and their squared magnitudes are independent exponentials. The ratio of the first squared magnitude to their sum is uniform.

Choose $L=2N+1$ equally spaced angles independently for each phase, starting at zero. For $x$ take $M=\lfloor N/2\rfloor+1$ Gauss–Legendre nodes on $[0,1]$. If $r_\ell$ are the roots of the Legendre polynomial $P_M$ on $[-1,1]$ with $P_M(1)=1$, the nodes and full weights are

$$
 x_\ell=(1+r_\ell)/2,\qquad
 w_{\ell pq}=\frac{1}{L^2(1-r_\ell^2)P_M'(r_\ell)^2}.
$$

The indices $p,q$ run from zero through $L-1$ for $\alpha=2\pi p/L,\ \beta=2\pi q/L$. These positive weights sum to one.

In the symmetric tensor power of degree $2t$, each matrix entry is a homogeneous polynomial of degree $2t$ in $z,v,\bar z,\bar v$. A product in the Schur formula has degree at most $2N$. Each phase frequency therefore has magnitude at most $2N$. The discrete phase sums remove exactly the same nonconstant terms as the continuous integrals. Each surviving term pairs equal powers of each variable and its conjugate, leaving $x^a(1-x)^b$ with $a+b\le N$. Gauss quadrature is exact through degree $2M-1\ge N$. This follows by dividing a polynomial by the degree $M$ orthogonal polynomial, integrating the quotient term to zero and interpolating the remainder.

The resulting $ML^2$ rotations suffice. No optimality is asserted. If every input reading has complex absolute error at most $\epsilon$, the filtered error is at most $\sqrt{d_s}\epsilon$. Indeed $d_s\sum w|D^s_{ab}|\le\sqrt{d_s}$ by Cauchy–Schwarz and the exact squared-entry quadrature. A failed spin bound introduces a different source of error.

## 3 · Every fixed finite rotation list has an exact ambiguity

Take any finite set $F$ in $\mathrm{SU}(2)$, including all products actually sampled if appropriate. Fix a desired spin $s$. We construct two responses $k\mapsto\mathrm{tr}(\rho D(k))$ of normalized positive states. One contains spin $s$ and one lacks it. All complex readings agree on $F$.

Let $x_k=\mathrm{tr}(k)/2$ in the defining representation, and $\chi_t(k)=\mathrm{tr}(D^t(k))$. Define

```math
 f(k)=\chi_s(k)\prod_{h\in F\cup\{I\}}(x_k^2-x_h^2)^2.
```

It vanishes at the identity and all specified rotations. From the eigenvalues $e^{\pm i\theta}$ of $k$, $\chi_t$ is the sum of $e^{i(2t-2j)\theta}$ for $j=0,\ldots,2t$. Thus $\chi_0=1$, $\chi_{1/2}=2x_k$ and $2x_k\chi_t=\chi_{t+1/2}+\chi_{t-1/2}$ with the negative index taken as zero. Expanding gives a finite real character sum $f=\sum_t c_t\chi_t$. The highest spin is at most $s+2(|F|+1)$, and every spin has the same parity under $k\mapsto-k$ as the target.

By character orthogonality $`c_s=\int\overline{\chi_s} f\,dk>0`$. The integrand is nonnegative and positive on an open set, since only finitely many trace levels and character zeros are excluded. At the identity $\sum_t c_t d_t=0$. Consequently

$$
 C=\sum_{c_t>0} c_t d_t=\sum_{c_t<0}(-c_t)d_t>0.
$$

Use density matrices with block $|c_t| I_{d_t}/C$ on positive and negative coefficients respectively, zero elsewhere. Both are normalized and their responses differ by $f/C$. They can also be realized by pure vectors after adding a multiplicity space for purification. For several probes, independent orthogonal copies give the same ambiguity for diagonal responses with zero cross terms.

This disproves universal exact recovery from a preselected finite list of these rotation readings with unbounded spin. It gives no fixed lower bound on the ambiguous weight as the list grows. [Uniform approximation](Rotations.md) can still certify a signal exceeding a known error threshold. The example concerns a restricted family of source correlations. Other preparation or symmetry information can distinguish the models.

## 4 · Nine rotations worked out

For $N=1$ the grid has $x=1/2$ and both phases run over the three cube roots of unity. The spin one-half highest-weight filter applied to the spin seven-halves highest weight gives $2\sum w\bar z z^7=1/8$. Its Haar value is zero.

For the stronger indistinguishability example put $y=\mathrm{tr}(k)^2$. On these nodes $y$ is 2 or $1/2$ and at the identity it is 4. Use $f(k)=\chi_{1/2}(k)(y-4)^2(y-2)^2(2y-1)^2$. The recurrence above gives

| Twice the spin | 1 | 3 | 5 | 7 | 9 | 11 | 13 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Character coefficient | 10 | 4 | 3 | −4 | −3 | −4 | 4 |

Here $C=110$. The positive mixture contains $2\cdot10/110=2/11$ at spin one half. The negative mixture contains none. Both have the same response on all nine settings.

[The replay](spin.py) checks the integer expansion, both mixtures and all matrix-unit formulas for caps from zero through spin three in half steps. The calculations are synthetic. They do not determine a spin cap in nature or imply that a particular material probe realizes any of these states.
