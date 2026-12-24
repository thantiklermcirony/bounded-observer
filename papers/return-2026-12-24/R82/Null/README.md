# The quarter test

[R82](../README.md) · [Move the controls](../Demo/index.html) · [Exact calculation](check.py) · [Results](results.txt) · [Lean](Null.lean) · [Axioms](Lean-log.txt)

Two devices can give the same answer whenever we send one pair of opposite labels through them. One exchanges amplitudes coherently. The other sometimes swaps the labels and otherwise leaves them alone. A third particle lets these alternatives interfere.

## What kind of noise is allowed?

Keep the [two internal labels](../Bridge/README.md). At each collision allow the entire triplet sector to be left undisturbed, and the singlet sector to be preserved. A dilation sends every triplet vector to itself times the same environment vector, since superpositions are preserved. The singlet can carry a different environment vector. Only their complex overlap, of modulus at most one, affects the channel. This sector-preserving assumption is stronger than rotation covariance.

For an input with opposite labels, the exchange probability $p$ fixes the real part of this overlap to $1-2p$. At $`0<p<1`$, set $x=\sqrt{(1-p)/p}$. The two endpoints of the vertical chord in the unit disk are $(x+i)/(x-i)$ and its conjugate. The entire chord is therefore the mixture of $R(x)$ and $R(-x)$ with weights $(1+h)/2,(1-h)/2$, where $-1\le h\le1$. Its action is

$$
\mathcal E_{x,h}(\rho)=
\frac{x^2\rho+P\rho P+ihx(\rho P-P\rho)}{1+x^2}.
$$

The case $h=0$ is a random swap, which can still carry quantum states. Full coherence corresponds to $|h|=1$. Independent environments let us compose the reduced channels. We test this particular class, without ruling out all classical explanations.

## A fair choice of order

Take two equal positive rapidity gaps $u$ and use channel $(x,h)$ at both. The outer gap $2u$ has its own pair calibration $(z,k)$. Prepare singlet 12 and a mixed third spin. Choose with equal probability between the chronological orders 12,13,23 and 23,13,12. Count a success when 13 exits in a singlet. Put $D=(1+x^2)^2(1+z^2)$. The [full eight-dimensional calculation](check.py) gives

$$
P_L-\tfrac14=\frac{3z(z-2hkx)}{4(1+x^2)(1+z^2)},\qquad
P_R-\tfrac14=\frac{3x[2h^2x(1-z^2)+2hkz(x^2-1)+x(z^2+2)]}{4D}.
$$

Each order by itself can mislead. With $x=z=1,h=1/2,k=1$, the first reads exactly one quarter and the second reads $17/32$. Their fair mean $\bar P$ has the special property

$$
\frac{8D}{3}(\bar P-\tfrac14)=
2x^2(1-h^2)(1+z^2)+4x^2h^2(1-k^2)+(z-2hkx)^2.
$$

Every summand is nonnegative. For $x>0,z\ge0$, **the mean is exactly one quarter if and only if $z=2x$ and $h=k=\pm1$**. No value of the coupling scale was supplied. This predicts $p(2u)=p(u)/(4-3p(u))$. It remains a conditional prediction of a saturated test.

A detector with known positive gain $g$ reads $P_d=1/4+g(\bar P-1/4)$. The same equality holds at its output. If an upper confidence bound, including systematic errors, is $P_d\le 1/4+\epsilon$, then

$$
1-h^2\le \frac{4(1+x^2)^2}{3g x^2}\epsilon .
$$

This bound weakens near pure transmission, pure exchange or zero gain. A finite sample never certifies exact equality. The [Lean statements](Null.lean) prove the decomposition, equality conditions, transfer through a positive gain and finite-error inequality starting from the two probabilities.

## Two ways to fool a stronger interpretation

* Toss a single hidden fair coin per launch. Use $R(x)$ everywhere for heads and its conjugate everywhere for tails, using $z=2x$ at double spacing. Every isolated pair channel sees $h=0$. Each complete run gives one quarter. The assumption about independent environments did real work.
* Relax the internal symmetry to conservation of one charge. [Four exact alternatives](../Rival/README.md) give one quarter at equal spacing. On fresh launches also check whether the original singlet survives. That separates the target from the three alternatives.

[The two-choice test](../Mirror/README.md) extends the argument to unequal gaps, finite packets and a specified class of correlated signs.
