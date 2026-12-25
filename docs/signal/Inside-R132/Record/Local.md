[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R132/Record/Local.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Which phase records force a local kinetic law?

[Record model](README.md) · [One-direction proof](../../../../papers/signal-2026-12-25/Inside-R132/Record/Record.lean) · [Spectral test](../Dispersion/README.md)

**Result.** In a fixed scalar chart, $d(d+1)/2$ suitably chosen phase directions suffice to force an interior differential operator of order at most two. Fewer fixed linear phase directions cannot force that conclusion. Each direction requires the cost inequality on **all** compactly supported launches. This is a statement about the number of settings, with no finite sample guarantee. The argument below extends the one-dimensional Lean result in prose.

## 1. Assumptions and the lattice argument

Let $\Omega\subset\mathbb R^d$ be bounded and open. Assume a Hermitian distribution kernel $T$ defining a continuous sesquilinear form on complex scalar test functions,

$$
 B(\phi,\psi)=\langle T,\overline{\phi(x)}\psi(y)\rangle,\qquad
 K[\psi]=B(\psi,\psi)\ge0,\qquad \phi,\psi\in C_c^\infty(\Omega).
$$

Continuity here is distributional. An ordinary continuous kernel supported only on the diagonal would vanish. The test domain is stable under multiplication by smooth phases. Use $U_i=\exp(i\delta_i x_i)$ with nonzero steps chosen so that the joint phase vector separates points. The kernel argument uses only separation modulo $2\pi$. To avoid the extra modulo-$`\pi`$ ambiguity of the actual two-state memories, take $|\delta_i|$ times the width of the chart in direction $i$ strictly below $\pi/2$. Then even the pairwise sums have range shorter than $\pi$.

Test every $U_i$ and every $U_i U_j$ with $`i<j`$. A record applies $U$ or $U^{-1}$ with equal weights. Write $M_U K[\psi]=(K[U\psi]+K[U^{-1}\psi])/2$. A second independent identical record costs no more in the mean than the first when

$$
 (M_U-I)^2 K[\psi]\le0 .
$$

A test on all normalized launches extends by homogeneity. For fixed $\psi$ put $F(n)=K[U_1^{n_1}\cdots U_d^{n_d}\psi]$ on $\mathbb Z^d$. Every translate is an admissible launch. Thus `Record.quadratic` makes $F$ quadratic or lower along every lattice line in each tested direction.

1. Interpolate in every coordinate at $-1,0,1$. Successive one-variable interpolation gives a single polynomial agreeing with $F$ on the whole lattice, of degree at most two in each variable.
2. Freeze all but coordinates $i,j$ and follow $(n_i,n_j)=(t,t)$. The coefficient of $t^4$ is precisely that of $n_i^2 n_j^2$ in the frozen polynomial. It vanishes for every integer choice of the other coordinates, hence identically by repeated univariate uniqueness. No monomial contains two squared variables.
3. The coefficient of $n_i^2$ is now affine separately in every other coordinate. It is nonnegative everywhere on their integer lattice, since otherwise sending $|n_i|$ to infinity would produce negative energy. An affine function nonnegative on both integer tails is constant. Apply this in each variable. This removes the cubic terms $n_i^2 n_j$ and every higher term containing a square.
4. Suppose a remaining square-free monomial of maximal degree $k>2$ has nonzero coefficient. Set all other coordinates to zero and each of its $k$ coordinates equal to $\pm t$. Only that monomial contributes at degree $k$. Choose one sign to make its contribution negative, contradicting positivity for large positive integer $t$.

Thus the **total** degree is at most two. In particular every tested second cost equals the first. The same equality now holds on every lattice direction.

## 2. From mixed differences to the kernel

For $\Delta_iF(n)=F(n+e_i)-F(n)$ every $\Delta_i\Delta_j\Delta_kF(0)$ vanishes, including repeated indices. The phases act on $T$ through multiplication. Polarizing the vanishing quadratic forms gives

$$
 m_i m_j m_k T=0,\qquad m_i(x,y)=\exp(i\delta_i(y_i-x_i))-1 .
$$

Products of scalar tests determine a distribution on the product chart. For instance, localize to rectangular boxes and use smooth Fourier convergence with separate cutoffs in each factor. Taking $i=j=k$ and using joint separation forces support on $x=y$. Near that diagonal $m_i=(y_i-x_i)h_i$ with $h_i$ smooth and nonvanishing there. Division gives

$$
 (y_i-x_i)(y_j-x_j)(y_k-x_k)T=0
$$

for every triple. Without separation, off-diagonal copies with identical phases could persist.

Use coordinates $(x,w)=(x,y-x)$. Taylor expand each test through degree two in $w$ at zero with a cutoff equal to one near the diagonal over the compact support. The integral remainder is locally a sum of $w_iw_jw_k$ times smooth functions and is annihilated. Consequently only the first three orders of the transverse jet matter. Pairing the kernel with the cutoff monomials $w^\alpha/\alpha!$ defines distribution coefficients on the chart, consistently on overlaps. Applied to the product test this gives

$$
 B(\phi,\psi)=\langle L\psi,\overline\phi\rangle,\qquad
 L\psi=\sum_{|\alpha|\le2}a_\alpha(x)\partial^\alpha\psi .
$$

This bounds the derivatives **of the input**. The coefficient distributions themselves can be singular. Conversely any such differential expression yields a polynomial of total degree at most two after phase conjugation, so the cost condition is an equality. The interior characterization leaves boundary conditions and self-adjoint realization open.

## 3. What the directions actually measure

Add smooth coefficients and spinless time reversal, meaning $L\overline\psi=\overline{L\psi}$ in this chart. Smoothness also follows if $L$ sends tests to smooth functions, by testing cutoff polynomials of degrees zero, one and two successively. With Lebesgue volume, Hermiticity now gives

$$
 L=-\sum_{i,j}\partial_i(A_{ij}\partial_j)+V,\qquad A=A^T\ \text{real},\quad V\ \text{real}.
$$

Indeed take $-A$ as the symmetric second-order coefficient. Subtract the divergence term. The remaining real first-order term changes sign in its leading coefficient under formal adjoint, so it vanishes. Complex first-order terms can survive without the time reversal assumption.

Every smooth real phase $f$ now passes the same cost test. Integration by parts gives the first mean cost for $U=\exp(if)$, which remains unchanged after any number of phases because they preserve the spatial density,

```math
 c_f[\psi]=\int_\Omega |\psi|^2 (\nabla f)^T A(x)\nabla f\,dx .
```

Write $c_v$ for the linear phase $f(x)=v\cdot x$. Positivity of energy for arbitrarily large repeated phases gives $c_v\ge0$. Localization implies $A(x)\succeq0$. With $v_i=\delta_i e_i$ the measured difference $c_{v_i+v_j}-c_{v_i}-c_{v_j}$ is $2\delta_i\delta_j\int|\psi|^2 A_{ij}$. Hence the settings recover all entries in principle. The potential cancels. Strict ellipticity, isotropy and a particular metric remain additional inputs.

**Sharpness.** For fewer than $d(d+1)/2$ fixed linear directions $v$, there exists a nonzero real symmetric matrix $S$ with $v^TSv=0$ for all tested $v$, by dimension. On the abstract shift lattice take energy $E(m)=(m^TSm)^2$ and finitely supported launches with weights $|\psi_m|^2$. For integer test directions every $E(m+nv)$ is at most quadratic in $n$. All tests pass although some integer ray has quartic growth. In the chart itself use $D=-i\nabla$ and

```math
 K[\psi]=\|(D^T S D)\psi\|_2^2 .
```

Conjugation replaces $D$ by $D+nv$. The term $n^2 v^TSv$ vanishes before squaring the norm, so all tested costs again pass. The operator has genuine order four. This proves necessity even for arbitrary fixed real linear phase directions in the chart.

## 4. The one-dimensional radiation exponent

Specialize to one coordinate with $A>0$. Assume the classical dispersion $Q(x,p)=A(x)p^2+V(x)-g(x)$, a fixed scalar load $g$, and the additive constraint $q-2P Q=0$ with $P>0$. Put $z=q/(2P)$ and stay on the positive branch away from turning points. Then

$$
 p(x,q)=\sqrt{\frac{z+g(x)-V(x)}{A(x)}},\qquad
 \frac{\partial p}{\partial q}
 =\frac{(z+g(x)-V(x))^{-1/2}}{4P\sqrt{A(x)}}.
$$

The derivative of the accumulated phase gives the classical travel density for the conjugate clock, up to orientation. The exponent $r=1/2$ follows once this Hamiltonian interpretation and additive coupling hold. The record test alone permits $A=0$ and purely multiplicative energy. A bounded real load shifts the lower bound at most by its supremum norm and leaves every phase cost unchanged.

There is a separate spectral check. On a finite interval with Dirichlet ends, $A$ smooth and uniformly positive up to the ends, and bounded $V-g$, put $s=\int^x A^{-1/2}dx$ and $u=A^{1/4}\psi$. This is unitary from $dx$ to $ds$. Direct differentiation transforms $L-g$ into

$$
 -\partial_s^2+V-g+\tfrac14 A''-\tfrac1{16}(A')^2/A
$$

with primes in $x$. The added potential is bounded. Comparing to the Dirichlet sine spectrum shifted by its upper and lower bounds gives $N(z)=(\int A^{-1/2}dx)\sqrt z/\pi+O(1)$. Hence the count in $(2z,4z]$ divided by that in $(z,2z]$ tends to $\sqrt2$. This recovers the asymptotic signature in [Dispersion](../Dispersion/README.md). Its finite error budget requires separate bounds.

The record postulate, chart, scalar amplitudes, unrestricted launches and clock physics have been specified explicitly. Their physical availability and any extension to gravity or matter are independent questions.
