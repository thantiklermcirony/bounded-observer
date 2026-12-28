# How far must an edge reader see?

**Daniel John Murray · The Bounded Observer · R327 · Finite model for review**

[Calculation](stair.py) · [Results](stair.txt)

A reader pricing one step at a time can miss the prescribed length of a straight edge by at least **3.9566%** in the worst direction. Reading eight steps at once brings the best possible worst error below **0.097%**. Both statements allow arbitrary corner corrections, even negative ones. The optimum needs only a count of rises.

## The comparison being made

Supply a square grid and the target length of a straight segment in an orthonormal plane. For a horizontal run of $n$ and rise of $m$ with integer $0\le m\le n$ and $n>0$, let $s=m/n$. The target per column is $f(s)=\sqrt{1+s^2}$. This metric is an input against which we test the reader. No assumption of physical Euclidean space follows from a successful approximation.

Take the digitized edge $h_j=\lfloor js\rfloor$ for every integer $j$ and the increments $b_j=h_{j+1}-h_j$. The increments repeat after $n$ columns. Use a fixed positive integer range $R$ and any real charge $g$ on binary words of length $R$. Apply exactly the same charge at every column, wrapping across the end. The quoted length per column is

$$
 C_g(s)=\frac1n\sum_{j=0}^{n-1}g(b_j,\ldots,b_{j+R-1}).
$$

The fractional error is $|C_g(s)/f(s)-1|$. A common scale calibration is allowed as part of $g$. Giving the reader a direction, feeding it a hidden state from previous columns or allowing a nonlinear conversion of the final sum would change this question.

## A finite test at three slopes

When $s\le1/R$ each window contains at most one rise. Each of the $m$ rises occurs in exactly one window at each possible offset. Write $g_0$ for the cost with no rises and $g_i$ for the cost of a single rise in position $i=1,\ldots,R$. Then

$$
 C_g(s)=(1-Rs)g_0+s\sum_{i=1}^R g_i .
$$

Hence the price at $1/(2R)$ must be the mean of the prices at $0$ and $1/R$. Put $A=(1+f(1/R))/2$ and $B=f(1/(2R))$. Strict convexity gives $A>B$. A fractional error bound $e$ on these three slopes requires $(1-e)A\le(1+e)B$. Therefore the smallest possible bound is

$$
 e_3=\frac{A-B}{A+B}>0.
$$

To achieve it multiply the two endpoint prices from the target by $1-e_3$ and interpolate. The middle price is then $(1+e_3)B$. A local implementation is given below. Thus one can use runs of exactly $2R$ columns with rises zero, one and two. An observed midpoint violation exceeding the combined measurement uncertainties rejects this additive window model on those preparations.

## The sharp error over all directions in the sector

In the stated model

$$
 \boxed{\min_g\sup_{s\in[0,1]\cap\mathbb Q}
 \left|\frac{C_g(s)}{f(s)}-1\right|
 =E_R=\tan^2\left(\frac{\arctan(1/R)}{4}\right)
 =\frac1{16R^2}+O(R^{-4}).}
$$

**Lower bound.** Let $L$ interpolate $f$ linearly between $a$ and $b$. Write $\alpha=\arctan a$, $\beta=\arctan b$, $\mu=(\alpha+\beta)/2$ and $\theta=\arctan s$. Then

$$
 \frac{L(s)}{f(s)}
 =\frac{\cos(\theta-\mu)}{\cos((\beta-\alpha)/2)} .
$$

Indeed the numerator before division by $f(s)$ is proportional to $\cos\mu+s\sin\mu$, an affine function which after normalization matches both endpoints. The largest ratio occurs at the angular midpoint. On the first interval $[0,1/R]$ call this ratio $\rho=\sec(\arctan(1/R)/2)$. Any reader within error $e$ at the endpoints has price at least $(1-e)L$ throughout this interval. Rational slopes approach the angular midpoint, so $(1-e)\rho\le1+e$. Solving gives $e\ge(\rho-1)/(\rho+1)=E_R$. The arithmetic midpoint of the three-slope test is close but gives a strictly weaker lower bound.

**Attainment.** For a window containing $c$ rises, charge

$$
 g=(1-E_R)\sqrt{1+(c/R)^2}.
$$

The rise count is a difference of floors. It takes only the two integers bracketing $Rs$ and has mean $Rs$. Consequently the average price is exactly $1-E_R$ times the linear interpolant of $f$ on the uniform grid $0,1/R,\ldots,1$. The opening angle of each successive interval decreases since the derivative of arctangent decreases. The ratio on each interval is between $1-E_R$ and $(1-E_R)\rho=1+E_R$. This proves attainment with positive charges. Replacing $E_R$ by $e_3$ realizes the preceding three-point optimum. Leaving the scale at one matches the uniform knots exactly and gives worst fractional excess $\rho-1$.

**How many columns are needed?** For a desired fractional tolerance $0 < e < E_1$, the least possible window length is the ceiling of $1/\tan(4\arctan\sqrt e)$. For example, one part in a thousand requires eight columns. Seven fail even with signed charges.

## Which other laws can such a reader express?

Exactly the continuous piecewise affine functions with possible knots at reduced fractions of denominator at most $R$, restricted to rational slopes.

For necessity, choose a phase $u$ uniformly in $[0,1)$ and form the word from consecutive differences of $\lfloor u+js\rfloor$, $0\le j\le R$. At reduced slope $m/n$ the phases of the actual cyclic shifts are the $n$ equally spaced grid points in some order. The words are constant on the half-open phase cells of width $1/n$, so the integral and the cyclic mean agree. The breakpoints in phase are the fractional parts of $-js$. Their order is fixed until $(i-j)s$ is an integer for two different indices. Between such slopes the word on each moving interval stays fixed and its width is affine. At collisions the integral remains continuous because the word converges away from finitely many phases and every charge is bounded.

For sufficiency, use the constant charge and the first increment to produce $1$ and $s$. For any eligible knot $p/q$ let $c_q$ count rises in the first $q$ positions. Charge $\max(0,c_q-p)/q$. Its mean is $\max(0,s-p/q)$, since the integer $p$ cannot lie strictly between the two adjacent possible counts. Adding these functions with the successive changes in prescribed slope as coefficients realizes any such interpolant. In particular it can match all eligible knot values, although the first interval still prevents a better worst error.

## Interpretation and prior work

Repeating the period or shrinking each grid cell at fixed $R$ leaves the obstruction unchanged. A family with growing $R$ can instead converge uniformly, even with physical reach tending to zero if the cell width shrinks faster than $1/R$. The argument covers cyclic mechanical staircases and a specified additive reader. It makes no inference about physical entropy, gravitational coupling, arbitrary disordered grids or the behavior at the ends of an open segment.

The same optimal error constant occurs in the distinct problem of minimizing asymptotic relative error for shortest paths with weighted grid moves. See [A. Hajdu, L. Hajdu and R. Tijdeman, Theorem 13](https://math.unideb.hu/sites/default/files/inline-files/hht_approx4.pdf). Their square root in the optimal ratio equals $\rho$ by the half-angle identity. Here the path is prescribed, and the choice is how to charge overlapping windows along it. No priority claim is made.

The [check](stair.py) compares all word frequencies by exact fractions, tests the hinge charges, and samples the optimum at rational slopes. It checks extrema of the interpolants separately with floating-point arithmetic. The proof above supplies the uniform statement.
