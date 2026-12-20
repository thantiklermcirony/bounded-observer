# How far must an exact collision reach on a ring?

[Transfer access](TransferAccess.md) · [Energy transport](EnergyTransport.md) · [Finite tests](FiniteShift.py) · [Output](FiniteShift.txt)

A particle that goes round a ring returns to the same place. Its phase can return after any whole number of turns. Can a local detector take that phase, assign it a single real momentum and balance the resulting numbers exactly in every collision?

**[P]** For two distinguishable particles on an $N$-site ring, a nonzero interaction preserving an additive real lift of the translation phases must have position diameter at least $\lceil(N-1)/3\rceil$ sites under the assumptions of section 3. For a consecutive lift this is the exact minimum for $N\ge3$. The interaction can therefore have no fixed finite range as the ring grows. This holds even if the momentum operator itself has unlimited range.

A separate estimate concerns the range and strength of the momentum operator. A third result describes what a local observer can read from a phase collision after many ticks. No continuum geometry, Lorentz symmetry or energy shell is assumed. The cyclic ordering, uniform translation, finite complex Hilbert spaces and available preparation are inputs.

## 1. The quantity that is to be conserved

Write $\omega=\exp(2\pi i/N)$, $S|x\rangle=|x+1\rangle$ on the ring and

$$
 |j\rangle=N^{-1/2}\sum_x\omega^{jx}|x\rangle,\qquad
 S|j\rangle=e^{-ik_j}|j\rangle,\qquad k_j=2\pi j/N .
$$

We measure momentum in units of $\hbar/a$ for a chosen site spacing $a$. With no spacing assigned, the labels are dimensionless. A scalar Hermitian generator $B$ with $e^{-iB}=S$ has eigenvalues $p_j=k_j+2\pi m_j$ with integer $m_j$. This follows from commutation with $S$ and its simple spectrum. We call such a choice a *lift*. The sum $p_j+p_l$ determines the phase of a joint translation. The phase leaves its whole turns undetermined.

Suppose a material momentum density obeys an exact local continuity equation on the ring, with stress the momentum flux across each cut. Summing the divergence gives zero. In discrete time this requires $U^\dagger P U=P$ for the total $P$. In continuous time it requires $[H,P]=0$. We test the particular proposal that $P$ in the two-particle sector is exactly the sum of two one-particle lifts, with no other carrier or interaction contribution. Failure of this necessary condition excludes such a stress. Its success would still require a construction of the density and flux.

## 2. The cost of a rigid shift

Allow $d$ internal states per site on an invariant one-excitation sector. Write a translation-invariant dimensionless Hermitian operator $B$ there as

```math
 B(k_j)=\sum_r B_r e^{-irk_j},\qquad M=\sum_r |r|\,\|B_r\|.
```

Use one shortest signed representative of each displacement and the operator norm. Suppose $\exp(-iB)$ differs from the rigid shift of **all** $d$ states up to an overall phase by at most $\Delta\le2$ in operator norm. For an exact shift, translation invariance of $B$ is automatic. For an approximation we assume it.

**[P]** With $\alpha=2\arcsin(\Delta/2)$,

$$
 M\ge N-1-\frac{N\alpha}{\pi}.
$$

At each sample take the least eigenvalue $f_j$ of $B(k_j)$. There are integers $m_j$, errors $|e_j|\le\alpha$ and a common $c$ such that $f_j=k_j+c+2\pi m_j+e_j$. Close the list by $k_N=2\pi$, $m_N=m_0-1$, $e_N=e_0$. Some successive integer difference is at most $-1$. The corresponding $|f_{j+1}-f_j|$ is at least $2\pi(1-1/N)-2\alpha$. Minimizing the quadratic form on unit vectors bounds this same difference above by the norm of the matrix difference. Each Fourier factor changes by at most $2\pi |r|/N$. This gives the estimate. In particular, if $M+1\le N$, the miss is at least $2\cos(\pi(M+1)/(2N))$.

**[P] Exact range even with unbounded strength.** If $N$ is prime and does not divide $d$, every nonzero displacement has nonzero hopping trace for an exact rigid shift. Indeed $`A_j=\mathrm{tr}\,B(k_j)=d(k_j+c)+2\pi n_j`$ for integers $n_j$. The cyclic differences

$$
 b_j=(A_{j+1}-A_j)/(2\pi)-d/N
$$

are integers with sum $-d$. For $r\ne0$ and $z=\omega^r$,

```math
 \sum_j b_j z^j=\frac{N(z^{-1}-1)}{2\pi}\mathrm{tr}\, B_r .
```

If this vanished for prime $N$, the polynomial would be a multiple of $1+z+\cdots+z^{N-1}$, irreducible by the Eisenstein criterion after shifting the variable by one. Its integer coefficients would all be equal, contrary to the sum. For even $N$ and odd $d$, evaluating at $-1$ instead gives an odd integer and $`|\mathrm{tr}\,B_{N/2}|\ge\pi/N`$.

For comparison, the consecutive scalar lift $p_j=2\pi j/N$ has $|B_r|=\pi/(N|\sin(\pi r/N)|)$ at every nonzero separation by a differentiated geometric sum. It reaches the antipodal bound, with $M\le\pi(N-1)/2$. The local choice $B(k)=\sin k$ costs $M=1$ and the phase error on $|k|\le\kappa$ is at most $\kappa^3/6$ by integration of $1-\cos k$. Restricting the measurement band changes the question.

The shift obstruction is related to [Gross and colleagues on the index of walks and automata](https://arxiv.org/abs/0910.3675) and [Ranard and colleagues on approximately local dynamics](https://arxiv.org/abs/2012.00741). There is also a full many-body result without the one-excitation premise. For a ring of $4L$ qubits with nearest-neighbour generators of norm at most one per bond, [Yin, Lucas and Stephen, theorem 2.2](https://arxiv.org/pdf/2402.07990#page=4) give operator-norm distance at least $1/8$ from the full shift for $vT\le L-C$ with their locality constants. A rigid shift is a spatial symmetry here. A physical tick can move different parts in opposite directions.

## 3. A bound on the interaction alone

Take two distinguishable particles A and B. Their labels $p_j$ and $`p'_l`$ may use different lifts. We need only that the labels for each species are real and distinct and that the interaction $V$ commutes with joint translation. For lifts the latter follows from conservation of their sum. Impose

$$
 \langle x',y'|V|x,y\rangle=0
 \quad\text{if any pair among }x,y,x',y'\text{ has cyclic distance greater than }R .
$$

This is a restriction on the connected interaction. A free term commuting separately with the momentum can be removed first. For a unitary collision gate take its difference from the identity. The condition does not hold automatically for evolution over many ticks.

**[P]** If $V\ne0$ conserves $`p_j+p'_l`$, then $3R\ge N-1$.

It suffices to take $V$ Hermitian, since at least one of its two Hermitian parts is nonzero and both retain the support and conservation conditions. Suppose $`3R<N-1`$. All nonzero transitions have the form

$$
 F(j,l,q)=\langle j+q,l-q|V|j,l\rangle
$$

with indices reduced modulo $N$. Choose the least **active** A momentum $`p_{j_*}`$, meaning the least among those with some nonzero transition out. By Hermiticity all outputs are active too. With $`j=j_*`$ the A momentum can only increase or stay fixed. The B momentum can only decrease or stay fixed.

Put $z=\omega^l$, $w=\omega^q$. At fixed $`j_*`$ the matrix element is a Laurent polynomial $F(z,w)$. Each contributing position quadruple gives, up to a constant, the monomial

$$
 z^{y-y'}w^{y'-x'} .
$$

Use the shortest signed exponents $u=y-y'$ and $v=y'-x'$. Each of $u,v,u+v$ has magnitude at most $R$. For the last claim, $u+v$ is congruent to a displacement of size at most $R$, and any wrap would require $3R\ge N$. Thus the degree width in $w$ is at most $2R$ at fixed $z$ and also on every line $z=w z'$ for fixed outgoing phase $z'$. The width in $z$ at fixed $w$ is at most $2R$ too.

At any fixed incoming B label, a nonzero row must allow at least $N-2R$ transfers, by the polynomial root bound. But if that label has rank $h$ in increasing B order starting at 1, at most $h$ outgoing labels are possible. Thus the lowest $c=N-2R-1$ incoming labels have zero rows. Their rows vanish as polynomials in $w$, since $N>2R$. The highest $c$ outgoing labels likewise have zero rows by counting possible incoming labels. The same polynomial argument applies with $z=w z'$.

Now regard $z^R F(z,w)$ as a polynomial in $z$ over the field of rational functions in $w$. It has $c$ distinct constant roots from the low incoming labels and $c$ distinct roots $w z'$ from the high outgoing labels. These are distinct as functions even when some coincide at individual samples. The degree is at most $2R$. Since $c>R$, this contradicts activity of $`j_*`$. This proof does not assume a smooth lift or put a bound on interaction strength.

## 4. Attaining the minimum

**[P]** For $N\ge3$ and consecutive lifts $`p_j=p'_j=2\pi j/N`$ with $`0\le j<N`$, the minimum for nonzero Hermitian $V$ is exactly $R=\lceil(N-1)/3\rceil$.

Put $D=N-1-2R$, $g=(N-1)/2$. Then $0\le3D\le N-1$. Define half powers by $\omega^a=\exp(2\pi i a/N)$ for real $a$. Form

$$
 W(z)=\prod_{b=R+1}^{N-R-1}(z-\omega^b),\qquad
 f(r)=\omega^{-Dr/2}W(\omega^r).
$$

An empty product is one. The polynomial $W$ has degree $D$ and positive symmetric real coefficients. Indeed each conjugate pair gives $1-2\cos(2\pi b/N)z+z^2$ with positive middle coefficient, and any unpaired root gives $1+z$. Thus $f$ is real and even. It vanishes precisely on displacements of cyclic distance greater than $R$.

Use positions $X=(x,y,x',y')$ and signs $\epsilon=(1,1,-1,-1)$. Set

```math
 \langle x',y'|V|x,y\rangle =
 \omega^{-g\sum_i\epsilon_i X_i}
 \prod_{i<h}f(X_i-X_h).
```

Adding $N$ to any one position multiplies the phase by $(-1)^{N-1}$ and its three incident factors together by $(-1)^{3D}$. Their product is one. The kernel is periodic, Hermitian, translation invariant, supported at the required diameter and nonzero when all positions coincide.

Expand each factor on a pair $`i<h`$ in frequencies $t_{ih}=-D/2,-D/2+1,\ldots,D/2$. Let $a_i$ be the sum of frequencies entering the coefficient of $X_i$ with positive sign at the first endpoint and negative sign at the other. Thus $\sum_i a_i=0$ and $|a_i|\le3D/2\le g$. In the Fourier matrix element the sum over $X_i$ selects

$$
 j_i\equiv g-\epsilon_i a_i\pmod N .
$$

The right side is an integer between $0$ and $N-1$. No wrap occurs. Thus $\sum_i\epsilon_i j_i=0$ as an ordinary integer. Positive expansion coefficients prevent cancellation. For $D>0$, choose $t_{12},t_{13},t_{14}=-D/2$ and the other three $+D/2$. The pair $g\pm3D/2$ goes to $g\pm D/2$, a genuine redistribution. When $D=0$ the construction only proves attainment by a nonzero interaction.

This is a Hamiltonian interaction term. Exponentiating it need not preserve its compact support. A related question for products and difference operators on an infinite lattice is treated by [Kato, Sakamoto and So](https://arxiv.org/abs/0810.2360). The present bound uses the finite ring, exact additive conservation and four-position support.

## 5. A contact collision and the exact size of the failure

For the same lift on both particles let $C=\sum_x|x,x\rangle\langle x,x|$ and $P=B\otimes I+I\otimes B$. The contact projection has Fourier entry $1/N$ if the total index is conserved modulo $N$ and zero otherwise. It has rank one in each of $N$ blocks. A fully local phase collision $I-2C$ preserves the translation phase.

**[P]** For every common lift,

```math
 \mathrm{rank}[P,C]\ge2(N-1),\qquad
 \|[P,C]\|\ge\frac{2\pi}{N}\sqrt{\lfloor N^2/4\rfloor}.
```

Both are equalities for a consecutive lift. In block $s$ with $j+l=s\bmod N$, let $u$ be the uniform unit vector. Write $Pu=\mu u+v$ with $v$ orthogonal to $u$. The commutator in this block is $|v\rangle\langle u|-|u\rangle\langle v|$. Its norm is the standard deviation $`\|v\|`$ of the pair sums. Its rank is two whenever the variance is nonzero.

The block mean $\mu=2\sum_j p_j/N$ is independent of $s$. Pair sums in this block lie in $2\pi(s/N+\mathbb Z)$. Let $\beta_s$ be the fractional part of $\mu/(2\pi)-s/N$. The variance is at least $(2\pi)^2\beta_s(1-\beta_s)$. For an integer variable $Z$ of mean $\beta_s$ this follows from $Z(Z-1)\ge0$ after subtracting the integer part of the mean. Here $N\mu/(2\pi)$ is an integer. Thus the $\beta_s$ are exactly $0,1/N,\ldots,(N-1)/N$ in some order. This proves both bounds. Consecutive lifts take only two adjacent possible sums in each block, or one in a constant block.

There are at least $(N^3-N)/3$ ordered nonzero contact entries violating real momentum balance. To see this, sort the multiplicities of the distinct positive differences of the $N$ labels in decreasing order. The first $m\le N-1$ multiplicities sum to at most $\sum_{j=1}^N\min(m,N-j)$ by fixing the lower endpoint in sorted order. Thus the multiplicities are majorized by $N-1,N-2,\ldots,1$ padded by zeroes. Their squared sum is at most $\sum_{j=1}^{N-1}j^2$ by convexity. Equal pair sums correspond to equal differences, including zero and both signs. At most $N^2+2\sum_{j=1}^{N-1}j^2=(2N^3+N)/3$ entries balance exactly, out of $N^3$. Consecutive lifts attain the count. At $N=8$ the commutator has rank 14, norm $\pi$ and 168 nonzero entries.

## 6. What a finite reader can see

Apply the phase collision and then fly the A channel one site right and the B channel one site left. The tick is $U=F(I-2C)$ with $F=S\otimes S^{-1}$. In a chain with two occupation bits per site, the sign is an onsite gate. An onsite swap of channels followed by swaps of B at $x$ with A at $x+1$ implements the two flights in parallel. This gives a reversible finite rule with propagation of one edge per flight tick. The particles are distinguishable. Their directions are part of the rule.

Start with both momenta zero, so every position pair has the same amplitude $1/N$. After one tick the state differs from free flight by norm $2/\sqrt N$. In a frame moving with the free flights, the successive tests for coincidence are the disjoint sets

$$
 y-x=2h \pmod N,\qquad h=0,\ldots,t-1
$$

up to $t=N/\gcd(2,N)$. The squared norm difference from free flight is exactly $4t/N$ up to that time. For fixed $t$ it vanishes as $N$ grows.

**[P]** For even $N$ and $t=N/2$, precisely the even separations have acquired one minus sign. Thus

$$
 U^{N/2}=-F^{N/2}D_0,\qquad
 D_0|x,y\rangle=(-1)^{x-y}|x,y\rangle .
$$

The original state has gone from $(0,0)$ to $(\pi,\pi)$ in phase coordinates. The real sum changes by an odd multiple of $2\pi$ for any common lift. For odd $N$ all pairs have acquired a sign by $N$ ticks and $U^N=-I$. The even-ring result is a finite-size effect that survives along a sequence of growing observation times. A fixed-time low-frequency check misses it.

**The reader.** At the chosen tick mix A with an empty right lane by a Hadamard gate. Shift the right lane one step, balancing it with a spare empty lane moving left. Mix A and the right lane by the same gate again. At input phase $k$ the output amplitudes are $(1+e^{-ik})/2$ and $(1-e^{-ik})/2$. Thus the zero mode exits in A and the alternating mode in the right lane with certainty. The lane is a record carried by the particle. This readout on the one-excitation sector preserves the phase and any lift common to its lanes. A translated copy of the reader gives the same answer.

The schedule can be stored inside the device. Give each site a synchronized finite counter, use local gates for the flight phases and the read phase, and advance the counters together modulo a period longer than the run. Two-site swaps may require matching phases at both ends. Each controlled layer remains reversible even on unsynchronized inputs. This assumes synchronized initial counters and an extended plane-wave preparation. It gives neither a localized observer instant access to the entire ring nor a derivation of the preparation cost.

## 7. Can a local current replace real momentum?

In the [free example](EnergyTransport.md) the integrated energy current is a scalar times the identity across the two components, with label $\sin k/a$. Its real values need no choice of a logarithm. Can this label be conserved additively by a nonzero local interaction?

**[P]** On the full site space, for a connected, translation-invariant vertex with at least three legs in total and position diameter at most $R$, exact additive conservation requires $2R+2\ge N$. All legs use the same sine current, all independent phase indices are available, and no momentum can be held by a hidden system or the interaction. There is no assumption of distinct current values.

To see this, use signs $\epsilon_i$ for legs entering and leaving. Eliminate the last phase using conservation of the translation phase. Each exponent of an independent phase in a vertex component is, up to sign, a displacement from the last site. Thus it admits a Laurent representative in $[-R,R]$ on every axis. The sine mismatch $\sum_i\epsilon_i\sin k_i$ has exponents in $[-1,1]$ and is a nonzero polynomial since the last sine contains mixed monomials. Conservation makes their product zero on the complete grid. If $N>2R+2$, each exponent width is smaller than the number of samples. Repeated univariate interpolation makes the product identically zero. A Laurent polynomial ring has no zero divisors, so the vertex vanishes.

For even $N\ge8$ a two-particle Hamiltonian example reaches the bound. With positions ordered as in section 4 use the determinant with entries $\omega^{s_i X_j}$, for $s=(1,-1,3,-3)$. The distinct frequencies give a nonzero determinant for some positions by independence of the four Fourier rows. It is real by two conjugate row exchanges, Hermitian by exchanging the two pairs of columns, and translation invariant since the frequencies sum to zero. Antipodal columns are opposite. Hence its diameter is at most $N/2-1$. The signed incoming and outgoing phase indices in each Fourier term reproduce the four opposite frequencies up to a common sign and permutation. Their signed sine sum vanishes. For odd $N$ the bound requires the full cyclic diameter. The projector onto the normalized sum of all coincident position pairs attains it, since every pair in its Fourier support has opposite momenta.

This does not prove the same estimate if only a projection of the interaction has to conserve the current, or if an interaction term enters the integrated current. The additive candidate fails at fixed range even though the free current itself is local.

## 8. Checks and scope

[The calculation](FiniteShift.py) enumerates 3,279 scalar lifts on rings of sizes 2 through 8, tests the integer jump and its stability for a chosen alternating error, and counts the contact failures. It propagates the signed state in the position basis on rings of size 3 through 32 across 390 time slices and tests both output lanes.

For the support result it pins the first incoming position to zero by translation. Each admissible triple of remaining positions is an unknown coefficient. Rows are the forbidden Fourier transitions. An exact reduction modulo a prime with an element of order $N$ gives full column rank at $R=\lfloor(N-2)/3\rfloor$ for both a centred lift and the lift $p_j=2\pi(j/N+(j\bmod 2))$ on the following rings.

| Sites | Diameter tested | Independent columns |
| --- | --- | --- |
| 4 | 0 | 1 |
| 5, 6, 7 | 1 | 15 |
| 8, 9, 10 | 2 | 65 |
| 11, 13 | 3 | 175 |

A nonzero minor after reduction witnesses a nonzero minor over the complex numbers. The substitution sends the cyclotomic root to a primitive root of the same order in the finite field. The script also checks the attaining kernel at sizes 3 through 13 after reduction. Zeroes after a single reduction alone would be inconclusive. The general proof is in section 4.

These results separate three questions about a ring. Does it have a discrete translation? Can its exact real generator be uniformly local? Can a local contact conserve a sum of such generators? The first is compatible with failure of both later tests. A conserved current built from a different label, an interaction contribution to the charge, an explicit recoil carrier, a restriction to low energies or a different spatial structure requires its own argument. The theorem places no direct bound on an asymptotic scattering matrix generated over long times. No gravity equation or empirical claim follows from this example.
