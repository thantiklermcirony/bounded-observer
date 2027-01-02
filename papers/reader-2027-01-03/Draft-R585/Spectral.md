# What does it cost to see a correlation through one qubit?

**Bounded Observer R585 · Sharp growth exponent in a finite model**  
[Underlying record test](../Draft-R584/Waiting.md) · [Its exact error radius](../Draft-R584/Robust.md) · [A controller that performs the actual resets](Autonomy.md) · [Numerical checks](spectral.py) · [Results](spectral.txt)

A boxed instrument and its observer share a fixed Hamiltonian. The observer touches just one exposed qubit. Both can be finite. The instrument can run through exactly the same cycle at each scheduled reading even while its internal energies grow without bound. **How strong must the observer be to distinguish two preparations whose difference is hidden $k$ layers inside?**

For the family below the answer, up to constants at fixed $k\ge2$, is

```math
 \boxed{J\asymp g^{1-1/(2k)}\,t^{-1/(2k)}}.
```

Here $g$ is the device energy spacing, $\hbar=1$, $t$ the observation time and $J$ the norm of the **whole additional Hamiltonian**, after subtracting a constant. We take $gt\to\infty$. At smaller order even unbounded growth in observer dimension cannot sustain a fixed distinguishing probability gap. At this order a single internal pointer qubit can asymptotically attain the entire trace distance of the two input preparations. No sequence of control pulses is granted. This is a statement about distinguishing a known pair. Actually generating a prescribed record distribution is a different task.

For the five-level example in R584 the exponent is **three quarters**. The strong dependence comes from the distance a perturbation must travel to encounter a difference between two otherwise translated environments, then return to the starting energy.

## 1. A device that keeps its ideal records

Put $D=2k+1$. Hidden levels are $0,\ldots,D-1$. In units of $g$, use energies $0,2D-1$ for $|0,0\rangle,|1,D-1\rangle$ and the matrix

```math
 (2j-\tfrac12)I+\tfrac12 X,\qquad
 (|1,j-1\rangle,|0,j\rangle),\qquad 1\le j<D ,
```

where $X$ interchanges the two entries. Call this dimensionless matrix $H_0$. Every integer energy from 0 to $2D-1$ occurs once. Within sector $j$ the plus and minus states $\chi_{j,\pm}$ have energies $2j$ and $2j-1$. Their port marginals are both $I/2$.

At rest put probability $h_j=r^j/c$ on **each** basis state of count $j$, with $`0<r<1`$ and $c=1+2\sum_{j=1}^{D-1}r^j+r^D$. A second preparation reduces $h_k$ by $\delta\in(0,h_k)$ and increases $h_{k+1}$ by $\delta$. The change affects both vectors of each of the two sectors. Both preparations are stationary under the bare device and have the same port marginal. Their trace distance is $2\delta$. Only the first is independent across the port.

If $gT$ is an odd multiple of $\pi$, every ideal wait of duration $T$ swaps the states of each interior pair up to a phase. The waiting law is $f_i=h_{D-1-i}+h_{D-i}$ on $`0\le i<D`$. The change adds $\delta$ at $i=k-1$ and removes it at $i=k+1$. This record distance is $\delta$, unchanged with the odd multiple. For $k=2$, $r=1/2$ and $\delta=7/93$ these are exactly the two preparations of [R584](../Draft-R584/Waiting.md). The controlled-clock issue persists at fixed $T$. A measurement of the energy scale could of course distinguish different $g$. Our two preparations always have **the same** $g$.

## 2. Lower bound for every fixed autonomous controller

Let $H=gH_0+V$ with $V$ acting on the port and any finite ancillary system, including its own clocks and supplies. Assume $`\|V\|\le J`$, allowing scalar shifts. The observer starts independently in the same arbitrary state for both preparations. The final measurement can access port and ancillary system jointly. Any intermediate recording must itself be implemented by $H$. At any elapsed time $t$, the trace distance $d_{\rm out}$ available there obeys, for $\eta=J/g\le1/16$,

```math
 d_{\rm out}\le 2\delta\min\left\{1,\;24\eta+4gt(8\eta)^{2k}\right\}.
```

The constants are conservative. A free controller Hamiltonian of very large spectral range would lie outside this estimate even if only a weak coupling to the device were charged.

### Proof by small closed paths

For $J>0$ write $F=V/J$. Set $H(z)=H_0+zF$, appending identities as needed. For energy $e$ let $P$ be the unperturbed band including the ancillary space. Its perturbed projection $P(z)$ is the integral of $(w-H(z))^{-1}$ divided by $2\pi i$ around $|w-e|=1/2$ in the positive direction. The unperturbed resolvent norm is at most 2. A geometric series gives

```math
 \|P(z)-P\|\le u=\frac{2|z|}{1-2|z|}\le1/3\quad(|z|\le1/8).
```

On the original band let $B=(PP(z)P)^{-1/2}$ by its analytic series. Then $`\|B\|\le(1-u)^{-1/2}`$. The matrix on that band

```math
 K_e(z)=B\,P(H(z)-e)P(z)P\,B
```

is analytic with norm at most one there. Indeed in the contour integral for $(H(z)-e)P(z)$ the integrand acquires $w-e$, yielding a bound $1/[2(1-2|z|)]$ before multiplication by the two $B$ factors. At real $\eta$, $W=P(\eta)P B$ is an isometry onto the perturbed band, $W^\dagger H(\eta)W=e+K_e(\eta)$ and

```math
 \|W-P\|\le (1+u)/\sqrt{1-u}-1\le6\eta
```

where $P$ on the left is the original inclusion. Replacing it by $W$ at the beginning and end of evolution costs at most $12\eta$ in vector norm. Thus an input $\chi_{j,\pm}$ yields, to that accuracy, the unchanged device eigenstate times an ancilla evolving with generator $gK_e(\eta)$, up to a global phase. A mixed ancillary input is handled by purification.

Identify each unperturbed band with the same ancillary space. Every coefficient of order $a$ in each compressed contour integral is a sum over paths with $a$ insertions of $F$ that leave and return to $e$. A single insertion can change total device count by at most one. Its matrix elements in the interior are invariant under simultaneous translation of the count labels. All intermediate resolvent denominators depend only on differences of energies after changing variable to $w-e$. Starting at $k$ or $k+1$, reaching a singleton and returning requires at least $2k$ insertions. Therefore for the same sign the coefficients through degree $2k-1$ agree, including those of the analytic products and inverse square root.

The norm bound on $|z|=1/8$ gives a coefficient bound $8^a$ by the Cauchy integral. Hence the two $K_e$ differ by at most $4(8\eta)^{2k}$ for $\eta\le1/16$. Integrating the difference of their two unitary evolutions bounds its effect by $4gt(8\eta)^{2k}$. Both unperturbed port marginals are $I/2$. Adding the two isometry errors and weighting the two signs by the changed mass $\delta$ proves the claim. $J=0$ is immediate. This uses ordinary isolated-band perturbation theory, which also appears in [Bravyi, DiVincenzo and Loss](https://arxiv.org/abs/1105.0675).

**Implication for simulators of the ideal test.** If on both inputs an autonomous device claims to generate the ideal capped record with error at most $\epsilon$ in total variation, then $\delta-2\epsilon\le d_{\rm out}$. Below the strength exponent above, the limiting error on at least one input is at least $\delta/2$. In R584 this is precisely $7/186$, the radius at which the two record laws can coincide.

## 3. An interaction of the required size

Attach a pointer qubit prepared in $|+\rangle$. Leave the device untouched on pointer zero and add

```math
 V=g z (X_p+bZ_p)\otimes |1\rangle\langle1|_{\rm pointer}
```

on the exposed port and pointer, with $Z_p|0\rangle=|0\rangle$. We choose two static real numbers $z,b$. On pointer one the dimensionless perturbation is $z(X_p+bZ_p)$. Denote its eigenvalue shifts in the interior by $d_{j,s}(z,b)$, $s=\pm$. The analyticity above applies locally in both parameters with $|z|\sqrt{1+b^2}<1/8$ for real $b$.

Reversing the hidden levels and applying $iY_p$ maps $H_0$ to $(2D-1)I-H_0$ and reverses both fields. Thus $d_{k+1,s}=-d_{k,-s}$ exactly. Direct expansion of the simple eigenvalue gives

$$
 d_{k,+}=(b^2-1/6)z^2+O(z^3),\qquad
 d_{k,-}=-(b^2-1/6)z^2+O(z^3).
$$

The diagonal first-order terms vanish. For the plus state the $Z_p$ matrix element to the other state of the same pair has modulus one and denominator one. The four $X_p$ destinations in the neighboring pairs have squared amplitudes $1/4$ and denominators $2,3,-2,-1$. The minus signs reverse this sum. Dividing the difference by $z^2$ and using its nonzero derivative in $b$ at $b=1/\sqrt6$ gives a real analytic choice $b(z)=1/\sqrt6+O(z)$ making the two shifts at $k$ **equal** for all sufficiently small $z$. This is a calibration condition. The observer has to know the Hamiltonian family and spacing.

### The first term that survives

For either sign,

$$
 d_{k,s}-d_{k+1,s}
 = c_k z^{2k}+O(z^{2k+1}),\qquad
 c_k=\frac{2k}{2^{2k}(2k+1)[(2k-1)!]^2}>0 .
$$

To verify the coefficient, isolate the starting eigenstate by a rank-one projection $P$ and put $Q=I-P$. For $F=X_p+bZ_p$, the scalar shift solves

$$
 d=z F_{ee}+z^2\langle e|FQ(e+d-QH_0Q-zQFQ)^{-1}QF|e\rangle ,
$$

using the inverse on $Q$. Expand by a geometric series around $e-QH_0Q$. Shorter paths and lower-order insertions of $d$ agree by translation. At order $2k$ the only paths distinguishing the starts go straight to one end and back. Every insertion must change the count, so no $Z_p$ can appear. At the left the starting count $k$ reaches the actual singleton. For count $k+1$ its translated counterpart is still a pair. At the right the roles reverse.

For $a=0,1$ corresponding to plus and minus set $L_l(a)=1/[2(2l-a)(2l-a+1)]$. At intermediate distance $`l<k`$ on the left the off-diagonal entry of the pair resolvent between successive charge-lowering steps is $L_l(a)$, the half-difference of the two reciprocal denominators. The same factor occurs on the return. At the outermost point the actual diagonal resolvent minus that of the translated pair is $L_k(a)$, since the actual value is $1/(2k-a)$ and the pair entry is its average with $1/(2k-a+1)$. On the right the corresponding diagonal difference is $-L_k(1-a)$, with the same intermediate factors in magnitude using $1-a$. The initial and final port amplitudes multiply to $1/2$. Subtracting the two shifts therefore gives the coefficient

$$
 \tfrac12\sum_{a=0,1}L_k(a)\prod_{l=1}^{k-1} L_l(a)^2=c_k .
$$

The coefficient is independent of $b$, so it holds along the chosen analytic curve too.

### A readable interval

Write $\Delta=d_{k,+}-d_{k+1,+}$. The field design gives shifts $+\Delta/2$ on both eigenstates in sector $k$ and $-\Delta/2$ on both in sector $k+1$. Take

$$
 z=\left(\frac{\pi}{c_k gt}\right)^{1/(2k)},\qquad
 J=g z\sqrt{1+b(z)^2}.
$$

At inspection time $u$, the pointer states for the affected sectors differ in relative phase. Each is within $O(z)$ in trace distance of an equatorial qubit with phase $\mp gu\Delta/2$, uniformly in time by the same isometry estimate. Reading the pointer in the $Y$ basis therefore gives total variation, uniformly on $2t/3\le u\le4t/3$,

$$
 2\delta\left(\left|\sin\frac{\pi u}{2t}\right|+O(z)\right).
$$

Unaffected populations cancel. The limiting fraction is one at $t$ and at least $\sqrt3/2$ throughout this window. The coupling is a single two-qubit term. The comparison uses an ideal initialization and final inspection, with no postselection or precisely timed intervention between them. The norm cost is essential. A scalar shift makes the total Hamiltonian positive without changing the result.

A version with exact excitation conservation uses a finite register $B=0,\ldots,2D$, initially at $D$, and replaces $X_p$ by $\sigma_p^+\otimes S_B^-+\sigma_p^-\otimes S_B^+$ using truncated unit shifts. Now total device count plus $B$ is conserved. This is a conserved occupation label. A degenerate register does not supply a separate energy proportional to that label. At every original count $j$, the fixed total $D+j$ leaves room for every target count $j'$ with $B=D+j-j'$. This block is exactly the preceding model, including the pointer coherence. This register has degenerate bare energy in the construction. Assigning it a nonzero energy gradient would change the resonances. Its extra state preparation and the apparatus for choosing the static field remain physical inputs.

## 4. Cost, checks and limitations

The small coefficient is severe. For $k=2$ it is $1/720$, for $k=3$ it is $1/1{,}075{,}200$, and for $k=4$ it is $1/7{,}315{,}660{,}800$. The exponent describes the limit at each fixed depth. It gives no uniform scaling with depth. To preserve the phase setting at large $gt$, an error in $b$ should obey $gt z^2 |\Delta b|\ll1$ since the shift difference has a first derivative of order $z^2$ there. A bounded coupling budget and a bounded frequency-calibration budget are different assumptions.

The [script](spectral.py) uses a tridiagonal determinant and high-precision scalar roots to tune $b$, then independent dense diagonalization for the overlaps in the pointer readout. It sets $t=T=1$ and rounds $1/\Delta$ to a nearest odd integer $g/\pi$ to keep the ideal waits exactly fixed. For $k=2$ the observed fractions of the maximum input trace distance are

| $z$ | $b$ | $g/\pi$ | At time 1 | Least on 21 sampled times |
|---:|---:|---:|---:|---:|
| 1/10 | 0.478810 | 6,486,583 | 0.991856 | 0.860998 |
| 1/20 | 0.442489 | 109,520,011 | 0.998481 | 0.864826 |
| 1/40 | 0.425134 | 1,797,851,935 | 0.999646 | 0.865745 |
| 1/160 | 0.412428 | 468,960,894,581 | 0.999978 | 0.866003 |

There are also 54 finite comparisons with unrelated port and ancillary Hamiltonians. The [transcript](spectral.txt) checks coefficients, the equal shifts, dynamical contrast and sampled inequalities. The asymptotic result and uniform interval follow from the written proof. The examples use extremely large frequencies in dimensionless units. There is no hardware claim, inference of a physical upper frequency, or claim that nature optimizes such a measurement.
