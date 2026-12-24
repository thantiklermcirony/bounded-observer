# When guessing the direction becomes as hard as identifying the route

**Daniel John Murray · Bounded Observer programme · R79 · 24 December 2026**

[Research guide](../README.md) · [R78 memory model](../Memory/README.md) · [Lean](Witness.lean) · [Compiler](Lean-log.txt) · [Certificates and devices](check.py) · [Results](results.txt)

R78 allowed a perfect final comparison of phase. What if the object used for that comparison fits on a finite ladder of energy levels? The comparison then has a known visibility limit. We can now compute what this costs a **second** observer who is trying to recover the route from an isolated memory.

Give the first observer priority. Maximize the common response of the three R78 tests. Within that optimum, the second observer can try to guess either the direction of the scale change or the label of the exact history. Optimize the design separately for each guessing task.

| Levels $D$ | Best final visibility | Best common response | Least direction error | Least exact-label error |
|---:|---:|---:|---:|---:|
| 2 | 0.50000 | 0.33333 | 13.4131% | 17.7919% |
| 3 | 0.70711 | 0.44721 | 13.0766% | 14.6822% |
| 4 | 0.80902 | 0.49655 | 12.1812% | 12.5667% |
| 5 | 0.86603 | 0.52223 | 11.1963% | 11.2151% |
| 6 | 0.90097 | 0.53731 | 10.3282% | 10.3282% |
| 10 | 0.95949 | 0.56144 | 8.7455% | 8.7455% |
| Ideal | 1 | 0.57735 | 7.5802% | 7.5802% |

**For every integer $D\ge6$ the last two optima coincide.** Four histories attain both simultaneously. With two through five levels they differ strictly. The smaller errors in the direction column at these sizes are infima. Approaching them requires distinguishing the sign of a scale arbitrarily close to zero. This distinction would matter in a laboratory with a detection floor. All numbers concern the model, with no observed data.

## 1. Pay for the last question

Take signal energies $0,1$ in the $Z$ basis. The first operation is exactly the [isolated memory model](../Memory/README.md). Each path has
$$
M_j=\alpha_j\exp[(1+i)z_j Z/2],\quad \sum_j M_j^\dagger M_j=I.
$$
Write a distinct flag and a normalized memory ket depending only on $j$. A binary measurement on the flag with sign observable $F$ gives $s$. Nobody reads the memory to set the instrument. The last sign $r$ comes from a separate measurement with effective observable $g X$ on the signal, calibrated on a bypass, $0\le g\le1$. It uses a fresh independent ladder with levels $0,\ldots,D-1$, energy-conserving coupling, invariant readout and no other phase supply. No transfer of the ladder to the earlier operations is allowed. The earlier filters and the flag reader act within fixed energy sectors. Their coupling parameters remain supplied.

This separation is important. The [block study](../Block/README.md) allows an entirely redesigned joint measurement. A signal encoded at one degenerate energy can instead use the [relational construction](../Relational/README.md). Neither is governed by the following table of isolated readout costs.

For a ladder state with populations $p_j$ the off-diagonal entry of the effective observable is bounded by
$$
\sum_{j=0}^{D-2}|\rho_{j,j+1}|\le\sum_j\sqrt{p_jp_{j+1}}\le \cos\frac{\pi}{D+1}=g_D .
$$
Conservation pairs only adjacent levels, and the global observable is a contraction. The last sum is the quadratic form of a path matrix with off-diagonal entries $1/2$. Its strictly positive sine eigenvector gives the maximum. The [Lean certificate](Witness.lean) bounds a symmetric nonnegative form by the eigenvalue of any strictly positive eigenvector. Take amplitudes $\sqrt{2/(D+1)}\sin((j+1)\pi/(D+1))$ and swap $|0,j+1\rangle$ with $|1,j\rangle$ as the measured observable, returning a fair coin on the two singletons. This attains $g_D$. This visibility and optimizing state are established results. [Navascués and Popescu, §5.3 and Appendix E](https://arxiv.org/pdf/1211.2101)

Let $a,b,v$ be the measured half-differences of means $s,sr,r$ on opposite $Z,Y,X$ inputs respectively. For $g>0$ put $b_0=b/g$, $v_0=v/g$. In the logical two-dimensional span of $|00\rangle, |11\rangle$ used in R78, $a,b_0,v_0$ are the expectations of $FZ,-FY,X$. They are contractions that anticommute in pairs, so the sum of squared expectations is at most one. For $a=b=v$ this proves the maximum cannot exceed
$$
q(g)=g/\sqrt{2+g^2}.
$$
It is increasing. Take $g=g_D$ and write $w=1/\sqrt{2+g^2}$. The desired logical vector $(a,b_0,v_0)=(gw,w,w)$ is a unit vector. The constructions below attain this vector. One level has zero phase visibility and lies outside the nonzero task.

## 2. The restriction on each memory answer

For one path define
$$
x(z)=\cos z/\cosh z,\qquad d(z)=\tanh z-g\sin z/\cosh z .
$$
Its logical Bloch vector is $(x(z),-\sin z/\cosh z,\tanh z)$. Weights in the route check are $|\alpha_j|^2\cosh z_j$ from maximally mixed input. Test the route directly on other randomized launches with that same coupling. For direction take a sign guess $G$ on the remote memory. A zero scale is assigned to the positive side.

The three contractions $F(gZ-Y)/\sqrt{1+g^2}$, $X$, $G(Z+gY)/\sqrt{1+g^2}$ anticommute in pairs. It follows that the additional coordinate $`D_*=\langle G(Z+gY)\rangle`$ obeys

```math
(ga+b_0)^2+(1+g^2)v_0^2+D_*^2\le1+g^2. \tag{1}
```

At the target $`D_*=0`$. In fact, condition first on **any** memory outcome of positive weight. The other three *original* means still lie in the unit ball. Their average is the unit target, so they all coincide with that target. This follows by taking the dot product with the target or by [the posterior lemma](Witness.lean). Now apply (1) to that conditional state with $G=I$. Tracing out the flag gives two equations on its conditional distribution of paths,
$$
\mathbb E x=w,\qquad \mathbb E d=0. \tag{2}
$$
In particular these equations hold separately for every guess of a complete path. They also hold after reflecting $z$ to $-z$ throughout any one conditional distribution.

**Conversely**, take a distribution meeting (2) and mix it equally with its reflection. Write orthogonal group labels into the memory. Label all paths separately in the flag. For total path probability $p$ use $\alpha=\sqrt{p/\cosh z}$. Reflection enforces completeness. In each group the logical mean has the form $(w,-m,gm)$ and lies on the segment joining $(w,-s w,s g w)$ for $s=\pm1$. These endpoints are pure. The flag purifies the conditional logical mean and allows this two-state ensemble to be read out. Explicitly, make arrays of weighted input and desired output columns, padding with zero columns if necessary. Their products with their adjoints coincide. The singular value decomposition gives a unitary right multiplier taking one to the other. Combine the group unitaries into one flag measurement. The final $gX$ readout then gives all four effects
$$
E_{sr}=(I+q(g)(sZ+rX+srY))/4 .
$$
The [matrix tests](check.py) check these operators for every input, including the three-column cases.

## 3. Direction and the special role of zero

For a slope $c$ write $f_c=d+cx$, $U=\min_{z\ge0}f_c(z)$ and $L=\min_{z\in\mathbb R} f_c(z)$ at the slopes below. A correct sign guess puts the reflected path in the positive half-line. Averaging the scores gives
$$
\epsilon_{\rm sign}\ \ge\
\frac{U-cv_0-\sqrt{1+g^2-(ga+b_0)^2-(1+g^2)v_0^2}}{U-L}. \tag{3}
$$
Take the maximum with zero. This follows directly from (1) and needs no exact target. At the target the numerator becomes $U-cw$. For noisy data minimize the bound over a joint uncertainty region including the measured $g$. The sharper exact-label argument below uses saturation.

The extrema are controlled by

```math
h(z)=\cosh^2 z\, f'_c(z)
=1+g(\sin z\sinh z-\cos z\cosh z)-c(\sin z\cosh z+\cos z\sinh z),
\quad h'=2\cosh z(g\sin z-c\cos z).
```

In all the brackets below $`0<c<0.74`$, $1/2\le g\le1$. With $\beta=\arctan(c/g)$, $h$ increases on $[-5,\beta-\pi]$ and decreases to $1-g$ on the rest of the negative interval. Thus a root $-t$ with $h'(-t)>0$ supplies the interior minimum. On $[0,5]$ the only possible interior minimum is at a root $u$ in $(\beta,\beta+\pi)$. Compare it with $f_c(0)=c$. The tails use $f_c(z)\ge\tanh z-\sqrt{g^2+c^2}/\cosh z$, greater than $0.98$ for $z\ge5$ and greater than $-1.017$ for $z\le-5$. The negative minimum in each case is below $-1.018$. For positive $z$, $d(z)\ge0$ and $|cx(z)|\le c$.

### Six levels and above

Solve $h(u)=h(-t)=0$ and
$$
(x(u)-w)d(t)+(x(t)-w)d(u)=0 . \tag{4}
$$
Here $`U=f_c(u)<c`$ and $L=f_c(-t)$. The distribution on $u,-t$ with probability $e=d(u)/(d(u)+d(t))$ on the negative point obeys (2). Its direction and exact-label errors both equal $e=(U-cw)/(U-L)$. No decoder can do better since the label determines the sign.

The [certificate](check.py) covers the entire interval $0.90096\le g\le1$, which includes every $D\ge6$. For $0.36\le c\le0.39$, signs at the corners and the shape of $h$ isolate $`0.55<u<0.74`$ and $`3.54<t<3.64`$. Testing $`f_c(0.575)<c`$ forces the strict positive minimum. At either endpoint of the slope range, bracket both roots over each of 128 closed visibility intervals. Since $h$ is affine in $g$, intermediate roots stay between the endpoint roots. Interval evaluation gives opposite signs of (4) at the two slopes throughout. Continuity supplies a solution for every such $g$.

### Two through five levels

Choose $c$ so that the positive minimum ties the origin, $f_c(u)=c=U$. Solve $h(u)=h(-t)=0$ as before. Set

```math
e=(c-cw)/(c-L),\qquad p=e\,d(t)/d(u),\qquad r=1-p-e .
```

All three weights $r,p,e$ on $0,u,-t$ are strictly positive and obey (2). In a group guessing the negative sign the exact zero would be wrong. Replace zero by any sufficiently small $\delta>0$ before reflection and solve the three linear equations for the weights afresh. The points in the $(x,d)$ plane form a nondegenerate triangle since two lie on one supporting line and the third strictly below. The weights vary continuously and stay positive. Error approaches $e$ from above.

Equality would force support at the three contacts in every reflected group and their weights are unique. A negative guess would need a *correctly* classified zero, impossible under the convention. Using only positive guesses also fails since $p\tanh u-e\tanh t>0$, whereas completeness requires zero average of $\tanh z$. Thus the sign optimum is an infimum.

## 4. The exact-label gap at small sizes

For $D=2,3,4,5$, solve (4) with the two stationary equations again. Use the separate roots in the [full-label table](results.txt). They need not minimize $f_c$ on the positive half-line. The proposed optimum is $e=d(u)/(d(u)+d(t))$. The two-point distribution attains it. We now exclude all better conditional distributions.

Reflect the scale of the guessed label to $z\ge0$. If that label has mass greater than $1-e$, then

```math
u-0.025<z<u+0.12 .
```

Indeed $x\ge-0.14$ globally and $x$ decreases up to $\pi/2$. At the left endpoint $(1-e)x-e(0.14)>w$. On the right use $|d|\le\sqrt{1+g^2}$ and $(1-e)d(u+0.12)>e\sqrt{1+g^2}$. The function $d$ increases up to $\pi$ by the derivative formula with $c=0$, and its lower bound $\tanh\pi-1/\cosh\pi$ beyond $\pi$ exceeds $d(u+0.12)$.

Choose a separate slope for each possible correct label in this short interval,
$$
k=c-1.2(z-u),\qquad
L(k)=\min_y f_k(y),\qquad
B(z)=(1-e)f_k(z)+e L(k)-k w .
$$
Here $f_k(z)>0>L(k)$. Equation (2) would force $B(z)<0$ if the label mass exceeded $1-e$. Instead $B(u)=B'(u)=0$ by (4), the contact weights and stationarity. With $y$ the minimizing negative contact for $k$, differentiation gives
$$
B''(z)=(1-e)\left[\partial_z^2 f_k(z)-2.4 x'(z)\right]
-e(1.2)^2\frac{x'(y)^2}{\partial_y^2 f_k(y)}.
$$
The partial derivatives treat $k$ as constant. The last term follows from differentiating $\partial_y f_k(y)=0$. The [certificate](check.py) encloses the moving negative contact and proves $B''>0$ on 48 closed slices covering each window. Thus $B\ge0$. The conditional bound for every label proves the average bound for any memory decoder.

## 5. Audit boundary

Individual contacts are located approximately, then bracketed independently with 240-bit Arb arithmetic. Eliminate $c$ using $h(u)=0$. Bracket $t$ with $h(-t)=0$. Opposite residual signs at the two ends of a small $u$ interval give existence by continuity. The script checks inequalities on enclosures, with the algebraic equalities coming from the written argument. It also tests the actual effects of 28 devices. The positive-operator reduction, contact arguments, interval method and unitary construction use written proofs. Lean covers the scalar spectral bound, posterior rigidity, turning derivative, sign and label implications and contact algebra.

The result concerns a single calibrated read. The [next-use study](../Second/README.md) gives the cost of asking for another read without replenishing the reference.
