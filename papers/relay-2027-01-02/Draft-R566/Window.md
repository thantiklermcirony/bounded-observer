# A growing room with a finite consistency penalty

**R566 · Written proof for review**  
[Original model](../Draft-R560/Microscopic.md) · [Sector estimates](../Draft-R563/Threshold.md) · [Earlier iterated limit](../Draft-R564/Places.md) · [Fourier theorem](../Draft-R565/paper/Uniformity.pdf) · [Readout](../Draft-R565/Geometry.md) · [Checks](window.py) · [Output](window.txt)

The order of limits can be relaxed. In a specified simultaneous limit the **original full determinant** forces the short-word test with high probability. The key is a cancellation. The greater volume available to nearly coincident labels is paid for by the small open determinant of those same pairs. This argument integrates over all collisions at once.

## 1. Claim

Use the five-door equilibrium law of R560 with $r=5$, one full open determinant, unmarked tables and independent normalized Haar measure. We treat $b=1/2$ and the modified choice $b=3/4$ separately. Only the former is the original parameter. Fix the fifth door to identity. Put

$$
B=\log_{1/b}\beta,\qquad L=\lfloor\alpha B\rfloor,\qquad
1/8\le\alpha<1/4,\qquad \ell=\lfloor q^{1/4}\rfloor .
$$

For the corresponding periodic $g$, assume that at all nonzero balanced frequencies the weights $w_n=-\widehat g(n)$ satisfy

```math
 w_n\ge 2000^{-J_n}/J_n,\qquad J_n=\max(7,\tfrac12\|n\|_1),\qquad
 \sum_{\|n\|_1/2\ge \ell}w_n\le T_\ell=A\rho^\ell/\ell
```

for sufficiently large $\ell$, where $n$ has five entries summing to zero. For $b=1/2$ the [R565 Fourier theorem](../Draft-R565/paper/Uniformity.pdf) supplies $A=80$, $\rho=19/20$. For $b=3/4$ the [interval certificate](Interval.md) supplies $A=400$, $\rho=99/100$. The argument never uses a sign claim for finite stack height.

Here $B$ denotes a scalar, unrelated to the block matrix in the original stack. Let $q$ grow and $B/\log q\to\infty$. Constants may depend on the fixed $\alpha$ and the specified model. Except with probability at most $\exp[-c q^2\log(qB)]$ for sufficiently large sizes, there is a common frame and a diagonal list of four-angle records within Frobenius error

$$
\epsilon=C q^3 B^{1/4}\beta^{-1/4}
$$

of the four relative doors, with the following property. For their empirical measure $\mu$, set $`E(\mu)=\iint g(x-y)\,d\mu(x)d\mu(y)`$, where $g$ is the periodic log symbol of R563. Write $D(\mu)=E(\mathrm{Haar})-E(\mu)$. Then

$$
0\le D(\mu)\leT_\ell+C\frac{\log(qB)}B .
$$

All unspecified logarithms are natural. The bound concerns an equilibrium draw, with no assertion about simulation mixing. The window is sufficient. The constants and growth requirements are conservative.

## 2. Uniform estimates from the fixed-size sectors

Write $N=\binom q2$, $f_0=4\log(b(b+10))$, $g(0)=f_0+4\log(1/b)$. On a diagonal tuple define $d_{ab}$ as Euclidean length of the wrapped four-angle difference in $[-\pi,\pi]^4$. This is a coordinate estimate on the parameter torus. Take any Hermitian logarithms whose eigenvalues stay within a fixed bounded interval and put $r_{ab}=|x_a-x_b|$ for the unwrapped difference, so $d_{ab}\le r_{ab}$. With $w_L(\theta)$ the modulus of a single ordered open determinant,

$$
 w_L(x_a-x_b)\le C L^4 e^{L g(x_a-x_b)}(r_{ab}+b^L)^4 .
$$

The [sector proof](../Draft-R560/Crossover.md) applies for both fixed $b$. For the periodic symbol, at zero the two diagonal energies $b,b+10$ stay off the unit circle. Away from zero the same inverse bound as for the open matrix applies by replacing the lower shift with a unit-modulus scalar. Compactness gives a uniformly bounded periodic inverse. For the open matrix the inverse is $O(1/d_{ab})$ off zero and at zero is bounded plus a rank-four part of norm $O(b^{-L})$. The latter and a Neumann series cover $d_{ab}\le c b^L$, proving the uniform $O(b^{-L})$ bound together with the former estimate. These claims concern the unmarked spin tables. Angular grid quadrature of the smooth periodic log symbol gives a bounded error in the full periodic log determinant, by bounded first derivative.

For $d_{ab}\ge c_0/L$, the periodic upper bound in [R563 §1](../Draft-R563/Threshold.md) suffices. Closer to zero, its rank-four estimate gives $w_L\le C e^{L f_0}(1+Cb^{-L} d_{ab})^4$ and $L|g(0)-g(\theta)|$ stays bounded by smoothness. For $d_{ab}\ge c/q$, comparison in the other direction gives $w_L\ge e^{Lg}(Cq)^{-C}$. Indeed the periodic matrix is the open matrix plus a perturbation of bounded rank and norm, and the open inverse is $O(1/d_{ab})$ by [R560 §3](../Draft-R560/Crossover.md). The diagonal sector has exactly $w_L(0)=e^{Lf_0}$.

Moving all four doors by at most $C\epsilon$ in operator norm changes the whole matrix by at most $C'\epsilon$ in operator norm. Tensoring a unitary with its conjugate is Lipschitz with constant 2, and the same blocks are repeated along the stack. The commuting inverse has norm at most $Cb^{-L}$ by direct sum, uniformly in $q$. The log determinant shift is therefore $O(q^2 Lb^{-L}\epsilon)=o(1)$ by the relative singular-value bound in dimension $8Lq^2$. Here $B/\log q\to\infty$ and $\alpha<1/4$ are essential to this estimate.

## 3. Low action provides a commuting approximation

Retain the cutoff $S\le Mq^2B/\beta$ with a large fixed $M$. The discarded unnormalized integral is at most $\exp[-Mq^2B+8Lq^2\log(17)]$ by the same norm bound as in [R560 §5](../Draft-R560/Microscopic.md), using $b+10+1+5<17$ here. We compare this with a lower bound below.

For each relative door choose a logarithm cut in a gap at distance at least $c/q$ from every eigenvalue. A fixed grid of $O(q)$ possible cuts suffices by removing arcs of radius $c/q$ around the spectrum or using a largest gap. All logarithms $H_i$ lie in branches of length $2\pi$ with bounded endpoints. Chord versus angle in each branch and the commutators controlled by the ring imply

```math
 \|[H_i,H_j]\|_F\le C q^2\|[V_i,V_j]\|_F
 \le C q^3 B^{1/2}\beta^{-1/2}=\delta .
```

For clarity the first inequality applies the spectral chord estimate to one entry of the commutator at a time, diagonalizing its corresponding normal matrix.

Diagonalize $H_1$. Group consecutive eigenvalues whenever their gap is at most $4\sqrt\delta$. Delete off-block entries of the other three matrices. If their current commutator bound with the selected matrix is $a\delta$, each discarded matrix has Frobenius norm at most $a\sqrt\delta/4$, since all deleted gaps exceed $4\sqrt\delta$. Within the surviving blocks each commutator norm is at most $(a+a^2/8)\delta$, by compressing the original commutator and bounding two products of deleted entries. Repeat on $H_2,H_3$ within each surviving block, then diagonalize $H_4$. Starting at $a=1$, the constants stay below 2 for these three splits. Each selected matrix on each of its subblocks has spectral diameter at most $4q\sqrt\delta$. Replacing those copies by scalars costs at most $4q^{3/2}\sqrt\delta$ in combined Frobenius norm per stage. At any stage the sum of squared norms of the deleted entries is at most $C q\delta$. In the resulting common basis each logarithm therefore lies within $Cq^{3/2}\sqrt\delta$ of its own diagonal part. Enlarge the constant in $\epsilon$ once to cover these errors. Exponentiation of Hermitian matrices times $i$ is Frobenius Lipschitz with constant one by the integral formula for the difference.

## 4. Volume without a choice of collision tree

Within each logarithm chart normalized Haar measure relative to Hermitian Lebesgue measure has density at most $\exp[Cq^2\log q]$. It is at least $\exp[-Cq^2\log q]$ when the spectral interval has width at most $2\pi-c/q$. To see both, in the eigenbasis the differential of exponentiation acts on each complex off-diagonal coordinate by a factor of modulus $2|\sin(u/2)|/|u|$ for eigenvalue gap $u$, with diagonal factors one. The Jacobian is at most one and in the latter case at least $(c'/q)^{q(q-1)}$. Before normalizing, the total volume is bounded above by a cube of side $C\sqrt q$ in $q^2$ real dimensions. The unit Frobenius ball contains a cube of side $c/q$ and has Jacobian bounded below there by $\exp[-Cq^2]$. These facts also apply to a new conjugating unitary near identity.

Let the list of diagonal entries in a chosen basis be $x_a\in\mathbb R^4$ and $r_{ab}=|x_a-x_b|$. A basis with all four off-diagonal norms at most $\epsilon$ persists under conjugations by $\exp(iK)$, $K$ Hermitian, with

$$
 |K_{aa}|\le c/q,\qquad |K_{ab}|\le c\epsilon/[q(r_{ab}+\epsilon)] .
$$

Indeed $`\|K\|_F\le Cc`$, and the Frobenius norm of each commutator of K with a diagonal part is at most $Cc\epsilon$. Integrating the unitary conjugation path gives the same bound on its change. The off-diagonal remainders have invariant Frobenius norms under conjugation. Thus in every such frame the off-diagonal norms are at most $C\epsilon$, diagonal coordinates change by at most $C\epsilon$, all $r_{ab}+\epsilon$ change by bounded factors and $D$ changes by $O(\epsilon)$. The Haar fraction of these frames is at least

```math
 e^{-Cq^2\log q}\prod_{a<b}\left(\frac{\epsilon}{r_{ab}+\epsilon}\right)^2 .
```

To upper-bound the probability of seeing a frame of error at most $\epsilon$ and deficit above $d$, integrate instead in a **fixed** basis over off-diagonal errors at most $C\epsilon$ and deficit at least $d-C\epsilon$, inserting the factor

```math
 e^{Cq^2\log q}\prod_{a<b}\left(\frac{r_{ab}+\epsilon}{\epsilon}\right)^2.
```

Indeed for every tuple with such a bad frame, the conjugation average of this weighted indicator is at least one by the preceding fraction. Invariance of the charts, ring and determinant under simultaneous conjugation lets us integrate that average in a fixed frame. This step counts even highly degenerate spectra. No claim of a unique diagonalizing basis is needed.

Now hold the diagonals fixed in that frame. For an unordered pair $`a<b`$, let $z\in\mathbb C^4$ collect the four off-diagonal entries. With $v=x_a-x_b$, the commutator estimate gives $|v_i z_j-v_j z_i|\le C\epsilon^2$ by subtracting the quadratic off-diagonal terms. Thus one complex coordinate of $z$ along $v$ has size at most $C\epsilon$ and the three transverse complex coordinates have size at most $C\epsilon^2/(r_{ab}+\epsilon)$. For small or zero $v$ use just the individual entry bounds. Dropping all remaining constraints increases the integral. The resulting volume per pair, including the orientation factor, is at most

```math
 C\,\epsilon^2
 \left(\frac{\epsilon^2}{r_{ab}+\epsilon}\right)^6
 \left(\frac{r_{ab}+\epsilon}{\epsilon}\right)^2
 =C\frac{\epsilon^{12}}{(r_{ab}+\epsilon)^4}.
```

The two ordered determinants for this pair contribute a factor $(r_{ab}+b^L)^8$ besides the periodic exponent and polynomial factors in $L$. Since $b^{8L}\le b^{-8}\beta^{-1}\le C\epsilon^4$ at and above $\alpha=1/8$, their product removes the full denominator uniformly in $r_{ab}$, which is bounded. Also $\epsilon^{12}=(C q^3 B^{1/4})^{12}\beta^{-3}$. This is the required cancellation.

## 5. Partition comparison

Introduce the common reference

```math
 Z_*=\beta^{-3N}
 \exp\{L[q f_0+q^2 E(\mathrm{Haar})-q g(0)]\}.
```

The remaining diagonal domain has volume at most $C^{4q}$ and there are at most $(Cq)^4$ charts. Sections 2–4 imply that the cutoff integral of the bad event is at most

```math
 Z_*\exp\{-Lq^2 d+Cq^2\log(qB)\}.
```

Here $L\epsilon=o(1)$ absorbs the shift of the deficit. No neighborhood of a fixed maximizing list was assumed.

For a lower bound take the comparison list $x_a=2\pi a(1,\ell,\ell^2,\ell^3)/q$, $`0\le a<q`$. By [R565](../Draft-R565/Geometry.md) its deficit is at most $T_\ell$ for sufficiently large $\ell$ using the indicated Fourier inputs. Its first coordinates are separated by at least $2\pi/q$ in the circular metric. Allow each of the four coordinates of each color to vary by $c/(qL)$. Smoothness of $g$ changes the per-pair energy by $O(1/(qL))$. The first separation stays at least $c'/q$.

Diagonalize the first door and condition on its eigenbasis. The Haar eigenangle density on labeled angles is proportional to $`\prod_{a<b}|e^{ix_{a1}}-e^{ix_{b1}}|^2`$, by the differential in the two real orbit directions per pair. Its normalizing integral is at most $(2\pi)^q 4^N$. Its mass on the specified boxes is therefore at least $\exp[-Cq^2\log(qB)]$. The remaining doors are still independent Haar in that frame. For each use a logarithm cut at $\pi/q$ modulo the $2\pi/q$ grid, away from every target coordinate. Constrain its diagonal to the boxes and both real components of each upper off-diagonal entry to $[-c/(q\sqrt\beta),c/(q\sqrt\beta)]$. The whole perturbation is $O(\beta^{-1/2})$ in Frobenius norm, so the spectra stay at least $c'/q$ from their cuts. The three volumes together are at least $\beta^{-3N}\exp[-Cq^2\log(qB)]$ by the lower Jacobian estimate. The tuples have $\beta S=O(1)$ since each relative commutator is Lipschitz in the Frobenius norm around commuting unitaries. The lower sector estimates and determinant stability of section 2 give

```math
 Z\ge Z_*\exp\{-Lq^2 T_\ell-Cq^2\log(qB)\}.
```

In particular $Z\ge e^{-C_0 q^2 B}$ with $C_0$ fixed independently of the original cutoff constant $M$ since this lower bound needs only the perturbation $O(\beta^{-1/2})$. Choose $M$ large enough that the discarded relative tail is bounded by $e^{-q^2 B}$. Taking $d=T_\ell+C'\log(qB)/B$ with sufficiently large fixed $C'$ proves section 1, including an exponential probability bound.

## 6. A simultaneous transport and measurement window

Set $h=2048$ for $b=1/2$, $h=8192$ for $b=3/4$ and

```math
 m=\left\lfloor\min\left\{\ell/h,\frac{\log(B/\log(qB))}{128}\right\}\right\rfloor,\qquad J=\max(7,8m).
```

Then $m\to\infty$. The box norm below uses only the first four entries, with the fifth equal to minus their sum. Thus $`\|n\|_1/2\le 8m`$ on the box and the assumed Fourier lower bound gives

```math
 \eta_m=\sum_{0<\|n\|_\infty\le 2m}|\widehat\mu(n)|^2
 \le J\,2000^J\left(T_\ell+C\frac{\log(qB)}{B}\right).
```

This is exponentially small in $m$ since $2000\rho^{h/8}<1$ and $8\log 2000<128$. The word Gram error $\delta_m\le(2m+1)^2\sqrt{\eta_m}$ also decays exponentially. Each actual word of length at most $4m$ in the four relative doors and their inverses differs from its commuting version in operator norm by at most $4m\epsilon$. The normalized vectorized word columns then differ in synthesis norm by at most $4m(2m+1)^2\epsilon$ by Frobenius summation. Their Gram matrices still approach identity. For the paired representation the operator error per occurrence is at most $2\epsilon$ by the tensor product inequality. Products with fixed norm-one scatterers have the same telescoping control uniformly over input states.

The [independent round-trip readout](../Draft-R565/Geometry.md) thus has $B_t\sim 5^{5/2}t^{-2}/(16\pi^2)$ whenever $t\to\infty$, $t=o(m^2)$, in equilibrium probability. Indeed the commuting estimate holds uniformly on the good event and the error in the square root of the probability is at most $2t\epsilon=o(1/t)$. The same relative prediction holds in equilibrium mean since the exceptional probability decays faster than $t^{-2}$.

For example $B=2^\ell$ suffices for the full $m=\lfloor\ell/h\rfloor$ at large sizes. Then the ideal list has covering radius of order $q^{-1/4}$. At times from $\sqrt q$ through $o(1/(\epsilon\sqrt q))$ the actual return is of order $1/q$ by the same telescoping bound and the commuting plateau. No claim extends that plateau to arbitrarily late times at nonzero error. Even $B=(\log q)^2$ supplies an unbounded, much shorter window. These growth choices are illustrative sufficient hypotheses. Neither the layer law nor the preparation protocol follows from boundedness alone.
