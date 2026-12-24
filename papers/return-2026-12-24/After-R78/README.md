# How much can a second observer recover?

**Bounded Observer programme · Daniel John Murray · 24 December 2026 · Local follow-up to R78**

[Interval and matrix checks](check.py) · [Results](results.txt) · [Weighted proof](Edge.lean) · [Second proof](Guess.lean) · [Replay](verify.py)

One observer keeps several alternatives available and then asks a question sensitive to their relative phase. A second observer has access only to a separate memory. How reliably can that memory say whether the scale went up or down?

**At the strongest symmetric setting, the exact maximum success probability in the model below is 92.41983097119…%.** The same maximum holds for guessing the complete path. A device with four paths reaches both limits. This probability concerns the specified measurement procedure. No laboratory data enter the result.

The operational distinction matters. On a randomly chosen set of trials the first observer measures the path directly and the second submits a guess. On separate trials with the same preparation of the apparatus the first observer instead makes the phase-sensitive measurement. This compares two settings of one device. Neither observer is asked to retrieve two incompatible outcomes on one launch.

## 1. Fix the physical operations

Use a qubit with Pauli matrices $X,Y,Z$, $Y=-iZX$. One complete operation has a finite set of histories with
$$
M_j=\alpha_j\exp[(1+i)z_jZ/2],\qquad z_j\in\mathbb R,\qquad
\sum_j M_j^\dagger M_j=I .
$$
This is the common-axis, unit phase per unit log scale rule of R78. Its realization writes an orthogonal flag $j$ and a normalized state $e_j$ into a separate memory,

```math
V|\psi\rangle=\sum_j|j\rangle_f |e_j\rangle_E\, M_j|\psi\rangle .
```

The memory states can be nonorthogonal. They depend only on the history. The flag reader measures a Hermitian contraction $F$ with sign effects $(I\pm F)/2$ and then measures $X$ on the signal. There is no subsequent joint signal and flag gate. The memory reader can make any measurement on $E$ alone. There is no further communication.

Let $s$ be the flag sign and $r$ the final sign. Measure $a,b,v$ as half the differences of the means of $s,sr,r$ between opposite eigenstates of $Z,Y,X$, respectively. Include every launch. The memory score is measured on maximally mixed input, produced for example by hiding a uniformly random input sign. Let $\epsilon$ denote the chance of an incorrect guess of the sign of $z_j$ when the flag is read in the history basis. Assign zero to the positive side. Guessing the full history can only be harder.

A stronger signal rotation, a different phase law, an input-dependent memory, access to the flag by the second observer, or a change of the coupling between settings requires a fresh analysis. These assumptions carry physical content.

## 2. A bound on any isolated memory

Apply $V$ to one half of the normalized pair $(|00\rangle+|11\rangle)/\sqrt2$. This is a calculation of the device responses. It does not require entangled input in the laboratory. Diagonal histories keep the output and reference in the span of $|00\rangle, |11\rangle$. Treat this span as a logical qubit.

The path weights are $p_j=|\alpha_j|^2\cosh z_j$. The logical pure state on branch $z$ has Bloch coordinates
$$
\left(x(z),-\sin z/\cosh z,\tanh z\right),\qquad
x(z)=\cos z/\cosh z,\qquad d(z)=(\sinh z-\sin z)/\cosh z .
$$
The sign on the second coordinate follows by taking the relative phase of the two components $e^{\pm(1+i)z/2}$. With identities suppressed, the three observed responses are
$$
a=\langle F Z\rangle,\qquad b=-\langle F Y\rangle,\qquad v=\langle X\rangle .
$$
Indeed the input transpose on the maximally entangled pair takes $Y$ to $-Y$, and $X_{\rm out}\otimes Y_{\rm in}^T$ restricts to $-Y$ on the logical span.

Represent the memory guess by a Hermitian contraction $G$ and write $D=\langle G(Z+Y)\rangle$. The three contractions
$$
F(Z-Y)/\sqrt2,\qquad X,\qquad G(Z+Y)/\sqrt2
$$
anticommute in pairs since $F,G$ act on separate factors. A real linear combination squares to at most the sum of squared coefficients times the identity. Choose the coefficients to be the three expectations themselves. This gives
$$
(a+b)^2+2v^2+D^2\le 2. \tag{1}
$$

For a real number $c$ set $f(z)=d(z)+cx(z)$. Let $U$ be its infimum on $z\ge0$ and $L$ its infimum on the whole real line. In the joint distribution of the history $j$ and memory sign $g$,
$$
D+cv=\mathbb E[f(g z_j)]\ \ge\ (1-\epsilon)U+\epsilon L.
$$
Here $x$ is even and $d$ odd. All off-diagonal flag terms drop out because this expression acts trivially on the flag. A correct guess has $gz_j\ge0$. A mistaken guess at zero also respects the weaker lower bound.

Combining the two inequalities, whenever $U>L$,

```math
\boxed{\epsilon\ge\max\left\{0,\frac{U-cv-\sqrt{2-(a+b)^2-2v^2}}{U-L}\right\}.} \tag{2}
```

At $a=b=v=q=1/\sqrt3$ the radical vanishes. This is the maximum common response allowed by (1).

## 3. Identify a sharp supporting function

We specify $c$ by an equation. None of the rounded constants below defines the optimum. Write
$$
R(z)=\frac{1-\cos z\cosh z+\sin z\sinh z}{\sin z\cosh z+\cos z\sinh z}.
$$
Take $c$ in the interval with endpoints $0.36678622834600027607704088049$ and $0.36678622834600027607704088050$. Let $u\in(0.6,0.75)$ solve $R(u)=c$, and $t\in(3.5,3.7)$ solve $R(t)=-c$. Choose $c$ such that
$$
\frac{x(u)d(t)+x(t)d(u)}{d(u)+d(t)}=q. \tag{3}
$$
The derivative of $R$ is $2\cosh z(\cosh z-\cos z)$ divided by the square of its denominator. It is positive wherever defined. The denominator is positive on the first interval and negative on the second. Thus the roots are continuous in $c$, with $u$ increasing and $t$ decreasing. The [interval calculation](check.py) certifies the bracket signs and opposite signs of the residual in (3) at the endpoints. At least one such $c$ exists. Uniqueness of the choice is unnecessary.

To locate the minima, set $h=\cosh^2(z)f'(z)$. Direct differentiation gives
$$
h=1-\cos z\cosh z+\sin z\sinh z-c(\sin z\cosh z+\cos z\sinh z),
\quad h'=2\cosh z(\sin z-c\cos z).
$$
On $[0,5]$, $h$ decreases from zero until $z=\arctan c$, increases until $\pi+\arctan c$, then decreases. Since $h(u)=0$, any later crossing is a local maximum of $f$. On $[-5,0]$, $h$ increases until $-\pi+\arctan c$ and decreases to zero. Its interior zero at $-t$ gives a minimum. For $z\ge5$, $f(z)>0.98$, and for $z\le-5$, $f(z)>-1.015$, by
$$
f(z)\ge\tanh z-\sqrt{1+c^2}/\cosh z.
$$
Comparing with $f(0)=c$ gives $U=f(u)$ and $L=f(-t)$.

| Quantity | Approximate value |
|---|---:|
| $u$ | 0.67806433684427 |
| $t$ | 3.61202189331718 |
| $U$ | 0.31448486814899 |
| $L$ | −1.04063980107642 |

Define $\eta=d(u)/(d(u)+d(t))$. Equation (3) gives $(1-\eta)U+\eta L=cq$. Consequently (2) at the symmetric limit yields
$$
\epsilon\ \ge\ \eta=0.07580169028808961246938639\ldots .
$$

## 4. Attain the bound

Let two groups $g=\pm1$ be equally likely for the maximally mixed signal. In group $g$ use the paths $gu,-gt$ with conditional weights $1-\eta,\eta$. A path with total weight $p$ has $\alpha=\sqrt{p/\cosh z}$. Reflection between the groups cancels the $Z$ term in completeness, so these four filters form a valid instrument.

Give the memory the orthogonal group label $g$ and nothing else. Within a group its states are identical. The best guess is therefore $gu$, correct with probability $1-\eta$, for both the sign and the entire path. This also explains why testing the binary sign avoids a loophole where one path is merely given several interchangeable names.

The flag reader must still reach the other three targets. After tracing out the flag, the logical qubit in group $g$ has Bloch vector
$$
(q,-g m,g m),\qquad m=(1-\eta)\tanh u-\eta\tanh t .
$$
Equation (3) gives the first coordinate. The mean of $d$ is zero, which makes the other two opposite. This state lies on the segment joining the two pure states with vectors $(q,-s q,s q)$ for $s=\pm1$. Their weights in the group are $(1+s g m/q)/2$.

In each group put the two conditional path kets, multiplied by square roots of their conditional weights, into the columns of $A$. Put the two weighted target kets into $B$. Then $AA^\dagger=BB^\dagger$. The columns of $A$ are independent since the two log scales differ, hence $A^{-1}B$ is unitary. This change of ensemble is implemented by a flag measurement whose bra coefficients for result $s$ are the entries of column $s$ of that unitary. Combining both blocks yields **one fixed flag measurement**. It needs no access to the memory.

Averaging the groups gives equal weight to the two signs. Pulling the final $X$ test back to the input gives all four effects
$$
E_{sr}=\tfrac14[I+q(sZ+rX+srY)] .
$$
Thus all three responses equal $q$ and both guessing bounds are attained. The [matrix replay](results.txt) constructs the block unitaries and checks the complete effects.

## 5. Away from the ideal limit

The dependence on precision is substantial. For exactly equal contrasts the same fixed $c$ gives the following lower bounds on sign error, rounded down.

| Common response | Minimum error guaranteed by (2) |
|---|---:|
| $1/\sqrt3$ | 7.5801% |
| 0.5773 | 6.2044% |
| 0.5770 | 3.9549% |
| 0.5760 | 0.4834% |
| 0.5750 | 0% |

Only the first row is proved optimal. For unequal measurements use (2) directly and take the lowest allowed bound over the joint uncertainties. A zero bound is inconclusive. Do not substitute the ideal value into a noisy experiment.

**A separate guarantee for guessing the complete history.** This test can still work at $a=b=1/2$. Let $P=\pi/2$, $S=\sinh P$, $C=\cosh P$, and $K=-\cosh r/\cos r$ at the root $\tan r=-\tanh r$ in $(P,\pi)$. R78 proves $\cosh y+K\cos y\ge0$ for all $y$ by convexity on $[P,\pi]$, evenness and the tails. Apply it to $P\pm z$ to get
$$
|K\sin z-S\sinh z|\le C\cosh z.
$$
Let $N=\sqrt{K^2+S^2}$, $H=(-K Y-S Z)/N$, and $\ell=\sqrt{1-(C/N)^2}$. Every path Bloch vector has projection on $H$ of magnitude at most $C/N$. Its component perpendicular to $H$ has length at least $\ell$.

For each guessed path choose the unit spin along that path's perpendicular component. The average observable $T$ formed by weighting those spins with the memory measurement effects is a contraction, since every term is bounded above and below by its effect tensored with $\pm I$. It anticommutes with $FH$. A correct history guess contributes at least $\ell$, an incorrect one at least $-1$. The two-observable version of (1) therefore gives
$$
\epsilon_{\rm full}\ge
\frac{\ell-\sqrt{1-((K b-S a)/N)^2}}{1+\ell}.
$$
The result at two halves is at least **0.2326%** full-history error. This lower bound may be loose and does not apply to the sign alone.

## 6. What would challenge this?

Randomly interleave history and phase-sensitive measurements after the same coupling. Have a separate memory decoder commit its guess before disclosure of the input, setting or outcome. Check both path calibration and the absence of communication. A decoder beating the conservative success bound established from the actual contrast intervals would reject the joint model. A poor decoder by itself establishes little about the best possible decoder. These tests concern the instrument, independent of whether anyone reads the stored result later.

The open physical question is whether a finite apparatus can supply and reuse the phase reference for both measurement blocks while respecting its own dynamics. This calculation supplies the unitary and assumes control over it. It does not derive that control from the observer axioms.

## Replay and scope

Run **python -B verify.py** from this folder with NumPy, python-flint, Lean and compiled Mathlib on the paths. The run used Python 3.12.14, NumPy 2.3.5, python-flint 0.9.0, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The [numerical script](check.py) alone needs only the Python packages. Interval arithmetic brackets the contacts. Floating point tests check the realization and 375 examples with nonorthogonal memory states.

[Edge](Edge.lean) proves finite weighted averaging, the scalar bound, its symmetric specialization and the derivative formula. [Guess](Guess.lean) proves the separate scalar bound and a conservative 0.2% cutoff. The [first report](Edge-log.txt) and [second report](Guess-log.txt) cover 17 statements. The operator model, the extrema argument and the construction are written proofs. No claim of complete machine formalization, experimental confirmation or priority is made.
