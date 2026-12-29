# Can a binary reading force a rotating qubit?

**Bounded Observer · R375 · Written proof, exact limits and a finite test**

[Paper](Carry.pdf) · [Operator checks](signs.py) · [Results](signs.txt) · [Proof of the final algebra step](Spin.md)

## 1. Seven questions with the same detector

The physical assumptions matter. Let the complete finite system, including any retained memory, have a time-homogeneous, norm-continuous semigroup $\Phi_t$ of unital completely positive maps on observables, with generator $D$. Its Schrödinger dual preserves trace. This includes Hamiltonian motion and allows dissipation. We work with one sharp binary observable $A=A^\dagger$, $A^2=I$. Identical readings have the Lüders update, so with $P=(I+A)/2$, $Q=I-P$ the signed update is $PXP-QXQ=J(A,X)=(AX+XA)/2$. Delays are independently drawn, with no side information or extra disturbance. All records are kept. Take the first mean interval as the unit of time. Define

```math
R_r=\int_0^\infty r e^{-rt}\Phi_t\,dt=(I-D/r)^{-1},
\quad R=R_1,\quad S=R_2.
```

In setting $(i,j)$ wait for $i$ successive events at rate two, read, wait for $j$ events at rate one, read again. Zero events means read immediately. The mean product of the two signs is the expectation of $C_{ij}=S^i J(A,R^j A)$. Use the same input ensemble for every setting. Choosing the setting independently after preparation suffices. The observed score is the expectation of

$$
F=I+4(C_{02}-C_{01})+2C_{31}-4C_{21}+4C_{11}+2C_{22}-4C_{12}.
$$

**Theorem.** $F$ is positive semidefinite. With a full-rank input, zero score is equivalent to a rotating qubit algebra at angular frequency one on which the dynamics is an automorphism. With the random preparation in section 3 this equivalence holds on the entire reachable support from an arbitrary starting state. A spectator can dissipate freely. The conclusion concerns this algebra and this reading. The dynamics outside that algebra need not be a rotation.

At stationarity only two settings are needed. Write $c_j$ for the mean product with $j$ rate-one events between the reads. The score simplifies to $1+2(c_2-c_1)$. Thus $c_1-c_2\le 1/2$, and the endpoint has $c_1=1/2,c_2=0$. A single correlation alone is not the test.

## 2. Where the positivity comes from

For Hermitian $X$ put
$$
\Gamma(X)=D(X^2)-D(X)X-XD(X).
$$
This is positive semidefinite by the derivative at zero of $\Phi_t(X^2)-\Phi_t(X)^2\succeq0$. The latter is the Schwarz inequality for a unital completely positive map, obtained by applying the map entrywise to the positive block matrix with rows $(X^2,X),(X,I)$ and taking a Schur complement. For complex $X$ the same proof uses $X^\dagger X$.

Write $B=R A,\ C=R^2 A,\ Y=A-2B+2C$. Introduce the real signed weight and its remaining effect at time $t$,

```math
a(t)=2(t-1)e^{-t},\qquad
Z(t)=\int_t^\infty a(s)\Phi_{s-t} A\,ds
=2e^{-t}\big((t-1)B+C\big).
```

Then $Z'=-aA-DZ$, so
$$
\frac{d}{dt}\Phi_t(Z^2)=\Phi_t\big(\Gamma(Z)-2aJ(A,Z)\big).
$$
The upper endpoint vanishes by the exponential bound. Integration and $A^2=I$ give

```math
\boxed{\quad F=Y^2+\int_0^\infty\Phi_t\big(\Gamma(Z(t))\big)\,dt .\quad}
```

Indeed the cross term $`\{A,Z(0)\}`$ gives the two immediate settings. The integral of $2aJ(A,Z)$ has weights $8e^{-2t}(t-1)^2$ and $8e^{-2t}(t-1)$ on $J(A,B)$ and $J(A,C)$ respectively. Integrating powers of $t$ gives the stated five delayed settings, using the densities $2^i t^{i-1}e^{-2t}/(i-1)!$ for $i=1,2,3$.

For a faithful state zero forces $Y=0$ and every positive integrand zero. Each finite $\Phi_t=e^{tD}$ is linearly invertible, though its inverse need not preserve positivity. Hence $\Gamma(Z(t))=0$ for every $t$. The complex sesquilinear defect
$$
\Gamma(X,W)=D(X^\dagger W)-D(X^\dagger)W-X^\dagger D(W)
$$
has positive diagonal. Applying each state to it gives scalar Cauchy–Schwarz. A zero diagonal at $X$ therefore makes all cross terms with $X$ vanish as operators. Thus the two independent combinations of $B,C$ obtained at $t=0,1$ imply the product rule with either $B$ or $C$ on either side of any operator.

Since $DI=0$ by unitality, $DB=B-A$ and $DC=C-B$, $Y=0$ gives $`DA=2C=:Z_*`$ and $`DZ_*=-A`$. Differentiating $A^2=I$ gives $`AZ_*+Z_*A=0`$. Differentiating this identity gives $`Z_*^2=I`$. The [Lean check](Spin.lean) treats this algebraic deduction under the indicated product identities. The generated algebra obeys the product rule, by iteration on words, and is invariant. Equivalently $`\Phi_t A=A\cos t+Z_*\sin t`$ and the corresponding rotated $`Z_*`$ are sharp for all times, so they lie in the multiplicative domain of each $\Phi_t$.

The two involutions are Pauli matrices with common spectator multiplicity. In fact $`Z_*`$ maps the two eigenspaces of $A$ unitarily onto each other. Transport a basis of the plus space to the minus space. In those bases $A$ is the diagonal Pauli matrix and $`Z_*`$ the exchange matrix, each tensored with identity. Conversely these relations and rotation give the stated correlations by compression on either eigenspace of $A$. The score is zero.

For any previous record ending in sign $x$, the next sign $y$ after time $t$ has conditional probability $(1+xy\cos t)/2$ regardless of the spectator. For $j$ events of rate $r$ replace $\cos t$ by $\mathrm{Re}(r/(r-i))^j$, with $i$ here the imaginary unit. Together with the first sign law this fixes every sequence of such readings, including adaptive delays. It does not determine the first sign bias of an unknown launch.

## 3. How to remove the faithful preparation

Before selecting a setting, draw a nonnegative integer $N$ with geometric law $\Pr(N=n)=2^{-n-1}$. Repeat $N$ times an independent fair choice of a bare exponential wait or a reading with its sign ignored for the score. Keep the records. Optionally finish with one more independent exponential wait, at rate $1/10$ for section 4. Do not give the measured system access to the instruction list except through the specified operations.

The averaged input after the repetitions is a positive mixture with support equal to the span of the supports after every finite sequence of the two operations. This span contains the initial support. It is invariant under both reading projections and every Kraus operator of each $`\Phi_{t*}`$. To verify this, test a vector orthogonal to the span. Each nonnegative contribution to the averaged output weight there must vanish. For the bare wait the integral has strictly positive density and continuous integrand, so this holds separately at each $t$. The extra final wait preserves the same support by continuity at zero. The support is exactly the minimal subspace closed under the allowed evolutions and readings from that launch.

Restrict the Schrödinger dynamics to states on this support. It remains a completely positive trace-preserving semigroup. Its dual on the smaller matrix space is unital. The reading projections reduce the space. All records from the original launch are therefore covered by the faithful version of the proof on the restricted system. This protocol has finite expected length with unbounded possible length. Truncating it changes the exact guarantee. An invariant support disjoint from the launch remains undetectable.

## 4. A strict gap for noninvasive classical records

In the comparison class a single measurable sign path $`x(t)\in\{-1,1\}`$ exists independently of which times will be read. The observations do not change the later signs. Time dependence and classical memory are unrestricted. We assume the clocks and settings used for the test are independent of that path. The final warm-up wait in section 3 is used here.

For a fixed path define $b(t),c(t)$ by averaging the future $x$ with one and two rate-one waits. Write $e=x-2b+2c$. Conditional on a final warm-up duration $s$, the seven-setting score averaged over the other waits is $e(s)^2$. This follows by expanding the square of $`x(s)+\int_0^\infty a(u)x(s+u)\,du`$, splitting the double integral into its two time orders and using the densities in section 2. In particular the final average is the squared norm in $L^2(\lambda e^{-\lambda s}ds)$ with $\lambda=1/10$.

Here is a lower bound independent of the path. Put $y=2c$. The absolutely continuous representatives obey $b'=b-x,\ c'=c-b$, so $y'=e-x$ and $y''+y=2e$ almost everywhere. For $h=\pi/3$ put $\Delta x(s)=x(s+2h)-x(s+h)+x(s)$. The three signs imply $|\Delta x|\ge1$. Solving the forced oscillator over two adjacent intervals, or differentiating its sine integral, gives

```math
\Delta x(s)=\Delta e(s)+2\int_0^h\cos u\, e(s+u)\,du
-2\int_h^{2h}\cos(2h-u)\,e(s+u)\,du.
```

The homogeneous part cancels since $2\cos h=1$. A forward shift by $u$ has weighted norm at most $\exp(\lambda u/2)$. Taking norms and using the triangle inequality gives $`1\le(3+2\sqrt3)e^{\lambda h}\|e\|`$. Thus after the specified warm-up every such classical model has
$$
\mathbb E F\ \ge\ \frac{e^{-\pi/15}}{(3+2\sqrt3)^2}>0.0194 .
$$
Averaging over other randomness preserves the inequality. A classical device that reacts to being read need not obey it. The integrals here concern independent ensembles or settings randomized after an arbitrary common history. The calculation does not assign a joint classical trajectory to an actual quantum system.

## 5. A simpler finite comparison

For a test with larger separation use three schedules, each with two independent rate-two gaps. Choose uniformly which one of the three possible times to skip. Record the sign product for adjacent readings and its negative for the two ends. All time slots, including the skipped one, are allowed to pass. No information about which slot was skipped reaches a noninvasive sign path. This is the three-time Leggett–Garg comparison with a specified distribution of waits.

For any fixed three signs $a,b,c$, $ab+bc-ac\le1$. The classical conditional mean of the random score is therefore at most $1/3$. The forced qubit has mean $(4/5+4/5-12/25)/3=28/75$ for every incoming state. Classify towards the latter when the average is above $53/150$. With 24,000 fresh schedule draws either one-sided error is bounded by
$$
\exp\big(-24000(1/50)^2/2\big)<0.00824 .
$$
This follows by the conditional bounded-score exponential inequality on $[-1,1]$. No independence of the hidden states across trials is required. The classical bound requires the path to be independent of the **current** schedule and gaps given the past. The qubit bound requires the specified dynamics, timing and Lüders update. Failure of either family is possible. Winning this test alone does not certify the operator identity.

## 6. A useful error statement at stationarity

There is a dimension-independent consequence of a small stationary score $f=1+2(c_2-c_1)$, even with a dissipative generator and only the binary reading. Use $`\|X\|^2=\mathrm{Tr}\,\rho X^\dagger X`$ for an invariant state $\rho$. By Schwarz and invariance, $\Phi_t$ is contractive. The identity gives $`\|Y\|\le\sqrt f`$. Set $y(t)=2\Phi_t C$, $e(t)=\Phi_t Y$ and $x(t)=\Phi_t A$. As in section 4, $y'=e-x,\ y''+y=2e$. The solution yields

```math
x(t)=x(0)\cos t+y(0)\sin t+e(t)-e(0)\cos t
-2\int_0^t\cos(t-s)e(s)\,ds.
```

Taking the real inner product with $A$ gives
$$
|c(t)-\cos t|\ \le\ 2|c_2|+(2+2t)\sqrt f ,
$$
where $c(t)$ uses the definite gap $t$ and $c_2$ uses two exponential gaps. This compares correlations, not Hilbert-space dimensions. For noisy data use simultaneous confidence limits on $c_1,c_2$ and the resulting upper bound on $f$. The bound weakens at long times. Without stationarity the two-setting simplification is unjustified.

[Seven-setting checks](signs.txt) · [Shorter sign bound](Bell.md) · [Known temporal self-testing work](https://arxiv.org/abs/2012.07593) · [Leggett–Garg inequalities and the role of noninvasiveness](https://arxiv.org/abs/1508.02271). Here the tested assumption concerns the continuous dynamics of a specified sharp reading. We have not obtained quantum mechanics from boundedness alone or established priority.
