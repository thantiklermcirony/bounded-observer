# How a source can miss an open channel

**Daniel John Murray · The Bounded Observer · R202 · 26 December 2026**

[Guide](README.md) · [Calculation](hidden.py) · [Recorded run](hidden.txt)

Consider driving one site and measuring both the energy escaping into a new channel and the total response at the source. A square-root rise in the former can disappear from the latter. The number of independent ways into the new channel makes a decisive difference.

* **One fixed coupling vector.** With a lower energy bound and an analytic background, a nonzero opening must appear somewhere in the local expansion of the source spectrum. It can appear at order $3/2$ even when the partial signal starts at order $1/2$. With reciprocity in the source and coupling basis the leading feature survives on at least one side.
* **Two independent coupling vectors with the same threshold.** The **entire** source Green function can equal that of a simpler system with the new channels absent. The example below is unitary, reciprocal, bounded below and uses only real nearest-neighbor hoppings on a graph. A second choice of source exposes the difference.

The results concern passive linear models. Existence of such a local probe in a relativistic field theory needs a separate argument.

## 1 · One coupling vector cannot hide every order

Write $R(z)=(z-H_0)^{-1}$ for the old system including any open channels. Let $H_0$ be self-adjoint and bounded below. Take a normalized source vector $f$ and a fixed coupling vector $u$. Set

$$
 F=f^\dagger R f,\quad A=f^\dagger R u,\quad B=u^\dagger R f,\quad D=u^\dagger R u .
$$

Assume these four matrix elements on the upper half-plane have analytic continuations from above through the threshold at zero. These continuations need not equal the physical resolvent on the lower half-plane. The old system can absorb energy at zero.

Attach a new self-adjoint system by the coupling $|u\rangle\langle v|$ and its adjoint. Its boundary response is $r(z)=v^\dagger(z-H_{\rm new})^{-1}v$. Assume locally

$$
 r(z)=a(z)+b(z)\sqrt{-z},\qquad b(0)\ne0,\qquad 1-a(0)D(0)\ne0,
$$

where $a,b$ are analytic, real below threshold, and the root is positive for negative real $z$. Above the cut its upper value is $-i\sqrt{E}$. Assume the new channel opens with $b(0)>0$. Block elimination gives the total source response and the new channel's contribution to the loss,

```math
 G=F+\frac{rAB}{1-rD},\qquad
 W_{\rm new}=(-\mathrm{Im}\,r)\frac{|B|^2}{|1-rD|^2}.
```

Here $`W=-\mathrm{Im}\,G`$ omits a common density factor $1/\pi$. To see the partial formula, the driven solution in the new system is $`(z-H_{\rm new})^{-1}v\,B/(1-rD)`$. Multiply its squared norm by $`\mathrm{Im}\,z`$ and approach the real axis from above. The resolvent identity gives precisely the displayed contribution. The total is the sum of this and the corresponding nonnegative old-system term. The old contribution can itself develop a cusp.

Change the sign of the root in $r$ to obtain $r'$. The odd part of $G$ on exchanging the two sheets is exactly

```math
 \frac{G(r)-G(r')}{2}=
 \sqrt{-z}\,\frac{b(z)A(z)B(z)}{(1-rD)(1-r'D)} .
```

The factor multiplying the square root is analytic. If $W_{\rm new}$ is nonzero arbitrarily close to the opening, $B$ is not identically zero. Neither can $A$ vanish identically. Indeed if $A$ vanishes as a germ it vanishes in the upper half-plane by the identity theorem. The physical resolvent continues around the bottom of the spectrum through a real interval below the lower bound, so $A$ vanishes throughout the lower half-plane as well. But $B(z)=\overline{A(\bar z)}$. This last step uses the lower bound and self-adjointness, without reciprocity.

Consequently the odd part has a first nonzero coefficient $C z^m\sqrt{-z}$ at some finite integer $m\ge0$. The coefficients of $|E|^{m+1/2}$ in the total loss below and above are $`-(-1)^m\mathrm{Im}\,C`$ and $`\mathrm{Re}\,C`$. Their squared sum is $|C|^2>0$. The even part is analytic in energy and cannot remove this feature. Its detection can demand more precision than the leading partial loss does.

If $B(0)\ne0$ and the chosen amplitudes obey $A(0)=B(0)$, as for real vectors and a real symmetric Hamiltonian, then $m=0$. Moreover the quadrature magnitude of the two total coefficients is

$$
 |C|=\frac{b(0)|B(0)|^2}{|1-a(0)D(0)|^2}
 =\lim_{E\downarrow0}\frac{W_{\rm new}(E)}{\sqrt E}.
$$

Equality of the magnitudes $|A(0)|=|B(0)|$ suffices here. A self-adjoint generator alone does not imply it for retarded matrix elements with already open channels.

## 2 · The leading cusp can disappear

Use a half-line of zero on-site energy and real hopping $h>0$. Its end-site Green function is $r_h/h^2$ with

$$
 r_h(z)=\frac{z-\sqrt{z-2h}\sqrt{z+2h}}2 .
$$

Use principal roots in the upper half-plane. Removing the first site leaves the same half-line, so the end value $g$ obeys $g=1/(z-h^2g)$ with $zg\to1$ at imaginary infinity. This proves the formula. See also [the semi-infinite chain Green function, equation 10](https://arxiv.org/pdf/1110.4533#page=4).

Take the old unit-hopping half-line with sites $1,2,\ldots$ and $u=|1\rangle$. Attach a second unit-hopping half-line with on-site energy 2 and unit coupling. Its onset is zero. Use the phase-sensitive source $f=(|1\rangle+i|2\rangle)/\sqrt2$. With $s=r_1(z)$, the first row of the old resolvent begins $(s,s^2)$, so

$$
 A=(s-is^2)/\sqrt2,\qquad B=(s+is^2)/\sqrt2,\qquad D=s,\qquad r=r_1(z-2).
$$

At zero $s=-i$, $A=0$ and $`B=-\sqrt2\,i`$. The new loss divided by $\sqrt E$ tends to one. Since $AB=s^2(1+s^2)/2=iz/2+O(z^2)$ and $r(0)=-1$, the odd part of the total response is $-z\sqrt{-z}/4+O(|z|^{5/2})$. The leading square-root term has vanished. The $3/2$ term still survives above threshold. The example is bounded below and breaks the source's reality condition while keeping a real Hamiltonian.

**There is no uniform bound on the delay.** For any positive integer $m$ use the finite source

$$
 f=\binom{2m}{m}^{-1/2}\sum_{j=0}^m\binom mj i^j|j+1\rangle .
$$

The norm is one by the binomial identity. The old first row has entries $s^{j+1}$, obtained from the chain recurrence with the solution decaying at infinity for $`\mathrm{Im}\, z>0`$. Thus $A$ and $B$ are proportional to $s(1-is)^m$ and $s(1+is)^m$, respectively. Since $s'(0)=1/2$, the first has an exact order-$`m`$ zero and the second remains nonzero. The total feature first appears at order $m+1/2$ even though the partial signal opens at order $1/2$.

## 3 · Two openings can be completely invisible

Choose $`0<d<1`$, let $\mu_1=1-d,\ \mu_2=1+d$, and set

$$
 h^2=\frac{1}{1+d^2},\qquad
 \eta=\frac{1-d^2}{1+d^2},\qquad
 w_1=\mu_2/2,\quad w_2=\mu_1/2 .
$$

Take two central sites, each with its own old unit-hopping half-line attached by a unit bond. Also attach to each site its own new half-line of hopping $h$ by a bond of strength $h\sqrt{\mu_j}$. Every on-site energy is zero. These disjoint sectors are driven by one normalized real source $f=\sqrt{w_1}|1\rangle+\sqrt{w_2}|2\rangle$ on the central sites. Equivalently a real orthogonal change of central coordinates makes $f$ the first site and connects it to all four leads. The two new continua open at the same energy $-2h$, strictly inside the old band $(-2,2)$.

The symmetric hopping operator is bounded by 3 in norm since its absolute row and column sums are less than 3. A common shift by 3 puts the spectrum above zero without changing any conclusion about the openings. Evolution preserves norm. The full Hamiltonian has no absorbing term.

Put $s=r_1(z)$, $t=z-s=1/s$, $r=r_h(z)$ and $r'=z-r$. Then $rr'=h^2$ and the central resolvent is diagonal in the original coordinates with entries $G_j=1/(t-\mu_j r)$. Their rationalized denominators satisfy

$$
 (t-\mu_j r)(t-\mu_j r')
 =(1-\mu_j)t^2-\mu_j+\mu_j^2 h^2
 =(1-\mu_j)(t^2-\eta).
$$

The two denominators are negatives of one another. Since $w_1\mu_1=w_2\mu_2$ and $w_1-w_2=d$, the source sees

$$
 G=w_1G_1+w_2G_2=\frac{t}{t^2-\eta}
 =\frac{1}{z-(1+\eta)s}.
$$

The last expression is exactly the response of a single central site attached only to an old unit-hopping half-line by a bond of strength $\sqrt{1+\eta}$. Equality holds in the whole upper half-plane, hence for the entire source spectral measure. Even perfect knowledge of this source's autocorrelation at every time cannot distinguish the two systems.

Yet the contribution of the new leads to the loss is

```math
 W_{\rm new}=(-\mathrm{Im}\,r)\sum_j w_j\mu_j |G_j|^2 .
```

Immediately above $-2h$ the first factor is $\sqrt{h(E+2h)}$ to leading order. The sum has a finite strictly positive limit because $`\mathrm{Im}\,t>0`$ there. Thus the new channel carries an actual square-root onset. Its entire signature in the total response cancels against the change in the old loss $`(-\mathrm{Im}\,s)\sum_j w_j |G_j|^2`$.

The two sectors share a threshold, but each is coupled through an independent direction. The rank-one theorem does not apply to their sum. Exchanging the weights by probing the orthogonal central vector leaves an uncancelled coefficient of $r'$ proportional to $w_1\mu_2-w_2\mu_1\ne0$. Either central site separately also reveals the onset.

**An extra sufficient test for several channels.** Suppose identical leads have scalar response $r$ as in §1, with couplings collected in columns of $U$. In a reciprocal real basis take $f,U,H_0$ real, $D=U^\dagger R U$ and $B=U^\dagger R f$. At the opening assume the inverse exists and write $y=(I-a(0)D(0))^{-1}B(0)$. The source correction is $rB^T(I-rD)^{-1}B$. Differentiating in $r$ and using $D^T=D$ gives the leading coefficient $b(0)y^Ty$, whereas the partial coefficient is $b(0)y^\dagger y$. If all nonzero components have phases within $\theta<\pi/4$ of one common phase modulo $\pi$, projecting their squares onto the doubled common phase gives

```math
 |y^Ty|\ge\cos(2\theta)\,y^\dagger y.
```

This is an observable lower bound when the phase spread is independently controlled. At the extreme of cancellation, the real and imaginary parts of $y$ have equal lengths and are orthogonal. If the weights of §3 are perturbed to $w_1+\epsilon,w_2-\epsilon$ the uncancelled coefficient of $r'$ in $G$ becomes $-2\epsilon/[d(t^2-\eta)]$. This makes the leading feature arbitrarily small relative to the new loss even for nonzero perturbations.

## 4 · Scope and checks

[The replay](hidden.txt) takes $d=3/4$, giving $h=4/5$, $\eta=7/25$ and weights $7/8,1/8$. It checks the cancellation identities by rational arithmetic. At relative energy $-1.5$, the new loss is about $0.108805$ out of $0.839588$ total. The simpler single-lead model gives the same total. The script checks the resolvent on 797 real and 483 complex settings, the positive losses and the recovery by a second probe. As an independent check it computes the first 65 moments, including order zero, from powers of the real symmetric finite truncations divided by two. A path cannot visit a missing site and return in that many steps for the chosen 32-site lead lengths. The finite truncations alone have discrete spectra.

**Consequence for the observer argument.** An independently measured reaction rate is insufficient to establish that the corresponding onset appears in the unfiltered local two-point signal. Even measuring both sides perfectly can fail with multiple channels. Evidence for a fixed one-dimensional coupling, a sufficiently complete space of probes, or an independent visibility criterion is needed. The graph example establishes a limit of what follows from passivity and bounded energy. It supplies no relativistic locality, spacetime spectral constraint or claim about a particular charged field. All examples are synthetic.
