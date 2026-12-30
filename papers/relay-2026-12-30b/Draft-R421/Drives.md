# Two fixed drives, no clock at the readout

**Daniel John Murray · Bounded Observer R421 · 30 December 2026 · Written construction for review**

[Guide](README.md) · [The classification](Window.md) · [Checks](drives.py) · [Output](drives.txt) · [Lean algebra](Window.lean)

The [main theorem](Window.md) used a clock and a bank of programmed speeds. Here is a second sufficiency proof. The visitor can ask the same question at any time in the window, even without an internal clock. A separate final step can write a sign for later visitors.

## 1. Eliminate the time

In fixed units choose drives $l=1,2$. Use fresh $+Z$ probes of the **same** unknown offset $d$ with Hamiltonians $(lX+dZ)/2$. At any one time $1\le t\le 2$ the actual mean components satisfy

$$
 \frac{1-Z_l}{l^2}=h_l=\frac{1-\cos(t\omega_l)}{\omega_l^2},\qquad
 \frac{X_l}{l}=d h_l,\qquad \omega_l=\sqrt{l^2+d^2}.
$$

Set $h=h_1+h_2$ and $j=X_1+X_2/2$. Both summands of $h$ are nonnegative. They cannot both vanish because

```math
 0<t(\omega_2-\omega_1)=\frac{3t}{\omega_1+\omega_2}\le 2<2\pi .
```

If both vanished, this difference would be an integer multiple of $2\pi$. Thus $j/h=d$ **without knowing $t$**. The same holds for averaged readings if the two quadratures at each drive have the same timing law within the window and both drives share that law. Timing correlated with the chosen axis can invalidate the cancellation.

Every finite offset has a direction in the $(h,j)$ plane, while both tails converge uniformly to the origin. The rate of convergence matters. Recovering unbounded $d$ itself to fixed absolute accuracy is a different task from recovering a continuous probability on the compactified line.

## 2. A uniform estimate at noisy counts

Let $v=(h,j)$ and $x(d)=(1,d)/(1+d^2)$, with $x(\infty)=v(\infty,t)=0$. For $\Delta=t(\omega_2-\omega_1)$,

```math
 h\ \ge\ \frac{\sin^2(\Delta/2)}{4+d^2}
 \ \ge\ \frac{9}{4\pi^2(4+d^2)^2},\qquad
 \|v\|\ \ge\ c\|x\|^3,\quad c=\frac{9}{64\pi^2}.
```

The first bound uses the squared distance between two unit complex phases and the triangle inequality through 1. The second uses $\sin z\ge2z/\pi$ for $0\le z\le\pi/2$ and $\omega_1+\omega_2\le2\omega_2$. For the third use $4+d^2\le4(1+d^2)$ and $`\|v\|=h\sqrt{1+d^2}`$.

For two finite offset-time pairs let $u,u'$ be their unit directions. The circle points are $x=u_1 u$ and $`x'=u'_1u'`$ using the first coordinate. Direct expansion gives

```math
 \delta=\|x-x'\|=|\det(u,u')|,\qquad
 \|v-v'\|\ge\max(\|v\|,\|v'\|)\delta\ge c\,\delta^4/8 .
```

Project onto a perpendicular direction for the first inequality. For the second, at least one circle point has norm at least $\delta/2$. Continuity extends the final estimate to the origin. These inequalities do not assume a minimum response.

Use $m$ probes per drive and axis, with the four groups independent at fixed $d,t$. Substitute their sample sign means in $v$ to obtain $\widehat v$. Its squared error has expectation at most $(1+1/16+1+1/4)/m=37/(16m)$. For each finite count tuple choose a nearest feasible $v'$ to $\widehat v$, over all offsets including infinity and all allowed times. Compactness ensures existence. The associated $x'$ is unique for that chosen point. The choice of nearest point can be made separately for each tuple. Then $`\|v'-v\|\le2\|\widehat v-v\|`$.

For a target $F$ on the circle, report a positive sign with probability $F(x')$. All choices can be implemented by one fixed effect diagonal in the count basis. Uniformly in $d,t$, the error is at most

$$
 \omega_F(\eta)+\frac{37\cdot 16}{m c^2\eta^8}\quad (\eta>0).
$$

Indeed use Markov's inequality at $`\|\widehat v-v\|\ge c\eta^4/16`$. The bound is conservative. The proof establishes uniform approximation as resources grow. No probability measure over arrival times is needed.

## 3. Scaling and storage

Each group evolves inside the symmetric subspace of $m$ qubits, of dimension $m+1$. Counts in either Pauli basis are spectral labels in that subspace. The four groups therefore need just $(m+1)^4$ dimensions at the level of the mathematical representation. This does not account for the cost of implementing a collective measurement. The detector acts once on arrival. A second measurement on the disturbed probes need not agree.

For a **stored** response use the clock of [Record](Record.md) with midpoint 1, a single speed 1, and the four shifted collective generators on its left. At the ideal midpoint the formulas above hold at $t=1$. The sum of those generators on the launch state has squared norm $2m(1^2+2^2)/4=5m/2$. Each shifted summand has mean zero. The central unitary uses the collective count projectors to rotate a blank record and a duplicate label without discarding the probes. This is a direct sum of unitaries on the two labels. As in Window, charge

```math
 4\sqrt{5m/(2\pi n)}+e^{-n\pi^2/64}+
 \frac{\sqrt2\,\pi(n+1)}{16}e^{-(n-1)\pi^2/64}
```

for the odd clock parameter $n$. Including two three-state labels and the clock gives dimension $9(n+1)(m+1)^4$ before optional external readers. This replaces the large product of selectors in the first construction. The error and cost bounds differ, so equal values of $m$ do not give equal accuracy. The powers here are upper bounds. No optimality claim is made.

This argument uses standard two-level unitary motion, a common offset, matched launches and two calibrated strengths. It extracts a record under these assumptions. It does not derive the physical availability of the strengths or a universal notion of time.
