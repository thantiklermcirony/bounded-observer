# One uncertain signal qubit can drive a reliable clock

**Daniel John Murray · Bounded Observer R423 · 30 December 2026 · Written result for review**

[Guide](README.md) · [Budget](Budget.md) · [Calculation](spin.py) · [Output](spin.txt)

The signal changes just one qubit. A fixed coupling turns the field on that qubit into two possible ranges of clock speeds. The clock can travel in either phase direction. Both directions give the same answer when the reader asks which half of the clock has been reached.

## Result and resources

For every integer $n\ge1$ and $J>0$, a time-independent device with a signal qubit $S$, an $(n+1)$-level clock and a flag qubit achieves

```math
 JT=6900n,\qquad
 \sup \Pr(\text{wrong flag})\le \min\{1,256 e^{-0.065n}\}.
```

The supremum includes both $|d|\le1/8$ for answer zero and $|d-1|\le1/8$ for answer one, throughout $3T/4\le t\le 9T/8$. The state is common at launch. One visitor measures one qubit. The full norm and the sum of incident term strengths per site are at most $J$. The coefficient of $d$ acts on $S$ alone. The clock dimension and the rank of that coefficient on the occupied space grow with $n$.

Thus fixed positive signal uncertainty admits exponentially small error in $JT$ even with the signal confined to one physical qubit, allowing a growing clock site. The constants are generous. This statement supplies no refinement for simultaneous shrinking of both tolerances.

## 1. A tridiagonal clock and a local record

In clock states $|j\rangle$ for $0\le j\le n$, let $L$ have zero diagonal and nearest-neighbor entries
$$
 L_{j-1,j}=L_{j,j-1}=\frac{\sqrt{j(n+1-j)}}{n},\qquad 1\le j\le n.
$$
Equivalently, identify $|j\rangle$ with the normalized uniform sum of binary strings of weight $j$ on $n$ auxiliary mathematical spins. Flipping one spin gives $L=\sum_i X_i/n$ on that symmetric space by counting edges between successive weights. Hence $`\|L\|=1`$. This is a representation of a single clock register.

Set $c=10^{-3}$. First consider, with tensor identities suppressed,
$$
 H_d=\frac J3\left[X_S+(d+cL)Z_S\right].
$$
Start the signal in $+Z$ and the clock at zero. Define the answer to be one at $j\ge\lceil n/2\rceil$. To store it locally, append a flag initialized to zero. Conjugate $H_d\otimes I$ by the unitary $W$ that flips the flag on that upper half. The launch is unchanged. In the physical Hamiltonian, only the clock hop across the threshold acquires a flag flip. At any time the flag probabilities equal the two half-clock probabilities in the original calculation. The conjugation specifies fixed matrix elements and requires no timed gate.

The terms proportional to $X_S$, $dZ_S$ and $W L Z_S W^\dagger$ have total norm sum at most $`J(1+9/8+c)/3<J`$. There are at most three sites per term. The changed term is precisely $(Jd/3)Z_S$, with no clock dependence.

## 2. Both branches of the exact evolution

Use $\tau=Jt/3$, so $1.725\le\tau c/n\le2.5875$. At spectral coordinate $z$ of $L$, write

$$
 K(z)=X_S+(d+cz)Z_S,\quad \omega(z)=\sqrt{1+(d+cz)^2},
 \qquad P_\pm(z)=\tfrac12\left(I\pm K(z)/\omega(z)\right).
$$

The propagator is the sum of two terms $e^{\mp i\tau\omega(L)}P_\pm(L)$. In each take out a scalar phase and a linear rotation. Define

$$
 \alpha=\frac{\tau c}{n}\frac{d}{\sqrt{1+d^2}},\qquad
 F_\pm(z)=P_\pm(z)
 \exp\left(\mp i\tau[\omega(z)-\omega(0)-z\omega'(0)]\right).
$$

Each term now equals $e^{\mp i\tau\omega(0)}F_\pm(L)e^{\mp i\alpha nL}$. We apply the rightmost factor first. In the spin representation it independently rotates each mathematical spin, so the clock weight is binomial with success probability $\sin^2\alpha$ for either sign.

On the lower band $|\alpha|\le 2.5875/\sqrt{65}$. On the upper band monotonicity gives

```math
 1.725\,\frac{7}{\sqrt{113}}\le \alpha
 \le 2.5875\,\frac{9}{\sqrt{145}} .
```

Thus $|\alpha|<0.44$ on the lower band and $|\alpha-\pi/2|<0.44$ on the upper. Count a one on the lower band or a zero on the upper as an individual error. Its probability is less than $\sin^2(0.44)<0.2$.

## 3. How much can the residual factor move the clock?

On the complex disk $|z|\le2$, the real part of $1+(d+cz)^2$ is at least $1-4c^2$. Take the analytic square root positive on the real axis. Then

```math
 \|P_\pm(z)\|\le\frac12\left(1+\frac{1+9/8+2c}{\sqrt{1-4c^2}}\right)<2,
 \qquad |\omega''(z)|=\left|\frac{c^2}{\omega(z)^3}\right|<1.01c^2 .
```

Taylor's remainder along the segment from zero is bounded by $2.02c^2$. Multiplication by $\tau$ costs at most $2.5875\cdot 2.02 c n<0.006n$. Consequently $`\|F_\pm(z)\|\le2e^{0.006n}`$ on the disk.

Cauchy's coefficient estimate at radius two bounds the degree $k$ matrix coefficient by $2e^{0.006n}2^{-k}$. For the Taylor polynomial $G_\pm$ through degree $m=\lfloor n/8\rfloor$, summing and using $`\|L\|=1`$ gives

```math
 \|G_\pm(L)\|\le4e^{0.006n},\qquad
 \|F_\pm(L)-G_\pm(L)\|
 \le 2e^{0.006n}2^{-m}\le4e^{-0.080n}.
```

A degree $m$ polynomial moves weight by at most $m$ since $L$ is tridiagonal. Only weight components with at least $3n/8$ individual errors before $G_\pm$ can reach a wrong half after it. Tie conventions obey this bound for odd and even $n$. For the binomial error count $B$,
$$
 \Pr(B\ge 3n/8)\le 2^{-3n/8}\mathbb E 2^B
 \le (1.2/2^{3/8})^n.
$$
The norm on those components is the square root of that probability. Projecting one branch onto the wrong half therefore gives norm at most
$$
 4e^{0.006n}(1.2/2^{3/8})^{n/2}+4e^{-0.080n}
 \le 8e^{-0.0325n}.
$$
Add the two amplitudes by the triangle inequality, then square. This proves the stated error bound without discarding interference.

## 4. Rank, physical sites and checks

The common occupied invariant space is $W$ applied to the signal and clock with the flag fixed at zero. To see minimality before this conjugation, invariance under $H_0,H_1$ implies invariance under $Z_S$ by subtraction. Commuting with $H_0$ gives $Y_S$, hence also $X_S$ by multiplication. Subtracting $X_S$ and multiplying by $Z_S$ then gives $L$ up to a nonzero factor. Starting at $|0\rangle$, its powers span the whole clock because every successive link is nonzero. Both signal components are accessible. Thus the space has dimension $2(n+1)$. The signal coefficient there has eigenvalues $\pm J/3$, each with multiplicity $n+1$. Even after subtracting a scalar its rank is at least $n+1$.

If the symmetric representation is implemented literally as $n$ qubits, the drift before flag conjugation uses a star of two-site couplings with total strength $Jc/3$. Reading majority is then an extended operation. The three-site implementation above pays for a growing clock level count. See [Relay](Relay.md) for spatial separation and [Wall](Wall.md) for bounded local dimensions. These constructions need no fixed occupied rank.

The [NumPy check](spin.py) propagates both energy branches and compares the full complex state with a separately assembled $4(n+1)$-dimensional signal-clock-flag Hamiltonian in 126 cases. It also samples both bands and the time window. Wrong probabilities are sums over the wrong sector, avoiding subtraction from one. Tiny numerical values are grouped in the [transcript](spin.txt). The grid illustrates the behavior. The uniform claim rests on the analytic bound. No empirical or formal verification is claimed.
