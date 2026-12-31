# A reference of dimension 48 with sixth-order disturbance

**R498 · [Main result](Power.md) · [Construction](Graph.md) · [Matrix check](device.py) · [Results](device.txt)**

Use three core qubits. Each consults the other two. Correct a sign only when both neighbors agree with each other and disagree with it. Use the same three operators per vertex as in [the trial](Graph.md). There are nine equiprobable choices. The correction operators still have even and odd computational parity. With three qubits the largest even weight difference is two and the largest odd difference is three. Choose output energy $b=2$ on the even correction and $b=3$ on the odd correction. The required even input levels are $0,2,4,6$, supplied by the incoming signal and two compressed copies at sector $j=2$ with probabilities $\binom3i/8$. Extraction uses the fresh signal alone. The buffer dimension is $1+2+3=6$ and the core dimension is eight.

## Cancellation

Let $C_v$ be the projector with precisely one minus at $v$ and $C_0$ the all-plus projector. Set $s=t^2$ and prepare
$$
 c_s=(1-3s/4)C_0+(s/4)\sum_v C_v .
$$
For small $s\ge0$ this is a density matrix. Write $T_s=I+sG_0+s^2G_1+O(s^3)$ for the core channel on the even trial. Both corrections annihilate the all-plus vector, so $K$ does too on its prepared input. The failure operator there acts as the identity.

On the extraction branch the failure factors for the two even signal energies are $\mathrm{diag}(1,r)$ and $\mathrm{diag}(r,1)$ on qubit $v$, where $r=\sqrt{1-2s}$. The exact core channel on this branch is
$$
 c\mapsto (1-s-\lambda)c+sX_v c X_v+\lambda Z_v c Z_v,\qquad
 \lambda=(1-s-r)/2=\frac{s^2}{2(1-s+r)} .
$$
Here $Z_v$ flips the $X$ sign at $v$. We obtain
$$
 G_0 C_0=0,\quad G_1 C_0=\frac1{36}\sum_v(C_v-C_0),\quad
 G_0 C_v=(C_0-C_v)/9 .
$$
In the one-minus configuration only that minus can be corrected. Its jump occurs at rate $1/9$. The $X$ conjugations fix all these projectors. Substitution gives $T_s(c_s)-c_s=O(s^3)$.

The order is exact for this family. Project onto the state with minuses at two specified vertices $v,w$. It has zero initial probability. Extraction at $v$ alone adds at least $\lambda(s/4)/9$ from $C_w$, and all other branch probabilities are nonnegative. This bounds the trace distance below by a positive multiple of $s^3$. Together the estimates prove $\Theta(t^6)$, leaving open the best possible power at dimension 48.

## Two readouts

For even arrival probability $p$ the stationary sector weights are $(1,1,p)/(2+p)$. The full reference distance equals the core distance times $p^2/(2+p)$, which is $1/3$ on the even signal and $1/10$ on each sign message. Since $c_s$ is diagonal in the sign basis, $\mathrm{Tr}(X_v c_s)=1-s/2$ and $\mathrm{Tr}(X_v c_s Z_v)=0$. The forbidden entry and row gap are
$$
 B=\frac{t(1-s/2)(1+\sqrt{1-2s})}{18\sqrt2},\qquad
 q(+|+)-q(+|-)=\frac{t(1-s/2)}{15}.
$$
The [calculation](device.py) builds the correction matrices on all eight core states and the occupied input energy directions. It checks their isometric lifts, computes the core state and extraction interference directly, and uses the stationary weights for the final errors. It omits unused environmental extensions. At $t=0.08$ the row difference is approximately $0.0053163$ and the marginal return error is about $1.25\cdot10^{-9}$. These are ideal-model calculations. Measuring such a small error is a separate issue.
