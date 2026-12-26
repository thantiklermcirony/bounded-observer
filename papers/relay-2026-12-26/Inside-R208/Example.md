# One extra site reveals the sign of a force

**Daniel John Murray · The Bounded Observer · R208 · Research draft**

[Guide](README.md) · [Numerical experiment](example.py) · [Recorded run](example.txt)

Put one particle at a single site. Let a fixed network split its wave, pass one part through an unknown target, recombine the parts and flip a stationary spin at one exit. No pulse sequence, incoming phase setting, momentum filter or external reference clock is needed during the flight.

**Theorem.** In the model below, if the two routes have equal length, the limiting probability of a flipped spin is $5/16$ for every allowed target. Add one site to the reference route. That same probability becomes

$$
 p_1=\frac{3}{16}-\frac{q}{8},\qquad q=\frac{g}{J}\in[-1,1].
$$

Here $g$ is the contact energy and $J$ the known hopping energy. The formula survives an arbitrary finite network of hidden resonances behind the contact, subject to the bound and geometry below. For a bare contact the equal routes actually hide the sign at **every** time. One extra site changes the information available from the same initial state and the same pointer.

More generally, $2d-1$ initial delay settings determine the entire spectral measure seen at a contact of dimension at most $d$. Section 5 gives a finite waiting and size bound. For a bare contact with $|q|\le1/2$, we also prove strict invertibility throughout an explicit time window on **finite** rails.

## 1 · Build the apparatus

Use units $J=\hbar=1$. Both rails have outer sites $x\le-1$ and $x\ge1$, with nearest-neighbor matrix element $-1$. Between the two halves put the following.

* Rail 0 couples sites $-1$ and $1$ each to the same vertex $c$ with hopping $-1/\sqrt2$. The intervening target has a finite real symmetric Hamiltonian $K$ on a local graph, $`\|K\|\le1`$, with $K_{cc}=q$. There are no other leads on it. For a single vertex the term is a contact interaction $q n_c n_b$ with a trapped particle of conserved occupancy $n_b=1$. Its only effect is present when the probe is also there. Any bare site offset must be known to interpret $q$ as the interaction.
* Rail 1 has $1+r$ ordinary sites between $-1$ and $1$, with integer $r\ge0$. Start with $r=1$. This is one fixed graph for the entire family of targets.

On the two links $-3\to-2$ and $2\to3$ replace the two-rail hopping matrix $-I$ by $-U$ where

```math
 U=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
```

On the link $3\to4$ of rail 0 use $-X$, where $X$ flips a degenerate spin living on the link. Include the adjoint on every reverse link. Prepare the probe at site $-3$ on rail 0, the spin blank. Count the spin alone after a wait. All trials enter the denominator.

These are static, number-conserving hoppings in the one-probe sector. The calibrated signs, relative lengths, contact couplings and blank memory are physical inputs. The spin is local even though a useful change of basis for the proof extends down the whole exit. Flip the spin basis on rail 0 at every $x\ge4$. This removes $X$ from the Hamiltonian and identifies the spin probability with the probability on that part of the rail. A return crossing erases the mark. Next rotate both left tails $x\le-3$ and both right tails $x\ge3$ by $U$. This removes the two mixing links. The source now feeds the two paths equally and the marked amplitude is half the sum of the two unit-input amplitudes.

The resulting Hamiltonian has norm at most two. In the absolute quadratic form each ordinary edge costs at most the sum of its endpoint populations. Each contact edge costs at most the lead endpoint population plus half the population at $c$. The core costs at most its total population. Each population thus appears at most twice. A shift by $2J$ per probe makes the energy nonnegative. The bound is independent of rail length. The construction needs graph locality and allows either sign of a real matrix element.

## 2 · Solve the localized launch exactly

Put $P=|c\rangle\langle c|$, $z=e^{ik}$, $E=-(z+z^{-1})$ and

$$
 B(z)=I+zK+z^2(I-P),\qquad
 Y(z)=\frac{1-z^2}{2}B(z)^{-1}|c\rangle,\qquad
 T(z)=\langle c|Y(z)\rangle.
$$

For an incident wave on the target rail use $z^x+(T-1)z^{-x}$ on the left, $\sqrt2 Y$ on the core and $Tz^x$ on the right. The two lead endpoint equations follow from $\langle c|Y\rangle=T$. The core equation reduces to $B Y=(1-z^2)|c\rangle/2$. The free reference rail gives $z^{x+r}$ on the right.

**Why no missing bound wave enters the launch.** Restrict the core to the span of $K^n|c\rangle$. The orthogonal complement never couples. On this span $B$ has no kernel for $0<|z|<1$. Any null vector would extend to a square-summable eigenstate with tails proportional to $z^{|x|}$, by the same endpoint equations with zero incident wave. Its energy would be nonreal or outside $[-2,2]$. On the circle use $B=-z(E-K+zP)$. Away from $z=\pm1$ the imaginary part forces any null vector to vanish at $c$, impossible for an eigenvector in the stated span. At $z=\pm1$, $B=(I\pm K)+(I-P)$ is a sum of positive matrices. Singularity requires $K|c\rangle=\mp|c\rangle$, reducing the problem to one site. There

$$
 T(z)=\frac{1-z^2}{2(1+qz)}
$$

and the endpoint zero cancels. Thus $Y,T$ are rational and analytic through the closed unit disk after cancellation.

Multiply the incident-wave solution by $z^3 e^{2it\cos k}$ and integrate over the **whole** circle with measure $dk/(2\pi)$. At $t=0$ only the incident term at $x=-3$ has a constant coefficient. Every other contribution carries positive powers of $z$. This gives exactly the localized source. The lead amplitudes are square summable by Parseval, satisfy the time equation and hence give the unique evolution. No large initial separation has been taken.

Write $T(z)=\sum_{m\ge0}a_m z^m$, $h(z)=T(z)+z^r=\sum h_m z^m$ and

$$
 b_n(t)=\int_{-\pi}^{\pi}e^{ink+2it\cos k}\frac{dk}{2\pi}.
$$

The measured probability at **any time** on infinite rails is

$$
 p_r(t)=\frac14\sum_{n\ge D}\left|\sum_{m\ge0}h_m b_{n+m}(t)\right|^2,\qquad D=3+4=7.
$$

The left-moving part of the localized launch is included. For a bare contact, changing $q$ to $-q$ sends $T(z)$ to $T(-z)$. With $r=0$ this multiplies $h_m$ by $(-1)^m$. Since $\overline{b_n}=(-1)^n b_n$, each amplitude is conjugated up to a sign. The spin cannot distinguish the two forces at any time.

## 3 · Which coefficient does the spin read?

Full-line orthogonality gives $\sum_{n\in\mathbb Z} b_{n+i}\overline{b_{n+j}}=\delta_{ij}$. Reflection $n\mapsto-n-i-j$ conjugates the summand since $b_{-n}=b_n$. Thus twice the real part of the sum over $n\ge D$ equals $\delta_{ij}$ minus the real part of a middle sum over $1-D-i-j\le n\le D-1$. Each fixed $b_n(t)$ goes to zero, as quantified below. The $h_m$ are real and absolutely summable. Consequently

$$
 p_r=\lim_{t\to\infty}p_r(t)=\frac18\sum_m h_m^2.
$$

On the unit circle write $R=\langle c|(E-K+zP)^{-1}|c\rangle$. Then $T=i\sin(k)R$. Subtracting the inverse matrix and its adjoint gives $`\mathrm{Im}\,R=-\sin(k)|R|^2`$. Hence $`\mathrm{Re}\,T=|T|^2`$. Parseval and the first two Taylor coefficients give

$$
 \sum_m a_m^2=a_0=\frac12,\qquad a_1=-\frac{K_{cc}}2,\qquad
 \boxed{\displaystyle p_r=\frac3{16}+\frac{a_r}{4}} .
$$

Thus the total transmitted weight of the test path is constant. A single extra site selects the first coefficient of its interference with the reference. Hidden modes can change all later coefficients without changing this answer.

## 4 · Recover all the dynamics visible at one contact

For variable delays install a row of $2d-1$ identical cells on the reference path. Each cell has a direct edge between successive vertices and a detour through one extra vertex. A conserved local bit selects either the direct edge or both detour edges by multiplying the corresponding hoppings by $1-n$ or $n$. Unused vertices are isolated. Install the same baseline length in the other path using ordinary edges. This increases $D$ by the common added length. The number of set bits gives $r$. Every trial uses the same Hamiltonian with different initial bit values. No switching while the probe moves is required.

Set $\mu_n=\langle c|K^n|c\rangle$. Removing the rank-one term in $B$ gives

$$
 F(z)=\langle c|(I+zK+z^2 I)^{-1}|c\rangle
 =\frac{2T(z)}{1-z^2+2z^2 T(z)}
 =\sum_{n\ge0}\frac{(-z)^n\mu_n}{(1+z^2)^{n+1}} .
$$

These are expansions near zero. The first $2d-1$ nonconstant coefficients of $T$ therefore give $\mu_1,\ldots,\mu_{2d-1}$ successively, with $\mu_0=1$. Two candidate contact measures each have at most $d$ atoms. Their difference has at most $2d$ support points. Vanishing moments through degree $2d-1$ force all weights of that difference to vanish by the Vandermonde determinant.

This determines the dynamics on the cyclic span up to an orthogonal change of basis fixing the contact. Indeed all inner products of $K^i|c\rangle$ and $K^j|c\rangle$ are moments. Eigenstates invisible at $c$ stay invisible. A single-port measurement cannot generally name the internal sites. Close spectral lines and tiny weights can also make exact inversion poorly conditioned.

**Why $2d-1$ settings are enough and necessary for smooth binary data.** Consider ordered distinct energies strictly between $-1$ and $1$ and positive weights summing to one. These measures fill an open parameter set of dimension $2d-1$. Each occurs even on a nearest-neighbor chain. Orthonormalize $1,x,\ldots,x^{d-1}$ in the measure with positive leading coefficients. Multiplication by $x$ is symmetric and tridiagonal in this basis by degree and orthogonality, has norm below one and has the chosen measure at the first vector. The construction varies smoothly on the open set.

Suppose a fixed list of $s$ binary probabilities varies continuously differentiably with these parameters and $s<2d-1$. Near a point of maximal Jacobian rank $k$, a nonzero $k$-minor keeps the rank constant. Use its $k$ outputs and the remaining input coordinates as local coordinates by the inverse function theorem. Every other output then has zero derivatives along those remaining directions, or the rank would increase. Thus locally distinct measures give identical data. Rank zero gives the same conclusion directly. Our limiting probabilities are polynomials in finitely many moments and attain the lower bound. It counts independent real probabilities for a fixed list, without counting the shots needed to estimate them.

One can see the last missing datum directly. Change only the final site energy of a chain with all neighbor couplings nonzero. A walk from the contact and back that uses this diagonal entry requires at least $2(d-1)+1$ steps. All earlier moments agree. At exactly that length their difference is the change in site energy times the product of the squared intervening couplings. Hence the last delay is essential in this list.

## 5 · A finite record and a finite room

Here are conservative error bounds. They permit a check without guessing the lifetime of a hidden resonance.

For $t\ge4$ and $|n|\le t$, $|b_n(t)|\le2/\sqrt t$. To see this, take one period from $-\pi/2$ to $3\pi/2$. Where $|n-2t\sin k|\le\sqrt t$, one has $|\sin k|\le3/4$. The length of this set is at most $8/\sqrt{7t}$ by monotonicity on each half. On its complement there are at most four intervals of monotone phase derivative with magnitude at least $\sqrt t$. Integration by parts costs at most $2/\sqrt t$ per interval, before dividing by $2\pi$.

Denote the real middle sum in §3 by $W_{ij}$. Cauchy–Schwarz bounds its magnitude by one. When $D-1+\max(i,j)\le t$, apply the preceding estimate term by term. Otherwise the following second bound is already larger than one. Thus

$$
 |W_{ij}|\le \min\left(1,\frac{4(2D-1+i+j)}t\right),\qquad
 p_r(t)-p_r=-\frac18\sum_{i,j\ge0} h_i h_j W_{ij}.
$$

**Uniform bound over the hidden networks.** The function $w=2T-1$ has unit modulus on the circle. Its numerator has degree at most $2d$ by the adjugate formula for $B^{-1}$. Averaging $\bar w z w'$ on the circle gives $\sum m|w_m|^2$ by orthogonality and the number of interior zeros by the argument principle. There are no interior poles. Hence $\sum m a_m^2\le d/2$. For $M\ge\max(1,r)$ set $\delta=\sqrt{d/(2(M+1))}$ and $H_M=\sum_{m=1}^M 1/m$. Then

$$
 |p_r(t)-p_r|\le
 \delta+\frac{\delta^2}{8}
 +\frac{2D-1+2M}{2t}\left(\frac32+\sqrt{d H_M/2}\right)^2 .
$$

Indeed truncating $h$ at $M$ removes at most $\delta$ in coefficient norm. By Parseval the projected amplitude changes by at most $\delta/2$. Both amplitude norms are below one since $`\|h\|_2\le1+1/\sqrt2`$. The limiting probability loses at most $\delta^2/8$. Cauchy–Schwarz bounds the retained absolute coefficient sum by the parenthesis above. For example $M=\max(r,\lceil t^{2/3}\rceil)$ makes the bound vanish for every fixed $d,D,r$.

**Finite rails.** Cut off both leads far enough that a walk from the source needs at least $L$ steps to reach any omitted site. All powers below $L$ agree on the source. If $t\le t_{\max}$ and $L\ge4e t_{\max}$, each exponential tail term obeys $(2t)^n/n!\le2^{-n}$ for $n\ge L$. The state error is at most $2^{2-L}$ and the added probability error at most $2^{3-L}$. This gives an entire waiting interval with controlled error. Arbitrarily long storage on one finite graph is a different requirement.

**Strict finite-time inverse for a bare contact.** For $r=1$, $D=7$, $|q|\le1/2$ the coefficients are

$$
 h_0=\tfrac12,\qquad h_1=1-q/2,\qquad
 h_m=\tfrac12(q^2-1)(-q)^{m-2}\quad(m\ge2).
$$

Summing the geometric series and its derivatives bounds $\sum |h_m|,\sum m|h_m|,\sum|\partial_q h_m|,\sum m|\partial_q h_m|$ by $2.5,3.5,3.5,13.5$ respectively. The middle sum estimate then gives

$$
 |p_1(t)-p_1|\le49.375/t,\qquad
 |\partial_q p_1(t)+1/8|\le159.75/t.
$$

Cut both leads at $|x|=65536$ and use any fixed $3000\le t\le6000$. Then $L=65534$ suffices. The derivative of a power of order $n$ costs at most $n2^{n-1}$ by the product rule. The derivative state error is at most $(L+1)2^{1-L}$ by the same tail sum. The full state derivative has norm at most $t$ by differentiating the unitary evolution. Therefore the added probability derivative error is at most $`2((L+1)2^{1-L}+t\,2^{2-L})`$. In particular, **throughout this finite window the measured probability decreases with slope of magnitude greater than $1/16$**. Exact inversion at fixed time uses the calibrated finite evolution. If time is known only within a window, use the probability error bounds instead.

## 6 · Checks and limits

The [replay](example.py) propagates the finite graph with the actual mixing links and both pointer states, independently of the integral formula. At $t=120$ the measured probabilities for bare $q=-1/2,+1/2$ are approximately $0.247805,0.122355$. Their limits are $0.25,0.125$. Adding two hidden sites at the positive contact changes that finite reading to $0.122327$ and leaves the limit at $0.125$. The script reconstructs a three-site spectral measure from five **limiting** probabilities. These are numerical checks of the model.

With $N$ independent repetitions the estimator $3/2-8\hat p_1$ has standard deviation at most $4/\sqrt N$, plus a separate systematic bias bounded by eight times the probability error. An individual mark contains one bit. Repetitions require fresh preparations. Mark retention uses flight away from the link and remains reversible. The calibrated passive network replaces externally scheduled gates for this task. Its construction, the initial resources and an eventual reading of the spin are supplied. Additional loss channels, stronger targets with bound states, unknown lead matching or unknown bare offsets require a fresh analysis.

The broader methods have precedents in [Childs on autonomous walks](https://arxiv.org/abs/0806.1972), [Childs and Gosset on graph scattering](https://arxiv.org/abs/1203.6557) and [Mikhaylov and Mikhaylov on inverse dynamics and moments](https://arxiv.org/abs/1907.11153). The specific contact, delay and pointer identities are derived above. This is a local lattice example under explicit quantum assumptions. It supplies no relativistic apparatus theorem or empirical evidence for a unique fundamental dynamics.
