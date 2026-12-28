# R333 · Which pair lengths give reciprocal angle responses?

[Guide](README.md) · [Rivals](Intersection.md) · [Lean](Rigid.lean) · [Axioms](Rigid-log.txt) · [Check](inverse.py) · [Output](inverse.txt)

**The answer is one continuous family.** If a pair has one length wherever it occurs and the three angles respond reciprocally to changes in the log inputs, the square of each length has to be a quadratic. The remaining parameter can be read from the curvature of one angle near three equal inputs. Even perfect agreement with the first derivative at equality leaves that parameter completely free.

The result concerns the geometry of a representation of **three shares**. It assumes the Euclidean sine and cosine laws for that representation. It makes no claim that physical space must be Euclidean.

## Statement

For positive inputs let $\ell(a,b)$ be a positive, symmetric, continuously differentiable pair function with $\ell(ta,tb)=t\ell(a,b)$. Suppose every positive triple gives a nondegenerate Euclidean triangle with these three side lengths. Write $\theta_a$ for the angle opposite $\ell(b,c)$, and likewise cyclically. The reports are $p_i=\theta_i/\pi$. Equal numerical inputs still label distinct vertices.

Then $\partial_{\log b}\theta_a=\partial_{\log a}\theta_b>0$ for all triples **if and only if**

$$
\ell(a,b)^2=k(a^2+b^2+2Iab),\qquad k>0,\quad 0\le I\le1.
$$

The overall scale $k$ disappears from the reports. The endpoint $I=1$ gives the sum of the two inputs up to scale. The [rivals](Intersection.md) explain why additional tests matter.

## The reduction to a difference of one-variable values

Put $x=\log a$, $y=\log b$, $W(a,b)=\ell(a,b)^2$, and abbreviate the three squared sides to $U=W(b,c)$, $V=W(a,c)$ and $W=W(a,b)$. Let $\Delta$ be area. Differentiating $\cos\theta_a=(V+W-U)/(2\sqrt{VW})$ and using $2\Delta=\sqrt{VW}\sin\theta_a$ gives

```math
4\Delta\,\partial_y\theta_a=U_y-\frac{U+W-V}{2W}W_y,\qquad
4\Delta\,\partial_x\theta_b=V_x-\frac{V+W-U}{2W}W_x.
```

Euler's identity gives $W_x+W_y=2W$. Define

```math
H(a,b)=a\,\partial_1 W(a,b)-W(a,b),\qquad
D(a,b,c)=H(a,b)+H(b,c)-H(a,c).
```

Subtracting the two readings gives the exact defect

$$
4\Delta(\partial_y\theta_a-\partial_x\theta_b)=D(a,b,c).
$$

Thus reciprocity says differences add along a chain, also called the cocycle identity. Homogeneity gives $H(ta,tb)=t^2H(a,b)$. Set $k=H(2,1)/3$. Expanding and cancelling $H(2u,1)$ gives

$$
3\big[H(u,1)-k(u^2-1)\big]=D(2u,2,1)-D(2u,u,1).
$$

This already reduces the check to **two one-parameter families of triples**. Agreement of the two defects at each $u>0$ suffices. Write $w(t)=W(t,1)$. Since $H(t,1)=t w'(t)-w(t)$,

$$
\frac{d}{dt}\frac{w(t)-k(t^2+1)}{t}
=\frac{H(t,1)-k(t^2-1)}{t^2}=0.
$$

The quotient equals $C=w(1)-2k$ throughout the positive axis. Rescale by $b^2$ at $t=a/b$ to obtain $W(a,b)=k(a^2+b^2)+Cab$. Substitution gives $H(a,b)=k(a^2-b^2)$ and hence reciprocity everywhere.

**Error bound.** If each of the two area-weighted defects has magnitude at most $\varepsilon$ for every $t$ between $1$ and $u$, the displayed derivative has magnitude at most $2\varepsilon/(3t^2)$. Integrating gives

$$
|w(u)-k(u^2+1)-Cu|\le\frac{2\varepsilon}{3}|u-1|.
$$

The bound needs control over the interval. A finite sample alone gives no such guarantee.

## Exact range from positivity

Positivity of $W(a,b)$ as $b\downarrow0$ requires $k\ge0$. If $k=0$, then $\ell(a,c)+\ell(b,c)$ tends to zero as $c\downarrow0$, violating the triangle inequality for the fixed positive side $\ell(a,b)$. Write $I=C/(2k)$. Equal inputs give $I>-1$. The same triangle inequality as $c\downarrow0$ gives $\ell(a,b)\le\sqrt{k}(a+b)$, hence $I\le1$. Substitution into the differentiated cosine law yields

$$
\partial_{\log b}\theta_a=
\frac{k ab(1+I)\big[(1-I)ab+Ic(a+b)\big]}
{2\Delta(a^2+b^2+2Iab)}.
$$

Negative $I$ fails for sufficiently large $c$. Conversely, when $0\le I\le1$ this expression is strictly positive and $\max(a,b)<\ell(a,b)/\sqrt{k}\le a+b$. The two other lengths together strictly exceed the third, as required.

## Starting with reports alone

Suppose the three reports are smooth, positive, sum to one, relabel with their inputs and are invariant under common rescaling. Set $\theta_i=\pi p_i$. One can replace the assumption of preassigned pair lengths by the following observable consistency test. With all angles in each ratio evaluated on the indicated triple, let

$$
R_a(b,c)=\frac{\sin\theta_c(a,b,c)}{\sin\theta_b(a,b,c)}.
$$

Require, for every positive quadruple,

```math
R_a(b,c)\,R_a(c,d)\,R_a(d,b)=1.
```

This is a loop of **sine ratios**. A test of ratios of *derivatives* is a different condition. If common lengths exist, the sine law gives $R_a(b,c)=\ell(a,b)/\ell(a,c)$, so the loop closes.

For the converse, choose an arbitrary reference $o$ and put $h_a(b)=R_a(b,o)$. Swapping the final two arguments inverts the ratio. The loop gives $R_a(b,c)=h_a(b)/h_a(c)$. Let $r_{ab}=h_a(b)/h_b(a)$. The cyclic product $r_{ab}r_{bc}r_{ca}$ is $R_a(b,c)R_b(c,a)R_c(a,b)=1$ by direct cancellation of the sines on one triangle. Thus $r_{oa}r_{ab}=r_{ob}$ and

$$
\ell(a,b)=r_{oa}h_a(b)=h_o(a)h_a(b)
$$

is symmetric, since $h_a(o)=1$. These positive lengths have exactly the sine ratios of the three angles. As the angles sum to $\pi$, they define a nondegenerate triangle up to scale, realizing the reports. Two solutions differ by a common factor because their ratio on pairs depends only on the first input and symmetry removes even that dependence.

Rescaling the inputs now gives another solution for the same ratios. Its common factor is a continuous multiplicative function of the scale $t$, hence $t^\sigma$. At three equal inputs the two log derivatives of each squared length are equal by symmetry and sum to $2\sigma W$. The angle formula therefore gives $\partial_{\log b}\theta_a=\sigma/(2\sqrt3)$. Strict positivity forces $\sigma>0$. In the variables $a^\sigma,b^\sigma,c^\sigma$ lengths are degree one and log responses are divided by the same positive $\sigma$. Applying the theorem proves the report-only version

$$
\ell(a,b)^2=k\big(a^{2\sigma}+b^{2\sigma}+2I(ab)^\sigma\big),\qquad
k>0,\quad \sigma>0,\quad 0\le I\le1.
$$

Every member has the required loop and reciprocal positive responses. The sine convention is a substantive input, and this equivalence makes it testable.

## Which observation pins down the free parameter?

On the triple $(1,1,e^t)$ let $\phi(t)=\pi p_c$ in radians. The isosceles half-angle identity gives

$$
\sin\frac{\phi(t)}2=\sqrt{\frac{1+I}{2(1+e^{2\sigma t}+2Ie^{\sigma t})}}.
$$

Differentiating twice at equality gives

$$
\phi'(0)=-\frac{\sigma}{\sqrt3},\qquad
\phi''(0)=\frac{\sigma^2(2I-1)}{3\sqrt3(1+I)}.
$$

Thus the slope fixes $\sigma$ and curvature separates the alternatives,

```math
Z=\frac{\sqrt3\,\phi''(0)}{\phi'(0)^2}=\frac{2I-1}{1+I},\qquad
I=\frac{1+Z}{2-Z}.
```

The allowed interval is $-1\le Z\le1/2$. A negative curvature excludes $I\ge1/2$, zero selects $I=1/2$, and the maximal normalized curvature selects $I=1$. These inferences require the model assumptions. Agreement at equality alone cannot establish them.

Two independent ways to read the same parameter follow. With $\sigma$ known, take $s\ne1$, $u=s^\sigma$ and $m=\ell(1,s)^2/\ell(1,1)^2$, available from sine ratios. Then $2(1+I)(m-u)=(u-1)^2$, so $I=(u-1)^2/[2(m-u)]-1$. Alternatively $\lim_{c\downarrow0}\cos\theta_c(a,b,c)=-I$ for any fixed positive $a,b$ by the cosine law.

## Two failures to keep

* **Reciprocal but incompatible.** Shares proportional to $1/a,1/b,1/c$ have positive cross responses $\partial_{\log b}p_a=p_a p_b$. The sine loop on $(1,1,1/2,1/3)$ is $`\sqrt2\,(2/\sqrt3)/(2\cos(\pi/5))=4\sqrt{2/3}/(1+\sqrt5)\ne1`$.
* **Compatible but nonreciprocal.** Take $W(a,b)=a^2+b^2+(ab/(a+b))^2$. Its square root lies strictly between $\max(a,b)$ and $a+b$, so all triangles exist and the sine loop closes. Yet $D(1,2,4)=1204/3375$ exactly.

## What was checked

[Lean](Rigid.lean) checks the reduction from the differentiated cosine and Euler identities to the defect, the two-family identity, its pointwise bound, the derivative and integration steps, the quadratic conclusion under the stated derivative data, and the finite contrast inversion. The geometric differentiation, integrated error estimate, admissible parameter range, sine transport and equality curvature are paper arguments. [The log](Rigid-log.txt) lists the axioms of all ten statements.

Run `python inverse.py` with the standard library. The [saved output](inverse.txt) records 864 exact rational cases and 450 synthetic checks of sine transport, length reconstruction and predictions away from the equality data used for estimation. The script uses five-point numerical derivatives with step $0.004$ in log input. These are internal consistency checks on constructed examples. No observational dataset was used.
