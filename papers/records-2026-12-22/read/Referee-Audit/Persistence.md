[All studies](../../ORDER.md) · [Original source](../../collection/Referee-Audit/Persistence.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much of a record has to survive?

**Working note · 21 December 2026 · [D] proof with [P] machine-checked identities and bounds**

[Audit](README.md) · [Original two-mode model](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/inside-2026-12-20/04-matter/README.md) · [Lean](../../collection/Referee-Audit/Retained.lean) · [Numerical checks](../../collection/Referee-Audit/retained.py) · [Output](../../collection/Referee-Audit/retained-results.txt)

A reviewer proposed a discontinuity in the visibility of an interference pattern. The programme does not predict that discontinuity. But a related question has an exact answer in a different place. How much of a correlation must a driven system keep for its activity to survive?

The original paper compared intact and erased records. Keep both amplitudes' intensities untouched and turn down only their cross term. Let $q$ be the fraction of that cross term left, between zero and one. It is a coefficient in the update law, not a fraction of bits, a probability of survival or a claim about a living cell.

| Fraction kept | Long-run consequence in this model |
|---|---|
| $0\le q\le 58000/1574361$ | Every schedule decays. |
| $58000/1574361< q\le 6886000/9839223$ | Repeating signs persist. Alternating signs decay. |
| $6886000/9839223< q\le1$ | Every schedule persists. |

The thresholds are about **3.684%** and **69.985%**. In the middle interval the identical device can keep going or die away even though every individual push is the same size and every quiet gap preserves both intensities. Which sign returns next matters. The bounds are sharp for the universal statements. They do not classify every schedule in the middle.

## 1. The one change

Keep $d=9/20$, $r=3/5$, the two shears, the loss law, an isotropic nonzero start and the two equal signs *within* each cycle from the original note. The two real mode vectors start with squared norms $a=b>0$ and dot product zero. A first push sends $y$ to $Y=y+s x$ for a sign $s$. At the quiet gap act on the matrix of inner products by

```math
 \begin{pmatrix}a&C\\ C&p\end{pmatrix}
 \longmapsto
 \begin{pmatrix}a&qC\\ qC&p\end{pmatrix},
 \qquad p=\|Y\|^2,\quad C=x\cdot Y .
```

This is possible on moments since the determinant increases by $(1-q^2)C^2$. Two real components suffice. Equivalently it is a mixture of identity and sign reversal on this matrix with weights $(1+q)/2$ and $(1-q)/2$. The model propagates these moments deterministically and applies saturation to their total. Randomly flipping individual trials and separately saturating them can give a different result. No averaging argument assumes that nonlinear update commutes with mixing.

In the preceding sign convention let $c$ be the previous sign times the current dot product. Put $u=c$ if the sign repeats and $u=-c$ if it switches. At the first step $c=0$. The next raw moments, expressed relative to the new sign, are

$$
 p=a+b+2u,\quad w=q(a+u),\quad
 A=a+p+2w,\quad B=d^2p,\quad C'=d(p+w).
$$

Multiply these three outputs by $r^2/(1+A+B)$ for the next state. Persistence means $\liminf(a+b)>0$. Decay means $a+b\to0$.

The rank-two geometry is preserved. In fact $ap-(a+u)^2=ab-c^2\ge0$ and $AB-C'^2=d^2(ap-w^2)\ge0$. From the first step on,

$$
 a>0,\quad 0\le b\le d^2a,\qquad 0\le c\le da.
$$

For the induction $w\ge0$, $p\ge0$, $A\ge a$, $B\le d^2 A$ and $0\le C'\le d A$. Also $a+u\ge(1-d)a$ and $a\le A+B\le 8a$ after the first step.

## 2. Two exact witnesses

Set $L=1/r^2=25/9$ and define $V_\pm=a+y_\pm b+z_\pm c$ with

| Witness | $y$ | $z$ | $`q_*`$ |
|---|---:|---:|---:|
| $+$ | $3312/5465$ | $34048/27325$ | $58000/1574361$ |
| $-$ | $12816/54455$ | $-238336/272275$ | $6886000/9839223$ |

Both satisfy $a/2\le V\le2a$ in the stated region. To obtain the rows without fitting, set $t=1$ for repeat and $t=-1$ for alternate. Equate coefficients of a linear functional after one raw step with $L$ times its old value when $u=tc$. Solving gives

```math
 y=\frac{1+td(1-1/L)}{L-d^2-td},\quad
 z=t(1-1/L+y),\quad q_*=\frac{L-d^2 y}{2+dz}-1.
```

For either row an exact identity holds even if that schedule is *not* followed,

```math
 V(A,B,C')-L V(a,b,c)=t L z(u-tc)+(2+dz)(q-q_*)(a+u).
```

The first term for $+$ is never positive. For $-$ it is never negative. Each vanishes on its own schedule. Lean checks these identities, both sign comparisons, the bounds on $V$, the ordering of the thresholds, the determinant expansion and the output inequalities. No infinite-time limit was delegated to Lean.

## 3. Why these are thresholds

For $q\le q_+$ use $V_+$. The raw value is at most $LV_+$ under every sign history. After the common multiplier,

$$
 V_{\rm next}\le V/(1+V/2).
$$

Thus the reciprocal increases by at least $1/2$ each cycle. This proves decay including equality. The same argument with $V_-$ applies for $q\le q_-$ on the alternating schedule.

For $q>q_-$ use $V_-$. Now the raw value is at least $`LV+(2+dz)(q-q_*)(1-d)V/2`$ under every sign history. For some fixed $\epsilon>0$,

$$
 V_{\rm next}\ge(1+\epsilon)V/(1+16V).
$$

The reciprocal is bounded above by an affine recursion with multiplier $1/(1+\epsilon)<1$. This proves persistence. The same lower bound with $V_+$ applies to the repeating schedule for $q>q_+$. Together these four comparisons prove the table.

## 4. What would actually test it?

At $q=1/2$ start with $a=b=0.2,c=0$. The dimensionless prediction at cycle 30 is **0.101246811** for repeating signs and **0.001187111** for alternating signs. The factor is about 85.3. The apparatus, gap retention, losses and initialization are identical. The script checks both sign histories directly in lab coordinates, independently of the witness calculation. It also checks 2,560 nine-cycle histories with exact rational moments. These are calculations, not instrument readings.

A mechanical or electronic two-mode apparatus could, in principle, challenge this result. First use isolated steps to determine the gains, attenuation, saturation, cross-term reduction and uncertainty. Verify that the operation preserves both intensities and that the measured moments follow the stipulated update. Freeze these estimates before scoring the full trajectories. In particular, bound offsets and noise floors independently, since a nonzero noise floor can imitate persistence. Compare the two 30-cycle outcomes to prediction intervals propagated from those calibrations. Include an intact control, an erased control and sham operations. Withheld repeated and alternating blocks outside the prespecified simultaneous intervals count against that implementation. A finite record cannot establish a limit at exact equality.

A conventional dynamical model using the same equations predicts the same threshold. The gain here is the exact statement for every sign history, a controlled test and the separation of retention from the usefulness of what was retained. The drive, mode space, losses and special intervention are inputs. Nothing establishes inevitable life, subjective experience or a new law of quantum measurement.
