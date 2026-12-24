# A trace of the first input in the second answer

**Daniel John Murray · Bounded Observer programme · R79 · 24 December 2026 · Local study**

[Guide](README.md) · [Lean](Echo.lean) · [Axiom report](Echo-log.txt) · [Direct construction](bridge.py) · [Numbers](bridge.txt) · [Two-use frontier](Second/README.md)

Run a meter twice. Let one two-level energy reference pass from the first use to the second. Isolate the old signal and notebook. At the best balanced response of the joint instrument, **the first signal must leave a measurable trace in the second answer**.

Prepare the first signal at its lower or higher energy. Give the second meter the same maximally mixed signal either way. In the optimal symmetric construction the chance of a positive second sign changes from **53.8273% to 46.1727%**. Replace the reference with an independent copy of its average state before the second launch and both probabilities become 50%. The entire separate measurement on each launch is unchanged under the unlabelled protocol. The difference appears after sorting by the first preparation.

The predicted **difference** follows from optimality and the stated hardware assumptions. The particular midpoint of 50% uses the unbiased effects of our construction. There are no laboratory results in this note.

## 1. Decide what has to be reproduced

Use the conservation rules of [Second](Second/README.md) with $D=2$. The signal energies are 0 and 1 in the $Z$ basis. All apparatus inputs except the initial reference are stationary and independent across uses. The only channel from one reader to the next is the returned two-level ladder. No clock, setting or shared random register is passed outside it. The apparatus may be different on the two launches. Fix both instruments before the batch. Include all outcomes.

Each instrument returns signs $s,r$. On each launch the contrasts $(a,b,v)$ are half-differences of mean $s,sr,r$ on opposite eigenstates of $Z,Y,X$ respectively. Signs and axes of the test inputs are hidden. The first input averages to $I/2$ independently of the second. Score the smallest of all six nonnegative contrasts, or require all six equal to $q$. The best value agrees for these two objectives here.

| Permitted measurement | Largest common score over two launches |
|---|---:|
| R78 diagonal histories with a flag and a separate calibrated final $X$ measurement using the ladder | $\sqrt{3/35}=0.292770021885\ldots$ |
| Any joint instrument within the same energy and memory rules | $\sqrt{3/32}=0.306186217848\ldots$ |

The second row need only return the tested final responses. It need not expose R78's original histories. A successful device in that row cannot be used to claim that those histories have been realized. The score is marginal, so it also leaves open the stronger [joint transcript test](Block/README.md).

## 2. The upper bounds

Write $R_i=\sqrt{b_i^2+v_i^2}$ for the transverse response of launch $i$ and $C$ for the modulus of the adjacent coherence of the averaged returned reference. In the first architecture replace $R_1$ by the first isolated phase visibility $g_1$ and use $g_2\le C$.

For the general instrument the two-use cone applies to $(R_1,C)$. For each output effect write its upper off-diagonal entry as $z_{sr}$. Its contribution to $(v,b)$ is $(r\Re z_{sr},-sr\Im z_{sr})$. The triangle inequality gives $R\le\sum|z_{sr}|$. The same energy-shift grouping that proves [Second, equation (1)](Second/README.md) bounds this sum by the cross edges, and bounds $C$ by the two same-input edges. In particular $R_2\le C$. The feasible region is downward closed.

The smaller coordinate of any such pair is at most $T=\sqrt3/4$. In the joint case $2q^2\le R_i^2$, hence $q^2\le3/32$. In the separate case the unattenuated triple obeys the [unit ball constraint](Witness/README.md). This gives $(2+g_i^2)q^2\le g_i^2$ on each use and therefore $q^2\le3/35$. Retuning the two separate flag readers to $g_1=g_2=T$ achieves this bound. For example choose $z>0$ with $\cos z/\cosh z=1/\sqrt{2+T^2}$, and the [R78 coherent two-route readout](../R78/Wall/README.md) for logical triple $(T,1,1)/\sqrt{2+T^2}$ in $(a,b_0,v_0)$ order. The unlabelled diagonal operation leaves $I/2$ unchanged.

## 3. A joint instrument that reaches the other bound

Take $0\le d\le\pi/2$, $\alpha=\pi/4-d/2$, $c=\cos\alpha$, $l=\sin\alpha$. Start the ladder in $(|0\rangle+|1\rangle)/\sqrt2$. The amplitudes $P_{ij}$ in the two shift bins $k=0,1$ for input signal $i$ and initial ladder $j$ are
$$
P_{00}=(1,0),\quad P_{01}=(c,l),\quad P_{10}=(l,c),\quad P_{11}=(0,1).
$$
Define $q_1=\cos d/(2\sqrt2)$, $q_2=c/(2\sqrt2)$. For the first meter let $m=q_1/c^2$ and use

```math
K_{sr}|i,j\rangle=
\sum_{k=0}^1 \sqrt{\frac{1+s(-1)^k m}{4}}\,
P_{ij,k}\,(r e^{-is\pi/4})^i\, |k,i+j-k\rangle .
```

Zero coefficients omit forbidden outputs. The first outgoing qubit stores $k$ and is isolated. Each column preserves energy. Normalization follows by summing $s,r$ and using the unit bin vectors. Opposite $r$ terms cancel the only cross terms between different columns with the same energy. Thus these Kraus operators have a conserving isometric implementation with an invariant pointer.

The two paths through the middle energy sector have equal bin products $cl$ in both bins. The $m$ terms therefore cancel from the transverse response. The diagonal tilt is $mc^2=q_1$. The returned ladder, averaged over the first input and all outcomes, has state
$$
\sigma=I/2+(c/2)X.
$$
For the second reader take the same formula with angle $\pi/4$ and $m=2q_2$. On this state each transverse contrast is $c/(2\sqrt2)$. The two marginal measurements are exactly

```math
E^{(i)}_{sr}=\frac{I+q_i(sZ+rX+srY)}4 .
```

These attain the entire general transverse boundary of [Second](Second/README.md) divided by $\sqrt2$. At $d=\pi/6$ the two triples are equal to $\sqrt{3/32}$. The [direct replay](bridge.py) checks 101 angles, the conserving maps, sixteen joint effects at every angle and both operator marginals. Matching the second marginal averages the first input. Holding the first input fixed can change it.

## 4. Why a trace is compulsory at the joint optimum

Let $P_0,P_1$ be the probabilities of finding the returned ladder in its ground state when the first signal is the corresponding energy eigenstate. Set $P=(P_0+P_1)/2$, $\Delta=P_0-P_1$. Estimate these in separate runs that end after measuring the ladder. On runs that continue, use an independent maximally mixed second signal. Define
$$
H=\Pr(s_2=+1\mid i_1=0)-\Pr(s_2=+1\mid i_1=1).
$$
This is a difference of probabilities and also half a difference of means.

**The first read forces the energy change.** At or above the optimum in all six coordinates, $R_1\ge T$ and $C\ge R_2\ge T$. The [equality case](Second/Second.lean) in the two-level cone forces initial populations $1/2,1/2$ and both coordinates $T$. To see what else that fixes, write $A_0=(a,0)$, $A_1=(x,y)$, $B_0=(z,w)$, $B_1=(0,b)$ in the notation of Second. Here $a,b$ are bin amplitudes, separate from the contrasts $a_i,b_i$. The squared entries obey
$$
a^2=b^2=1/2,\qquad y^2=z^2=1/8,\qquad x^2=w^2=3/8 .
$$
At the lower endpoint let $A$ count only shift zero within $a$ and at the upper endpoint let $B$ count only shift $-1$ within $b$. The only shifts contributing to the returned coherence for fixed signal inputs are respectively $0$ and $-1$. Thus $2C\le Ax+Bw\le ax+bw=2T$. Both endpoint inequalities must be tight. The returned ground probabilities are therefore
$$
P_0=A^2+y^2=5/8,\qquad P_1=z^2+(b^2-B^2)=3/8 .
$$
The second formula counts the middle-sector shift $-1$ and a possible upper endpoint shift $-2$. The latter must vanish. The first trial has written a trace despite unchanged *average* populations.

**The second read must see it.** Write $L,J,K,R$ for the diagonal entries of the second signed $s$ observable on joint basis $00,01,10,11$. Put $t=(J-K)/2$ and $m=(L+R-J-K)/2$. Conservation makes the second mean on a mixed signal depend only on the populations of the returned reference. Direct expansion gives

```math
a_2=[P(L-K)+(1-P)(J-R)]/2,\qquad
H=\Delta\,[a_2-t-(P-1/2)m]. \tag{1}
```

Restrict each second effect to the middle energy pair. Its diagonal entries form two probability laws $p_y,q_y$ on output labels $y=(s,r)$. Positivity bounds its off-diagonal entry by $\sqrt{p_y q_y}$. Thus $R_2\le C\sum_y\sqrt{p_y q_y}$. Also $|t|\le\sum_y|p_y-q_y|/2$. Factoring each difference into a sum and difference of square roots and applying Cauchy–Schwarz gives
$$
R_2^2+(C t)^2\le C^2 . \tag{2}
$$
Equality of $C$ and $R_2$ forces $t=0$. Substitution into (1) now gives the universal relation within the model,
$$
\boxed{H=a_2/4.}
$$
In particular if all six responses are at least the joint optimum, $H\ge\sqrt{3/32}/4$. Equality holds for the equal-response construction. The conclusion follows without assuming its particular Kraus operators.

## 5. A finite-error version and a control

Suppose $b_1,v_1,b_2,v_2,a_2\ge0.30$, $|P-1/2|\le0.005$ and $\Delta\ge0.24$. By the sharp two-level frontier,
$$
4C^2\le1/2+\sqrt{1/4-R_1^2}\le1/2+\sqrt{0.07}.
$$
So $C^2\le0.19115$. Equation (2) gives $t\le0.242$. With $|m|\le2$, equation (1) proves **$H\ge0.01152$**. This is a lower bound of 1.152 percentage points. It only needs the five specified contrasts and the two population checks. For the separate-reader exclusion also require $a_1\ge0.30$.

Measure these quantities on held-out launches. Use simultaneous bounds on the underlying means that account for sampling and systematic uncertainty. Interleave a reset condition in which the second reader receives an independent copy of the average returned state. Use the same reader and conceal the choice. The construction gives $H=0$ on reset and $H=0.07654655446\ldots$ on retention, with identical one-launch marginal effects. A reset difference signals an uncontrolled connection. A retained difference whose upper limit lies below 0.01152 while the lower-limit conditions pass rejects the stated joint assumptions. Do not measure the reference on the way through a retention trial.

For scale, in a **separate screening calculation** test whether each of the six sample means exceeds 0.30. For each axis run 500,000 independent pairs of launches with fresh batch initialization and independent fair signs hidden from the device. Each score is the product of the preparation sign and the appropriate recorded sign or product. It lies in $[-1,1]$. Both scores in a pair may correlate. For independent pairs the one-sided bounded-variable tail at distance $h$ is at most $\exp(-Nh^2/2)$. [Hoeffding, probability inequalities for bounded variables](https://www.tandfonline.com/doi/full/10.1080/01621459.1963.10500830) Using six times this bound, the chance of a false crossing under the separated model is below $0.000013$, and the ideal joint example misses with probability below $0.00042$. This example assumes no systematic error. The [replay](bridge.txt) also gives the numbers for bounded shifts of 0.001. These counts concern screening only. They do not certify the underlying 0.30 lower limits required for the second test. Budget separate confidence intervals for those, the populations and $H$.

## 6. Split the two ways the past can matter

Here is an independent check on what the trace means. It uses the balanced implementation of §3. Keep the returned reference with probability $k$. Otherwise supply an independent copy of its average state. Next multiply its off-diagonal entries by $\lambda$ through a random $Z$ operation of probability $(1-\lambda)/2$. Finally apply $\mathrm{diag}(1,e^{-i\theta})$ before the second instrument. All intervention settings are hidden from the reader. A fresh reset is an external resource.

The first intervention reduces the population difference by $k$ while preserving the average state. The second and third leave the populations alone. In the second instrument the central-sector off-diagonal terms are linear in the reference coherence. Consequently the second energy contrast stays $q=\sqrt{3/32}$, while

```math
H=kq/4,\qquad
\begin{pmatrix}
\langle r\rangle_X&\langle r\rangle_Y\\
\langle sr\rangle_X&\langle sr\rangle_Y
\end{pmatrix}
=\lambda q\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}.
```

Each subscript is the half-difference between opposite test inputs. The formula uses the phase convention of the Kraus operators above.

| Intervention, zero extra angle | First input's effect on the second sign | Both transverse contrasts |
|---|---:|---:|
| Pass through | 0.07655 | 0.30619 |
| Dephase in the energy basis | 0.07655 | 0 |
| Replace with the average state | 0 | 0.30619 |
| Replace and dephase | 0 | 0 |

A population trace can survive complete dephasing. Phase sensitivity can survive removal of every correlation with the first input. Either statistic alone gives an incomplete description of reuse. The [control script](controls.py) checks all four corners and [800 combined settings](controls.txt). For a physical challenge, calibrate the operations on separate batches, withhold the angle and intervention choices from the meters, then test the off-axis responses without fitting another scale or phase. These controls are predictions for the exhibited implementation. The optimality theorem in §4 has wider scope.

## 7. Scope of verification

[Echo.lean](Echo.lean) imports [Witness](Witness/Witness.lean) and [Second](Second/Second.lean). It checks both score ceilings, the algebra of the two-level constraint, forced population split, exact trace and the noisy implication from the reduced inequalities. The quantum-to-scalar reduction, realization and sampling argument are written. [bridge.py](bridge.py) tests the full matrices and 500 additional random middle-sector effects. The exact threshold concerns a fixed two-level reference, independent launches and specified information flow. The [equal-energy encoding](Relational/README.md) is a different physical task. No physical data or priority claim is supplied.
