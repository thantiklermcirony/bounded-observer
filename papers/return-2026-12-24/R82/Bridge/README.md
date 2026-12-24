# Can one spin comparison certify all eight amplitudes?

[R82](../README.md) · [Matrix derivation](check.py) · [Examples](results.txt) · [Lean](Bridge.lean) · [Axioms](Lean-log.txt)

The observer prepares two particles in a singlet and sends a third in a mixed state. The observer never needs to choose which way is up. Can the probability of finding the **outer** particles in a singlet decide whether changing the collision order changes *any* internal state?

## From the bounded coordinate to the input class

Use units with light speed one. In one spatial dimension let rapidity be $`\theta=\mathrm{artanh}\,v`$. For three collinear modes in decreasing rapidity order let $a=\theta_1-\theta_2$ and $b=\theta_2-\theta_3$. The bounded relative velocities compose by $(r+s)/(1+rs)$ because the rapidities add. We supply relativistic kinematics. The same mathematics describes other bounded composition laws, so this correspondence alone cannot select kinematics.

Each line carries a two-dimensional internal degree of freedom. A unitary commuting with all common SU(2) rotations acts by phases on the one-dimensional singlet and three-dimensional triplet. Indeed the total angular momentum squared separates them, rotations about one axis diagonalize the triplet, and raising and lowering connect its three states. Divide out the triplet phase. For any relative phase $q\ne1$ there is a real $x=i(q+1)/(q-1)$ such that

$$
R(x)=\frac{xI-iP}{x-i},\qquad q=\frac{x+i}{x-i},\qquad p=\frac{1}{1+x^2}.
$$

$P$ exchanges the two internal labels and $p$ is the probability of seeing opposite inputs exchanged in a fixed label basis. The identity case $q=1$ lies outside this chart. For the main theorem take finite $x$ with $`0<p<1`$ at positive gaps. Threshold reversal and the continuous extension $x(0)=0$ are explicit. The spin degree of freedom need not be ordinary spatial spin.

## Two orders

Write $x=f(a), y=f(b), z=f(a+b)$ and $D=(1+x^2)(1+y^2)(1+z^2)$. Keep labels attached to rapidity lines. The products applying the rightmost matrix first are

$$
L=R_{23}(y)R_{13}(z)R_{12}(x),\qquad
R=R_{12}(x)R_{13}(z)R_{23}(y).
$$

These are separate preparations with different separations. In an already factorized field theory they are two decompositions of one amplitude. Never sum them coherently as two extra paths. Direct multiplication gives

```math
L-R=\frac{(z-x-y)[P_{12},P_{23}]}{(x-i)(y-i)(z-i)},\qquad
\|L-R\|_{\rm op}^2=\frac{3(z-x-y)^2}{D}.
```

For the commutator $K$, $(K^\dagger K)^2=3K^\dagger K$ and its rank is four. This proves the norm formula on the entire eight-dimensional space, including arbitrary superpositions. The norm comparison fixes the same triplet phase convention in both products.

Prepare $(I-P_{12})/4$ and measure $(I-P_{13})/2$. If $A=xyz-x-y+2z$, $B=xyz+2x+2y-z$ and $C=xy-2xz+yz-1$, the two probabilities are $(A^2+C^2)/(4D)$ and $(B^2+C^2)/(4D)$. Their difference is

$$
\Delta=\frac{3(z-x-y)(2xyz+x+y+z)}{4D}.
$$

On the positive branch $|z-x-y|\le 2xyz+x+y+z$. Thus **every input** obeys $`\|L-R\|_{\rm op}^2\le 4|\Delta|`$. Equality occurs at $x=y=0,z=1$ and the constant is approached from the interior. A small observed difference must include sampling and calibration uncertainty. With signed inputs the local claim fails. At $(1,1,-2/3)$ both readings equal $37/52$ and the squared norm is $48/13$.

## Can the false root persist at every speed?

The answer is no for a continuous odd real function on the entire rapidity line. Suppose both readings agree at all nonnegative pairs. Then either $z=x+y$ or $2xyz+x+y+z=0$. If $f(u)=0$ for positive $u$, setting $a=b=u/2$ forces $f(u/2)=0$ under either alternative. Each zero generates all nonnegative integer multiples by the same equation. Continuity and the increasingly fine grids force $f=0$ on the positive line. Otherwise the sign stays constant, the second alternative is impossible for positive inputs and additivity follows. Oddness extends additivity to all real arguments. A continuous additive function is linear. Conversely $f(u)=u f(1)$ suffices, including the constant swap at slope zero.

The [Lean theorem](Bridge.lean) proves this equivalence for the scalar readings. The matrix traces and norm are separate exact symbolic checks. The [randomized test](../Mirror/README.md) removes the false root pointwise. The [combined theorem](../Synthesis/README.md) allows a loss of coherence at every collision.
