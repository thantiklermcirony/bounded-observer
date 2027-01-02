# From a five-door determinant to a clock and a many-mode space

**R566 · Conditional finite mathematics · Written proof and source checks**  
[Original stack](../Draft-R560/reference/stack_holds_it.py) · [Independent calculation](fock.py) · [Output](fock.txt) · [Earlier readout](../Draft-R565/Geometry.md)

The stack already admits a positive many-mode transfer, with no fitted hopping constant. The hand that is filled at its boundary matters. Its transfer trace is exactly a weighted average of the observer's return probabilities even for noncommuting doors. Its low-energy trace predicts a second clock on commuting lists. A physical identification of the layer direction with time is a separate hypothesis.

## 1. What the existing weight realizes

Fix the same five $q$ by $q$ unitary doors on each layer, spin size two, price five, $1/2\le b=1-\mathrm{REST}\le3/4$, the unmarked tables and the **whole** determinant from [R560](../Draft-R560/Crossover.md). Set $N=q^2$, $n=4N$, $h=5+b$, $u=h^2-25$, $P=\sum_i U_i\otimes\overline U_i$. Write $B,C$ for the source matrices of size $n$, with $B\ge bI$. Its transfer on two hands is

```math
T=\begin{pmatrix}I&0\\-C^\dagger&I\end{pmatrix}
\begin{pmatrix}B^{-1}&0\\0&B\end{pmatrix}
\begin{pmatrix}I&-C\\0&I\end{pmatrix}.
```

It is positive definite with determinant one. On the exterior algebra of $\mathbb C^{2n}$ set $\Gamma(T)=\bigoplus_k\wedge^k T$, $\mathcal F=(\det B)\Gamma(T)$. Let $\xi$ be the normalized wedge of the lower hand's entire basis. Then the open determinant $w_L$ and the antiperiodic comparison ring $R_L$ of the same doors satisfy

```math
w_L=\langle\xi,\mathcal F^L\xi\rangle,\qquad R_L=\mathrm{Tr}\,\mathcal F^L.
```

Indeed exterior minors give $`(\det B)^L\det((T^L)_{22})`$ on the boundary vector. Summing all principal minors gives $(\det B)^L\det(I+T^L)$ on the ring. These are the exact [elimination formulas](../Draft-R560/Crossover.md) and the signed closure used by the source. For one layer the more general identity with $z>0$ is

```math
z^n\det\begin{pmatrix}B+zI&C\\-C^\dagger&B+z^{-1}I\end{pmatrix}
=\det B\,\det(I+zT).
```

This follows by multiplying $I+zT$ on the left by the block triangular matrix with diagonal $B,I$ and lower left $C^\dagger$, dividing the last $n$ columns by $z$ and conjugating by the sign of the hand. The power of $z$ counts occupied modes. The derivative of the logarithm of the right side at zero is $`\mathrm{Tr}\,T`$. Varying $z$ is a proposed diagnostic, distinct from observing the original scalar weight at $z=1$.

**Positivity and evolution.** Both Hankel matrices $[w_{i+j}]$ and $[w_{i+j+1}]$ are positive semidefinite. More generally any half-stack insertions building states $v_i$ have positive reflected pairing $\langle v_i,\mathcal F^\epsilon v_j\rangle$ for $\epsilon=0,1$ when the reflected operations are the adjoints in reverse order. This is transfer reflection positivity for these correlators. A common nonnegative mixture over the same frozen doors on both sides preserves it. Changing the ensemble with the length, or dividing one moment sequence by another, need not. In fact at coincident doors the source's **ends only** ratio $w_L/R_L$ is a product of factors $a^L/(1+a^L)$ over eigenvalues $a$ of $B$. Its logarithm is strictly concave in $L$ since $a\ne1$. A positive transfer moment sequence would be log-convex by the two-by-two Gram inequality.

The canonical self-adjoint generator and its unitary group in layer units are

$$
\mathcal H=-\log\mathcal F=-\log\det B + d\Gamma(-\log T),\qquad
e^{-it\mathcal H}=(\det B)^{it}\Gamma(T^{it}).
$$

Here $d\Gamma$ sums the one-particle operator over occupied slots. Diagonalizing $T$ proves both formulas, including the order of the signs. In an ordered mode basis there are $2n$ binary occupancies. The exterior signs and parity restrictions on local operations matter. This construction supplies a free-fermion representation. The whole open amplitude samples only particle number $n$ and just the cyclic space generated from $\xi$. All open moments fix that minimal positive transfer up to unitary equivalence, since they fix all inner products of polynomial states and multiplication by the transfer on their span. Arbitrary orthogonal spectator sectors remain invisible. Thus the scalar data alone do not identify a physically accessible tensor decomposition, interacting matter, a real-time clock or its calibration. For commuting doors $T$ and $\log T$ preserve each ordered phase-pair block. Their unitary evolution cannot convert one such pair label into another. A Fourier transform of the labels can give propagation in a conjugate coordinate.

## 2. A finite identity with no commuting assumption

Put $W=PP^\dagger/25$, $\rho=25/h^2$. If the outward and inward doors of a round trip are independently uniform, the probability of returning a Bell pair to itself after $t$ trips is

```math
B_t=N^{-1}\mathrm{Tr}\, W^t .
```

Indeed $`|\mathrm{tr}\,V|^2=\mathrm{Tr}(V\otimes\bar V)`$ for a unitary word $V$, and independence multiplies the average paired matrices in order. The upper-hand, A-site compression of $T$ is exactly $I_{\rm spin}\otimes (I-\rho W)^{-1}/h$ by block inversion of $B$. This compression determines $W$ by inversion. Even without selecting a site, the trace obeys

```math
\boxed{\frac{\mathrm{Tr}\,T}{N}=5h+\frac{4-u}{h}\sum_{t\ge0}\rho^t B_t .}
```

To prove this, use $`\mathrm{Tr}\,T=\mathrm{Tr}\,B+\mathrm{Tr}\,[B^{-1}(I+CC^\dagger)]`$. The two diagonal site blocks of $CC^\dagger$ after **normalized** spin trace are $(25I-PP^\dagger)/4$ and $(25I-P^\dagger P)/4$, with off-site blocks zero. This follows from $\mathrm{tr}(G_iG_j^\dagger)/2=(5\delta_{ij}-1)/4$ for the simplex tables. Each eigenvalue $K$ of $25I-PP^\dagger$ thus contributes $4h+h(4+K)/(u+K)$. Expand the resolvent in $\rho<1$.

There is a bounded-mean sampling test. Stop after a geometric number of trips with probability $(1-\rho)\rho^t$. The Bell success $p$ gives $`\mathrm{Tr}\,T/N=5h+h(4-u)p/u`$. The mean trip count is $25/u$. This prediction concerns the same fixed matrices on both sides. It tests the transfer implementation without inferring a physical clock from a Euclidean weight.

## 3. The gap and the measured distance

For commuting relative doors, take one ordered phase-pair sector. Use $K=25d^2$ and $H$ equal to half the sum of products of squared chords over disjoint edges as in [R565](../Draft-R565/Geometry.md). Thus $0\le H\le K^2/4$. The eight eigenvalues of $T$ in this block are $\exp(\pm E_1),\exp(\pm E_2)$, each sign twice, where $c_i=\cosh E_i$ are the ordered roots of

$$
F(c)=(1+b^2-2bc)(1+(10+b)^2-2(10+b)c)+A(c)K+\tfrac{25}4H,
\qquad A(c)=\tfrac52 h^2-39-5hc+4c^2 .
$$

For the algebra, replace 5.5 by $h$ and $31.25-11c$ by $h^2+1-2hc$ in the [two-site expansion](../Draft-R564/Sign.md). With $v=25-K$ and $|e|^2=100-6K+H$ its square root polynomial is
$A_0^2+(\tfrac32 A_0-4(h-c)^2)v+\tfrac{25}2 A_0+\tfrac{25}4|e|^2$, where $A_0=h^2+1-2hc$. This gives $F$. The determinant for a layer shift $z$ and its reciprocal is $F((z+z^{-1})/2)^2$, first on the unit circle, then as a Laurent identity. The one-layer identity of section 1 then gives the characteristic equation. Positivity of $T$ forces both roots real with $c_i\ge1$. In particular $S=\mathrm{Tr}(T_{\rm pair})/4=c_1+c_2=h+h(4+K)/(4(u+K))$ determines $K$ exactly since $u>4$. Equal $K$ can still give different gaps through $H$.

Set $m=-\log b$, $`c_*=\cosh m`$, $s=\sinh m$. On $`1\le c\le c_*\le5/4`$, $A(c)\ge17/2$ by monotonicity in $c,h$. The first product in $F$ is nonnegative there. Therefore $E_1\ge m$ with equality precisely at coincidence. There $E_2=\log(10+b)>m$, so $E_2-m$ is uniformly positive by compactness. The ring growth per layer is $\log\det B_{\rm pair}+2(E_1+E_2)$, the negative lowest energy of the Fock generator. At coincidence $C=0$ and $B$ has eigenvalues $b,10+b$ each twice. The open boundary vector occupies a different eigenstate. The open and ring rates are $4\log u$ and $4\log(10+b)$ respectively, differing by $4m$ even at infinite length.

The derivative of the first product at $`c_*`$ is $-D$, $D=20(u-1)$. Therefore

```math
E_1=m+rK+O(K^2),\qquad r=\frac{A(c_*)}{Ds},\qquad
\kappa=25r=\begin{cases}10/3 & b=1/2\\230/21 & b=3/4.\end{cases}
```

In particular the bulk branch here has a positive gap and a quadratic edge in the four input angles. No massless real-time mode has been inferred.

## 4. A comparison at two ring lengths

Use the same doors at lengths $L$ and $2L$. Define

```math
J_L=\frac{2\log R_L-\log R_{2L}}{8 N b^L},\qquad
Q_L=\frac{\mathrm{Tr}\,\exp[-L(|\log T|-mI)]}{4N}.
```

**Uniform comparison.** For all commuting lists, allowing repetitions and with no maximizing assumption,

$$
J_L=Q_L[1+O(b^L)]
=B_{\lfloor\kappa L\rfloor}[1+O(1/L)] .
$$

The constants are independent of $q$ and the list. First write $\log R_L$ as a linear term in $L$ plus $\sum_i\log(1+\exp(-L|\log\lambda_i(T)|))$. The linear term cancels exactly. For $0\le x\le b^L$, $2x-2x^2\le 2\log(1+x)-\log(1+x^2)\le2x$. This proves the first estimate. Numerically the subtraction of extensive terms is ill-conditioned. Use the spectral residual in calculations. Testing the determinant ratio directly requires precision on the scale of the residual.

For the second estimate $Q_L$ averages $e^{-L(E_1-m)}+e^{-L(E_2-m)}$ over ordered pairs. Compare with $(1-d^2)^{\lfloor\kappa L\rfloor}$. Near coincidence, the two leading exponents differ by $O(d^2+Ld^4)$ and both decay at least as $e^{-cLd^2}$ for a positive $c$ and large $L$. Away from coincidence the strict gap gives exponential decay, also for the upper branch everywhere. Thus the absolute discrepancy per pair is at most $C L^{-1}e^{-c'Ld^2}$, reducing $c'$ as needed.

For clarity, average this estimate on arbitrary lists. Partition each of the four reduced angles into $\lceil\sqrt L\rceil$ equal periodic intervals, and let $p_j$ be the fraction of points in each four-dimensional box. The metric $d$ is comparable to the wrapped coordinate norm, by the four fifth-door chords and the triangle inequality for the others. Within a box the Bell term is bounded below by a positive constant for large $L$, so its average is at least $c''\sum p_j^2\ge c'''L^{-2}$. For a fixed box offset $v$ using nearest periodic representatives, the Gaussian is at most $`C'e^{-c'''\|v\|^2}`$ after changing constants. The sum of pair weights at this offset is $\sum_j p_j p_{j+v}\le\sum_j p_j^2$. Summing the Gaussian bound proves the required relative estimate.

**Stability.** If the actual doors differ in operator norm from a commuting reference by at most $\xi$ in common frames, with $L\xi=o(1)$, the relative comparison survives with error $O(1/L+L\xi)$. Indeed $`\|\Delta W\|,\|\Delta T\|\le C\xi`$ by the fixed block formulas and $B\ge bI$. The inverse triangular factors bound $`\|T^{-1}\|`$ independently of $q$. Ordered eigenvalues therefore change by $O(\xi)$, and so do the absolute log energies. The first estimate then uses $x\le b^L e^{O(L\xi)}$. For the Bell moment, eigenvalues of $W$ at least $1/2$ in the reference change their powers by a relative $O(L\xi)$. All smaller reference values and their perturbed counterparts contribute at most $(3/4)^{\lfloor\kappa L\rfloor}$ to the average for sufficiently small $\xi$. The preceding $L^{-2}$ lower bound absorbs this error. This is a sufficient condition. The original fixed-size equilibrium limit gives no such uniform rate by itself.

On lists satisfying the [R565 return window](../Draft-R565/Geometry.md), for $L\to\infty$ and $L=o(\sqrt q)$ it follows that

$$
L^2J_L\longrightarrow C_b=\frac{5^{5/2}}{16\pi^2\kappa^2}.
$$

At and above order $\sqrt q$, $J_L$ is of order $1/q$ on those lists. This is a prediction conditional on the list property. Extending the transfer formulas to $b=3/4$ alone does not establish that its equilibrium selects these lists. At fixed $q$ both limits as $L\to\infty$ are the sum of the squared multiplicity fractions of the distinct phase records.

## 5. Why the leading limit can be slow

For continuous uniform phases the relative correction to $C_b/L^2$ for $Q_L$ and $J_L$ is $c_b/L+O(L^{-2})$ with

$$
c_{1/2}=\frac{8329}{680},\qquad
c_{3/4}=\frac{25703589}{2092195}.
$$

To obtain it put $a=rs$, $`v=(4ua^2+A'(c_*)a)/(Ds)-c_*a^2/(2s^3)`$ and $w=25/(4Ds)$. Expanding the simple lower root gives $E_1-m=rK+vK^2+wH+O(K^3)$. In the centered five-angle hyperplane write $K=K_2+K_4+O(|\theta|^6)$ where $K_2=5|\theta|^2$ and $`K_4=-\sum_{i<j}(\theta_i-\theta_j)^4/12`$. Write $H_4$ for the leading fourth-degree part. Under the normalized Gaussian proportional to $\exp(-r K_2)$ every pair difference has variance $1/(5r)$, and disjoint differences are independent. Hence the means of $K_4,K_2^2,H_4$ are $-1/(10r^2),6/r^2,3/(10r^2)$ respectively. Scaling by $L^{-1/2}$ gives

$$
c_b=\frac1{10r}-\frac{6v+3w/10}{r^2}.
$$

The Gaussian expansion is justified on scaled radius $L^{1/12}$ by the bounded Taylor remainder times an integrable Gaussian and polynomial. The exterior decays faster than any power by the quadratic lower bound and compactness. These coefficients concern Haar integration. An arbitrary finite list may have larger discretization error. The [checks](fock.txt) retain a finite $64^4$ grid and a separate local Gaussian quadrature. At $L=128$ the grid results are still about ten percent above the leading term.

## Scope

The checks use the archived functions for arbitrary matrices at $q=2,3,4,5$, the actual representation restricted to a single phase-pair sector for the eight modes, and explicit exterior minors on all 256 occupation states of that sector. The ring comparison changes the stack boundary in a specified way. Neither the geometric stopping diagnostic nor a ratio of two partition functions is automatically available as an internal local measurement. No equivalence between this fermionic construction and the separately postulated tensor of spin faces is assumed.
