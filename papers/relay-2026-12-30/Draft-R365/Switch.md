# Can the clock itself supply the switch?

**R365 · An exact supremum with separate maximum link strengths**

[Constant relay theorem](ConstantRelay.md) · [Explicit clock tests](switch.py) · [Results](switch.txt)

The preceding theorem optimizes the sum of two rates. Suppose the peak strengths instead have individual limits $a/2,b/2$ in units of $\hbar$, including all clock couplings that cross the links. Arbitrary local terms are free. Use exactly the same assumptions about the fresh bit and the complete joint system as in [the relay proof](Relay.md). Here we allow arbitrarily large finite relay memory and arbitrarily strong **local** clock dynamics. Include the clock in the relay. Let $a\ge b>0$ by the reverse comparison in section 3 of [the constant proof](ConstantRelay.md). Set

$$
\omega=\sqrt{a^2+b^2},\quad\lambda=b/a,\quad
t_0=\arccos(-\lambda^2)/\omega,\qquad
t_1=t_0+\arccos(\lambda)/b .
$$

For a total duration $T$, the exact supremum of the decision bias, even over **constant** finite Hamiltonians, is

```math
G(T)=\begin{cases}
\frac{ab}{\omega^2}(1-\cos\omega T)&T\le t_0,\\
\sin(\arcsin\lambda+b(T-t_0))& t_0<T<t_1,\\
1&T\ge t_1 .
\end{cases}
```

The words “supremum” and “constant” both matter here. For unequal rates and $`t_0<T\le t_1`$ no finite constant Hamiltonian attains this supremum. Larger clocks can approach it as closely as desired. This statement holds for **peak** strengths. In the constant case both links are charged for the full duration at the norm of their coupling, including when a clock sector prevents actual transfer. A pulse turned on for part of an interval can be cheaper under an integrated cost.

### Upper bound and timed equality

Sections 4 and 5 of the constant proof give the upper bound before $t_0$ and then the arcsine bound afterwards. To attain it with switching, put $A=Z_RY_C$, $B=X_CY_L$ and start in $|z00\rangle$. Run $(a A+b B)/2$ through $t_0$, then $b B/2$ through $t_1$, then stop. Truncate at $T$. The conditional expectations of $Z_R Z_C Z_L$, $X_C Z_L$ and $X_L$, each multiplied by $(-1)^z$, obey

$$
\dot F=-aD,\qquad \dot D=aF-bY,\qquad \dot Y=bD
$$

on the first arc, as follows from the Pauli commutators. They start at $(1,0,0)$ in the order $(F,D,Y)$. At $t_0$ they reach $(0,\sqrt{1-\lambda^2},\lambda)$. With the first coupling off, the last two coordinates rotate at rate $b$. This gives $G(T)$ on the final reader. Reversing the protocol with the witness construction gives equality in the other orientation.

### Why a finite constant device misses equality on the second arc

Suppose $a>b$ and $`t_0<T\le t_1`$. Equality requires equality in the integrated speed bound for $\arcsin y$ from $t_0$ through $T$. In particular $y(t_0)=\lambda$ and the entire intervening curve must follow the sine arc. One can integrate up to any earlier point, so the singular derivative at final perfection is harmless. The coupled bound $|\dot y|\le b\sqrt{1-y^2-f^2}$ now forces $f=0$ on the open arc, first almost everywhere, then everywhere by continuity. But $f$ is the trace norm of the reduced cross operator of the two pure states on the writer. For a finite constant Hamiltonian every entry of that matrix is real analytic in time. Vanishing on an open interval forces vanishing at launch, contrary to $f(0)=1$. If the rates were interchanged, equality would give a finite reverse witness reaching the same bound, with the same contradiction.

### Approach by one autonomous finite relay

No switch is needed for $T\le t_0$. For longer intervals put a clock at $C$ initialized in the all-zero state of $N$ bits. Use the symmetric subspace, dimension $N+1$. Let the free local generator be

$$
H_c=\frac{\pi}{2T}\sum_{j=1}^{N} X_j .
$$

Under this generator alone the weight of ones at time $t$ is binomial with parameter $p(t)=\sin^2(\pi t/(2T))$. For an intended switch-off time $s\in(0,T)$ take $P_s$ to project onto weights strictly below $Np(s)$. For $s\ge T$ take identity. Use the constant generator

$$
H=H_c+\frac a2 A\otimes P_{t_0}+\frac b2 B\otimes P_{t_1}.
$$

Each projection is internal to the relay, so the terms have exactly the prescribed two-site supports and norm ceilings. The clock can become entangled with the other degrees of freedom. No assertion of an unchanged trajectory for the coupled clock is needed.

Compare with the ideal externally switched generator plus the same independent clock. Duhamel's identity bounds the vector error at $T$ by the time integral of the generator difference applied to the **ideal** trajectory. For each interior switch this is at most the link strength times the integral of the square root of the wrong-side binomial probability. That probability is at most $\exp[-2N(p(t)-p(s))^2]$ by the one-sided bounded-sum inequality. For completeness, the centered log moment generating function of a Bernoulli variable has second derivative equal to a tilted Bernoulli variance, at most $1/4$. Integrating twice yields the bound $u^2/8$, and Markov's inequality optimized over $u$ gives the stated tail.

The sine subtraction formula gives $|p(t)-p(s)|\ge c_s|t-s|/T$ for $c_s=\min(\sin(\pi s/(2T)),\cos(\pi s/(2T)))>0$. Integrating a Gaussian bounds the vector error by

```math
\frac{\sqrt\pi\,T}{2\sqrt N}\sum_{s\in\{t_0,t_1\},\,s<T}\frac{r_s}{c_s},\qquad
r_{t_0}=a,\quad r_{t_1}=b .
```

Count both switches if simultaneous. Expectation error is at most twice the vector error. This proves convergence of a sequence of finite constant devices. The local clock has spectral width $\pi N/T$ and requires a supplied aligned state. The construction exposes the resource that diverges as this particular approximation improves. It is an upper construction, with no claim that this growth rate is optimal.

For $T>t_1$, the same construction proves the supremum. It does not settle finite attainment there for unequal rates. At equal rates the simple constant three-qubit device already attains the full envelope by reducing the rates as needed.
