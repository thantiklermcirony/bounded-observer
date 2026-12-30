# A weak first link reads an uncertain signal

**Daniel John Murray · Bounded Observer R423 · 30 December 2026 · Written result for review**

[Guide](README.md) · [Matching lower bound](Budget.md) · [Calculation](port.py) · [Output](port.txt)

The signal changes the energy of the launch site alone. A visitor asks whether that site is empty. If the signal lies below the energies of the rest of the chain, the excitation stays near its starting point. If the signal lies well inside that band, the excitation spreads down the chain. A sufficiently long **finite** chain postpones its return beyond the deadline.

For $0<\epsilon\le1/4$ one fixed machine answers zero for $|d|\le\delta$ and one for $|d-1|\le\delta$, with error at most $\epsilon$ at **every** inspection time in $[3T/4,T]$. The construction works simultaneously for $0<\delta\le1/8$. It uses

$$
 T=O\big(\epsilon^{-1}\log(1/\epsilon)\big)
$$

in units where the signal separation is one and $\hbar=1$. The [lower bound](Budget.md) concerns the same launch and vacancy readout at fixed positive $\delta$. This construction does not optimize arbitrary preparations or other readouts.

## 1. Finite design

Take sites $0,\ldots,N$ with a single excitation launched at $|0\rangle$. Put $P=|0\rangle\langle0|$ and use the effect $I-P$ for answer one. On the remaining sites let $A$ have diagonal 1 and nearest-neighbour hopping $h=1/4$. With $v=|1\rangle$ take

```math
 H_d=\begin{pmatrix}d&g\langle v|\\g|v\rangle&A\end{pmatrix},
 \qquad
 a=\epsilon/16,\quad \beta=\frac{a}{1+a}=8g^2,\quad g>0.
```

Set

$$
 T=\frac{10}{3a}\log\frac4{\sqrt\epsilon},\qquad
 N=\lceil eT/2\rceil .
$$

The bath has $`\|A\|\le3/2`$. The full matrix satisfies $`\|H_d\|\le3/2`$ and $`\|H_d-3I/4\|\le1`$ by absolute row sums, since $g<1/20$. The signal coefficient $P$ has rank and norm one. The only adjustable link in the design is fixed before launch.

The centered matrix can also be implemented with excitation exchanges on two-state sites, on-site energies $d-3/4$ and $1/4$ elsewhere, and a local check of the first site's occupation. The sum of incident term strengths per site is at most one on the promised bands when the first on-site energy is counted as a single term. Rank one refers to the one-excitation space. The first site's number operator has higher rank on the full spin tensor product.

## 2. The low signal, for all times

Write $\psi(t)=e^{-itH_d}|0\rangle$. Conservation of $`\|(H_d-dI)\psi(t)\|`$ fixes it at $g$. Projecting onto the rest of the chain then gives

```math
 \|(A-dI)(I-P)\psi(t)\|\le g+g|\langle0|\psi(t)\rangle|\le2g .
```

The spectrum of $A$ lies in $[1/2,3/2]$. Its distance from a low signal is at least $3/8$. Hence the probability of a false one is at most

$$
 (16g/3)^2=32\beta/9<\epsilon .
$$

## 3. The high signal, before truncation

For analysis only, extend the chain past $N$ indefinitely. Subtract $I$ from the Hamiltonian and write $s=d-1$, so $|s|\le1/8$. The bath now has zero diagonal. The surface entry $m(z)$ of its resolvent $(zI-(A-I))^{-1}$ satisfies $m=1/(z-h^2m)$ by deleting its first site. Choose the branch approaching $1/z$ at infinity. Taking one more Schur complement gives the launch resolvent

$$
 G(z)=\frac1{z-s-g^2m(z)}
 =\frac1{(1-\beta)z-s+\beta\sqrt{z^2-1/4}} .
$$

The square root behaves as $z$ at infinity. On either real ray outside the band the two terms $(1-\beta)x-s$ and $\beta\sqrt{x^2-1/4}$ have the same sign. The denominator stays nonzero at the endpoints and has nonzero imaginary part on the open cut. Off the real axis the resolvent exists by self-adjointness. Thus the spectral measure has density

$$
 f(x)=\frac{1+a}{\pi}\frac{a b(x)}{(x-c)^2+a^2 b(x)^2},
 \qquad b(x)=\sqrt{1/4-x^2},\quad c=(1+a)s
$$

on $|x|<1/2$ and zero elsewhere. Indeed this is $-\Im G(x+i0)/\pi$. Integrating the jump of $G$ around the cut recovers $`G(z)=\int f(x)/(z-x)\,dx`$, since the bounded endpoint contributions vanish and $G$ decays at infinity. The return amplitude up to an overall phase is $`\int e^{-itx}f(x)\,dx`$.

### A uniform decay estimate

Replace $b(x)$ by $b(c)$ and extend the resulting function $f_0$ to the whole real line. Its Fourier integral is $(1+a)e^{-itc-a b(c)|t|}$ by the two simple poles. This comparison function has mass $1+a$. Keep that factor.

For $|x-c|\le1/6$ we have $|x|\le(1+1/64)/8+1/6<3/10$, hence $b(x)\ge2/5$ and $|b'(x)|\le1$. With $y=x-c$, the absolute derivative of $ab/(y^2+a^2b^2)$ in $b$ is at most $a/(y^2+a^2b^2)$. Integrating the resulting error bound $a|y|/(y^2+(2a/5)^2)$ on this interval, and bounding the sum of both tails outside by $a/y^2$ before the common prefactor, gives

```math
 \|f-f_0\|_1\le
 \frac{(1+a)a}{\pi}\left[12+\log\left(1+\left(\frac5{12a}\right)^2\right)\right]
 <\sqrt\epsilon/5 .
```

For the last inequality use $\log(1+(5/(12a))^2)\le 2\log(7/\epsilon)$ and note that $\sqrt\epsilon[12+2\log(7/\epsilon)]$ increases up to $\epsilon=1/4$ on the stated range. For $t\ge3T/4$, the infinite-chain amplitude is therefore bounded by

$$
 (1+a)e^{-2at/5}+\sqrt\epsilon/5
 \le(1+a)\sqrt\epsilon/4+\sqrt\epsilon/5<\sqrt\epsilon/2 .
$$

## 4. Return to the finite machine

Both shifted high-signal generators have norm at most $1/2$ by row sums. Their return moments agree through degree $2N-1$ because a walk leaving the finite chain and returning to zero requires at least $2(N+1)$ hops. Use the Taylor polynomial through degree $2N-1$ for each exponential. The integral remainder along real time uses unitary norm one, so through time $T$ the discrepancy in return amplitudes is at most

$$
 2\frac{(T/2)^{2N}}{(2N)!}
 \le 2\left(\frac{eT}{4N}\right)^{2N}
 \le 2^{1-2N}\le\sqrt\epsilon/2 .
$$

Here $2N\ge eT\ge\log_2(4/\sqrt\epsilon)$. Adding the two amplitude bounds and squaring gives the promised miss probability. No assumption of permanent decay in a finite machine is needed.

## 5. Numerical cross-check

[The script](port.py) computes the bounds and separately solves the finite high-signal matrix at nine settings and 17 times per illustrated small design. For the shifted matrix write its energy as $2h\cos\theta$. The bath eigenvector is proportional to $\sin((N+1-j)\theta)$ at site $j\ge1$. Matching at the first link gives

$$
 (2h\cos\theta-s)\sin((N+1)\theta)-(g^2/h)\sin(N\theta)=0 .
$$

There is one root in each open interval between consecutive multiples of $\pi/(N+1)$ from 0 to $\pi$. At interior boundaries the left side has alternating signs. At the outer boundaries its one-sided leading terms give the same alternation since $2h-|s|>g^2/h$. These $N+1$ distinct roots exhaust the dimension. Relative to unit launch amplitude the bath components are $(g/h)\sin((N+1-j)\theta)/\sin((N+1)\theta)$. Normalizing gives the launch weights. The replay checks moments zero through eight against direct matrix multiplication before summing the return amplitude.

For $\epsilon=1/16$ the chain uses 3,216 hops and the largest sampled miss is about 0.00123. [All results](port.txt) are synthetic floating-point checks. The uniform guarantee comes from the inequalities. The design assumes the specified static couplings and one inspection without earlier disturbances. It does not charge for constructing or calibrating the machine.
