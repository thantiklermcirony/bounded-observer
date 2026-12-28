# Can a system choose how to test itself?

**Daniel John Murray · Bounded Observer R353 · 29 December 2026 · Ongoing research**

## 1. Two versions of the same experiment

Ask which side of a partition a signal occupies. Let it move twice by the same rule. Read its final side. In a second run read the middle side as well. How much more often can the signal end on the opposite side because we made that extra record?

**At most fifty percentage points.** In a finite unitary model, attaining the maximum on a preparation that covers the whole device forces an exact two-state subsystem. Each step acts there as a Hadamard gate. The rest of the device can have an arbitrary unitary motion of its own.

There is a practical consequence. The middle answer is then a fair choice even given the starting and final sides and the rest of the measured system. It can select a test on a signal that shares a past with this apparatus.

The assumptions include sharp readings, identical steps and protected records. The construction does not establish that all systems pass the test. Some familiar graph motions necessarily fail it.

## 2. What the two readings measure

Use a nonzero finite complex Hilbert space. Write $A=2P-I$ for the sign of an orthogonal projection, $P_a=(I+aA)/2$ for $a=\pm1$, and $U$ for one unitary tick. Reading a side uses exactly the branch $P_a$, with no extra operation inside that side. Initial and final readings are always made.

Write $u$ for the chance of a change with the middle unread, $m$ with it read, and $v$ for the chance of a **return** if the sign $A$ is applied instead. Put $W=U^2$ and $D=UAU$. For a given initial side $a$ and final side $c$ the two recorded paths have amplitudes

$$
K_b=P_c U P_b U P_a=(P_c W P_a+bP_c D P_a)/2 .
$$

Add their squared lengths at $c=-a$. The cross terms cancel. Sum over the initial readings and average in the same input state throughout. Because $D$ is unitary,

$$
2m=u+1-v,\qquad \Delta=m-u=\tfrac12-\tfrac12(u+v).
$$

**Only two settings are needed.** The signed run is optional. It gives a direct way to count rare errors, or an independent check of the identity.

For example, a device with $u=0.01$ and $v=0.03$ gives $m=0.49$. Recording raises the change rate by 48 points. Both errors count against the maximum. Swapping their values changes the measured change rate but leaves the increase the same.

## 3. A two-state system forced by the data

Suppose the input density matrix is positive definite. A zero probability for a branch $K$ forces $K=0$, since $K\sqrt\rho$ has zero Hilbert--Schmidt norm and $\sqrt\rho$ is invertible. Equality $\Delta=1/2$ therefore means that $W$ preserves both sides and $D$ interchanges them.

Set $`B=U^*AU`$. Since $D=WB$, these facts give

```math
[A,W]=0,\qquad AB=-BA,\qquad U^*BU=A.
```

The Hermitian involution $B$ takes each side unitarily to the other. Choose a basis on the positive side and its image under $B$ on the negative side. Then $A=Z\otimes I$ and $B=X\otimes I$, where $Z$ is the sign and $X$ the interchange of two coordinates.

Both $U$ and $(A+B)/\sqrt2$ exchange $A,B$ by conjugation. Their product commutes with both. A matrix commuting with $Z$ has zero off-diagonal blocks. Commuting also with $X$ makes its diagonal blocks equal. Hence, for some unitary $V$,

```math
U=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}\otimes V .
```

Conversely this form gives $u=v=0$. No angle, dimension or division into two factors was specified in advance.

A hidden sector can spoil the inference. Add a separate sector on which both ticks do nothing. A calibration confined to the first sector still passes perfectly. An input confined to the second gives a predictable middle answer.

## 4. What the rest of the world can tell

For fixed endpoints, equality makes the two middle maps either equal or negatives of each other. At a return only the $W$ term survives. At a change only the $D$ term survives. In either case

```math
(K_+\otimes I)\rho(K_+\otimes I)^*
=(K_-\otimes I)\rho(K_-\otimes I)^* .
```

This holds for every input, including a signal entangled with a reference. The maps include their probabilities. On every endpoint pair that occurs, either middle answer has probability one half and the same residual state. The endpoint records are part of this claim. Selecting favourable endpoints is unnecessary.

**Can the choice register itself start correlated?** Let a two-state pointer interchange its coordinates on the negative middle side. In its symmetric and antisymmetric basis the joint motion is $W\otimes G_++D\otimes G_-$, where $G_\pm$ project on $(1,\pm1)/\sqrt2$. After reading the endpoints only one rank-one pointer direction survives. Reading its original coordinates gives a fair bit even from an arbitrary joint input.

This still uses the endpoint records. Copying the setting into a system allowed to prepare the tested signal would defeat the experiment.

Measuring the pointer consumes its prepared direction. A full account must include the recording interaction and the cost of keeping the endpoints. This procedure does not create a supply of blank memory in a closed apparatus.

## 5. A test one observer can give another

In R352 two calibrated detectors each name a direction for the same proposed signal. Let their absolute overlap be $c$. A corresponding transfer with a perfect reference succeeds with probability $c^2$. Before delivery, fix which pair of directions will be used. Once the signal is committed, the middle bit selects one detector. Count a hit on its named direction.

For a fair bit independent of that signal, the hit probability is bounded by the largest eigenvalue of the mean of the two projectors. Their two-column Gram matrix has eigenvalues $1\pm c$. Thus

$$
c^2\le 0.36\quad\Longrightarrow\quad q=(1+c)/2\le 0.8 .
$$

Apply this after every previous history. The chance of 23 hits out of 23 is at most $0.8^{23}$, about $0.59$ percent. The extra trials allow for calibration error. The signal source may adapt to past answers. It must have no access to the present choice before commitment.

If the source already holds a copy of the answer it can send the desired direction every time, even for orthogonal detectors. All setting frequencies can look perfect. That is why conditional independence matters.

A failed test has several explanations. Even if the two detectors agree, a source pointing away from both can fail on every trial. Count all attempts and use a source with a declared target when testing for real transfer.

## 6. The experiment need not be perfect

Write $d$ for the selector dimension. Calibrate on the uniform mixture in two independent fixed samples. Count changes in the uninterrupted run and returns in the signed run. With $d=8$ require zero forbidden events in each of 38,003 trials per setting.

**What the count buys.** If $u+v>0.0002$, the chance of passing is at most $(1-0.0001)^{76006}<0.0005$. Otherwise the two sides have equal ranks. Indeed their rank difference has magnitude at most $dv<1$ by comparing the two diagonal blocks of $D$. Opposite off-diagonal blocks of $W$ have equal squared matrix lengths. So do the diagonal blocks of $D$ once ranks balance.

For an ordinary middle record, the total weight in the two wrong pointer directions is at most $d(u+v)/4\le 0.0004$ for any later input. Section 3 of the calibration note derives this bound. Projecting onto a hit then gives at most

$$
(\sqrt{0.8}+\sqrt{0.2}\cdot0.02)^2=0.81608.
$$

The combined chance of clearing calibration and falsely passing the transfer test is below $0.983$ percent under the assumptions. This calculation needs stable operations, complete records, a trusted dimension and exact detector calibration.

## 7. A physical distinction between finite motions

Take a wave moving between $n$ sites and $b$ bonds, with only site-to-bond couplings. The grade sign $\Gamma$ changes sign between the two lists. Suppose the side test respects these lists. Reversing the sign of the generator by $\Gamma$ makes $T=\Gamma U$ a Hermitian involution. Its integer trace varies continuously with time, so it remains $n-b$.

Intersect the larger eigenspace of $T$ with each side. The two intersections together have dimension at least $|n-b|$. On those directions $Ux=\pm\Gamma x$ stays on the same side. The middle answer is certain. Consequently on the uniform mixture

$$
\Delta\le \tfrac12-\frac{|n-b|}{2(n+b)} .
$$

A tree always misses. Restricted preparations can still work. Equal counts alone do not guarantee success.

A different motion passes on every input. Use adjacency as the generator on two layers linked by a matching. One layer is a four-by-four complete bipartite graph with its matching removed. The other contains only that matching. At time $\pi/(2\sqrt2)$ the two forbidden probabilities vanish. The graph note proves minimal size within the commuting two-layer class.

## 8. What this adds to the programme

The bounded observer has to pay for its own experimental choices. Here one can infer a precise internal operation from the effect of making one extra record. The proof also identifies a physical obstruction and the preparation needed to detect it.

**Where the mathematics begins.** The programme's finite law supplies a trace representation of operations. Sharp instruments, a fixed tick and the observed disturbance are additional premises. The conclusions are conditional predictions within finite quantum theory. We report no laboratory data. Nothing here selects a unique dynamics for nature or identifies a subjective experience.

**What remains to test.** A clock, a register for the endpoints and a way of protecting the setting are still supplied. A useful next experiment would construct these contacts under the same fixed motion, measure the full cost in retained records and test the prediction on signals excluded from calibration.

[1] For gate certification see [van Dam and colleagues](https://arxiv.org/abs/quant-ph/9904108). For agreement histories see [Marriott and Watrous](https://arxiv.org/abs/cs/0506068), Section 3. For temporal measurement certification see [Das and colleagues](https://arxiv.org/abs/2110.01041). The accompanying notes distinguish those precedents from the calculation here.
