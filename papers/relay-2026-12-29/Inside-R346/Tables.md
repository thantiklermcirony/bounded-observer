# What can an observer infer without reading the clock?

**Daniel John Murray · Bounded Observer · R346 · Conditional identification theorem**

[Guide](README.md) · [How the readings arise](Square.md) · [Meter](Meter.md) · [Three waits in Lean](Wait.lean) · [Verification](Checks.md)

A laboratory has a repeat button. It can let the same system evolve once, twice or three times before looking again. No clock dial, known duration, phase reference or thermometer is available. Can the laboratory read off a signed interaction energy **in units of the hopping energy**? In a particular four-site model, yes. There is a difference between repeating a physical procedure independently and using the same uncertain duration several times.

## 1. What counts as a reading

Use the [signed square](../Inside-R345/Square.md). The sites in cyclic order are left, top, right and bottom. Each experiment begins with a fresh stationary state in the two-particle sector. Alternatively select that sector by a final number measurement, provided the whole procedure conserves number and has no outcome-dependent losses. Call an opposite pair $+$ and an adjacent pair $-$. Two readings tell which of four histories occurred. The first distinguishes these alternatives without resolving the arrangements inside either one. The second can be a full occupation read. [Two settings of local measurements](Square.md) also suffice.

Write $\Omega^2=4+\Delta^2/4$, $k=\Delta/(2\Omega)$ and $K=1-k^2=4/\Omega^2$. The interaction energy is $\Delta J$, with $J>0$ the hopping energy. Let $L,M,U$ be the masses on the low, middle and high two-dimensional energy spaces, $H=L+U$ and $G=L-U$. For passivity in this sector the six energy populations can be ordered from largest to smallest with increasing energy. Nonuniform passive preparations give $G>0$.

With a common delay independent of the preparation and outcomes the history table has the form

```math
\begin{array}{c|cc}
 & + & -\\ \hline
+ & A(1-r)&Ar\\
- & Br &1-A-Br
\end{array}
\qquad
A+B=H,\quad z=A-B=kG,\quad
r=K\,\mathbb E[\sin^2(\Omega T)] .
```

The [block calculation](Square.md) proves this identity directly. $A$ is the initial opposite probability. $B$ is the population in the part of the adjacent space that can make the return. The remaining mass $M$ never returns. For $A,r>0$, the first row determines $A,r$ and the second gives $B$. The comparison of the off-diagonal counts already gives the sign when $G>0$. This does not give the duration of a single run.

## 2. Exactly what one table can hide

Let $`0<r<1`$. Require a valid probability table, $A>0$, $B,M\ge0$ and $H=A+B$. The permitted gaps for some passive input and some waiting law are **exactly**

```math
\max\left\{|H-2M|,\frac{|z|}{\sqrt{1-r}}\right\}\ \le G\le H.
```

In fact $L=(H+G)/2$ and $U=(H-G)/2$ must satisfy $L\ge M\ge U\ge0$. Also $r\le1-k^2$. Conversely, for any positive gap in this interval choose $k=z/G$ and

$$
\Delta=\frac{4k}{\sqrt{1-k^2}}.
$$

Divide each energy mass equally within its two-dimensional space. Choose one wait with $\sin^2(\Omega T)=r/(1-k^2)$. This realizes all four probabilities. An empty interval rejects the assumptions. The zero-gap case is uniform, $A=B=M=1/3$, and leaves any $k$ with $k^2\le1-r$. At $r=1$ one needs $k=z=0$ and the population ordering. At $r=0$ no crossing is available, $B$ is unmeasured and a wait at a revival can mask the interaction. Under passive finite-energy preparations $A>0$, since the low space has positive weight and overlaps the opposite space.

## 3. Three repetitions determine the magnitude

On fresh trials apply the physical wait $n$ times, **without reading or resetting in between**. Within each trial draw successive waits independently from one common distribution. The same distribution applies to every arm. A constant delay is allowed. There is no assumption that the times are short, narrow, continuous or known. Write

```math
w=\mathbb E[e^{2i\Omega T}]=1-a+ib,\qquad
r_n=\frac K2(1-\mathrm{Re}\, w^n).
```

Independence gives the power. Only the return frequencies are read. For $r_1>0$ write

$$
R=\frac{2r_1-r_2}{r_1},\qquad
V=\frac{3r_1-3r_2+r_3}{r_1}.
$$

The first three real powers give $R=a-b^2/a$ and $V=a^2-3b^2$. Thus $2a^2-3Ra+V=0$. There is no root choice left to make. Since $a>0$, the expression $4a-3R=a+3b^2/a$ is strictly positive. Therefore

$$
\boxed{a=\frac{3R+\sqrt{9R^2-8V}}4,\qquad
K=\frac{2r_1}{a},\qquad |\Delta|=4\sqrt{1/K-1}.}
$$

The [Lean proof](Wait.lean) verifies the scalar inversion. The sign comes from $z$ under the nonuniform passive premise. Even without passivity the magnitude follows from the crossing rates, since a launch in the opposite space always has this same crossing probability. For $K=1$ the interaction vanishes. If $G=0$ and $K<1$, either sign is possible. A perfect revival on every draw gives $r_1=0$ and hides the frequency at every repetition.

**The fourth reading is a prediction.** With $c=1-a$ and $d=a(a-R)=b^2$, require $`0<K\le1`$, $d\ge0$, $c^2+d\le1$. Then

$$
r_4=\frac K2(1-c^4+6c^2d-d^2).
$$

Higher real moments obey $u_0=1$, $u_1=c$, $u_{n+2}=2cu_{n+1}-(c^2+d)u_n$ and $r_n=K(1-u_n)/2$. All observed row sums and inferred $B$ must agree. Conversely every such complex moment is an average of points on the unit circle, realizable by nonnegative waits. Together with the one-table test at the recovered $k$, these are operational feasibility checks. Neither the sign of $b$, the underlying distribution nor the absolute scale of time is identified. With a single deterministic unknown duration the faster formula $K=4r_1^2/(4r_1-r_2)$ follows by doubling the angle. It generally fails for random independent waits.

## 4. Two repetitions are insufficient in general

Fix $H=2/3$, $M=1/3$, $z=1/5$. Both cases below have $A=13/30$, $B=7/30$, and admit passive preparations by the construction in section 2.

| Case | $k$ | $G$ | $K$ | $w$ | $r_1$ | $r_2$ | $r_3$ |
|---|---:|---:|---:|---|---:|---:|---:|
| I | $4/5$ | $1/4$ | $9/25$ | $i$ | $9/50$ | $9/25$ | $9/50$ |
| II | $2/5$ | $1/2$ | $21/25$ | $(4+3i)/7$ | $9/50$ | $9/25$ | $(9/50)(3-18/49)$ |

So the first **two whole tables** coincide despite different coupling strengths. A draw of phase $1$ with probability $4/7$ and $i$ with probability $3/7$ supplies case II. Even a shared physical waiting distribution across the two explanations is possible. Use the positive times giving phase $i$ in case I. The ratio of frequencies $\sqrt{3/7}$ is irrational. The corresponding phases in II are dense on the circle. Their convex hull contains the open disk, since a triangle enclosing an interior point can be approximated while retaining that point inside. A finite mixture therefore suffices.

This establishes minimality for the stated pair of readings at consecutive repetition counts starting at one. Additional timing information or other instruments can change the problem.

## 5. How even infinitely many successful predictions could mislead

In case II choose the phase once per trial and reuse it at every repetition in that trial. This models a setting that fluctuates between trials but stays fixed within each. The one-wait distribution is unchanged. Every $r_n$ is now

```math
\frac{21}{50}\frac37(1-\mathrm{Re}\, i^n)
=\frac9{50}(1-\mathrm{Re}\, i^n).
```

This equals case I for **all** $n$. Every unconditional two-reading table of this type at every repetition count passes. An observer assuming independence would infer the wrong interaction.

**Keep one more record.** In a separate arm measure the same parity between two waits, maintaining the waiting procedure. Condition on an initial opposite pair. If the first wait crosses to adjacent, the state in that branch lies entirely in the returning adjacent space. A second crossing has probability $q_2=K\sin^2(\Omega T_2)$, independently of which opposite state began the run. Hence the frequency of the path $+\to-\to+$ conditional on starting at $+$ is $D=\mathbb E[q_1q_2]$. Independence predicts $D=r_1^2$. The repeated setting predicts $D=r_1^2+\mathrm{Var}(q_1)$. In cases I and frozen II the two answers are $81/2500$ and $189/2500$. The midpoint record separates these explanations. Resolving every site halves the two midpoint probabilities, a correctable effect proved in [Controls](Controls.md).

Under the frozen assumption $r_2=4r_1-4D/K$ by the angle-doubling identity applied within each trial. Thus $K=4D/(4r_1-r_2)$ if the denominators are informative. Agreement with the independent prediction for $D$ alone does not prove independence. Correlated delays with constant crossing probability can evade this check. Identifying a physical cause for the waiting law remains a separate task.

[Exact calculations and error tests](Controls.md) · [Thermal alternative](Thermal.md) · [Programme overview](Overview.md)
