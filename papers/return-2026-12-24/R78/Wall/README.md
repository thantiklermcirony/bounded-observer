# When keeping a classical record costs a response

**R78 · Daniel John Murray · Bounded Observer programme · 24 December 2026 · Working research**  
[Try the calculation](Demo/index.html) · [Guide](../README.md) · [Support proof](Wall.lean) · [Compiler](Lean-log.txt) · [Numerical certificates](check.py) · [Results](results.txt)

Two ways of describing a clock appear to give the same unit response. In the first, multiplying the odds of two paths also turns their relative phase. In the second, a device returns two signs and a relation between them. Can the first description generate the second by combining enough recorded steps?

**It depends on when the path becomes a classical record.** A sharp inequality separates the possibilities. It holds for every number of steps in the class below, including choices based on earlier records. Keeping just one two-way flag coherent until the readout removes the obstruction completely in a specified dilation.

| Task | Largest equal contrast in the recorded-path model | With coherent flag readout |
|---|---:|---:|
| $a=b=q$, third contrast free | 0.480168604488… | $1/\sqrt2$ |
| $a=b=v=q$ | 0.480016902941… | $1/\sqrt3$ |
| All three exactly $1/2$ | Impossible | Attained |

The two decimals are rounded. The [three-level battery example](../Terminal/README.md) attains all three halves. It exchanges energy and is outside the diagonal recorded-path class. The comparison locates a failed identification between models. It does not show that an actual clock prepares or senses either process.

## 1. Count every path

Use Pauli axes $Z,X,Y=-iZX$. A meter returns sign $s$ followed by a sharp $X$ reading $t$. Define $a$ as half the difference of mean $s$ on the two $Z$ inputs. Define $b$ the same way with $st$ on $Y$ inputs, and $v$ with $t$ on $X$ inputs. All are unconditional contrasts of one fixed instrument. The input axis is hidden from the instrument. Any such measurement has
$$
a^2+b^2+v^2\le1 .
$$
Indeed expand the four positive effects as $p_{st}(I+r_{st}\cdot\sigma)$ in the order $Z,Y,X$. Then $\sum p_{st}=1$, each vector is in the unit ball, and the contrast vector is their average after the respective coordinate sign changes $(s,st,t)$.

**Assumption under test.** Every fine history $j$ has operator
$$
M_j=\alpha_j \exp[(1+i)u_j Z/2],\qquad u_j\in\mathbb R,\qquad
\sum_j M_j^\dagger M_j=I .
$$
Report a sign $s_j$ computed from the classical history. Randomization can be included in the fine history. Operators multiply along each path. Each next real increment and scalar can depend arbitrarily on previous outcomes. The class requires a common diagonal axis and the same signed phase per unit log scale on every step. It permits a final sign disagreeing with the direction of the accumulated change. No additional signal rotations or interference between histories are included. A missing outcome needs an explicit completion in the class. Discarding failed runs is a different protocol.

This is the [R75 derivative convention](../../../measure-2026-12-24/R75/Orientation/README.md). For the [opposite phase convention](../Return/README.md) conjugate the filter and reverse the sign of $b$. A statement that every successful filter has this form does not establish it for the failure operators.

Completeness gives $\sum|\alpha_j|^2\cosh u_j=1$ and $\sum|\alpha_j|^2\sinh u_j=0$. Put $w_j=|\alpha_j|^2\cosh u_j$ and $x_j=s_j u_j$. Direct multiplication gives

```math
(a,b,v)=\sum_j w_j\,r(x_j),\qquad
r(x)=\left(\tanh x,\frac{\sin x}{\cosh x},\frac{\cos x}{\cosh x}\right).
```

Conversely any finite convex combination occurs. For each term split its weight $w$ into the two histories with $u=\pm x$, $s=\pm1$ respectively, each having $|\alpha|^2=w/(2\cosh x)$. They contribute $wI$ to completeness. They also realize the full signed law $`D^*(H)=a\{Z,H\}/2-ib[Z,H]/2`$ after summing. The unsigned $X$ output is $vX$.

Thus the exact question is the convex hull of a single curve on the sphere. Its first coordinate obeys the original [bounded addition](../../../measure-2026-12-24/R76/Bridge/BoundedObserver/Einstein.lean). Its transverse phase advances by the same additive parameter. Infinitesimally $a$ and $b$ agree. At any single nonzero positive setting $\sinh x>|\sin x|$. If the reporter always assigns the sign of $u$, exact positive equality is already impossible. Allowing opposite reports makes the sharp problem less simple.

## 2. A sharp family of planes

Set $p=\pi/2$. Let $d\in(p,\pi)$ be the unique root of $\tan d=-\tanh d$ and set
$$
K=-\frac{\cosh d}{\cos d}=\sqrt{\cosh(2d)},\qquad
d\simeq2.365020372431352,\quad K\simeq7.526918518432732 .
$$
The tangent equation has strictly increasing left-minus-right side. For all real $x$,
$$
\cosh x+K\cos x\ge0 .
$$
By evenness consider positive $x$. Up to $p$ both terms are nonnegative. On $[p,\pi]$ the function is strictly convex and has value and derivative zero at $d$. Past $\pi$, $\cosh x>K$ since already $\cosh\pi>K$. Equality occurs exactly at $\pm d$.

Replace $x$ by $x-m$, divide by $\cosh x$, and average. Every recorded-path instrument satisfies, for every real $m$,
$$
\boxed{L_m=\cosh m-a\sinh m+K(v\cos m+b\sin m)\ge0.} \tag{1}
$$
Equality requires every nonzero weight to lie at $m-d$ or $m+d$. This converts an unbounded range of possible histories to two contacts.

**The inequalities characterize the whole section.** Fix $|a|<1$ and write $`A=\mathrm{atanh}\,a`$. Every normal at $m\in[A-d,A+d]$ attains its minimum in (1). Mix $r(m+d)$ with $r(m-d)$ using upper weight
$$
w=\frac{a-\tanh(m-d)}{\tanh(m+d)-\tanh(m-d)}.
$$
Both endpoints of this interval of normals touch the same transverse point of $r(A)$. The missing arc has width $2\pi-2d<\pi$, so each missing normal is a positive combination of the endpoints. Its minimum is attained at the shared point. Thus the convex hull of this compact set of contact mixtures achieves every supporting minimum allowed by the interval inequalities. Separation of compact convex sets proves sufficiency. Every point inside the section is a finite mixture, not just a limit. The two polar cases $a=\pm1$ require infinite settings.

### Two equal readings

Taking $m=-p$ in (1) gives the directly testable bound

```math
\boxed{K b-\sinh(p)\,a\le \cosh(p)}. \tag{2}
```

If $a=b=q$, this gives $q\le\cosh(p)/(K-\sinh(p))=0.4801686044876\ldots$. The upper weight at this $q$ is $0.891190887364$ to twelve decimals and $v\simeq0.465811822226$. The mixture attains the bound. It is important that the signs are fixed. For $a=-b=q$ the other supporting normal $+p$ gives the smaller upper bound $\cosh(p)/(K+\sinh(p))$.

### Three equal readings

Choose $m$ near $-1.5855367967961002$ solving
$$
K(e^{-m}\cos m-e^m\sin m)=1,\qquad
q=\frac{\cosh m}{\sinh m-K(\cos m+\sin m)} .
$$
This makes $L_m=0$ and $\partial_m L_m=0$ at the proposed $(q,q,q)$. The denominator is positive. Equation (1) bounds every equal triple by this $q$. The contact weight above lies strictly between zero and one. The resulting mixture with first coordinate $q$ must have both $L_m$ and its derivative zero since it satisfies all inequalities and touches this one. Those two linear equations uniquely fix its other coordinates by a rotation matrix. They equal $q$. The [interval calculation](results.txt) brackets the root and verifies the signs and weights. No global numerical optimization is needed.

**An equality constraint is essential.** At $x=\pi/4$ a single symmetrized pair has all three coordinates above $0.533$ with $a>b=v$. This does not violate either bound. Maximizing a minimum and requiring identical responses are different tasks.

## 3. How much extra phase would repair the failure?

Keep the classical history but allow a net phase slip $e$ on each path with $|e|\le\delta$. The curve now has transverse coordinates $\sin(x+e)/\cosh x,\cos(x+e)/\cosh x$. The following are **maximum absolute slips per completed history**, not average fluctuations or error limits on each individual step.

| Target | Smallest possible allowance, radians |
|---|---:|
| $a=b=1/2$, free $v$ | 0.028433980015… |
| $a=b=v=1/2$ | 0.028635679637… |
| $a=b=v=1/\sqrt3$ | 0.126919214935… |

For the first two rows take $0\le\delta\le0.03$. Let $r$ solve $\tan(r+\delta)=-\tanh r$ with $`p<r+\delta<\pi`$ and let $K_\delta=\sqrt{\cosh(2r)}$. The uniform inequality is
$$
\cosh y+K_\delta\cos(y+e)\ge0,\qquad |e|\le\delta .
$$
Up to $|y|=\pi-\delta$, the smallest cosine is at $|y|+\delta$. Use the same convexity argument on $[p-\delta,\pi-\delta]$. Beyond it $\cosh |y|>K_\delta$ since $\cosh(\pi-0.03)>K$ and $r$ decreases as $\delta$ increases. Contacts are now at $y=\pm r,e=\pm\delta$ with matching signs. Hence (1) holds with $K_\delta$ and is sharp at these shifted contacts. For a desired constant $L=K_\delta$ invert by
$$
r=\tfrac12\mathrm{arcosh}(L^2),\qquad
\delta=\pi-\arctan(\tanh r)-r .
$$

For two halves use $m=-p$ and $L=2\cosh p+\sinh p$. For three halves take $m$ near $-1.5848021515430141$ and solve
$$
L=\frac{\sinh m-2\cosh m}{\cos m+\sin m},\qquad
\cosh m-2\sinh m=L(\cos m-\sin m).
$$
These are equality and stationarity of the supporting plane. The contact construction of section 2 with $r$ in place of $d$ attains each target. A smaller slip increases $K_\delta$ and violates the respective plane. For the last row the target has norm one. All unit vectors entering the average must coincide. This forces $x=\mathrm{atanh}(1/\sqrt3)$ and phase $\pi/4$ modulo a full turn, giving the stated difference.

## 4. Keeping the flag coherent

Use the same two filters
$$
M_\pm=e^{\pm(1+i)u Z/2}/\sqrt{2\cosh u}.
$$
The map $V|\psi\rangle=|+\rangle M_+|\psi\rangle+|-\rangle M_-|\psi\rangle$ is an isometry. Now measure the flag with effects $(I\pm F)/2$, where $F=hZ_f+kY_f$ uses the conventional flag Pauli matrices, $h^2+k^2\le1$. The extra operation is access to a phase-sensitive readout **on the flag**. With a degenerate logical encoding all these operations can stay within a fixed bare energy. They still require a controlled relative phase. No extra rotation acts directly on the signal.

Write $A=\tanh u,B=\sin u/\cosh u,v=\cos u/\cosh u$. Direct multiplication on $I,Z,X,Y$ gives

```math
D^*(H)=V^\dagger(F\otimes H)V
 =a\{Z,H\}/2-ib[Z,H]/2,\qquad
\binom{a}{b}=
\begin{pmatrix}A&-B\\B&A\end{pmatrix}
\binom{h}{k}.
```

Also $V^\dagger(I\otimes X)V=vX$. For **any** $a^2+b^2+v^2\le1$ with $0\le v<1$, choose $`0<u\le p`$ by $\cos u/\cosh u=v$, strictly decreasing on this range. Then
$$
h=\frac{Aa+Bb}{1-v^2},\qquad k=\frac{Ab-Ba}{1-v^2}.
$$
Since $A^2+B^2=1-v^2$, the flag observable is a contraction. The remaining case $v=1$ needs only $a=b=0$. Relabelling the final test gives an equivalent convention for negative $v$ with the corresponding phase sign reversed. Thus the full half-ball of contrasts is attained, including the tetrahedral four-word detector of [Record](../Record/README.md). The unsigned map preserves $Z$. It is physically different from the energy-exchanging construction of [Reuse](../Reuse/README.md).

### What can a later observer learn about the flag?

Let dephasing retain a fraction $\gamma$ of the off-diagonal flag entries. This replaces $k$ by $\gamma k$. For a fixed $u$ and target with $|h|<1$, the readout can compensate exactly if and only if
$$
\gamma\ge |k|/\sqrt{1-h^2}.
$$
Here $k$ on the right is the required effective coefficient. If $|h|=1$ only zero effective $k$ is possible. The equal triple $(1/2,1/2,1/2)$ needs $\gamma\ge0.15646723352\ldots$ for this pair construction. The tetrahedral point needs $\gamma=1$. The [demo](Demo/index.html) keeps the readout fixed while changing visibility, so its curve differs from reoptimizing the apparatus at every setting.

There is a weaker, implementation-independent bound **within the following mixture assumption**. Suppose the total instrument is a mixture of weight $1-\gamma$ from the recorded class and weight $\gamma$ from any quantum measurement. This includes a uniform partial dephasing of a history register when the fully dephased apparatus satisfies the recorded assumptions. Put $S=\sinh p,C=\cosh p$. The ball bound and (2) imply
$$
\gamma\ge\max\left(0,\frac{K b-S a-C}{\sqrt{K^2+S^2}-C}\right).
$$
At two halves at least 1.93% lies outside the recorded class under this model. This is a witness of departure, not a unique identification of its cause. At the tetrahedral point every component has to attain the same unit vector, so no positive recorded fraction remains possible.

## 5. One experiment that could reject the identification

1. Fix a single diagonal axis. Check the isolated two paths by their transmission odds and relative phase using an independent reference. Check whether hidden successful and unsuccessful branches fit the assumed filters.
2. Choose the input signs on the two axes independently of the apparatus. Record the bit and final label on every trial. Obtain $a,b$ from half-differences. For deterministic errors $\epsilon_a,\epsilon_b$, reject the recorded model if $K\hat b-S\hat a-C>K\epsilon_b+S\epsilon_a$.
3. With the same two-path coupling and readout, randomly copy the path label to an isolated memory that will not be read or recombined. The model predicts removal of the $k$ contribution when the copy is fully distinguishable. A physical test must check for changes to the path amplitudes, direct disturbance and common calibration errors.

At nominal two halves the witness is about 0.104. Absolute errors below 0.010 on each contrast still leave a positive lower bound. The ideal coherent experiment and the one with the isolated copy are different physical interventions. Later looking at or ignoring an already separate classical copy does not change any earlier event. No conscious action is presumed.

[Lean](Wall.lean) proves existence of the contact, the supporting inequality, the finite weighted implication and the strict 0.481 cutoff without a supplied numerical estimate. [TwoReadings](../TwoReadings.lean) connects this result to word symmetry, the coherent scalar construction and the error margin. [Arb and the matrix checks](check.py) verify numerical brackets, attainability examples, 512 adaptive trees and the coherent measurements. The hull characterization, slip extension, flag dilation and physical interpretation also use written arguments. All experimental numbers are predictions of specified models.
