# When the imitation fails

**R335 · Deadline theorem** · [Guide](README.md) · [Model](Motion.md) · [Interactive run](index.html) · [Lean](Transient.lean) · [Endpoint certificates](ticks.py) · [Exact intervals](ticks.txt)

Let the three ports choose either 1 or $t$ with $1500\le t\le1600$. Start the interacting feedback device from three equally spaced phases. Record the strict order after exactly $n$ simultaneous updates, with a fresh uniform phase for reading. What could three separated instruments imitate if told the pair of possible settings and the deadline **before** each experiment?

| Completed updates | Can a shared classical seed reproduce all eight rank distributions? | Can isolated quantum instruments reproduce them? |
|---|---|---|
| 0–4 | Yes | Yes |
| 5–11 | No | Yes. One Bell pair with ordinary shared randomness suffices. |
| 12 and later | No | No |

This classification is exact in the specified model. It permits different simulators for different deadlines and public pairs. It concerns full ranks, without requiring simulation of the underlying real outputs. The generating device is classical and interacting at **all** deadlines. The change is in the explanations that remain compatible with the record. No physical system has been observed crossing these thresholds.

## 1. One variable determines a symmetric run

Use port settings $(x,x,y)$, and define $k=x/(x+y)$ between zero and one. The normalized channel strengths are $k/(1+k)$ on AB and $1/[2(1+k)]$ on each of BC and CA. With the first phase fixed at one, the others stay conjugates $u\pm i\sqrt{1-u^2}$ and $u_0=-1/2$. The field is real. The update becomes

$$
p=\frac{k+u}{2(1+k)},\quad D=1-2pu+p^2,\quad
u^+=F_k(u)=\frac{(1+p^2)u-2p}{D}.
$$

The real map is the real part of [the complex update](Motion.md). For the chance $U_n(k)$ that the third site is middle, the two adjacent record differences are symmetric about a vertical axis. Equivalently the base from A to B is horizontal with length $(2k-u)/[3(1+k)]$ and the height is $\sqrt{1-u^2}/[2(1+k)]$. Hence

$$
\tan\frac{\pi U_n(k)}2=\frac{2k-u_n}{3\sqrt{1-u_n^2}}.
$$

All such triangles are nondegenerate. Interchanging the two equivalent ports reflects the figure up to rotation. Cyclic shifts permute the sites up to rotation. The uniform readout phase and its opposite give equiprobable polarities. Equal settings give an equilateral figure with uniform ranks. Thus two numbers determine the full table at each deadline,

$$
z_n=U_n(t/(t+1)),\qquad v_n=U_n(1/(t+1)).
$$

These are respectively the probabilities that a lone small or lone large site is strictly middle.

## 2. Why four endpoints suffice for the whole interval

For $`-1<u<0`$ the recurrence gives

$$
F_k(u)+k=(u+k)\left(1-\frac{1-u^2}{(1+k)D}\right).
$$

Since $D=1-u^2+(p-u)^2$ the factor is strictly between zero and one. Hence the orbit stays in $(-1,0)$ and approaches $-k$ monotonically. The tangent in Section 1 has derivative $(2ku-1)/[3(1-u^2)^{3/2}]<0$ in $u$. Therefore $z_n$ increases and $v_n$ decreases with time.

The tangent increases in $k$ at fixed $u$. Moreover $F_k(u)$ decreases in $k$ at fixed $u$ because $p$ increases and the partial derivative of the update with respect to $p$ is $-2(1-p^2)(1-u^2)/D^2$. The full derivative with respect to $u$ at fixed $k$ is positive,

```math
F'_k(u)=\frac{(1-p^2)[(1+k)(1-p^2)-(1-u^2)]}{(1+k)D^2}.
```

After multiplying the bracket by $4(1+k)$ it becomes $3(1+k)(k+u^2)+k(1-u)^2>0$. The [Lean file](Transient.lean) verifies this derivative and the contraction algebra. Induction now gives increasing $U_n(k)$ as $k$ increases, including at launch. Thus $z_n$ increases and $v_n$ decreases as $t$ increases as well.

## 3. A complete classification for this range

Three tests enter, each in its own direction.

* **Classical equivalence.** For the present symmetric tables, $z-v\le2/3$ is necessary and sufficient. The [six-number proof](Scales.md) gives necessity. For sufficiency use independent bits $H,R$ with means $3(z-v)/2,3v$. For $HR=00,01,10,11$ respectively take large and small lists $(543,210),(542,310),(541,320),(530,214)$ where each digit is one site's score. Their lone-small hit counts are $2H+R$ and lone-large hit counts $R$. Randomly permute roles and reverse signs with probability half. This gives every rank probability since $0\le v\le1/3$ and $v\le z$. The construction is from R334.
* **Quantum sufficiency.** In our range $z\ge1/3$ and $v\le1/3$. The [two-qubit construction](BellPair.md) gives an exact simulator if $b=v-z\max(0,4z-3)^2/3\ge0$.
* **Quantum exclusion.** The [weighted cycle inequality](Cycle.md) forbids a simulator if $q=2z-1-(1-2v)/2-\sqrt{3v(1-v)}>0$ when $v\le1/4$. The maximum $v$ here is bounded by its time-zero value at $t=1500$, less than $1/4$ from the launch formula.

All three tests move in the same direction with time and ratio. The [outward rational intervals](ticks.txt) give strict margins at the four needed endpoints.

| Ratio | Tick | Certificate | Consequence |
|---:|---:|---|---|
| 1600 | 4 | $z-v-2/3<-0.005$ | Classical simulation works through tick 4. |
| 1500 | 5 | $z-v-2/3>0.016$ | Classical simulation fails from tick 5. |
| 1600 | 11 | $b>0.000009$ | Quantum simulation works through tick 11. |
| 1500 | 12 | $q>0.00038$ | Quantum simulation fails from tick 12. |

The endpoint computations use rational intervals for $u$ with outward rounding after each tick. At fixed $p$ the update is increasing in $u$ since the partial derivative is $(1-p^2)^2/D^2$. At fixed $u$ it decreases in $p$. Thus opposite corners give enclosures even if the two arguments are treated as independent for this step. The readout uses integer square-root brackets, alternating arctangent bounds, reciprocal reduction and Machin's identity from [R334](angles.py).

**Selection and limits.** This interval was chosen after exploring the model to find where the sufficient and necessary tests cover every integer deadline. It is a proved example, not a held-out empirical discovery. At the earlier ratio 512 the Bell construction works through tick 12, the weighted test excludes simulation from tick 14, and **tick 13 remains undecided**. There the uniform score alone first exceeds the [transitive order ceiling](Anchor.md) at tick 43. Keeping the two separate hit rates reveals the failure much sooner.

## 4. A test that needs only the order records

At balance $u=-k$, so $\sin(\pi U_\infty/2)=k$. At launch $u=-1/2$. Eliminating the unknown gain ratio gives

```math
3\sqrt3\,\tan(\pi U_0/2)=1+4\sin(\pi U_\infty/2).
```

There is a separate timing prediction. For $x\ne y$, the error factor in Section 2 tends to $k$ at $u=-k$. The readout is smooth with nonzero derivative there. The ratios of successive nonzero readout errors therefore tend to $k$. Since $k<1$, the same limit holds for differences,

$$
\lim_{n\to\infty}\frac{U_{n+2}-U_{n+1}}{U_{n+1}-U_n}
=\sin(\pi U_\infty/2)=\frac{x}{x+y}.
$$

Run the reversed preparation $(y,y,x)$ and the two limiting ratios must add to one. The [simulation](feedback.txt) checks five pairs of reversed settings. For $x=1,y=3$ the predicted ratios are $1/4$ and $3/4$. For equal settings the series is constant, so this ratio is undefined.

Late differences become small. A practical check should fit no free rate to the late tail. Measure $U_0$ on fresh trials, use the first identity to infer $k$, then predict $U_1$ and later deadlines with the recurrence. Propagate uncertainty from the first observation and hold out the other trials. One explicit rival applies two feedback updates per tick. It has the same launch and equilibrium but rate $k^2$ and different finite predictions. A calibrated tick and a controlled reset are necessary to tell these apart.

This is a way to discriminate feedback mechanisms even when they agree on every settled observation. Neither mechanism has been selected by the basic observer law or verified in an instrument.
