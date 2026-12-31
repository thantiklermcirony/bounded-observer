# When making a record sharper amplifies the wrong answer

[Reconstruction](Reconstruction.md) · [Four-source replay](planes.py) · [Output](planes.txt) · [Balanced replay](threshold.py) · [Output](threshold.txt)

The two-plane proof uses arbitrarily accurate inputs and as many fresh copies as needed. This worked example asks what happens at a finite separation, with preparation noise and a cost for every failed comparison. It uses additional specified sources. The two-source test in the main paper is a separate algebra reconstruction.

## From less than one per cent to almost all the weight

Let $x,y,z$ be orthonormal memory labels. The target is $z$. Supply rays $x,x+a z,y,y+a z$ after normalization. In each arm compare the untilted and tilted ray and keep a minus. Choose either arm fairly. A success gives half the projection onto the corresponding plane. Its probability is $t/2$ where $t=a^2/(1+a^2)$. The two arms together give eigenvalues $(1/4,1/4,1/2)$ in the indicated basis.

Now compare independent copies of this mixture with each other and retain the plus branch. Repeat on the resulting outputs. With $a=1/10$ the largest initial target population in any source is $1/101$. Twelve rounds give $0.99726554$ target population, costing an estimated 12.32 million original inputs per output. Twenty rounds fall short of $0.99999$. Round 21 reaches $0.999994615$ at about 6.34 billion original inputs. In each round failures discard both inputs and require restarting, so the mean copy cost multiplies by two divided by the success probability.

This is a high cost for one particular preparation method. Nothing here requires all methods to pay it. With 5% white admixture on all four sources, round 30 instead gives approximately **0.00955** target population. Sharpening amplifies the largest eigenvalue, wherever its direction has moved.

## A balanced version with an exact boundary

Use six source types. For each $u=x,y$ choose $u$ and $u\pm a z$ with either tilt equally likely when the tilted input is called for. Every ray $v$ is supplied as
$$
\rho_v=rP_v+sI,\qquad s=\epsilon/3,\quad r=1-\epsilon,\quad 0\le\epsilon<1.
$$
Here $P_v$ is the normalized ray projector. The white admixture $\epsilon$ is a specific source model, separate from reporting errors. Assume the exact comparison instrument. Averaging the two tilts cancels the rotated off-diagonal terms.

Let $p$ be the minus probability for two copies of an untilted input and $q$ for an untilted and its tilted partner. Then
$$
p=2s-3s^2,\qquad q=p+r^2t/2,\qquad r=\sqrt{1-3p}.
$$
For a pair with ideal projectors $P,Q$, four times the unnormalized minus output is
$$
2s(1-s)I+r^2(P-Q)^2+rs(P+Q).
$$
Averaging across arms and tilts gives diagonal $(D,D,Z)$ with
$$
D=2s(1-s)+r^2t/2+rs(2-t)/2,\qquad
Z=2s(1-s)+r^2t+rst.
$$
Their sum is $2D+Z=4q$. The difference is $Z-D=r(t-2s)/2$. Thus the target wins exactly when
$$
\boxed{\epsilon<\frac{3t}{2}}
\qquad\text{or equivalently}\qquad
\boxed{q-p>(1-3p)(1-\sqrt{1-3p})/3}.
$$
The second criterion uses sign rates alone under the stated symmetry and noise model. The case $q=0$ gives no retained state.

If the target population is $b$ the other two are both $(1-b)/2$. One plus round changes the target by
$$
b'-b=\frac{b(1-b)(3b-1)}{2(1+(1-b)^2/2+b^2)} .
$$
Below the noise boundary the target tends to one. At the boundary it stays at one third. Above it the target tends to zero and the two other directions share the weight. The **next plus frequency** on two independent copies tends respectively to $1$, $2/3$, or $3/4$. Every finite-round curve is continuous. The abrupt change belongs to the limiting protocol.

There is also an internal cross-check. For the balanced state $M$ with diagonal $(d,d,b)$,

```math
\mathrm{Tr}\,M^3-\mathrm{Tr}\,M^2+2/9=2(b-d)^3/9.
```

The two trace moments follow from successive sign products on copies, as in R507. This checks the inferred ordering without measuring $z$ directly. Near the tie the cubic signal is weak. With a tilted amplitude of $1/10$, the critical admixture is $3/202$, about 1.485%.

## Spending copies before the first comparison

One can first apply a plus round to each individual source type, always using two independent copies of the same type. This keeps the eigenbasis and changes the smaller eigenvalue to

```math
s'=\frac{s+s^2}{2-4s+6s^2}<s\quad(0<s<1/3).
```

At 5% admixture and $a=1/10$, one preliminary round still fails. Two rounds cross the threshold but give a small advantage that is expensive to amplify. Of the 13 schedules tested, six preliminary rounds then eleven final rounds have the lowest mean cost to reach target population $0.99$, about $4.89\times10^8$ original inputs. Two preliminary rounds cost about $5.68\times10^{13}$ for the same target. This search compares only equal numbers of preliminary rounds on each source with restarts and a fixed stopping target.

The result distinguishes whether preparation is possible in a limit from whether a finite observer can afford it. The experiment is a model prediction. The sources, independence, stable mapping of the labels, retention of earlier preparations and the absence of drift in the comparator must each be checked separately.
