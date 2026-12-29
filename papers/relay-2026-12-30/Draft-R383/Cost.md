# What does a second inspection cost?

Daniel John Murray · Bounded Observer · R383 · Mathematical draft for review

[Check the calculations](cost.py) · [Recorded output](cost.txt)

A register that gives the right answer at any one time can fail when two people read it in succession. The first person can disturb the register even when the answer is correct. Here we require **every answer in the same run** to be right, allowing arbitrarily many inspections, however closely spaced, over a fixed time interval.

The costs change in two ways.

* For a long retention interval at fixed error, a readable answer needs a number of internal states at least proportional to the duration, measured in formation times. One time-independent chain attains that order, with bounded energy width.
* In the long-window limit, the best possible product of half-width and formation time has an additional cost growing as half the logarithm of the logarithm of inverse amplitude error. This is relative to the single-inspection result in R304. The proof below includes the limiting order of operations. It gives no small numerical constant in the asymptotic remainder.

For example, at 99% reliability over 10,000 formation times, the single-read task in R304 is achievable below a scaled half-width of 2.994. Even two inspections require **more than 3.05** if the joint reliability guarantee must hold for every choice of the two times. A fully explicit repeated-read design works below 9.742. These bounds leave a considerable finite gap.

## 1. The physical question

A finite device has a time-independent Hamiltonian $H$ and a fixed success projector $P$ for a particular correct record. At launch its state is supported on a blank subspace orthogonal to $P$. Between readings it evolves freely. At a reading the branch that passes is projected by $P$, without renormalizing the history probability. This is an ideal Lüders inspection. We demand probability at least $1-\epsilon$ of passing every inspection, for **every finite schedule** in $[a,b]$, $`0<a<b`$. No resetting, active error correction, read-dependent rewriting or intervening feedback is allowed. The time of each inspection may be unknown to the apparatus. The evolution up to the first read is autonomous. The interrogators, their timing, blank output registers and any energy exchanged by the projections are external resources here.

Set $\hbar=1$. Use $a$ as time unit, write $R=b/a$, $m=\sqrt{\epsilon}\in(0,1)$ and $B=\Omega a$, where $2\Omega$ bounds the occupied energy width at launch. Lower bounds allow any larger budget $B$. After removing a central energy and purifying the launch with a stationary reference we can use a pure state $\psi$, $P\psi=0$, and survival amplitude

```math
 f(t)=\langle\psi,U(t)\psi\rangle=\int_{-B}^B e^{-ixt}\,d\mu(x),\qquad U(t)=e^{-it aH}
```

with the central shift implicit. The probability measure $\mu$ is the energy law. The time $t$ is now dimensionless. The event of failure at one time has probability at least $|f(t)|^2$. A single look therefore requires $|f(t)|\le m$ on $[1,R]$.

The upper constructions use a one-dimensional blank $Q=|\psi\rangle\langle\psi|$, $P=I-Q$. The readable fact is that a blank has become a mark. For a retained classical source with different orthogonal labels one may take separate copies per label, all launch sites blank, all other sites bearing the corresponding label. This shows the cost of retention when the right branch has been selected. It does not explain how an unknown source selects that branch, or allow copying an arbitrary unknown quantum state.

## 2. The exact trace inequality

Suppose the launch is uniform on a rank-$`r`$ blank projector $Q_0\le I-P$. Take $M=\lfloor R\rfloor$ inspections at $1,\ldots,M$ and let $A=P U(1)$. Then
$$
 A Q_0 A^\dagger\le P-A P A^\dagger,\qquad
 \sum_{j=1}^M A^j Q_0(A^\dagger)^j
 \le P-A^M P(A^\dagger)^M\le P .
$$
The first inequality uses $AA^\dagger=P$, and the sum telescopes. Dividing the trace of term $j$ by $r$ gives the probability all readings through $j$ passed. Each is at least $1-\epsilon$. Therefore

```math
 \boxed{\mathrm{rank}\,P\ge r\lfloor R\rfloor(1-\epsilon).}
```

The same proof works for a general mixed launch replacing $r$ by the reciprocal of its largest eigenvalue. Orthogonal answer sectors add their requirements. The bound at integer ticks is tight for zero error on those ticks alone, using a cyclic shift on $M+1$ sites with initial site blank. That shift can return between desired times for other choices of the Hamiltonian logarithm. Exact success on a continuous interval is impossible from a genuine blank by analyticity.

This telescoping is the finite-horizon form of a monitored return argument. It explains why an apparatus with a long recurrence time when left alone may have a much shorter useful life under interrogation. In the rank-one blank construction the cyclic subspace of $\psi$ is also invariant under $P$, so the number of occupied energies is at least $1+M(1-\epsilon)$. For other projectors the bound counts the answer space, including any new directions reached by the projections.

## 3. A finite separation from one look

Use the R304 sampling identity with
$$
 t_j=\sqrt{1+(j\pi/B)^2},\quad W_0=\frac{\sinh B}{B},\quad
 W_j=\frac{2 B\sinh B}{B^2+j^2\pi^2}\quad(j>0).
$$
For $h(t)=\int\cos(xt)d\mu(x)$ we have
$$
 1=\sum_{j\ge0}(-1)^j W_j h(t_j),\qquad
 \sum_{j\ge0}W_j=\cosh B.
 \tag{1}
$$
To verify this directly put $g(z)=h(\sqrt{1+(z/B)^2})$. Its even power series removes the branch. The imaginary part of $\sqrt{B^2+z^2}$ has magnitude at most $`|\mathrm{Im}\,z|`$, hence $`|g(z)|\le e^{|\mathrm{Im}\,z|}`$. Integrate $g(z)/((z^2+y^2)\sin z)$ on squares with sides at real and imaginary coordinates $\pm(n+1/2)\pi$. The integral tends to zero by the growth bound and the quadratic denominator. The residues at $j\pi,\pm i y$ give $g(i y)=\sum_{j\ge0}(-1)^j W_j(y)g(j\pi)$ with weights as above replacing $B$ by $y>0$. For $y=B$ the left side is one. Applying the formula to $\cos z$ gives the sum of the weights.

Let $t_N\le R$. The nonnegative deficits $m-(-1)^j h(t_j)$ have weighted sum through $N$ bounded by
$$
 D=m\cosh B-1+(1-m)\frac{2 B\sinh B}{N\pi^2}.
$$
This follows by using the bound one on the omitted samples and the integral test. If $D<0$ even a single look is impossible. Otherwise in each group of total weight $w>0$ some sample has $`|f(t)|\ge (m-D/w)_+`$.

Choose two groups with every late time at least one after every early time. At selected times $s,t$ let $u=|f(s)|$, $v=|f(t)|$. Write the failed component $(I-P)U(s)\psi=f(s)\psi+\eta$, $\eta\perp\psi$. Its probability is $`u^2+\|\eta\|^2`$. At the second time the amplitude of the surviving branch along $\psi$ has magnitude at least $`(v-m^2-\|\eta\|)_+`$ because $|f(s)f(t-s)|\le m^2$. These two ways of failing are disjoint. Minimizing over $`\|\eta\|`$ gives

```math
 \boxed{\epsilon\ge u^2+\tfrac12(v-m^2)_+^2.}\tag{2}
```

The argument uses the same success projection at both times. A successful measurement that re-prepares a new state can defeat this inference.

For $R=10000$, $m=0.1$, test $B=3.05$, $N=9000$. Use indices $0,1$ and $3,\ldots,N$. The early times are below 1.5, the late ones above 2.5. The rational bounds in the script make the right side of (2) larger than 0.01052, a contradiction. The script also evaluates a 65-level single-read design with $B$ about 2.99213, reliable over $[1,5]$ at one look. Reading at 1 and approximately 2.32516 instead gives joint failure about 0.02179. The second time is chosen at an exact extremum of the construction, prior to any outcome.

For every fixed $`0<m<1`$ the limiting budget for two looks is strictly greater than $\mathrm{arcosh}(1/m)$. Otherwise let $R\to\infty$ with budgets approaching that value and take $N\to\infty$ in (1). The deficits at any two fixed eligible indices tend to zero. Choose index zero and another with limiting time greater than two. Then (2) requires $m^2\ge m^2+(m-m^2)^2/2$, which is impossible.

## 4. A finite chain safe under arbitrarily dense inspections

Here is a simpler explicit upper bound independent of the asymptotic proof in sections 5–6. For a rank-one blank, the square root of the total failure probability on **any** schedule in $[1,R]$ is at most

```math
 |f(1)|+\int_1^R (|f'(s)|+B|f(s)|)\,ds . \tag{3}
```

Indeed store each first failure in a separate orthogonal history. The combined update from an undecided vector $v$ to $(PU(t-s)v,(I-P)U(t-s)v)$ is isometric, with previous failures retained. Compare the true process with a fictitious surviving trajectory $PU(s)\psi$, with no failed histories. At 1 the difference is $|f(1)|$. At an update from $s$ to $t$ the local defect has norm $`\|f(t)\psi-U(t-s)f(s)\psi\|`$. This is bounded by the integral in (3) on that interval by differentiating $U(t-u)f(u)\psi$. Add the defects by the triangle inequality. Ignoring the last surviving component gives (3). Histories are mathematical bookkeeping, without any claim that the device supplies an unlimited external tape.

Take period $p=4\lceil R\rceil$, $x=\pi/p$, $n=2\lceil 3.3p/\pi\rceil$, $M=p/2$, $C=nx$, and define
$$
 f(t)=g(t)d(t),\quad
 g(t)=\frac{T_n(\cos(xt)/\cos x)}{T_n(\sec x)},\qquad
 d(t)=\left(\frac{\sin(\pi t/2)}{M\sin(xt)}\right)^2.
$$
Here $T_n(\cos z)=\cos(nz)$. These are positive spectral weights. For $g$ expand $T_n((1+\delta)y)$ at $\delta=0$ for $y=\cos(xt)$. Differentiation in $y$ preserves nonnegative Chebyshev coefficients since $T_j'(\cos z)=j\sin(jz)/\sin z$ has nonnegative cosine coefficients. Products preserve them too. For $d$ use the squared modulus of a uniform sum of $M$ phases. The spectrum lies on multiples of $2x$, with half-width $B=C+\pi-2x\le6.6+\pi$ and at most $n+2M-1$ lines.

On $[1,R]$ put $`q=\mathrm{sech}\, C`$. We have $|g|\le q$ since $`\mathrm{arcosh}(\sec x)=\int_0^x\sec u\,du\ge x`$. Also

```math
 |g'|\le q C\,\frac{\sin xt}{\sqrt{\cos^2 x-\cos^2(xt)}}
 \le q C\frac{\pi t}{2\sqrt{t^2-1}},
 \qquad |d|\le t^{-2},\quad |d'|\le2\pi t^{-2}.
```

Use $\sin(x(t\pm1))\ge 2x(t\pm1)/\pi$ and differentiate the sine quotient. Applying (3) and $\int_1^\infty dt/(t\sqrt{t^2-1})=\pi/2$ gives

```math
 \Pr(\text{any error})^{1/2}
 \le \mathrm{sech}\, C\, [1+3\pi+(1+\pi^2/4)C]<0.1 .
```

The expression decreases for $C\ge6.6$. Increasing the design value 6.6 allows any fixed smaller positive error. Together with section 2 this gives linear size order in $R$ at fixed error.

Any of the finite spectra with positive weights here can be implemented in the one-excitation sector of a nearest-neighbour chain. Orthogonalize $1,x,x^2,\ldots$ in the spectral law. Multiplication by the energy variable has a real symmetric tridiagonal matrix because degree increases by at most one and the matrix is symmetric. The launch is the first site and the mark is read by its vacancy. The matrix entries are bounded by its operator norm. Engineering the couplings to high precision and keeping the entire system isolated are assumptions.

## 5. Sharp high-reliability law, lower bound

Let $\mathcal B(m)$ be the limit as $R\to\infty$ of the infimum of the scaled occupied half-width among finite devices meeting the all-schedules guarantee. The infimum is nondecreasing in $R$ and bounded at fixed $m$ by section 4. Devices may change with the horizon. In this order of limits we obtain
$$
 \boxed{\mathcal B(m)=\log(1/m)+\tfrac12\log\log(1/m)+O(1)\quad(m\downarrow0).} \tag{4}
$$
All logarithms here are natural. This sharpens the leading term by a diverging additive correction. We do not have the optimal bounded remainder.

Fix a budget $B>\mathcal B(m)$ and take a sequence of devices of increasing horizon. On the compact energy interval a subsequence of their launch laws converges weakly to $\mu$. It satisfies $|f(t)|\le m$ at every fixed $t\ge1$. By (1), $m\cosh B\ge1$, so $B$ tends to infinity in the regime of interest.

### First failures constrain all peaks together

Use the schedule $t_0,\ldots,t_N$ of (1) with any fixed $N$. Let $\xi_l$ be the failed vector at inspection $l$ after passing every earlier one, before normalization. The probability guarantee gives $`\sum_l\|\xi_l\|^2\le m^2`$. Expanding the undisturbed vector by its first failed branch, and noting that the final passing vector is orthogonal to $\psi$, gives
$$
 f(t_j)=\sum_{l\le j}\langle\psi,U(t_j-t_l)\xi_l\rangle .
$$
This identity applies to the finite devices. Multiply by $a_j=(-1)^j W_j$, sum, and use Cauchy-Schwarz on the vectors $\xi_l$. The coefficient norms depend only on the launch law. Thus the inequality passes to the limit even when the Hilbert spaces differ:
$$
 \left|\sum_{j=0}^N a_j f(t_j)\right|^2\le
 m^2\int\sum_{l=0}^N
 \left|\sum_{j=l}^N a_j e^{ixt_j}\right|^2 d\mu(x). \tag{5}
$$
This step does not assume that the projections leave the occupied energy band invariant. Only their free backward action on the launch vector enters.

For $|x|\le B/2$ the successive phase increments of $\pi j+x t_j$ are monotone and belong to $[\pi/2,3\pi/2]$ by convexity of $t_j$ as a function of $j$. Each unweighted partial sum has modulus at most 4. To see this, write a term as its difference from the next term divided by $1-e^{i\Delta_j}$. The two endpoint multipliers have moduli at most one and the multiplier has total variation at most one, since its real part is constant and its imaginary part is monotone between $-1/2$ and $1/2$. Sum by parts. For $l\ge1$ the weights are decreasing, hence the inner sum in (5) is bounded by $4W_l$. At zero use $W_0+4W_1$. Consequently the sum of squares is $O(e^{2B}/B)$ uniformly in $N$, using $\max W_l\le 2\sinh B/B$ and $\sum W_l=\cosh B$.

Without the central frequency restriction, use the sum of the absolute weights from $l$ onward, at most $C_1 e^B\min(1,B/l)$ for $l>0$. This gives $O(B e^{2B})$ for the sum of squares. The region where we need this weaker bound has very little mass in any competitive design.

### Concentration follows from the single-read requirement

If $m\ge\sqrt B e^{-B}$ the desired lower estimate already holds. Otherwise apply the interpolation in (1) to $g(i y)$ with $y=\sqrt5 B/2$. Then

```math
 \int \cosh(x/2)\,d\mu(x)=h(i/2)
 \le m\cosh(\sqrt5 B/2).
```

The mass outside $[-B/2,B/2]$ is bounded by
$$
 \frac{m\cosh(\sqrt5 B/2)}{\cosh(B/4)}
 \le 2\sqrt B \exp[-(5/4-\sqrt5/2)B] .
$$
The exponent coefficient is positive. Therefore the entire integral on the right of (5) is $O(e^{2B}/B)$. Let $N\to\infty$. The real part of the sum on the left tends to one by (1). We conclude $`m\ge c\sqrt B\,e^{-B}`$ with an absolute $c>0$. Taking logarithms and then the infimum proves the lower half of (4).

## 6. Matching construction for (4)

A separate estimate is needed here. Adding absolute trajectory errors as in (3) loses a factor of order $\sqrt B$. We instead bound first failures on irregular grids. Constants in this section are independent of the number and spacing of inspections, the horizon and the large parameter $L$.

### A finite positive spectrum with a controlled centre

Use the even function

```math
 F_0(t)=\frac{\cos(L\sqrt{t^2-1})}{\cosh L}
          \left(\frac{\sin\pi t}{\pi t}\right)^4,\qquad q=\mathrm{sech}\, L .
```

For $|t|<1$ the cosine is interpreted by its series, giving a hyperbolic cosine. The energy density is nonnegative and supported on $[-L-4\pi,L+4\pi]$. Indeed $g_s(t)=\cos(s\sqrt{t^2-1})$ solves the integral equation

```math
 g_s(t)=\cos(st)+\int_0^s\frac{\sin((s-u)t)}{t}\,g_u(t)\,du .
```

The cosine corresponds to two equal endpoint masses and the sine quotient to a positive uniform measure of mass $s-u$. Iteration gives positive measures supported on $[-s,s]$, with successive masses $s^{2j}/(2j)!$ by integration at zero. Their sum has mass $\cosh s$. The fourth power of sinc adds four independent uniform frequencies in $[-\pi,\pi]$, giving a continuous density.

Take an integer period $p\ge4R+4$, choosing the least such integer for size estimates. Periodize
$$
 F(t)=\sum_{k\in\mathbb Z} F_0(t+kp).
$$
The value at zero is exactly one. Its Fourier coefficients at $\omega_n=2\pi n/p$ equal $p^{-1}\widehat F_0(\omega_n)$ with $\widehat F_0(\omega)=\int F_0(t)e^{-i\omega t}dt$. By Fourier inversion these are nonnegative and zero outside the band. The convergent periodization therefore gives a finite launch law with weights $w_n$ and at most $1+p(L+4\pi)/\pi$ frequencies. Take its blank rank one and $f=F$.

We need the following bounds, with unlabelled norms over one period:

```math
 \begin{aligned}
 |F^{(j)}(t)|&\le C q L^j(1+t)^{-4}
            &&(1\le t\le p/2,\quad j=0,1,2),\\
 \|F'\|_1&\le C,\qquad \|F''\|_1\le C\sqrt L,\\
 w_n&\ge c_A/(p\sqrt L)
            &&(|\omega_n|\le A\sqrt L)
 \end{aligned}\tag{6}
```

for every fixed $A$ and all sufficiently large $L$ depending on $A$. For the first estimate differentiate $F_0$. At $t$ near 1 the fourth-order zero of the taper absorbs the factors up to $(t^2-1)^{-3/2}$ in two derivatives. Beyond 2 the taper and its first two derivatives are $O(t^{-4})$. Sum the translates. On $|t|\le1/2$ the first two derivatives of the normalized hyperbolic cosine have bounds $CL|t|e^{-Lt^2/2}$ and $C(L+L^2t^2)e^{-Lt^2/2}$. On $1/2\le |t|\le1$ bound the nonnegative series of $\cosh(L\sqrt u)$ and its first two $u$ derivatives at $u=3/4$, using $u=1-t^2$. Division by $\cosh L$ gives exponential suppression times a polynomial in $L$. These observations give the two integral bounds.

Finally $F_0(v/\sqrt L)$ tends in $L^1(dv)$ to $e^{-v^2/2}$. Inside $|v|\le\sqrt L$ the modulus is at most $2e^{-v^2/2}$, and the integral outside is $O(q\sqrt L)$. The rescaled Fourier transform thus converges uniformly to the Gaussian transform, strictly positive on every fixed compact interval. This proves the last line of (6).

### The renewal estimate

For any strictly increasing inspection times $s_i\in[1,R]$ write $\xi_i=c_i\psi$ for the first failed vectors. Identical adjacent times can be merged. The causal identity from section 5 becomes
$$
 F(s_i)=\sum_{j\le i} F(s_i-s_j)c_j.
$$
Put $\lambda=\sum_i c_i\delta_{s_i}$ on the period circle and $\widehat\lambda_n=\sum_i c_i e^{-i\omega_n s_i}$. Multiplying the identity by $\overline c_i$, summing and taking twice the real part yields

```math
 E=\sum_i|c_i|^2+\sum_n w_n|\widehat\lambda_n|^2
   =2\mathrm{Re}\,\sum_i\overline c_i F(s_i).
 \tag{7}
```

The second nonnegative term is the full Gram form. The first is the probability of at least one failed reading.

Use the periodic kernel $K(t)=F'(t)$ on $(0,p/2)$ and zero on $(-p/2,0)$, and define $`D=\|K*\lambda\|_2`$ on the circle, with $`(K*\lambda)(t)=\sum_i c_i K(t-s_i)`$. The derivative of $`F(t)-\sum_{s_j<t} F(t-s_j)c_j`$ between observations equals $`F'(t)-(K*\lambda)(t)`$ on the inspection interval since its length is below $p/2$. Its right limit after each read is zero and its next left limit is $c_i$.

Let $h=1/L$. Count the first time as long. Other indices are long if the preceding gap is at least $h$, short otherwise. Write $\delta_i$ for a short gap. By Cauchy-Schwarz on disjoint short gaps,
$$
 \sum_{\rm short}\frac{|c_i|^2}{\delta_i}
 \le C(L^2 q^2+D^2).
$$
The first line of (6) gives $\sum_{\rm long}|F(s_i)|^2\le C Lq^2$ by spacing, and $\sum_{\rm short}\delta_i|F(s_i)|^2\le Cq^2$ by integrating the decreasing envelope. Thus (7) implies
$$
 E\le C q(\sqrt{LE}+Lq+D). \tag{8}
$$

### Why dense readings do not spoil the estimate

We prove $D\le C'(\sqrt{LE}+Lq)$. All integrals use ordinary length measure. With unnormalized Fourier transform, Parseval gives
$$
 D^2=\frac1p\sum_n |\widehat K_n|^2|\widehat\lambda_n|^2 .
$$
The bounds (6) imply $|\widehat K_n|\le C$ and, for nonzero frequency, $|\widehat K_n|\le C\sqrt L/|\omega_n|$ by integration by parts. The endpoint terms vanish by evenness and periodicity of $F$. Below $J=A\sqrt L$, (6) and (7) therefore give $D_{\rm low}^2\le C_A\sqrt L E$.

For a smooth periodic test function $\phi$ use the interval of length $h$ preceding each long time and the interval of length $\delta_i$ preceding each short one. The local trace estimate $|\phi(s)|^2\le 2\ell^{-1}\int|\phi|^2+2\ell\int|\phi'|^2$ on $[s-\ell,s]$ gives

```math
 \begin{aligned}
 \sum_{\rm long}|\phi(s_i)|^2&\le2h^{-1}\|\phi\|_2^2+2h\|\phi'\|_2^2,\\
 \sum_{\rm short}\delta_i|\phi(s_i)|^2&\le2\|\phi\|_2^2+2h^2\|\phi'\|_2^2 .
 \end{aligned}
```

The intervals are disjoint except at endpoints. Combining with the short-gap bound gives, whenever $Jh\le1$,

```math
 \left|\sum_i c_i\overline{\phi(s_i)}\right|
 \le \frac{C}{J}(\sqrt{LE}+Lq+D)
       (J^2\|\phi\|_2^2+\|\phi'\|_2^2)^{1/2}.
```

Equivalently by Fourier duality the square root of $p^{-1}\sum_n|\widehat\lambda_n|^2/(J^2+\omega_n^2)$ is at most the same prefactor. This follows also by choosing the test coefficients proportional to $\widehat\lambda_n/(J^2+\omega_n^2)$ on any finite frequency set. The high-frequency bound on $\widehat K_n$ now gives
$$
 D_{\rm high}\le \frac{C_2}{A}(\sqrt{LE}+Lq+D)
$$
with $C_2$ independent of $A$. Fix $A>2C_2$, then take $L$ sufficiently large that $Jh\le1$ and (6) holds. The low part has norm at most $C_A' L^{1/4}\sqrt E$, so the $D$ term can be absorbed. Substitution into (8) yields $`\sqrt E\le C_3\sqrt L\,q`$ by solving the scalar quadratic. This controls **all finite schedules** with no minimum spacing.

Choose $L=\log(1/m)+\frac12\log\log(1/m)+C_4$ with a sufficiently large fixed constant. Then $\sqrt E\le m$ and $B\le L+4\pi$, proving (4). This is a sufficient construction for freely chosen couplings. We have not established sharp constants for the simultaneous dimension and bandwidth tradeoff.

## 7. Scope, checks and context

* The prior R304 result in *Latch* addresses one inspection, including its own timing and certainty conditions. Equation (1) reuses that argument. R124 in *Lines / Window* and the earlier *Inside-Learner / Clock* show how much longer a finite apparatus can look quiet if tested just once. R323 gives perfect repeatable results at integer ticks. Here both continuous choice of time and disturbance from previous readings enter the requirement.
* For monitored quantum recurrence see [Grünbaum and colleagues](https://arxiv.org/abs/1202.3903) and [Bourgain and colleagues on subspaces](https://arxiv.org/abs/1302.7286). Section 4 uses the classical [Dolph window](https://doi.org/10.1109/JRPROC.1946.225956) with a second taper. No priority claim is made.
* The calculation verifies the finite exclusion with rational enclosures, checks the explicit pair of readings, runs matrix trace tests, reconstructs trigonometric weights, tests the first-failure identities and compares repeated projections on schedules including tightly clustered ones. The finite periodization in the diagnostic is truncated only in the numerical check. The existence argument uses the full sum. The asymptotic estimates are written mathematics awaiting independent review. No laboratory measurements are reported.
* A detector with outputs that interact after reading, an external memory that rewrites the pointer, or a system allowed to reset or lose energy between interrogations is a different model. Supplying the correct branch, energy, local interactions and a physically realized inspector in one dynamical theory remains a further task.
