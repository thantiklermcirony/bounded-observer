# The ninth reading

**R66 · A finite converse for a bounded observer**  
[What the apparatus measures](README.md) · [Interactive example](../Demo/index.html) · [Lean](Return.lean) · [Exact arithmetic and numerical checks](check.py) · [Output](results.txt)

The observer samples a positive signal $x_i$ at equal intervals of an internal field-distance clock. An instrument multiplier common to the three readings of a comparison cancels in
$$
 D_j(i)=\frac{x_{i-j}+x_{i+j}}{2x_i}.
$$
All comparisons must refer to the same underlying sequence. A multiplier that drifts *within* a triple or a nonlinear regraduation of the clock can change the conclusion. This is a statement about records, independent of a proposed physical realization.

## Two forecasts, one future value

Suppose two-step comparisons always give $c$ and three-step comparisons always give $d$ on the first eight readings. Label the readings $0$ to $7$. Freeze the two constants. Before observing $x_8$, predict it separately as
$$
                    2cx_6-x_4,\qquad 2dx_5-x_2 . \tag{1}
$$
For the sequence $3,3,2,2,2,2,3,3$, every two-step test gives $5/4$ and both three-step tests give $3/2$. Yet the forecasts are **5.5 and 4**. No ninth value can preserve both. The failure is already predictable before the next reading. With those eight values exact, the acceptance intervals around the two forecasts remain disjoint at any common fractional tolerance below $3/19$. Errors in the first eight require their own propagation.

## Sharp finite theorem

For nine positive readings suppose $D_2(i)=c$ for $2\le i\le6$ and $D_3(i)=d$ for $3\le i\le5$. Neither value is specified in advance. Then $c>1/2$ and
$$
 D_1(i)=a=\frac{d}{2c-1}\quad(1\le i\le7),\qquad
 c=2a^2-1,\qquad d=4a^3-3a. \tag{2}
$$
Thus when $c>1$, a hyperbolic step is forced on this grid. When $c=1$ the readings lie on a straight line. When $c<1$ there is a trigonometric recurrence. The same formulas hold on longer chains by overlapping windows. Nine is the smallest nonvacuous window length guaranteeing (2) **from stationarity at these two spacings alone**. It is not the minimum needed if one already knows the constants are compatible, measures $D_1$ directly or restricts the candidate profiles.

**Proof.** Add the two-step equations centered at $i-1$ and $i+1$ and subtract the three-step equation at $i$. This leaves
$$
                 (2c-1)(x_{i-1}+x_{i+1})=2dx_i.
$$
Positivity gives $2c-1>0$. This proves the one-step rule at centers 3, 4 and 5. Using all three one-step equations around 4 gives $x_2+x_6=2(2a^2-1)x_4$. The two-step comparison at 4 now forces $c=2a^2-1$, then $d=(2c-1)a$. The two-step comparison at 3 together with the one-step equations at 3 and 4 forces the one-step equation at 2. Repeat to reach 1, and work outward on the other side to reach 6 and 7. This gives all of (2). Conversely the one-step rule implies the other two by substitution. The eight values above violate (2) since $D_1(1)=5/6$ and $D_1(3)=1$. Their prefixes also give shorter counterexamples once both spacings fit.

Even **strictly increasing** readings do not remove the eight-value ambiguity. Start from $x_i=r^i$, $r>1$, and $a=(r+1/r)/2$. Keep $x_2,\ldots,x_5$ fixed, perturb $c$ slightly away from $2a^2-1$, and put $d=(2c-1)a$. Solve the four two-step equations for the four outer values. The subtraction identity at 3 and 4 in reverse gives both three-step equations. Strict increase and positivity survive small changes. The central one-step equations are unchanged, so a single one-step rule throughout is impossible.

## What follows about UHL?

For $a>1$ set $`z=\mathrm{arcosh}\,a`$. The one-step characteristic polynomial is $p^2-2ap+1$. Its roots are $e^z,e^{-z}$, so the **sampled** sequence is a linear combination of their powers. Every fitting comparison $D_j$ equals $\cosh(jz)$. The bounded step $u_j=\sqrt{1-D_j^{-2}}=\tanh(jz)$ for $j\ge0$ then satisfies
$$
                     u_{j+k}=\frac{u_j+u_k}{1+u_ju_k}.
$$
This recovers the one-axis composition operation from a constraint on the readings. The dimensionless parameter is a translation parameter. Nothing here identifies it with an actual velocity of matter. For $a=1$ the characteristic root is repeated and real. For $`0<a<1`$ the roots have unit modulus and are conjugates. All three branches are allowed by stationarity. Which one is realized depends on the data.

A positive smooth curve may oscillate between every pair of grid points. For instance $\cosh(s)[1+\rho\cos(2\pi n s/h)]/(1+\rho)$ on $s=ih$ gives the very same samples as $\cosh(s)$ for integer $n$, yet can have opposite curvature at the origin. Recovering a continuous law requires further information. See [the continuum theorem and the failed finite approximations](README.md).

## How much can finite precision decide?

Assume only that each true two-step comparison is in $[c_-,c_+]$ with $c_->1/2$, and each three-step comparison is in $[d_-,d_+]$ with $d_->0$. A known relative error $\eta<1$ in each raw reading permits widening the observed ratios by factors $(1-\eta)/(1+\eta)$ and its reciprocal. For $i=3,4,5$ the exact subtraction with varying coefficients gives
$$
 (2D_2(i-1)-1)x_{i-1}+(2D_2(i+1)-1)x_{i+1}=2D_3(i)x_i.
$$
Consequently
$$
 L=\frac{d_-}{2c_+-1}\ \le D_1(i)\le\
 U=\frac{d_+}{2c_--1}.
$$
This controls the central comparisons. At the middle of the chain,
$$
 1+D_2(4)=2D_1(4)
 \frac{D_1(3)x_3+D_1(5)x_5}{x_3+x_5}.
$$
Hence $[c_-,c_+]$ must meet $[2L^2-1,2U^2-1]$. This test uses positivity and finite algebra alone.

**An exact feasibility test for the bands.** When $c_-\ge1$ the condition is also sufficient for *some* positive nine-value sequence obeying the stated bands. Define
$$
                    F(c)=(2c-1)\sqrt{(c+1)/2}.
$$
The two overlap inequalities above are exactly $d_-\le F(c_+)$ and $d_+\ge F(c_-)$. Since $F$ is continuous and increasing on this range, choose a $c$ in the first band with $F(c)$ in the second. Set $a=\sqrt{(c+1)/2}$ and $`x_i=\cosh(i\mathrm{arcosh}\,a)`$. This realizes both bands. It need not fit other measurements. In particular, with $c\in[1.24,1.26]$ and $d\in[1.49,1.51]$ the eight-value example still passes, but the nine-value test is impossible because $F(1.24)>1.51$.

The bands concern externally specified tolerances. Bands constructed by enclosing the comparisons of one existing nine-value sequence must pass the necessary inequality by construction. To test a law, set the bands using independent information before obtaining validation readings. The existence of a compatible sequence gives neither confidence levels nor a guarantee that a particular physical instrument can make those readings.

**Proof status.** The [Lean file](Return.lean) checks the exact nine-value implication with explicit $c>1/2$, $d>0$ and positive central value, the eight-value obstruction, and the subtraction identity with varying coefficients. The reduction by positivity, the interpretation of roots, monotonic variant and interval feasibility proof are written mathematics. The [checks](results.txt) include rational calculations. The entire example uses constructed inputs.
