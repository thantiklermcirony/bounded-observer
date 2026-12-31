# How many signals can one clock serve at once?

**Daniel John Murray · Bounded Observer · R488 · 31 December 2026 · Research draft**

[Plain account](../Where-we-stand-R488.md) · [Interactive test](Ladder.html) · [Finite errors](Errors.md) · [Static implementation](Inside.md) · [Formal scope](Kernels.md)

A finite device can read time for a stream of pairs and return to its starting level after every pair. Ask it to serve several pairs across the same wait and the required energy range grows. The difference gives an experiment on what an observer can keep outstanding at once.

## 1. What is given

Use two-level signals with energy $G=g|1\rangle\langle1|$, $g>0$. A visit applies the same unitary $R$ to one signal and a finite hidden register with energy $H$. Each visit conserves $G+H$, with identity factors understood. The only evolution in a gap of $n$ ticks is $e^{-in\tau H/\hbar}$ on the register. Write $\phi=g\tau/\hbar$. The carriers are held fixed during the gap. As [R487](../Draft-R487/Resource.md) proves, common free evolution on signals and register erases all delay contrast in this protocol.

The register starts independently in a fixed arbitrary state $\rho$ on $h$ levels, with arbitrary degeneracies or coherence. In particular the start need not be completely mixed. Fresh experiments use the same state. Reuse of one preparation is a separate claim proved for the explicit construction.

At width $j$, prepare $j$ singlets $|s\rangle=(|01\rangle-|10\rangle)/\sqrt2$. Send their first halves in order, wait, then send the partners in the same order. Read singlet membership separately. A pair escaping the singlet gives answer 1. Write $p_n$ for the single-pair escape probability.

## 2. The exact test and conclusion

Fix $k\ge2$. Require just these ideal probabilities.

* At each width from 1 through $k$, **all** pairs return to the singlet with certainty at zero delay.
* At width one, $`0<p_1<1/2`$ and $p_2=4p_1(1-p_1)$.

Then $p_1=\sin^2\phi$. For every width $j\le k$ and integer delay $n$, the full table of answers is that of **independent** trials with common escape probability
$$
p_n=\sin^2(n\phi).
$$
The inference is $\phi=\pm\arcsin\sqrt{p_1}$ modulo $\pi$. No finite period is assumed. All these probabilities are fixed because $\cos(2\phi)=1-2p_1$.

Most importantly, each initially occupied register energy requires its entire chain of neighbors from $-k g$ to $+k g$ relative to it. Hence
$$
h\ge2k+1,\qquad E_{\max}-E_{\min}\ge2kg .
$$
For $p_1=(2-\sqrt2)/4$ and $p_2=1/2$, the two-pair disagreement is $1/4$ at one tick and $1/2$ at two. The first certainty occurs at four ticks and the probability repeats every eight ticks. Over compatible choices of the gap, the smallest possible energy width times $\tau/\hbar$ is $k\pi/4$. [Sharp configurations and a test at the next width](Capacity.md) show exactly how the finite device runs out of room.

The key change from [R487](../Draft-R487/Main.md) is the preparation. A completely mixed finite register is excluded by the exact energy test. Dropping that preparation removes the earlier inference that the register must have even dimension. Adding conservation and the zero-delay checks gives a different inference. The carrier ports, energy split and allowed controls are still inputs to this result.

## 3. Why the two-pair check matters to a one-pair inference

Use a purification $x$ of the hidden state and leave its reference untouched. Write $R$ in carrier blocks as $`\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)`$. Put $W=R_2 R_1$ on two carrier slots. Perfect single return means

```math
W|s,x\rangle=|s,y\rangle,\qquad DAx-CBx=ADx-BCx=y,\quad \|y\|=1.
```

In the width-two experiment, the first two carriers enter in $I_4/4$. They must still have this marginal after their visits, because the final pairs are perfect singlets and subsequent operations never act on these first carriers. The singlet component of their input already supplies the entire output singlet probability $1/4$. Positivity prevents any triplet input from contributing. In particular the symmetric $01+10$ input gives
$$
DAx+CBx=ADx+BCx.
$$
Thus $u=-CBx=-BCx$. This is equality on the prepared vector. No global commutation of the hidden blocks has been assumed.

From $R_1|s,x\rangle=R_2^\dagger|s,y\rangle$ we read off $C^\dagger y=-Bx$ and $B^\dagger y=-Cx$. Define

```math
r=\langle y,u\rangle=\|Bx\|^2=\|Cx\|^2,\qquad b=\|u\|^2.
```

Then $0\le r\le1$ and $r^2\le b\le r$. A block that changes carrier energy by $g$ changes hidden energy by $-g$, and conversely. Factoring out the final hidden evolution, the two routes contributing $u$ acquire opposite phases and the two unchanged routes acquire none. The singlet survival vector is $y-(1-\cos n\phi)u$. Therefore
$$
p_n=2r(1-\cos n\phi)-b(1-\cos n\phi)^2 .
$$

## 4. Two short delays force a flip

Let $z=1-\cos\phi$, $w=\sin^2\phi$ and $q=rw$. Expansion gives
$$
p_1=q+(r-b)z^2,\qquad p_2=4q(1-q)-4(b-r^2)w^2.
$$
Consequently
$$
4p_1(1-p_1)-p_2
=4\big[(1-p_1-q)(r-b)z^2+(b-r^2)w^2\big]\ge0 .
$$
The first coefficient is positive because $q\le p_1<1/2$. Under equality, $p_1=q>0$ forces both $z,w$ positive. Thus $r=b=r^2$ and $r=1$. Each possible carrier input bit flips with certainty on the first visit. [Lean checks this implication](Speed.lean).

## 5. From one flip to a whole sequence

Suppose the first $j-1$ visits flip every input word, where $2\le j\le k$. Given a computational input word, the hidden state after these visits is a definite vector. Distinct input words have distinct first outputs. In the zero-delay width-$`(j-1)`$ experiment, the next input is the partner of the first bit. Its output must be the complement of the first output, by perfect singlet return. This partner therefore flips with certainty on each such hidden vector. One may check this by resolving the first outputs in the computational basis. Later visits cannot alter those bits.

Use instead the width-$`j`$ experiment with the same prefix. The $`j`$th fresh first half is uniformly random and independent. All first outputs have the joint marginal $I/2^j$ because of the zero-delay return. Conditional on any fixed preceding output, the next output is uniform. One of the two input values is already known to flip with certainty, so the other must flip with certainty as well. This proves the induction.

For an input word $a$ of length $j$ and weight $|a|$, the hidden shift at the gap is $(2|a|-j)g$. The delay contributes the scalar $e^{-in\phi(2|a|-j)}$ in addition to a common hidden evolution. For a coherent preparation let $T_{b,a}$ be the partner block taking the input complement of $a$ to an output word $b$. Write $V=e^{-i\tau H/\hbar}$. Conservation gives
$
T_{b,a}V^n=e^{in\phi(j-|a|-|b|)} V^n T_{b,a}.
$
Wrong output branches vanish at zero delay and hence remain zero. The surviving $b=a$ has the claimed phase. This works also with degenerate energy levels.

The zero-delay return fixes the relative signs of all branches and gives the same final hidden vector for each. The additional phase factors independently over the first input bits. Up to a common phase each resulting pair is
$$
(e^{-in\phi}|01\rangle-e^{in\phi}|10\rangle)/\sqrt2 .
$$
The register factors out. This proves the joint law. [The direct simulation](ladder.py) checks complete states before measuring the pairs.

## 6. Scope

For the worked four-tick curve, width one with perfect zero return is possible on three levels. Width two is possible on five. Within this conserving model the extra check selects the largest disagreement in the [earlier family](../Draft-R487/Doubles.md). This is compatible with the passive phase controller on the tested tables. It does not identify the implementation. [Counterexamples](Rivals.md) explain what can happen if the extra check is dropped.
