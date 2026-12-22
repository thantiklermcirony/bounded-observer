[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Reuse/Forecast.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A whole curve from first-pulse silence

[Guide](README.md) · [Two-pulse experiment](Travel.md) · [Lean proof](../../collection/Inside-Reuse/EveryPulse.lean#L58) · [Gate calculation](../../collection/Inside-Reuse/route.py) · [Transcript](../../collection/Inside-Reuse/route.txt)

There is one apparent unknown in each receiver row. It describes how much the hidden parts of two states overlap through the receiver's meter. The sender's stable mode fixes one row. A separation that prevents any influence after one pulse fixes the other. The entire later score then follows.

Take the [experiment and assumptions](Travel.md) unchanged. The conclusion concerns the mean success rate for a particular fixed decoder, with each input and sign independently fair. Individual outcome probabilities can carry extra information.

## Real recurrence used in Lean

For a clean eigenvector $z$ of the compressed first action with real eigenvalue $x$, saturation gives $W^2z=2xWz-z$. Define the two real numbers

$$
(u_0(x),v_0(x))=(0,-1),\qquad
(u_{k+1}(x),v_{k+1}(x))=(2xu_k(x)-v_k(x),u_k(x)).
$$

Induction gives $W^kz=u_k(x)Wz-v_k(x)z$. [Formal step](../../collection/Inside-Reuse/EveryPulse.lean#L18)

For a row with clean first values $x,y$ and initial one-pulse sign contrast $c$, expand the two vectors against the meter $G=2P-I$. It swaps the clean vectors. The four terms, abbreviating $u_k(x)$ by $u_x$ and similarly for $v$, give the [row forecast](../../collection/Inside-Reuse/EveryPulse.lean#L41)

$$
R_k(x,y,c)=u_xu_yc-u_xv_yx-v_xu_yy+v_xv_y.
$$

In row 0, $x=1$ fixes the first clean vector, so $c=b$. The sender's flip commutes through to the meter after one pulse when its depth is below the separation. This gives the same $c=b$ in row 1. Thus

$$
\boxed{S_k=\frac12+\frac{R_k(a,ab,b)-R_k(1,b,b)}4.}
$$

The [full Lean theorem](../../collection/Inside-Reuse/EveryPulse.lean#L90) carries this implication with the comparison parameter derived for two unequal dimensions. The [arbitrary pair version](../../collection/Inside-Reuse/EveryPulse.lean#L58) allows $a,b$ to differ. With a measured first contrast $D_1$ in place of the locality assumption, replace the first $b$ in the **third argument** of $R_k(a,ab,b)$ by $b+D_1$. This follows from the same row formula.

## Equivalent curve used for display

For $`0<a,b<1`$ let $\alpha=\arccos a$, $\beta=\arccos b$, $\gamma=\arccos(ab)$. The recurrence has $u_k(\cos\theta)=\sin(k\theta)/\sin\theta$ and $v_k=u_{k-1}$ for $k\ge1$. The fixed vector in row 0 gives $R_k(1,b,b)=\cos(k\beta)$. Substitution in row 1 gives

$$
4(S_k-1/2)=\cos(k\alpha)\cos(k\gamma)
+\frac{b\sqrt{1-a^2}}{\sqrt{1-a^2 b^2}}\sin(k\alpha)\sin(k\gamma)
-\cos(k\beta).
$$

For $a=b$ the coefficient simplifies to $a/\sqrt{1+a^2}$. The interactive chart uses this last formula. The separate simulation evolves the gate amplitudes and compares against the real recurrence. Values at zero or unit parameters are handled by the recurrence.

| Pulse | Joint score at 3∶4 | Independent score |
|---:|---:|---:|
| 1 | 50.0000% | 50% |
| 2 | 99.0884% | 50% |
| 3 | 59.5671% | 50% |
| 4 | 50.0171% | 50% |
| 5 | 41.1117% | 50% |
| 6 | 91.9977% | 50% |
| 34 | 1.4506% | 50% |
| 48 | 49.2585% | 50% |

At pulse 34, reversing the prescribed decoder gives **98.5494%**. A probability below one half can carry a strong signal. The chosen time and decision rule must be fixed before testing on fresh data. The figure at pulse 34 was selected from the first 48 model values. The underlying numerical calculations use no observed data.

## A cost hidden in the word “step”

A joint saturated rule fixes a nonzero second contrast for any two nontrivial modes in this experiment. With one fixed local pulse depth $n$, no two codes satisfying the localized preparation and reading hypotheses can obey this rule at separation $d>2n$. A single bounded-depth update therefore cannot impose this joint return on all pairs at arbitrarily large separations. The proof just applies [the depth theorem](../../collection/Inside-Reuse/SignedRead.lean#L94) to one such pair.

The model still permits independent systems with a different joint return, larger accessible preparations, a longer clock period for a larger system, or a nonlocal operation. The common physical law has to specify which of these occurs. Calling every laboratory's fastest isolated update a single universal tick would contradict the result under the stated locality and composition assumptions.
