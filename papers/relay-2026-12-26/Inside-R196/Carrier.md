# A clock that delivers a message above cheaper states

**Daniel John Murray · The Bounded Observer · R196 · Counterexample**

[Guide](README.md) · [Formal identities](Carrier.lean) · [Calculation](carrier.py) · [Results](carrier.txt) · [Spectral test](Window.md)

A stable clock, motion and a successful exchange of an unknown bit can coexist with lower energies at the same momentum and declared charges. Even a tunable clock can do this if the adjustment also changes how it is coupled. This rules out one proposed shortcut from a working observer to the energy minimum in R195.

Bound states in a continuum and even dispersive bands of them are established phenomena. See Longhi on [a single level](https://arxiv.org/abs/quant-ph/0612152) and [dispersive bands](https://arxiv.org/abs/2107.01603). We put a clock, a mobile receiver and an explicit exchange of information on a protected band, then separate two different adjustments.

## 1 · Protection by exact cancellation

At fixed total momentum $P$ let one molecular state $a$ convert to a pair $B,C$ with the same total charges. The pair energy $K$ multiplies a function of relative momentum $k$. Choose a unit vector $u$ in its domain and $\lambda=1/2$. For a target dispersion $\Omega=\Omega_s(P)$ define

$$
 T(x,y)=y+\lambda xu,\qquad H=\Omega I+T^\dagger(K-\Omega)T.
$$

The matrix has complement $K$, bare energy $e=\Omega+\lambda^2\langle u,(K-\Omega)u\rangle$ and coupling $v=\lambda(K-\Omega)u$. The off-diagonal term can be large while

$$
 \psi=\frac{(1,-\lambda u)}{\sqrt{1+\lambda^2}},\qquad H\psi=\Omega\psi.
$$

The visible molecular weight is $4/5$. For unbounded $K$ the block formula is a bounded perturbation of $0\oplus K$ at each fixed $P$. Since $`\|T\|^2=1+\lambda^2`$,

```math
 H\ge \big[\Omega-(1+\lambda^2)(\Omega-\inf K)_+\big] I .
```

The protected subspace has a conserved projector. The lower energies are compared within the **declared** momentum and charge sector. Requiring conservation of the projector itself changes the comparison. A cheaper state need not be reachable by the protected input.

## 2 · A finite-range lattice clock

On the infinite integer line use $dk/(2\pi)$ on the momentum circle, $u=1$ and

```math
 K_P(k)=6-\cos(P-k)-\tfrac12\cos k,\qquad
 \Omega_s(P)=6-2\cos P+s h,\quad s=0,1,\quad 0<h\le1/4 .
```

All terms are trigonometric polynomials in the constituent momenta. A molecule couples to a co-located pair and finitely many neighboring configurations. The pair band is $[6-R,6+R]$ with $R=\sqrt{1.25+\cos P}$. Since $K\ge4.5$ and $4\le\Omega\le8.25$, the full operator is bounded below by $3.5625$.

At $P=\pi/2$ both clock levels lie inside the pair band. The dressed group velocity is 2 while the two free constituent group speeds are bounded by 1 and $1/2$. These are group velocities. No strict propagation front follows. The clock packets have identical spatial evolution up to the phase $e^{-iht}$. A separate degenerate message bit is carried by the molecule or by $B$ in the pair. Dispersion of the packet does not dephase this clock.

## 3 · An autonomous write

Add a free mobile target at $y$ with dispersion $1-0.3\cos p_y$ and another degenerate bit. Call the sum Hamiltonian $H_0$. Define an involution $G$ which interchanges the two message bits just when $x>y$, where $x$ denotes the molecular position or the position of $B$. Use the time-independent Hamiltonian

$$
 H_{\rm pass}=G H_0 G .
$$

On the infinite line the order condition is invariant under joint translation. In each matrix element the two swaps cancel unless the move changes the ordering. A hop crossing the target acts on nearby sites. Molecule conversion occurs over a bounded distance. A remote $C$ is a spectator in a free $B$ hop. Thus the *change to the Hamiltonian* is local despite the nonlocal definition of the change of basis. The gate transfers information without requiring a net momentum kick, an external timing pulse or a work source during passage.

For a dressed packet start with $G$ applied to the product of the incoming packet and target. Evolution is exactly free encoded evolution followed by $G$. The norm difference from simply preparing the product is at most twice the square root of the initial wrong-order probability. At late times the bits have been swapped up to the same bound with the opposite ordering. This transfers an unknown state, including entanglement with a reference. The sender acquires the old target bit.

Choose smooth momentum packets supported where the carrier velocity is uniformly positive and the target velocity uniformly negative. On the wrong half-line at large positive time the phase derivative in each Fourier integral is bounded below in magnitude by $|x|+c t$ for some $c>0$ in the appropriate coordinate. Repeated integration by parts gives an arbitrarily high inverse power bound. Summing squared amplitudes and reversing the argument at large negative time proves the two limits.

The [replay](carrier.txt) verifies the intertwining and Hermiticity on small rings. The ring's ordering cut is artificial. Its locality is excluded from the infinite-line argument. A separate 1,024-site calculation evolves encoded Gaussians of amplitude width 24 starting at $-120,+120$ with momenta $\pi/2,-\pi/2$. The probability of swapped order goes from below $10^{-16}$ to $0.999999999802$ by time 150. This is a calculated order probability. No experimental fidelity was measured.

## 4 · Two ways to adjust the clock

Changing $\Omega$ in the formula for $H$ changes both $e$ and $v$ and preserves the state. Changing only the bare energy by $\alpha$ gives the original eigenstate energy uncertainty $|\alpha|\lambda/(1+\lambda^2)$, equal to 0.04 for $\alpha=0.1$. More strongly, in the interior the coupling measure is

```math
 d\nu(x)=\frac{\lambda^2(x-\Omega)^2}{\pi\sqrt{R^2-(x-6)^2}}\,dx .
```

At every interior energy except $\Omega$ the inverse-square integral diverges. At $\Omega$ the eigenvalue equation requires $\alpha=0$. Thus nonzero bare detuning leaves no visible embedded line in the interior of this band. Other bound states outside can exist. [Range](Range.md) identifies how many relative lattice sites allow this cancellation.

For direct comparison, with upper-half-plane square roots taken on the principal branch,

$$
 m(z)=\frac1{\sqrt{z-6-R}\sqrt{z-6+R}},\qquad
 G_\alpha^{-1}=(1+\lambda^2)(z-\Omega)-\alpha-\lambda^2(z-\Omega)^2 m(z).
$$

This follows by integrating the free cosine resolvent and dividing the quadratic numerator. At $P=\pi/2$, $s=0$, the [maximum over bare adjustments](Window.md) behaves as follows.

| Width | At 6 | At 6.1 |
|---:|---:|---:|
| 0.01 | 0.801434 | 0.679248 |
| 0.0001 | 0.800014 | 0.042193 |
| 0.000001 | 0.800000 | 0.000445 |

Near the center the leading extra inverse score is proportional to $(E-6)^2/\eta$. The apparent region of protection shrinks on the scale $\sqrt\eta$.

## 5 · A separate unbounded-momentum example

A lattice alone cannot test the large momentum limit of R195. In one continuous dimension choose a normalized Gaussian $u(k)$,

$$
 K_P(k)=\sqrt{1+(P-k)^2}+\sqrt{1+k^2},\qquad
 \Omega_s(P)=\sqrt{4+4P^2}+sh .
$$

The square roots give a spatially nonlocal model. The same cancellation gives an exact protected clock. Convexity gives $\inf K=\sqrt{4+P^2}$ and the lower bound in section 1 yields $H\ge(3/4)\inf K-h/4>0$. Trial states $(0,y)$ concentrating near $k=P/2$ give $F(P)=\inf H\le\inf K$ in this block. Thus

$$
 \liminf_{|P|\to\infty}\frac{\Omega_s(P)-F(P)}{|P|}\ge1 .
$$

The excess stays extensive. The replay uses the analytic pair floor for this bound, since a finite grid centered on the Gaussian can miss the minimizing momentum. This argument supplies neither locality at unbounded momentum nor generic stability to perturbations. [Protection](Protection.md) gives a different local classical example.

[Carrier.lean](Carrier.lean) checks the invariant graph identity, its iterates under an involution, rigidity against an added bare term on that graph, and a scalar threshold bound. Self-adjointness, Fourier propagation and the physical interpretation are analytical arguments here.
