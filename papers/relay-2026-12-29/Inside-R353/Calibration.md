# A calibration that can fail before the science test

**R353 · Finite trials for a uniform bound on two forbidden paths**

[Paired readout](Reach.md) · [Integer checks](calibration.py) · [Sample sizes](calibration.txt)

The later source can concentrate on the worst direction in the apparatus. How can a calibration that samples a uniform mixture say anything about that direction? Count rare forbidden outcomes and pay explicitly for the dimension. On an eight-dimensional selector, 76,006 attempts in each of two settings with no forbidden outcomes suffice for the two bounds below. For the 23-hit decision alone, **38,003 in each setting suffice**.

## 1. What has to be trusted

Use the same finite unitary $U$ repeatedly and the same two projectors $P_+=P$, $P_-=I-P$ at the beginning and end. A recorded side measurement uses the map $\rho\mapsto P_a\rho P_a$ for the unnormalized branch $a$. Define

$$
A=2P-I,\qquad W=U^2,\qquad D=UAU.
$$

Calibration starts each run with an independent trusted $I/d$ on the entire active selector. Account for every hidden degree of freedom that can change its evolution. Use independent runs in both settings, fixed sample sizes and complete records. An absent readout cannot count as a clean trial. Require a justified dimension $d$ or use a known upper bound in the sample sizes. Keep the operations fixed through the later experiment, including when the selector is correlated with a signal. These assumptions exclude a device that changes behaviour upon recognizing calibration.

Read the initial and final side and measure two fractions.

* In the **uninterrupted** setting, evolve by $W$. The forbidden event is a flip, of probability $u$.
* In the **signed** setting, insert the coherent sign $A$ between waits, giving $D$. The forbidden event is returning to the initial side, of probability $v$.

The coherent sign must implement the indicated reflection. Measuring the middle instead gives another statistic considered below. The scientific test itself records the middle side.

## 2. Paying for the worst input

Write $X_a=P_{-a} W P_a$ and $Y_a=P_a D P_a$. With Frobenius norm $`\|\cdot\|_F`$,

```math
du=\sum_a\|X_a\|_F^2,\qquad dv=\sum_a\|Y_a\|_F^2 .
```

Each squared operator norm is at most its squared Frobenius norm. For a unitary the two off-diagonal blocks have equal squared Frobenius norms. Each equals the rank of $P$ minus the squared Frobenius norm of the positive diagonal block, by taking a row sum or a column sum. Thus $`\|X_a\|_F^2=du/2`$. For $D$ the two diagonal squared norms differ by $\mathrm{rank}(P_+)-\mathrm{rank}(P_-)$. If $dv<1$, the absolute integer difference is below one, forcing balanced ranks. Then $`\|Y_a\|_F^2=dv/2`$ as well.

Set $\epsilon=1/2500$ and $\tau=2\epsilon/d$. It follows that

```math
\max(u,v)\le\tau
\quad\Longrightarrow\quad
\max_a\max(\|X_a\|^2,\|Y_a\|^2)\le\epsilon.
```

The small threshold itself enforces the rank condition. If using an upper dimension bound in $\tau$, the same implication holds. Tensoring with a reference identity leaves the operator norms unchanged.

**No dimension bound.** Take $k$ two-dimensional sectors. In each, $P$ selects the first coordinate. In $k-1$ sectors let $U$ be the Hadamard matrix, so $W=I$ and $D$ exchanges the sides. In the remaining sector let $U=I$. Now $u=0,v=1/k$, but a signal restricted to the last sector encounters squared return leakage one. Every fixed sample of the two uniform-mixture tests can look arbitrarily close to perfect as $k$ grows. This example also attains the factor $d/2$ for $v$.

## 3. Why the scientific decision needs only the average

Record all three sides and retain every trial. Given initial side $a$, the amplitude for middle side $b$ and final side $c$ comes from

$$
P_c U P_b U P_a=(P_c W P_a+bP_c D P_a)/2 .
$$

In the vector with orthogonal record labels, separate the $W$ part for $c=a$ and the $bD$ part for $c=-a$ as the good component. The remaining terms form its orthogonal complement in this decomposition, since summing $b$ cancels their inner products. For a normalized input on side $a$, including any reference, the remaining squared weight is

```math
z=\tfrac12\left(\|X_a\psi\|^2+\|Y_a\psi\|^2\right)\le d(u+v)/4
```

when the ranks balance. The same bound holds by purification and averaging over initial records. Thus $u+v\le2\tau$ suffices for $z\le\epsilon$ and already implies $dv<1$. This weaker requirement need not certify both operator bounds separately. For example take $d=2$, $A=\mathrm{diag}(1,-1)$, let $X$ exchange the coordinates and put $U=A\cos\theta+X\sin\theta$. Then $U^2=I$ and $v=\cos^2(2\theta)$. Choosing $v=2\epsilon$ meets the average criterion while both signed return blocks have squared norm $2\epsilon$.

In the normalized good component the middle side is fair and independent of the signal when read in the recording basis. The two middle amplitudes agree up to sign at each pair of endpoints. Assume the trusted paired readout uses just this middle setting, with the same signal and no side channel. Under the [paired null](Reach.md) of transfer at most 36%, the hit projection has probability at most $q=4/5$ on that component. For any unit vector in the hit space its absolute overlap $r$ with the normalized good component is at most $\sqrt q$. Its overlap with the actual state is at most $r\sqrt{1-z}+\sqrt{1-r^2}\sqrt z$ by orthogonality. This is increasing up to $r=\sqrt{1-z}\ge\sqrt q$. Maximizing over the hit space proves

$$
\Pr(\mathrm{hit}\mid\mathrm{past})
\le(\sqrt{q(1-z)}+\sqrt{(1-q)z})^2
\le (\sqrt q+\sqrt{(1-q)\epsilon})^2=0.81608 .
$$

Use the bound after every history, with every attempt retained. There is no conditioning on a favourable final side. Further setting leakage, routing error or uncertainty in the paired rays would need a separate budget.

## 4. Direct count with a fixed error budget

Allocate $\alpha=1/2000$ to accepting a bad selector. Fix one of the following certification goals before sampling. Require zero forbidden events in each arm.

* **Both bounds.** Use $N=\lceil\log(\alpha)/\log(1-\tau)\rceil$ trials per arm. If either true rate exceeds $\tau$, the probability of passing both tests is at most $(1-\tau)^N\le\alpha$ because passing requires that offending arm to pass.
* **Average for the decision.** Use $\lceil N/2\rceil$ trials per arm. If $u+v>2\tau$, then $(1-u)(1-v)\le(1-(u+v)/2)^2<(1-\tau)^2$. Independent calibration runs give false acceptance at most $\alpha$.

| Selector dimension | Both bounds, each arm | Average, each arm |
|---:|---:|---:|
| 2 | 18,999 | 9,500 |
| 8 | 76,006 | 38,003 |
| 64 | 608,069 | 304,035 |

Proceed only after acceptance. Pass the scientific test only on 23 hits from 23 predeclared attempts. A conservative union bound on a false claim in the entire protocol is

$$
\alpha+0.81608^{23}<0.009830<0.01 .
$$

This bound is unconditional over calibration and science runs. It excludes the cost and any error of establishing the private frames. Repeating calibration until it passes invalidates the stated guarantee. A device just inside the specified tolerance may rarely pass a zero-event rule.

## 5. If a coherent sign is unavailable

Let $r$ be the probability of a final return with the middle side measured and both middle outcomes retained. The two middle paths sum to the $W$ amplitude and subtract to the $D$ amplitude. The parallelogram identity gives

$$
2r=1-u+v,\qquad v=2r-1+u.
$$

This trades a rare-event measurement for a small deviation near one half. One sufficient design for **both** bounds requires zero uninterrupted flips in $\lceil\log(\alpha)/\log(1-\tau/2)\rceil$ runs. Independently measure the middle on $M=256/\tau^2$ runs and require the observed return fraction at most $1/2+\tau/8$. If $\max(u,v)>\tau$, then either $u>\tau/2$ or  $r>1/2+\tau/4$. In the latter case the one-sided [Hoeffding bound](https://doi.org/10.1080/01621459.1963.10500830) limits acceptance to $\exp(-2M(\tau/8)^2)=e^{-8}<\alpha$. At the ideal $u=v=0$ the same inequality bounds rejection of the measured arm.

For the **average** goal keep the same uninterrupted test, use $M=64/\tau^2$ and require the observed return fraction at most $1/2+\tau/4$. Indeed $u+v>2\tau$ and $u\le\tau/2$ imply  $r>1/2+\tau/2$. The same tail bound applies.

At $d=8$ the first design requires 152,015 uninterrupted runs and **25.6 billion** measured runs. The second still requires 6.4 billion measured runs. These are sufficient sample sizes for these particular rules. The [script](calibration.py) verifies the direct counts by outward-rounded integer powers, the indirect cutoffs and the combined probability arithmetic. [No experimental data enter the calculation.](calibration.txt)
