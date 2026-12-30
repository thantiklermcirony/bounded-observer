# Can two readings certify that the delay was randomized?

**Daniel John Murray · Bounded Observer R417 · 30 December 2026 · Written mathematics for review**

[Guide](README.md) · [R416 clock](../Draft-R416/Clock.md) · [Checks](schedule.py) · [Transcript](schedule.txt)

**No, if the evidence consists of the aggregate flip probability at each common phase.** A single qubit following a fixed sequence can match the entire curve for any prescribed distribution of delays. In a three-tick example changing only the last phase separates the two mechanisms by 75 percentage points.

## Exactly what the qubit can copy

Give the controller a setting specifying a distribution $p$ over $J=0,\ldots,d$ before the run. A random visit after $J$ ticks with the same unknown phase $z=e^{i\theta}$ at every tick gives the single-frequency R416 probability
$$
 F_p(z)=\tfrac12\left(1-\sum_{j=0}^d p_j\cos(j\theta)\right).
$$
The alternative uses the gate $D(z)=\mathrm{diag}(1,z)$ at specified ticks and fixed single-qubit unitaries before, between and after those gates. It starts in $|0\rangle$ and reports a flip for final outcome $1$ in the computational basis. An initial sharp reading in that basis followed by comparison also works. The two off-diagonal entries of any two-dimensional unitary have equal squared moduli.

**Claim.** The attainable probabilities with at most $d$ uses are precisely the real trigonometric polynomials of degree at most $d$ taking values in $[0,1]$ everywhere. Hence the minimum number of uses for $F_p$ is the largest delay with positive weight, even if the average delay is much smaller.

This is a scalar application of [Motlagh and Wiebe, generalized quantum signal processing, Theorem 3](https://arxiv.org/pdf/2308.01501#page=4) and [Corollary 5](https://arxiv.org/pdf/2308.01501#page=6). The rank-one factors below are equivalent to those of [Haah, Theorem 2](https://arxiv.org/pdf/1806.10236#page=4) after writing $z=t^2$ and multiplying $tP+t^{-1}(I-P)$ by the phase $t$. For spectral factorization see [Berntson and Sünderhauf, Appendix B.1](https://arxiv.org/pdf/2406.04246#page=26).

**Proof.** Each amplitude is an ordinary polynomial of degree at most $d$ in $z$. Squaring its modulus on the unit circle gives frequencies between $-d$ and $d$.

Conversely, apply Fejér–Riesz to $1-F$ and $F$ to write them as $|A|^2$ and $|B|^2$ with degrees at most $d$. Indeed, for either nonconstant nonnegative polynomial $G$ of trigonometric degree $n$, the roots of $z^nG(z)$ occur in reciprocal conjugate pairs. Unit-circle roots have even multiplicity by nonnegativity. Take the interior roots and half the multiplicities on the circle. The squared modulus of the resulting degree-$`n`$ factor agrees with $G$ up to a positive constant, fixed at any point where $G>0$. Constants use their nonnegative square roots. For a cosine series the factors can be real in their coefficients by conjugate pairing.

Let $v=(A,B)^T=\sum_{j=0}^n v_j z^j$ have actual degree $n>0$. Its norm is one on the circle, so the outer coefficient $v_0^\dagger v_n$ vanishes. Project onto the line spanned by $v_n$ with $P$. Then
$$
 w=(I-P+z^{-1}P)v
$$
has no term at $-1$ or $n$ and retains unit norm. Repeat to a constant unit vector. Reversing each step multiplies by $I-P+zP$, a fixed basis change of $D(z)$. The constant vector can be prepared by a fixed rotation. This proves the claim.

## A three-tick test

Condition a fair binomial count of three trials on its parity. Write $C=1-2F$ for the mean sign. For odd $J$, the weights on $1,3$ are $3/4,1/4$. For even $J$, the weights on $0,2$ are $1/4,3/4$. Thus
$$
 C_o=\tfrac34\cos\theta+\tfrac14\cos3\theta=\cos^3\theta,\qquad
 C_e=\tfrac14+\tfrac34\cos2\theta .
$$

For a unit vector $n$ in the $XZ$ plane use $D_n(z)=P_++zP_-$, with $P_\pm=(I\pm(n_x X+n_z Z))/2$. Here $X,Z$ are Pauli matrices and also denote the corresponding axes. These gates use real basis rotations around the same phase gate. In time order use

| Setting | Tick 1 | Tick 2 | Tick 3 |
|---|---|---|---|
| Odd | $u$ | $u$ | $X$ |
| Even | $v$ | $v$ | $Z$ |

Take $a=(\sqrt3-1)/2$, $b=\sqrt{1-a^2}$, $u=aX+bZ$ and $v=(\sqrt3 X+Z)/2$. The last even gate is optional for the measured probability.

Allow angles $\theta_1,\theta_2,\theta_3$ and put $L=\theta_1+\theta_2$. The first two odd rotations take the initial $Z$ direction to a vector with $Y,Z$ coordinates $-a\sin L,b^2+a^2\cos L$. Rotating about $X$ gives
$$
 C_o^{\rm prog}=\cos\theta_3(b^2+a^2\cos L)-a\sin\theta_3\sin L .
$$
At equal angles this reduces to $\cos\theta[1-2(a^2+a)\sin^2\theta]=\cos^3\theta$. The even program gives $1/4+(3/4)\cos L$ for every triple.

The [check](schedule.py) also recovers the odd axes by the column reduction above. With $s=(1+\sqrt3)/2$ take
$$
 A(z)=\frac{1+z}{2}\left(\frac{s+b}{2}+(1-s)z+\frac{s-b}{2}z^2\right),
 \qquad B(z)=A(-z).
$$
The squared modulus of the bracket is $1-\cos\theta+\cos^2\theta$, so $|A|^2=(1+\cos^3\theta)/2$.

## Change the last tick

Apply an extra phase $\pi$ only at tick three, with the first two ticks unchanged. The visit uses the prefix ending at $J$. A trial ending at tick one has already produced its answer. In the odd setting
$$
 C_o^{\rm visit}=\tfrac34\cos\theta-\tfrac14\cos3\theta,\qquad
 C_o^{\rm prog}=-\cos^3\theta,\qquad
 F_o^{\rm prog}-F_o^{\rm visit}=\tfrac34\cos\theta .
$$
For angles $(0,0,\pi)$ the random visit flips with probability $1/4$ and the program always flips.

Another check holds each tick's distribution fixed. Choose phase $\pi$ with probability $1/4$ and zero otherwise. Sharing one draw across all ticks gives both odd flip probabilities $1/4$. With independent draws and $m=\mathbb E\cos\theta=1/2$, the odd mean signs become $(3m+m^3)/4$ for the visit and $b^2m+a^2m^3$ for the program. The flip probabilities are now $0.296875$ and approximately $0.275120$.

These interventions distinguish the displayed implementations. Equal common-phase curves also agree after any averaging over a shared phase. They leave the visit time, its joint law with the outcome, intermediate states and responses to other interventions undetermined. An independently recorded delay would supply extra evidence. R416 assumes genuine delays with fixed readings. The alternative here consumes calibrated control, a supplied sequence of ticks, access to each phase gate and the setting in advance. Autonomy and energy conservation would require separate constructions.
