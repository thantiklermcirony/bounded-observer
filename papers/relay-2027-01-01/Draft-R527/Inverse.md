# Two maxima determine every other length

**Daniel John Murray · Bounded Observer R527 · Mathematical draft**  
[Overview](README.md) · [Code](inverse.py) · [Output](inverse.txt) · [Prior work](Prior.md)

Two readers share a fixed two-qubit state. In the length $L$ test they alternate around an even cycle, with a binary setting at each vertex. They sum the correlations between neighbours and reverse the sign of the last one. Assume independent choice of the tested pair, a fixed local measurement per setting, and no extra shared system or communication. The last vertex is a relabelling of the first. Local strategies using only prearranged answers have ceiling $L-2$.

Let $a\ge b\ge c\ge0$ be the singular values of the $3\times3$ Pauli correlation matrix $T$. Let $M_L$ denote the maximum over local spin axes. The [R526 reduction](Base.md) under review gives $M_L=a S_L(b/a)$ when $a>0$, otherwise zero. The normalized function $S_L(v)$ is obtained by [solving one scalar equation](Angles.md). Over arbitrary binary measurements the maximum becomes $\max(L-2,M_L)$.

**Claim.** Two distinct even lengths with known exact spin maxima determine $a,b$, hence all the other maxima. No estimate of the third singular value, the marginal biases or the directions of the principal axes follows in general. With binary measurements the inference goes through if both maxima strictly beat the local ceiling. Otherwise a score at the ceiling may hide a range of spin optima.

This is also a consequence of rigidity of the Mather function of an ellipse once the correspondence in [the literature audit](Prior.md) is made. Below we give a direct argument in the coordinates of the Bell problem, then a closed inverse at lengths four and six. We make no claim to priority for the rigidity or the four- and six-edge forward formulas.

## 1. Why the ratio is strictly ordered

For any even $`4\le m<n`$ the ratio $S_n(v)/S_m(v)$ decreases strictly on $[0,1]$. Work in the interior. Use $t$ for the first angle at a chosen length. Set

$$
k=v\cos t,\quad R(u)=\sin^2u+v^2\cos^2u,\quad
H(u)=\sqrt{R(u)-k^2},\qquad F(a)=\int_0^a \frac{du}{H(u)} .
$$

For $LF(t)=F(\pi)$ the length $L$ enters through $t$ and $k$. As $L$ increases $t$ decreases strictly and $k$ increases strictly, by the monotonicity in [the fixed endpoint proof](Angles.md). Consecutive angles $u,w$ obey

$$
\sin u\sin w+v\cos u\cos w=k,\quad
\sin u\cos w-v\cos u\sin w=-H(u).
$$

For their score $E(u,w)=\cos u\cos w+v\sin u\sin w$ elimination gives

$$
E(u,w)=\frac{kv-(1-v^2)H(u)\sin u\cos u}{R(u)} .
$$

The starting angle can slide freely in $F$ without changing the sum, by section 4 of [the free proof](Base.md). Average the start uniformly in $F$ modulo its half-turn period. Each angle then has density proportional to $1/H$ on $[0,\pi]$, and the second term above integrates to zero by reflection. With $e_L=S_L/L$,

```math
\frac{e_L}{k}=v\,\mathbb{E}_k\,[1/R].
```

For $k_2>k_1>0$ the ratio of their densities is proportional to $\sqrt{(R-k_1^2)/(R-k_2^2)}$. This decreases strictly as $R$ increases. Its covariance with $1/R$ under the first density is strictly positive. Indeed take two independent samples and average the product of the two differences, then divide by two. The product is nonnegative, and is positive whenever their $R$ values differ. Consequently $e_L/k$ increases strictly with length.

Differentiate the optimized mean at fixed length. The optimum varies differentiably on the open interval by the integral equation, whose two sides have strictly opposite derivatives in $t$. The internal angle terms vanish by stationarity. Endpoints are fixed. Thus $e_L'$ is the mean of $\sin u\sin w$ and

$$
(1-v^2)\frac{e_L'}{e_L}=\frac{k}{e_L}-v .
$$

The right side decreases strictly as the length increases. Hence the log derivative of $S_n/S_m$ is negative. Continuity of maxima on the compact set of angles includes the endpoints. The ratios run from $(n-2)/(m-2)$ to $n\cos(\pi/n)/(m\cos(\pi/m))$. Invert this single decreasing function and use either score to recover the scale. Two zero maxima give the zero matrix. A nonzero pair must also satisfy $a\le1$.

## 2. A closed calculation from four and six

Write $X=M_4$, $Y=M_6$. The four-edge result is the [Horodecki formula](https://doi.org/10.1016/0375-9601%2895%2900231-N). For six edges the mixed-state result already appears in [Zhang, Qiu and Chen, appendix A](https://advanced.onlinelibrary.wiley.com/doi/10.1002/adpr.202500105). These two formulas are sufficient for this section even if the longer-chain proof were to fail.

For $v=b/a$, write $r=v^2/(1+\sqrt{1-v^2+v^4})$. Thus $0\le r\le1/2$ and $v^2=r(2-r)/(1-r^2)$. At length six the symmetric optimal angles are $0,t,w,\pi/2,\pi-w,\pi-t,\pi$, with $\sin t=r$ and $\sin w=v\cos t$. The resulting spin scores are

$$
X=2a\sqrt{1+v^2},\quad Y=2a(2-r)\sqrt{\frac{1+r}{1-r}}.
$$

As a check, eliminating every second measurement in the six-edge sum turns it into the perimeter of a triangle on the correlation ellipse. For comparison see Chen and colleagues, [Theorem 4, equation with factors $`2a^2-b^2`$ and $`a^2-2b^2`$&#8203;](https://www.cecm.sfu.ca/CAG/proceedings/ASCM2012.pdf). [Two.perimeter](Two.lean) verifies their quartic directly for this parametrization.

For nonzero $X$, put $`R_*=Y/X`$, $z=1+2r(1-r)$. Then $`R_*=(3+z)/(2\sqrt z)`$ and $1\le z\le3/2$. The correct root and the strengths are

```math
u=R_*-\sqrt{R_*^2-3},\qquad
r=\frac{1-\sqrt{3-2u^2}}{2},\qquad
(a,b)=\frac{X}{2u}\left(\sqrt{1-r^2},\sqrt{r(2-r)}\right).
```

Require $`\sqrt{27/8}\le R_*\le2`$ and $a\le1$. Every $1\ge a\ge b\ge0$ can be realized with diagonal correlations $(a,b,-ab)$ by independent Bell signs of means $a,b$. Thus the consistency check is exact for spin maxima. [Two.identify](Two.lean) proves injectivity using the squared scores without dividing. Near equal axes $3-2u^2=(1-2r)^2$. Small changes can produce large errors in the inferred axial difference. Rounding observed data to the nearest feasible boundary can create false evidence for degeneracy.

## 3. What is actually measured?

* A raw score only lower-bounds an optimum. A single Bell pair with excess capability can deliberately reduce either score. For instance the two readers can return constants at four edges and attain the quantum maximum at six. Substituting those two results as maxima would falsely reject the model.
* Under a known bound $M_m\le x$ with $m-2\le x\le m\cos(\pi/m)$, any achieved longer score, even using constant answers, is at most $S_n(v_x)$ where $S_m(v_x)=x$. Indeed the constraint $a\le1$ bounds the score by $S_n(v_x)$ for $v\le v_x$, while the decreasing ratio gives the bound for larger $v$. The functions increase strictly by the positive derivative in section 1. This is sharp with $a=1$. For equality above the local ceiling, $a=1$ is necessary and $v=v_x$.
* With upper and lower intervals for actual maxima, intersect them with the ratio and scale conditions. If $X\in[X_-,X_+]$ and $Y\in[Y_-,Y_+]$ have positive lower limits, restrict $Y/X$ to $[Y_-/X_+,Y_+/X_-]$ and the physical interval. At each resulting $v$, the allowed $a$ lie in the intersection of $[0,1]$ and both intervals divided by their respective normalized optima. Additional lengths can then be bounded or tested without assigning a point estimate.

At $a=1$ matched strong-axis spins must agree with probability one. In their bases the state is supported on $|00\rangle,|11\rangle$ since the positive mismatch projector has expectation zero. A purification has the form $|00\rangle v_0+|11\rangle v_1$. The other two strengths are both $2|\langle v_0,v_1\rangle|=b$, as seen by rephasing and taking the transverse Pauli correlations. The best guess of this bit from *all* purifying degrees of freedom then succeeds with probability $(1+\sqrt{1-b^2})/2$ by the trace norm of the two subnormalized pure states. The argument includes biased bits. Near agreement, the best matched-spin mismatch rate is $(1-a)/2$. Actual access to only some of the outside registers can reduce guessing performance.

This is how a shared record can be inferred inside a specified model. The measurements do not establish an absolute location of an observer, and the angle integral does not impose physical space on the original comparison table.

**Replay and amendment.** [inverse.py](inverse.py) checks 1,701 ordered inversions and predicts a separate 14-edge test in each synthetic case. It also checks the integral identity and triangle polynomial. The R526 verification grid reproduced. Extending its numerical routine to $L=20,v=0.001$ hit the previous root iteration limit. The new version brackets down to very small positive angles and checks the residual. It reports unresolved double precision instead of certifying those cases. Neither numerical method proves the general theorem.
