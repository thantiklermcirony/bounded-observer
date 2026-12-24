[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R119/Offset/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# What does the reader know about the clock?

[Overview](../README.md) · [One-copy return](Return.md) · [Many copies](Many.md) · [Physical pulses](Pulse.md) · [Calculations](../../../../papers/records-2026-12-25/Inside-R119/Offset/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R119/Offset/check.txt)

The source sends two identical signs, choosing with equal probability between $|+\rangle^{\otimes2}$ and $|-\rangle^{\otimes2}$ with $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$ and unit excitation energy. Can one apparatus always get the extra accuracy of the second copy?

## 1. A physical displacement

On a nondegenerate ladder of nonnegative integer energies the clock occupies at most $M+1$ consecutive levels. Its state is

```math
 |c_q\rangle=\sum_{j=0}^M x_j\,|b+q+j\rangle,\qquad q=0,\ldots,H,\qquad \sum_j|x_j|^2=1.
```

Use a known buffer $b$ at least the number of signals. Displacement leaves the phases unchanged. Each trial uses fresh resources. The reader may know $M,H,x,b$ and act differently in every total energy sector. Its operation is fixed before $q$ is chosen. It can use the energy it observes. Its error is the worst over the permitted displacements of the mean over signs.

This changes the occupied levels on the same physical ladder. Adding a constant to the Hamiltonian with all states left in place has no such effect. A separate copy of $q$, even one stored in a degenerate register, changes the task. All timing resources count. A conserving dilation and a stationary pointer give a binary effect commuting with total excitation energy. Conversely any such effect can be implemented by taking the two square roots of the effects inside each sector and completing the isometry with sufficient degenerate space. We assume ordinary quantum probabilities.

Write $E_2(M,H)$ for least worst decision error, optimizing clock and reader. Allow $H=\infty$ for every nonnegative displacement.

**Result.** With constants independent of both integers,

```math
 \boxed{ E_2(M,H)\ \asymp\
  \frac{\min\{H+1,M+2\}^2}{(M+2)^4}.}
```

A range fixed in gaps retains fourth-power improvement. A range growing like the square root of the width gives third-power improvement. Uncertainty proportional to the width leaves second-power improvement. For arbitrary displacement,

```math
 \boxed{E_2(M,\infty)=E_1(M,H)=\sin^2\!\left(\frac{\pi}{2(M+2)}\right).}
```

The matching powers still hold when success includes returning the signals and the original pure clock with the correct sign. The second box concerns decisions.

## 2. Put all readers on the same footing

Use nonnegative $x_j$ extended by zero. This suffices even for bounding accuracy with complex or mixed clocks. The three symmetric signal amplitudes are $(1,\pm\sqrt2,1)/2$. The sign difference only connects the odd excitation to the two even ones. For the plus effect $F$, $2F-I$ is a Hermitian contraction. In sector $b+k+1$ its odd column towards excitations 2 and 0 has a vector of absolute values $t_k$ with $`\|t_k\|\le1`$. The contrast $C_q=1-2E_q$ obeys

```math
 C_q\le\sum_j x_j\, t_{j+q}\cdot v_j,\qquad
 v_j=(x_{j-1},x_{j+1})/\sqrt2. \tag{1}
```

This takes absolute values and uses positivity of each two-by-two clock minor with $x_j$ the square root of its population. It covers tests that first try to estimate the displacement.

Conversely use the pure real clock and a matrix with only the chosen odd-to-even entries and their adjoints in each sector. Its norm is $`\|t_k\|`$ and equality holds at every displacement. Increasing nonnegative components to unit norm cannot hurt. Make the matrix a reflection by assigning eigenvalue one on the unused even direction. This gives a projective measurement. Since $`\sum_j\|v_j\|^2=1`$, the key identity is

```math
         4E_q=\sum_j\|v_j-x_j t_{j+q}\|^2. \tag{2}
```

Arbitrary readers can be replaced by this form without increasing any decision error. The replacement need not retain every other feature.

For one copy each sector has only two relevant directions. A fixed balanced rotation reads the sign at every displacement with contrast $R_1$, where $R_h=\sum_j x_jx_{j+h}$. The largest $R_1$ is $\cos(\pi/(M+2))$, the top eigenvalue of the path with nearest-neighbor weights $1/2$. The sine eigenbasis gives maximizing amplitudes proportional to $\sin((j+1)\pi/(M+2))$.

## 3. A common reader couples different trials

Let $\epsilon=\max_q E_q$. For any two allowed displacements 0 and $h>0$, multiply the error vectors in (2) at $j,h$ by $x_{j+h}$ and at $j+h,0$ by $x_j$. Subtract and sum. The identical reader direction cancels. Each error sum has norm at most $2\sqrt\epsilon$ by Cauchy-Schwarz. The difference has opposite components, giving
$$
 |R_{h-1}-R_{h+1}|\le4\sqrt\epsilon . \tag{3}
$$
Summing over odd $h$ from 1 to $2t-1\le H$ gives $1-R_{2t}\le4t\sqrt\epsilon$. The step-$`k`$ path splits into chains by residue modulo $k$. Its longest chain has $\lfloor M/k\rfloor+1$ sites. Therefore
$$
 \epsilon\ge
 \frac{[1-\cos(\pi/(\lfloor M/(2t)\rfloor+2))]^2}{16t^2}. \tag{4}
$$
For $H\ge1$ choose $t=\min(\lfloor(H+1)/2\rfloor,\lfloor(M+2)/2\rfloor)$. The inequality $1-\cos(\pi/a)\ge2/a^2$ for $a\ge2$ shows the claimed order since $M+4t\le3(M+2)$ and $t\ge\min(H+1,M+2)/3$.

Even at $H=0$, put $f_j=(j-M/2)^2-(M+2)^2/8$ on $-1\le j\le M+1$. Its centered second difference divided by two is one. Thus $`\sum_j f_j(\|v_j\|^2-x_j^2)=1`$. Factoring the difference of squares and applying (2) gives
$$
 1\le \frac{(M+2)^2}{8}\cdot 2\cdot 2\sqrt\epsilon,
 \qquad \epsilon\ge4/(M+2)^4 .
$$

## 4. One operation attaining the powers

For a narrow displacement window take $K=M+2$ and amplitudes proportional to $f(u)=u^2(K-u)^2$ at $u=j+1$. Let $v=K-u$. At $k=j+q$ with $0\le j\le M$ choose
$$
 s_k=\frac{2}{k+1}-\frac{2}{M+H+1-k},
 \qquad t_k=\frac{(1-s_k,1+s_k)}{\sqrt{2(1+s_k^2)}}.
$$
Negative components can be replaced by absolute values since the desired vector is nonnegative. Both denominators are positive.

The logarithmic derivative of $f$ at $u$ is $2/u-2/v$. Multiplying the discrepancy from $s_k$ by $f$ gives at most $2H(u^2+v^2)\le2HK^2$. On $[0,K]$, $|f''|\le2K^2$, so the Taylor remainder for either neighbor is at most $K^2$. Normalizing the two components costs at most $f s_k^2/2\le2K^2$ since $|s_k|\le2/\min(u,v)$. Each unnormalized vector discrepancy is bounded by $(3+2H)K^2$. At the two outside sites $j=-1,M+1$ the same bound holds since only a single edge amplitude remains. Meanwhile $\sum_{u=1}^{K-1}f(u)^2\ge cK^9$ for an absolute $c>0$ by counting the middle half. Divide the sum of squared discrepancies by this normalization to obtain an upper bound of order $(H+1)^2/K^4$.

For any $H$ the sine clock and $t_k=(1,1)/\sqrt2$ give the one-copy error. Taking the better bound proves the first box.

**Returning the input.** Use the projective internal isometry $|\xi\rangle\mapsto\sum_s P_s|\xi\rangle|s\rangle$. For each input the probability of the correct label and a successful projection onto the entire original pure input is the square of the probability of the correct label. Thus the average joint error is at most twice the decision error. Decision failure is a lower bound for either joint task. This establishes the rates with one apparatus. It does not require the reference to be reusable on every trial.

## 5. Exact value when the position is unknown

Average (1) over $q=0,\ldots,L-1$. Replacing each mean of $t_{j+q}$ by the mean of $t_q$ costs at most $2M/L$ by the unit norm and Cauchy-Schwarz. The limiting contrast cannot exceed $`\|\sum_jx_jv_j\|=R_1`$. The equal-component reader attains it. This permits an arbitrary dependence on physical energy. No translation symmetry of the Hamiltonian has been postulated.

A **finite certificate** is stronger. Let $p$ be any probability vector over displacements and put $a_j=x_jx_{j+1}$, $`b=p*a`$ (here $b$ denotes a sequence). The best average contrast under that prior is
$$
  \mathcal J(b)=\sum_k\sqrt{(b_{k-1}^2+b_k^2)/2}. \tag{5}
$$
Maximize each direction separately. For a fixed real nonnegative clock the best worst contrast is the minimum of (5) over priors by finite-dimensional bilinear minimax on disks and the probability simplex. The optimizing directions for a given prior require separate verification if some of its vectors vanish.

By the triangle inequality $\mathcal J(b)\le R_1\mathcal J(p)$. The difference between the root mean square and the mean of nonnegative $u,v$ is at most $(\sqrt u-\sqrt v)^2/2$ by squaring. Choose $p_q$ proportional to $\sin^2((q+1)\pi/(H+2))$. Then

```math
  E_2(M,H)\ge
  \frac{1-\cos(\pi/(M+2))[\,2-\cos(\pi/(H+2))\,]}2 . \tag{6}
```

For large $H$ the advantage over one copy is at most $\pi^2/[4(H+2)^2]$. For small $H$ the earlier bounds can be stronger.

## 6. Three occupied levels with an exact answer

Take $M=2$ and $H=1$. Let $a=x_0x_1$ and $b=x_1x_2$. Then $a^2+b^2\le1/4$ and $a+b\le1/\sqrt2$. The equal displacement prior in (5) gives
$$
 \frac{a+b+\sqrt{a^2+(a+b)^2}+\sqrt{b^2+(a+b)^2}}{2\sqrt2}
        \le\frac{1+\sqrt5}{4}.
$$
Bound the sum of the roots by the square root of twice the sum of their squares. Equality holds for amplitudes $(1,\sqrt2,1)/2$. Take the four directions at $k=0,1,2,3$ proportional to $(0,1),(1,2),(2,1),(1,0)$. The contrasts at the two placements coincide and reach the bound. The exact minimum error is $(3-\sqrt5)/8$, or 9.549150%. The calibrated two-copy error for these three levels is $(2-\sqrt2)/8$, or 7.322330%, and the fully displaced error is 14.644661%. A source can randomly shift by zero or one, withholding the shift until both the guess and any returned state are sealed. A fair distribution is already the hardest one for this optimum.
