# A blank memory and a fresh bit

**Daniel John Murray · Bounded Observer R398 · 30 December 2026**

[R397 coupled source](../Draft-R397/Tones.md) · [Class being tested](../Draft-R397/Order.md) · [Algebra](Challenge.lean) · [Calculation](challenge.py) · [Replay](challenge.txt)

Can one physical sign store a bit written by applying a phase to a different sign? The simple motion in R397 puts an exact limit on this task, even if the observer has a very large hidden memory. A four-dimensional system outside that class writes the bit perfectly and can keep returning it after the input has been replaced. The test distinguishes a class of descriptions of the measured signs. Both sides obey quantum mechanics.

## 1. A test with one measurement per trial

Two commuting Hermitian signs $A,V$ are available at launch. The memory is $A$, the input operation is the unitary $V$, and the free generator is $H$. A sign is a Hermitian matrix squaring to identity. The unitary $V$ reverses the phase on its negative eigenspace. An unread measurement of $V$ would be a different operation.

Let the system prepare any state. After preparation, privately toss a fair coin to select one of two branches.

* **Blank.** Read $A$ immediately and score one if the answer is $+1$.
* **Write.** Choose a fresh fair bit $`b\in\{+1,-1\}`$. Apply identity for $+1$ and $V$ for $-1$. Wait a predetermined time $t$. Read $A$ and score one if the answer is $-b$.

Write $p$ for blank success, $q$ for mean write success and $S=(p+q)/2$. The choice and bit are independent of everything at launch. Both write branches use the same motion, delay and readout. There is no other path by which the challenge can get to the memory. These are trusted operations. The choice of reading convention $-b$ is fixed before testing.

For every R397 model satisfying condition (C) with these signs,

```math
 \boxed{(2p-1)^2+(2q-1)^2\le 1,\qquad S\le S_*=(2+\sqrt2)/4.} \tag{1}
```

This is sharp. It needs no dimension bound, no maximally mixed input, no assumption about equal frequencies and no access to unobserved sectors. A state with $p=1$ gives $q=1/2$. If the blank error is at most $\eta\le1/2$ then $q\le1/2+\sqrt{\eta(1-\eta)}$.

## 2. Proof and a quantitative obstruction

Use $X=A(t)=e^{itH}Ae^{-itH}$ in this section. Set
$$
 D=(VXV-X)/2,\qquad E=(VXV+X)/2 .
$$
With $\langle B\rangle=\mathrm{Tr}(\rho B)$, the scores satisfy $2p-1=\langle A\rangle$ and $2q-1=\langle D\rangle$. Sum and difference squares give $D^2+E^2=I$. In particular $D^2\le I$.

Only the following fragment of (C) is needed. The same-label anticommutator $`\{A,X\}`$ commutes with $V$. Since $A$ also commutes with $V$,

```math
 2\{A,D\}=V\{A,X\}V-\{A,X\}=0 .
```

For real $u,v$, $(uA+vD)^2=u^2 I+v^2 D^2\le(u^2+v^2)I$. Its mean squared is bounded above by its mean square. Put $u=\langle A\rangle$, $v=\langle D\rangle$ to obtain $(u^2+v^2)^2\le u^2+v^2$. This proves the disk in (1). The largest sum of the two coordinates in that disk is $\sqrt2$.

A large score also bounds the failure of centrality directly. Without (C), $`(A+D)^2\le(2+\|\{A,D\}\|)I`$. In operator norm this gives

```math
 \|[V,\{A,X\}]\|\ \ge\ 2\max\{0,(4S-2)^2-2\} .
```

At perfect success the lower bound is four, the largest possible value. This estimate concerns an underlying mean at a fixed delay. A sample proportion requires a statistical bound before substitution.

**Sharpness.** Now $X_i,Y_i,Z_i$ denote Pauli matrices on coordinate $i$. Take $A=Z_1,\ V=Z_2,\ H_0=X_1 X_2$. The two trajectories are $A(t)=A\cos 2t+Y_1X_2\sin 2t$ and $V(t)=V\cos 2t+X_1Y_2\sin 2t$. The same-label anticommutators are scalars. Every cross commutator is proportional to $H_0AV$, which anticommutes with both moving signs. In the lifted test of R397 the extra product of two letters contributes a second minus sign, so (C) holds. At $t=\pi/4$ we have $D=-Y_1X_2$. The states

```math
 \rho_\theta=(I+\cos\theta\, A+\sin\theta\,D)/4
```

are positive by anticommutation and trace one. They reach the whole boundary of the disk. In particular $\theta=\pi/4$ attains the balanced ceiling. This sharpness statement is for the full (C) class, which allows direct double reversals.

## 3. The coupled counterexample really writes

Use the same $A,V$ and the [four-state example of R397](../Draft-R397/Tones.md),
$$
 H=-X_1/2+(-X_2+X_1Z_2)/\sqrt2 .
$$
Prepare $Z_1=+1,Y_2=+1$. The phase operation writes $Y_2=b$. No adjustment to $H$ follows. Direct evolution gives
$$
 A(\pi/2)=-Z_1Y_2,\qquad e^{-i\pi H}=-iX_1 .
$$
Consequently $p=q=1$. The bit determines a physical sign different from the input. The blank test checks the initial memory. The late random choice prevents an advance copy of the challenge.

For the calculation, split into $X_1=\pm1$ sectors. The propagators of the second coordinate are

```math
 U_\pm(t)=e^{\pm it/2}\big(\cos t\,I-i\sin t\,(-X_2\pm Z_2)/\sqrt2\big).
```

Writing $c=\cos t,s=\sin t$, their relative propagator is

```math
 U_+^\dagger U_-=e^{-it}(c^2 I+i\sqrt2\,cs Z_2-i s^2 Y_2).
```

The memory sign is off-diagonal in this sector basis. At $\pi/2$ the relative propagator is $-Y_2$. More generally the restriction of $A(t)$ to the initial $Z_1=a$ subspace is

```math
 a\left(c^3 I+\sqrt2\,c s^2 Z_2-s^3 Y_2\right). \tag{2}
```

These equations yield the exact average write probability $q(t)=(1+\sin^3 t)/2$. The cancellation of $c^3$ uses a fair input with a common delay.

## 4. What remains after the input is gone

Read the memory at $\pi/2$ and again after each subsequent interval $\pi$. Demand $-b,+b,-b,\ldots$ in this order. After **each** successful projective read the second coordinate may be replaced by an arbitrary state. The memory is in a one-dimensional eigenspace on the first coordinate. The exact return propagator flips that coordinate independently of its partner. Thus all checks pass even if the original input no longer exists on the second coordinate. Requiring the entire sequence only lowers success under the null class since the first result must already be right.

This is a stroboscopic memory. It is readable at specified times with a fixed public decoding rule. In between, it can interact with the second coordinate. No claim is made about replacing that coordinate at arbitrary intermediate times or recovering from damage to the memory itself.

**Timing errors.** Suppose the first wait has error at most $d\le\pi/2$, independent of the fresh bit. Then $q\ge(1+\cos^3 d)/2$. At a later gap $\pi+\delta$, put $C=\cos\delta$. By (2), maximizing over the replacement state gives the exact largest probability of failing that return,
$$
 L(\delta)=\frac{1-C^3+\sin^2\delta\sqrt{1+C^2}}{2}
       \ \le\ \frac{3+2\sqrt2}{4}\delta^2 .
$$
Indeed the two Pauli coefficients in (2) have joint length $\sin^2\delta\sqrt{1+C^2}$, and a corresponding eigenstate attains the bound. The estimate uses $1-C^3\le3(1-C)$ and $1-\cos\delta\le\delta^2/2$. For $|\delta|\le d\le\pi/2$, the exact $L$ is maximized at $d$ since $1-C^3+(1-C^2)\sqrt{1+C^2}$ decreases with $C\in[0,1]$.

Even if the later errors and replacements depend on previous answers, the chance of passing the write and all $k$ returns is at least

```math
 \frac{1+\cos^3 d}{2}\,(1-L(d))^k .
```

This follows by conditioning on survival of each preceding check. At $d=0.01$ in these time units the bound exceeds 0.99846 for ten returns. These estimates use perfect input and reads and isolate timing error.

## 5. A short finite rejection rule

Independently randomize the two branches and the write bit after every preparation. A trial may depend on all previous ones. Conditional on that history, any state, any (C) model and any common delay obey (1). A random common write delay also obeys it by conditioning on the delay, provided the bit is independent of that choice and the prepared state has the same distribution across branches. There is no restriction on the magnitude of such common timing jitter for the null bound.

Assume that, conditional on history, implementation errors change the probability of scoring by at most $\epsilon$ from an ideal trial of this kind. For example, total variation distance at most $\epsilon$ on the joint distribution of settings and recorded outcomes suffices. Then each trial has conditional success probability at most $`r=\min(1,S_*+\epsilon)`$. For $N$ trials decided in advance,
$$
 \Pr(\text{all pass})\le r^N,\qquad
 \Pr(\text{at least }k\text{ pass})\le
 \sum_{j=k}^{N}\binom Nj r^j(1-r)^{N-j}.
$$
For the first bound condition successively on preceding successes. For the second use backward induction on trials remaining. The probability of passing the remaining threshold is larger after a success than after a failure in the bounding binomial process. Replacing the next conditional success probability by $r$ therefore gives an upper bound at each induction step. The bounds are attained by independent trials with probability $r$ at the level of the probability model.

| Prespecified test | Null ceiling | Rule with false rejection probability below 0.001 |
|---|---:|---|
| Balanced blank and write | 0.853554 rounded up | 44 out of 44 |
| Balanced with $\epsilon=0.02$ | 0.873554 rounded up | 52 out of 52, or a separately chosen plan of at least 97 out of 100 |
| Read a blank sign before every write | 0.5 | 10 out of 10 |
| Read before writing with $\epsilon=0.02$ | 0.52 | 11 out of 11 |

In the last two rows first measure $A$ to get $a$, choose the independent bit **after** this read and require the first write answer to be $-ab$. The state is then supported on a single eigenspace of $A$. Anticommutation makes $\langle D\rangle=0$ on that state for either $a$. The test requires an immediate phase choice after the first read with no uncontrolled intervening evolution. The counterexample in section 3 has $a=+1$ with certainty. The error budget in these rows must cover the first measurement and any motion during the choice as well. All trials count. Selecting the best of several tests or repeating a plan until it passes requires a new error analysis.

**What has to be calibrated.** A two percent error allowance is an illustrative assumption. It is not inferred from the numerical example. A total bound can be obtained by summing preparation trace distance, half the diamond norm of each channel or recording-instrument error, and any remaining classical total variation error by telescoping ideal replacements. No term should be counted twice. A timing mismatch $\Delta$ from a common ideal propagation contributes at most $\min(1,h|\Delta|)$ if $`h=\min_c\|H-cI\|`$ is bounded independently. Remove the scalar phase and integrate the generator, then use the vector distance bound for a purification. Without such a speed bound or a direct operational calibration, arbitrarily small **bit-dependent** timing errors can invalidate the test. An untrusted operation can write directly into the memory. A result outside (1) rejects the conjunction of the model and trusted assumptions.

## 6. Scope

The [Lean file](Challenge.lean) checks the phase algebra, a disk inequality given explicitly stated normalization, variance and positivity inputs, the balanced score and a conditional all-success recurrence including the 52-trial estimate. For a density matrix the real linear functional is $`f(B)=\mathrm{Re}\,\mathrm{Tr}(\rho B)`$. The needed variance and positivity facts follow by taking expectations of squares of Hermitian matrices. Use $E+D=VXV,\ E-D=X$. The [calculation](challenge.py) tests the boundary states, coupled evolution, write and retention formulas, and finite probability thresholds. The simulation uses floating point. The physical reduction, propagator analysis and statistical interpretation are written arguments.

The challenge uses supplied phase access to a second sign, a launch state, an independent random choice and an inspection clock. It tests transfer and survival of an unknown bit through a specified loss of the input. It establishes neither a spontaneous observer nor biological persistence. A failure of the R397 class for these signs leaves other choices of observables and ordinary finite quantum mechanics available.
