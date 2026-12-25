# An integer, an angle and a hyperbolic distance

**R163 · An operational consequence of the plane condition**

[Plane condition](Plane.md) · [Exact calculations](plane.py) · [Replay](plane.txt) · [Four paths](README.md)

How could an observer compare three different ways of measuring the same geometry? Use the rate of a response, the chance of passing a filter, and ratios obtained by comparing two positive records. The connection below is conditional. Implementing these operations on the same system is a physical requirement.

## 1. Angular probabilities

Work in the setting of [Plane.md](Plane.md). Let $X,Y$ be unit directions in the inferred metric and write $\gamma=G(X,Y)$. Let $n$ be the largest eigenvalue of $X$. It is a positive integer and the same for all unit directions. Write $P_X$ for the projection on its top eigenspace.

For a state supported on $P_X$, test $P_Y$ and $P_{-Y}$ on separate trials. The probabilities are

$$
p_+=\left(\frac{1+\gamma}{2}\right)^n,\qquad
p_-=\left(\frac{1-\gamma}{2}\right)^n .
$$

The two probabilities need not sum to one. Mid-spectrum outcomes are possible. If the directions are nonparallel, the unique positive real solution to

$$
p_+^{1/n}+p_-^{1/n}=1
$$

must be the same integer on each pair of axes for this carrier. Indeed the left side increases strictly and continuously from zero to two as the variable exponent denominator grows from zero to infinity. Then $\gamma=2p_+^{1/n}-1$. In particular for perpendicular axes each probability is $2^{-n}$. Top multiplicity does not change this rule. Parallel inputs give one and zero and do not determine the integer.

**Proof.** Write $Y=\gamma X+\sqrt{1-\gamma^2}Z$ with $Z$ perpendicular and unit. The ladder proof supplies orthogonal strings of degree $m$. On the string of length $m+1$, the normalized ladder coefficients are $\sqrt{j(m-j+1)}$. They agree with the actions on the symmetric subspace of $m$ two-level factors. Indeed the normalized equal-weight sums of bit strings with $j$ ones have precisely these coefficients under the sum of single-site raising maps, by counting the available flips. Matching the chains identifies $X$ with the collective diagonal Pauli generator and $Z$ with the collective flip, including the degree-zero case.

Only strings with $m=n$ attain the top eigenvalue. In a single factor the top projector for direction $Y$ is $(I+Y)/2$, giving probability $(1+\gamma)/2$ in the top state of $X$. In the symmetric power the top vectors are tensor powers, giving the formula. Each copy of the highest string has the identical compression, so $P_XP_YP_X=p_+P_X$, including coherent mixtures of the copies.

## 2. Positive records

Assume independently that the records for a ray can be represented by positive matrices $A=e^{rX}, B=e^{sY}$ up to positive factors, $r,s\ge0$. One route is a continuous one-parameter composition of invertible positive filters along each fixed direction, with generators identified with the above controls in calibrated units. If composition is projective, normalize each determinant to one. This removes the scalar and yields an ordinary commuting semigroup on each ray. Its simultaneous eigenvalues are continuous positive multiplicative functions of the parameter, hence exponentials. The identification of their infinitesimal generator with the measured $X$ or $Y$ is still an assumption. Generic state preparations need not have this form.

Use the Hilbert projective distance on the positive cone, in the logarithmic ratio convention. See [Reeb, Kastoryano and Wolf](https://arxiv.org/abs/1102.5170) for this metric in quantum information. For $R=A^{-1/2}BA^{-1/2}$ it is

$$
d_H(A,B)=\log\frac{\lambda_{\max}(R)}{\lambda_{\min}(R)}.
$$

This can be defined without a normalization of either record. The largest and smallest ratios $\langle v,Bv\rangle/\langle v,Av\rangle$ are the two endpoints by changing variables to $A^{1/2}v$. Access to the endpoints requires adequate probe directions or an independent bound. An incomplete list generally gives only a lower bound on the distance.

The same integer and angle as in Section 1 give

```math
\boxed{\cosh\!\left(\frac{d_H(A,B)}{2n}\right)=
\cosh r\cosh s-\gamma\sinh r\sinh s .}
```

**Proof.** Work first on a single two-level factor with traceless unit axes squaring to the identity. Its positive sandwich has determinant one. Half its trace equals the right side by cyclicity, $`e^{rX}=\cosh r\,I+\sinh r\,X`$ and $\mathrm{tr}(XY)/2=\gamma$. The eigenvalues are $e^t,e^{-t}$, with $t\ge0$ and $\cosh t$ equal to that half-trace. On each string of degree $m$, exponentiating the collective sum gives a tensor product restricted to the symmetric subspace. The sandwich has eigenvalues $e^{(m-2j)t}$ for $j=0,\ldots,m$. Thus the extremes are $e^{nt},e^{-nt}$, proving the result. The parallel cases follow by continuity.

This is exactly the distance law of hyperbolic space on these rays, with radial length $r$ after dividing all distances by $2n$. The distance to the identity determines $r,s$ in these units. The law is about distinguishability in this positive cone. The local tangent metric is Euclidean after choosing an orthonormal frame. Negative curvature of physical space does not follow.

## 3. Why a flat map can work and then lose accuracy

With $r,s$ small, put $t=d_H/(2n)$. Expansion of the exact formula gives

$$
t^2=r^2+s^2-2\gamma rs+\tfrac13(1-\gamma^2)r^2s^2+O((r+s)^6).
$$

The flat comparison is the full leading term. On a single line it stays exact. The first correction depends on the area spanned by the two inputs. For $r=s=1$ and perpendicular directions the flat distance is about $1.4142$ and the normalized projective distance about $1.5134$. Varying the radii while keeping the angle fixed is a test of the record construction.

**Independent copies** add their largest integers, multiply top probabilities and add projective distances at the same labels. **Direct sums** with the same directional parameters and the canonical exponential normalization in each block take the largest integer. Lower strings can remain undetected. In particular $n=1$ alone does not exclude a singlet. The full two-level requirement in the plane proof does exclude it.

## 4. A finite exclusion without knowing the integer

For the generator response $Y_t$ of Plane.md, compare three preparations and four time labels. Subtract the first reading in each row of the three-by-four mean table. The remaining three-by-three matrix has rank at most two. Sine and cosine are the only time-dependent terms, regardless of the multiplicities. This uses the response of $Y$ itself. An arbitrary detector can contain other harmonics.

For contrast use

$$
X=\tfrac13\mathrm{diag}(-4,-1,5),\qquad
Y=(|0\rangle\langle1|+|1\rangle\langle2|+\mathrm{h.c.})/\sqrt2 .
$$

Use equal superpositions of levels 0 and 1 with relative phases $1$ and $i$, then of 1 and 2 with relative phase $1$. The rows are $\cos t,\sin t,\cos 2t$ divided by $\sqrt2$. At $0,\pi/2,\pi,3\pi/2$ the three difference columns have determinant $-2\sqrt2$.

Every compatible table differs from these **raw** means in at least one cell by at least $1/(2\sqrt2)$. A nonzero real row combination $(a,b,c)$ would have to be constant on a compatible table. Its range on the displayed example is

$$
\frac{\max(2|a|,2|b|,|a|+|b|+2|c|)}{\sqrt2}
\ge \frac{|a|+|b|+|c|}{\sqrt2}.
$$

Changing every cell by at most $\epsilon$ can narrow the range by at most $2\epsilon(|a|+|b|+|c|)$. This proves the limit, which applies to uncertainty in the means, not to single sample deviations. The example is synthetic. No effect has been inferred from physiological or astronomical measurements.

**The radius is attained** if the frequency and probe preparations can vary. Let $\theta=\arccos(-5/6)$ and take Pauli generators $X=(\theta/\pi)\sigma_z$, $Y=(\sigma_z+2\sigma_x)/\sqrt5$. At $t_j=j\pi/2$ a state with Bloch vector $\sqrt{5/2}(p/2,-q/(2\sqrt{11}),c)$ gives the mean

$$
(c+p\cos(j\theta)+q\sin(j\theta)/\sqrt{11})/\sqrt2 .
$$

Use $(c,p,q)=(-5/22,8/11,2)$, its negative, and $(0,4/5,-16/5)$. The squared lengths are $665/968,665/968,54/55$. Multiplying the means by $\sqrt2$ gives $(1/2,-1/2,-1/2,1/2)$, its negative, and $(4/5,-6/5,6/5,-4/5)$. Thus the maximum change from the three displayed rows is exactly $1/(2\sqrt2)$. This sharpness concerns only fitting the twelve means. Additional calibrations could make the closest fit more distant.
