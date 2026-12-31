# Why all ten phases can line up

**R477 · [Guide](README.md) · [Device](Main.md) · [Arithmetic](phases.py) · [Output](phases.txt)**

The [step spectrum](Main.md) contains ten distinct cosines of the form $(a\pm\sqrt b)/16$. Here the five pairs $(a,b)$ are $(8,6),(8,2/3),(8,58/3),(6,6),(10,6)$. We want the first three pairs of phases near $+1$ and the last two near $-1$ at the same integer tick. This is an inhomogeneous simultaneous approximation problem. Number-theoretic phase alignment also appears in [Godsil, Kirkland, Severini and Smith on spin systems](https://arxiv.org/abs/1201.4822).

## 1. Independent square roots

Write $K=\mathbb Q(\sqrt6,\sqrt{29})$ and $r=a\pm\sqrt b$. All ten $r$ lie in $K$ since $\sqrt{2/3}=\sqrt6/3$ and $\sqrt{58/3}=\sqrt6\sqrt{29}/3$. Put $d_r=r^2-256$. We show that their ten square classes in $K$ are independent.

First, a nonzero rational is a square in $K$ only if its rational square class belongs to the span of 6 and 29. Indeed each sign change sends its square root to that root or its negative. The four simultaneous eigenspaces are rational multiples of $1,\sqrt6,\sqrt{29},\sqrt{174}$. The converse is immediate.

The conjugation group of $K$ has order four and permutes the ten radicands in five two-element orbits. The kernel of the square-class map from binary selections of the ten entries is a vector subspace invariant under that group. If the kernel were nonzero, its nonzero elements would number $2^k-1$, an odd number. Every orbit has size one, two or four, so some nonzero selection would be fixed by the whole group. Such a selection must be a union of pairs.

The five products of paired radicands are
$$
 (a^2+b-256)^2-4a^2b
 \quad\longrightarrow\quad
 33060,\quad327940/9,\quad223780/9,\quad44932,\quad20100.
$$
The [exact calculation](phases.py) checks all 127 nonempty products of these five numbers and 6 and 29 for rational squareness. None is a square. Alternatively the prime factors 863, 167 and 239 eliminate the second, third and fourth pairs in turn. Then 19 and 67 eliminate the first and fifth. This contradicts any nonzero fixed selection and proves the claim.

Consequently adjoining the ten $\sqrt{d_r}$ allows each radical to change sign separately. For completeness, induct on the number adjoined. Products of previously adjoined roots form the simultaneous eigenbasis for their independent sign changes. If the next radicand already had a square root in that field, this root would occupy one such eigenspace. Its square class would depend on the preceding square classes, contrary to independence. Thus the extension doubles and the new sign can be changed independently.

## 2. No integral resonance

Choose the positive imaginary square root in $z_r=(r+\sqrt{d_r})/16$. Then $z_r=e^{i\theta_r}$ and changing just this radical sends $z_r$ to its inverse. A root of unity would make $z_r+z_r^{-1}=r/8$ an algebraic integer. Its norm in the corresponding quadratic field equals $(a^2-b)/64$, which is respectively
$$
 29/32,\qquad95/96,\qquad67/96,\qquad15/32,\qquad47/32 .
$$
None is an integer. Thus no $z_r$ is a root of unity. If $\prod_r z_r^{n_r}=1$ with integer exponents, flip just one radical and divide the two relations. This gives $z_r^{2n_r}=1$, forcing $n_r=0$ for every $r$.

## 3. Simultaneous waiting

Every nonconstant Fourier character along the integer orbit $`(z_r^t)_r`$ therefore averages to zero by the finite geometric sum. Approximation by trigonometric polynomials gives uniform distribution on the ten-dimensional torus. In particular, any open neighbourhood of the desired vector of six positive and four negative phases is visited infinitely often. For an angular tolerance $\delta$ with $0<\delta<\pi$ imposed separately on all ten coordinates, the limiting fraction of ticks in that box is $(\delta/\pi)^{10}$. This is one sufficient test. High display accuracy can also occur outside the box.

The exact phase target never occurs at a positive integer time, since even one exact requested phase would force a root of unity. This does not rule out every possible exact pointer read by another mechanism. Neither the density argument nor the existence of long recurrences supplies a practical clock. [Finite examples](Finite.md) are checked independently of this proof.
