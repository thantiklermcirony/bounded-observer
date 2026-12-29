# Several frequencies, an exact obstruction and a direction of time

**Daniel John Murray · Bounded Observer R397 · Sufficient condition and counterexamples**

[General test](Order.md) · [Representation and interrupted records](Spectrum.md) · [Calculation](tones.py) · [Log](tones.txt)

The reconstruction survives some departures from the common oscillation in [Pair](Pair.md). This paper gives a sufficient frequency condition, the first point at which that guarantee can fail, and a reason to compare selective reads with complete records.

## 1. When the shape of the frequency lists suffices

Assume commuting binary questions and no direct double reversals, that is $[\dot Q_i(0),Q_j(0)]=0$ for $i\ne j$. Equivalently the probability for simultaneous changes under a tracial preparation has zero quadratic coefficient at the origin for each pair, by the short-time expansion in [Pair](Pair.md). Let $S_i$ be the signed real frequencies with nonzero coefficients in $Q_i(t)$, including zero only if present. These are visible in the complete tracial autocorrelation since the weights are squared norms.

Suppose for each ordered pair $i,j$, including $i=j$, every nonzero number has **at most two ordered decompositions** as $x+y$ with $x\in S_i,y\in S_j$. Then condition (C) of [Order](Order.md) follows. This is a sufficient test. Resonant systems can also pass (C). All individual lists contained in $`\{0,\pm\omega_i\}`$ with one positive frequency per label satisfy this count even if the frequencies differ. In that case a nonzero sum could have three decompositions only if the two three-point lists were reflected translates about that sum, which forces zero sum.

**Proof.** Lift and write $a_i(t)=\sum_x e^{ixt}A_{ix}$. At every time

```math
 \{a_i(t),a_j(t)\}=2\delta_{ij} I,\qquad \{a_i(t),\dot a_j(t)\}=0 .
```

The latter follows from no direct double reversals and, for equal labels, differentiating a square. For a nonzero sum $z$ these equations give

```math
 \sum_{x+y=z}\{A_{ix},A_{jy}\}=0,\qquad
 \sum_{x+y=z}y\{A_{ix},A_{jy}\}=0 .
```

With at most two distinct $y$ all terms vanish. For sum zero, put $`B_x=\{A_{ix},A_{j,-x}\}/2`$, allowing absent terms to be zero. Then $\sum_x B_x=\delta_{ij}I$ and $\sum_x x B_x=0$. Each $B_x$ commutes with $A_{kh}$ unless $h=\pm x$, by moving the letter through two factors. Commuting the two sums with $A_{kh}$ therefore isolates the sum and difference of the two remaining commutators if $h\ne0$, killing both. For $h=0$ the first identity suffices. This proves (C).

One consequence is that labels sharing no nonzero frequency have identically zero off-diagonal overlap, since only a constant could remain and they are orthogonal initially. A connected component with one nonzero frequency per label must share its frequency. This does not force all components to have the same frequency or equal stationary weights.

## 2. Why three terms are different

For any representation in [Spectrum](Spectrum.md), ask one sign at times $0,t,2t$. Discard the middle outcome. In each block the mean product of the first and last signs is $G_{ii}(t)^2$ by independent successive changes. Every mixture therefore predicts a **nonnegative** result. This gives a simple falsification test without knowing any block weights.

For a sign with $Q(2t)=-Q(0)$, direct Lüders calculation instead gives outer correlation $-\tau(K^2)$ on a tracial input, with $`K=\{Q(0),Q(t)\}/2`$ and $\tau$ normalized trace. Indeed the effect for the outer product is $-K^2$ by expanding the intermediate dephasing. Two models at the next decomposition count give a strict contradiction.

**Six dimensions.** Take

```math
 H=\mathrm{diag}(0,2,4,1,3,-1),\quad
 Q=\begin{pmatrix}0&U\\ U^{\mathsf T}&0\end{pmatrix},\quad
 U=\begin{pmatrix}
 1/2&-1/2&1/\sqrt2\\
 1/2&-1/2&-1/\sqrt2\\
 1/\sqrt2&1/\sqrt2&0
 \end{pmatrix}.
```

The orthogonal $U$ makes $Q$ a sign. The simple energy spectrum and connected support of the entries of $Q$ leave a scalar commutant. Dimension six is already impossible for one irreducible block of (2) in Spectrum. The frequencies are exactly $`\{\pm1,\pm3\}`$, with three ordered decompositions at $2$ and $-2$. The return curve is $(7\cos t+5\cos3t)/12$. At $t=\pi/2$ put $D=\mathrm{diag}(1,-1,1)$ and $M=2vv^{\mathsf T}-I$ for the first column $v$ of $U$. The upper block of $K$ is $\mathrm i(MD-DM)/2$. Its squared trace in the sense $\mathrm{Tr}(K_{\rm upper}^2)$ is $3/2$, and the lower block contributes equally since $K$ commutes with $Q$. Thus the outer correlation is $-1/2$.

**Two coupled questions.** Take
$$
 H=-X_1/2+(-X_2+X_1Z_2)/\sqrt2,\qquad Q_1=Z_1,\quad Q_2=Z_2 .
$$
There is no direct double reversal. The joint answer spaces are one-dimensional and the nonzero single flips connect them. In the $X_1=\pm1$ sectors the generators on the second coordinate are $\mp I/2+(-X_2\pm Z_2)/\sqrt2$. The two unit Pauli axes are orthogonal. The normalized trace of the relative propagator has real part $\cos^3 t$, giving the first return. The second return is $\cos^2 t$. Thus the frequency lists are $`\{\pm1,\pm3\}`$ and $`\{0,\pm2\}`$, with maximum nonzero sum count three.

At $t=\pi/2$ the relative propagator is a Hermitian sign, since the product of the orthogonal axes is anti-Hermitian and the relative scalar phase is $\pm i$. Hence $Q_1(t)$ commutes with $Q_1(0)$, $K^2=I$ and $Q_1(2t)=-Q_1(0)$. The outside answers are always opposite. The contradiction concerns a quadratic realization with the specified questions. Energy spacings alone would miss it.

## 3. A direction invisible in complete change records

Let $J$ be real skew-symmetric of operator norm one. Choose
$$
 G(t)=\frac{4\cos t+\cos4t}{5}I+\frac{4\sin t-\sin4t}{5}J .
$$
In (1) of Spectrum use $C_1=2(I-\mathrm i J)/5$ and $C_4=(I+\mathrm i J)/10$, their conjugates at negative frequencies and zero elsewhere. These are positive semidefinite and sum to identity. Also $G'(0)=0$, giving no direct double reversal in this construction. The frequencies $\pm1,\pm4$ meet the two-decomposition test.

For two labels take $J_{12}=1$. At $t=\pi/2$ the inclusion kernel is $0.4(I-J)$. Each sign changes with probability 0.4 and both change with probability 0.32. Their covariance is positive, 0.16. The two complex eigenvalues of the kernel are $0.4\pm0.4\mathrm i$.

For three labels take $J_{12}=J_{23}=J_{31}=1/\sqrt3$ and compare with $-J$. The two kernels are transposes and all joint change laws agree at every delay. A vertex convention cannot change the sign of a triangle product. Both positive-frequency coefficients have rank two, so $R=8$ and the physical block has dimension 32.

Set $a=\pi/3$. Read label 1 at times zero and $3a$. Optionally read 2 at $a$ and 3 at $2a$. For the four possible schedules let $c_S$ denote the outer product mean, with $S$ the set of intermediate labels read. Equation (3) of Spectrum gives

```math
 c_\varnothing-c_{\{2\}}-c_{\{3\}}+c_{\{2,3\}}
 = G_{12}(a)G_{23}(a)G_{31}(a)=\pm1/8 .
```

There is a separate check with one schedule. Read the pairs $(1,2),(1,3),(2,3)$ in that order, separated by equal delays $a$. The product of all six answers has mean $-0.03$ for $J$ and $0.12$ for $-J$. These last two values are direct [matrix calculations](tones.py) of the six signed Lüders maps, checking the effect against a scalar on the entire input space.

The direction here is a distinction between two possible finite dynamics, accessible through which intermediate questions are asked. It supplies no general thermodynamic arrow of time. The examples are exact idealizations and their [numerical replay](tones.txt) uses floating point.
