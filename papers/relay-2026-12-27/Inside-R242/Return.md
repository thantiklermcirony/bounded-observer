# Can a single area fix the speed at every area?

**Daniel John Murray · The Bounded Observer · R242 · Rigidity and finite precision**

[Guide](README.md) · [Starting assumptions](Compression.md) · [Clock equations](Clock.md) · [Formal theorem](Record.lean) · [Calculations](returns.py)

Suppose a signal crosses a material grid. One observer can measure its speed. A second can ask how strongly the signal responds to stretching the grid. The two questions have different answers in general. This paper gives a condition under which their agreement **at one size** fixes the speed at every size.

The key is a restriction on the shape of an entire response curve. A single reading on an arbitrary curve would tell us almost nothing. The independent stability tests are doing essential work.

## 1 · A stronger consequence of the weak test

Use [Compression §2](Compression.md), including its domain of arbitrarily unequal positive stretches, both signs of the aligned bias and the light-speed bound. Set $b=1/A$ and write

$$
 h(b)=\alpha+(1-\alpha)b,\quad
 u(A)=\frac{\alpha}{h(1/A)},\quad
 v(A)=\frac{g(1/A)}{h(1/A)}.
$$

Here $v$ denotes the **squared transverse speed** around zero signal, distinct from the axial speed on a biased state in [Clock](Clock.md). The logarithmic slope of the cell weight $A h(1/A)$ is $u$. We have $0\le v\le u$. Indeed $g$ is nonincreasing and $g(b)\le h(b)$, so $g(b)\le\alpha$ at each density by taking smaller densities to zero. Consider $0<\alpha<1$ and at least one nonzero transverse speed.

The tangent energy $g(b)q^2$ is jointly convex. The constant factor $1/2$ is immaterial. This follows by applying the finite segment test to two slopes scaled by a common factor and taking that factor to zero. Every fixed finite pair is available in this limit. No large signal has to be produced. If $g$ vanished at any density, mixing that density with arbitrary slope and another density with zero slope would give zero throughout the intervening interval. The other endpoint can be placed beyond any prescribed target. Thus $g>0$ everywhere.

Choose the two slopes to be $1/g(b_i)$ and mix them with weights $1-r,r$. Write $m=(1-r)b_1+rb_2$ and $q=(1-r)/g(b_1)+r/g(b_2)$. Convexity gives $g(m)q^2\le q$. Division by $q>0$ proves that **the reciprocal stiffness is concave**. Conversely this concavity gives the tangent energy inequality by weighted Cauchy–Schwarz. This is an exact characterization of that particular joint test.

Define the dimensionless excess

$$
 E(b)=\frac{\alpha}{g(b)}-1=\frac{u(A)}{v(A)}-1.
$$

It is nonnegative, nondecreasing and concave. For $`0<a<b`$, interpolate $a$ between $\epsilon$ and $b$ with $`0<\epsilon<a`$. Drop the nonnegative contribution of $E(\epsilon)$ and let $\epsilon$ decrease to zero. Therefore

$$
 E(a)\le E(b)\le\frac b a E(a).
$$

No value of the action at zero density has been assumed. In particular, for a reference density $b_0$,

$$
 \boxed{\min(1,b/b_0)E(b_0)\ \le E(b)\le\ \max(1,b/b_0)E(b_0).}
$$

**One exact contact.** If $u(A_0)=v(A_0)=p>0$ at a single finite area, both bounds give zero everywhere. Eliminating the reference convention gives

```math
 \boxed{v(A)=\frac{p\,A/A_0}{1-p+p\,A/A_0}.}
```

No scale transformation was postulated. In light units, squared speed $1/2$ at contact gives $2/3$ after doubling and $4/5$ after quadrupling. A squared speed of $1/2$ **alone** establishes no such law. With the flat matching assumptions of [Compression §3](Compression.md), vanishing leading swap at the reference cell is another sufficient contact condition, since $8H\sigma=\alpha-g(1)$.

### Finite mismatch and sharpness

The upper and lower excess bounds give lower and upper speed bounds through $v=u/(1+E)$. At fixed $E(b_0)=e$, the two extremal functions $E(b)=e$ and $E(b)=eb/b_0$ realize both edges, interchanging roles when the reference density is crossed. They arise in the weak tests from the explicit action term

```math
 f=-Tb+\tfrac12 h\,{\rm tr}C+\tfrac12(h-g)\,{\rm tr}P,\qquad g=\alpha/(1+E).
```

Its aligned part is affine in density and its static tangent passes the joint test. These examples establish sharpness within the stated weak tests. Large tilted signals could impose further requirements. At finite strain range one cannot extrapolate the boundary argument without further control.

An independent test uses [the weak clock current](Windows.md). At three quasi-static densities on the same calibration, measure the rate $w$ and blank squared speed $v$. The function $w/v=c/g$ must be nondecreasing and concave in **density**. The unknown positive constant $c$ cancels. For densities 1, 2, 3, readings proportional to 2, 5, 10 pass the ordering but fail the midpoint bound since $5<6$. With finite error, reject this chord if the upper middle reading is below the weighted lower endpoints. A ratio of interval means need not equal the value at the mean density.

## 2 · Identify contact using gravity

Assume the Einstein and clock equations, vacuum material law and transverse symmetry of [Clock §2](Clock.md). Keep the general signal law of §1. On a blank the longitudinal weight is $1-\alpha+\alpha A$. The twist depends only on the vacuum material. Thus the same canonical wave potentials follow with the fraction $u$ in place of the mixture fraction. Define

$$
 z=\frac{(\nabla R)^2}{\kappa H}=1-\frac{U_r}{3C_X},\quad
 S=-\frac{U_s}{C_X}=u-u^2z,\qquad R=\sqrt A.
$$

The signed comparison made using the actual squared speed has an exact factorization,

$$
 \mathcal D=-\frac{U_s+v^2 U_r/3}{C_X}-v(1-v)
  =(u-v)[1-(u+v)z].
$$

If $z\le1/2$, equality forces $u=v$ since $u,v<1$. At higher $z$ one can be fooled. For $u=1/2$, $v=3/8$, the value $z=8/7$ makes the comparison exact despite a real gap. Changing only $z$ to $1/4$ gives the detectable discrepancy $25/256$.

Two backgrounds at matched area with distinct $z$ remove the ambiguity. The equations imply

$$
 u^2=\frac{S_1-S_2}{z_2-z_1},\qquad
 u^2-v^2=\frac{\mathcal D_1-\mathcal D_2}{z_2-z_1}.
$$

Check the intercept $S_i+u^2 z_i=u$ as well as the slope. The positive root is required. A value below $v$ contradicts the weak assumptions. Equality gives the entire curve of §1. In the homogeneous blank equations one can vary $Q=A'>0$ at fixed $A,D,y$ and use the constraint for the initial lapse derivative. Then $z=Q^2/(4AD\kappa H)$ can take different positive values. This shows local availability in the equations. Measuring the canonical potentials, controlling the clock stress and finding such preparations in nature are open experimental tasks.

The theorem **from_two_blanks** in [Record.lean](Record.lean) takes the normalized tangent chord, the joint energy inequality, the vacuum light bound and the two expanded comparison equalities at unit area. It concludes the speed formula for **all** positive areas. The derivation of the observables from fields is separate.

### When exact equality is unavailable

Suppose the speed and both $z$ values are known and both absolute discrepancies are bounded by $\epsilon$. Then

$$
 v\le u\le \sqrt{v^2+2\epsilon/|z_2-z_1|}.
$$

Use the upper endpoint for the maximum possible reference excess and propagate by §1. For a numerical illustration, take $v=1/2$, unit separation in $z$ and $\epsilon=0.001$. At twice the reference area the conservative enclosure is 0.66401 to 0.66844, rounded outward. It uses only the difference bound. The intercept can narrow this. With uncertainty in the inputs, propagate it through the discrepancies, use a positive lower bound on the separation and allow the reference speed to vary. If the separation interval contains zero the difference estimate is unavailable.

## 3 · A different route through repeatable comparisons

An observer may have access to repeatable area changes and no gravitational measurements. Ask whether **one** fixed change of area by a factor $`0<r<1`$ multiplies the ratio $O(A)=v(A)/(1-v(A))$ by the same positive number $m$ at every starting area. The ratio compares squared speed to the unused part of the light bound. It has no probability interpretation here. The hypothesis $O(rA)=m O(A)$ is an extra physical regularity. Associativity of performing actions alone does not supply it.

Write $D(A)=O(A)/A$ and $G(A)=g(1/A)$. Then

```math
 0<D(A)\le\frac{\alpha}{1-\alpha},\quad
 D(rA)=(m/r)D(A),\quad
 G(A)=\frac{(1-\alpha+\alpha A)D(A)}{1+A D(A)} .
```

Iterating in both directions and using the upper bound forces $m/r=1$. This alone permits oscillations periodic in log area. For example $D(A)=0.5+0.1\sin(2\pi\log_2 A)$ passes the doubling test and the upper bound at $\alpha=1/2$. Its $G$ decreases on some intervals and therefore fails stability.

To rule out all such oscillations, take any $A,B>0$. Choose an integer $j\ge0$ so that $`r^j A<B`$. Monotonicity gives $G(r^{n+j}A)\le G(r^n B)$. Let $n$ increase without bound. The two sides tend to $(1-\alpha)D(A)$ and $(1-\alpha)D(B)$, since $D$ is constant along each orbit. Reverse the roles to conclude $D(A)=D(B)$. [Lean](Record.lean) proves this as **one_scale_rigidity**. No smoothness of $D$ was needed.

Thus $O(A)=A O(1)$ and the same speed law follows with $p=v(1)$. **This route leaves open $p<\alpha$.** For any $`0<p<\alpha`$, the choice $g(b)=p h(b)/(p+(1-p)b)$ has nondecreasing concave reciprocal and passes the weak tests. It obeys the same scaling rule while missing contact. The two derivations make different predictions about the other observables.

A finite record of $N$ exact steps in both directions from one base gives only $|\log(m/r)|\le \log[\alpha/((1-\alpha)D(A))]/N$ from the ceiling. If each log step incurs an error of at most $\delta$ add $\delta$ to this bound. No finite such record establishes the all-base premise or rules out variation between the recorded areas.

[Exact calculations and controls](returns.txt) · [What one curve leaves undetermined](Selection.md) · [Reproduction](Checks.md)
