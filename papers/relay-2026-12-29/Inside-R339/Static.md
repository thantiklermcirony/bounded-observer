# Three pointer averages in place of a prepared alternating state

**Daniel John Murray · Bounded Observer · R339 · Complementary experiment**

[Guide](README.md) · [Two-setting obstruction](Two.md) · [How to read an average](Timing.md) · [Lean](Static.lean) · [Exact tests](static_check.py)

The [forbidden-event apparatus](Clicks.md) needs a carefully filtered input. Another device can work with two independent, fully mixed carriers per probe. It pays for this simplification with multiple couplings and estimated averages. Its three exact settings are sufficient for every finite dimension and every spectral width.

## 1. Static interaction

Let $H_1,H_2$ be copies of a finite Hermitian generator. Take their initial state $I/D^2$. Couple a pointer prepared in the positive $Z$ state through the constant Hamiltonian

```math
H_1+H_2+r[(H_1-H_2)Z+gX],\qquad g>0,\quad 0<r<1 .
```

In a sector with gap $\delta$ between the two energies the pointer rotates under $r(\delta Z+gX)$. The flip probability is $g^2\sin^2(rt\sqrt{g^2+\delta^2})/(g^2+\delta^2)$. Its infinite-time mean is half the prefactor. Hence twice the average flip rate gives the reading

$$
M(g)=\mathbb E\frac{g^2}{g^2+z},\qquad z=(E_i-E_j)^2
$$

over two independent uniform indices, including equal indices. This is a rational function of each squared difference. [Timing](Timing.md) gives a finite bank approximating the mean in a declared arrival window. It bounds the error on $M/2$. The error on $M$ is twice as large. A finite bank need not resolve the much smaller differences in [Two](Two.md).

## 2. Three settings give a nonnegative certificate

Take any distinct positive $a_i=g_i^2$ for $i=1,2,3$. Write $A_i=1-M(g_i)$. If any $A_i=0$ every difference is zero and the spectrum is scalar. Otherwise a balanced pair with squared gap $b>0$ would require

```math
0<A_i<1/2,\qquad b=\frac{2a_i A_i}{1-2 A_i}
```

at all settings. **These conditions with a common $b$ are sufficient.**

To see why, define

$$
C(b)=\mathbb E\frac{z(z-b)^2}{(z+a_1)(z+a_2)(z+a_3)}
=\sum_{i=1}^3 \frac{(a_i+b)^2}{\prod_{j\ne i}(a_j-a_i)}A_i .
$$

Multiply by the common denominator before averaging. After removing $z$, the two quadratic polynomials agree at $-a_i$, proving the identity. Thus readings equal to those of the proposed balanced pair give $C(b)=0$. Positivity forces each squared difference to be zero or $b$. There can be at most two distinct real energies since the distance between extreme energies would exceed a positive intermediate distance. The nonzero difference then occurs with probability $1/2$ by a single reading. With level fractions $w,1-w$ this means $2w(1-w)=1/2$, forcing $w=1/2$. Conversely a balanced pair gives all those readings and zero certificate. [Static.lean](Static.lean) checks the finite weighted argument after the rational reduction, including both directions for positive $b$.

For example, with settings $1,13/8,4$ in squared units, the first two readings of the balanced spectrum with $b=13/27$ are identical to those of $(-1/2,0,0,1/2)$. The third readings differ by $57/82280$, about 0.000693. The [two-setting paper](Two.md) proves a general impossibility including an adaptive second setting, the sharp diameter condition in dimension four, and the different case where the gap is supplied in advance. The copy threshold for a single conclusive event in [Resources](Resources.md) concerns another task.

## 3. What precision can establish

For a specified candidate $b$ and simultaneous absolute error bounds $e_i$ on the three readings, estimate $C$ by the same linear formula and add $\sum_i |c_i|e_i$ to obtain an upper bound, where $c_i$ are the displayed coefficients. Subtract that amount for a lower bound. Positive lower bound excludes the candidate. If fitting $b$ from these readings, retain the whole allowed interval of candidates. The linear error bound is uniform in $b$ with its stated coefficient factors.

For $`0<u`$, the fraction of ordered pairs at which the rational integrand is at least $u$ is at most $C/u$. If this is strictly below $1/D^2$ then none of the finite set of pairs can be there. A small certificate alone does not prove equal multiplicities. That requires the separate one-reading check. Closely spaced settings magnify errors. Finite statistics can exclude a declared tolerance, not certify an exact identity.

The two approaches put different burdens on an observer. One uses correlated preparation and seeks an event forbidden under the proposed law. The other uses uncorrelated preparations and asks for a precise relation across measured rates. Neither explains why nature should pass.
