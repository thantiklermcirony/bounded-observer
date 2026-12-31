# The exact range for the next comparison

**Daniel John Murray · Bounded Observer R545 · A formula and a finite device for each endpoint**

[Comparison table](Paths.md) · [Numerical solver](interval.py) · [Computed checks](interval.txt) · [Fresh tests](Validation.md)

We want to decide how much uncertainty is forced by the records themselves. A poor predictor leaves avoidable error. Two different physical devices that agree with every available comparison and give different next answers prove that some uncertainty cannot be removed without changing the question.

## 1. The formula

Take any feasible exact real comparison table through $M\ge1$ in [Paths](Paths.md). Represent its labels by unit vectors $a_0=b_0,a_1,\ldots,a_M,b_1,\ldots,b_M$. Use columns
$$
 A_-=[a_0,\ldots,a_{M-1}],\quad A_+=[a_1,\ldots,a_M]
$$
and similarly $B_-,B_+$. For $\sigma=+1$ or $-1$ and real coefficient vectors of length $M$, put

```math
 D_\sigma(c,d)=
 \|a_M-A_-c\|+
 \|A_+c-\sigma B_+d\|+
 \|b_M-B_-d\|,\qquad
 d_\sigma=\min_{c,d} D_\sigma(c,d).
```

All three squared norms are quadratic forms in the **known** comparisons. Dependent columns cause no ambiguity since the shifted and original columns have identical within-family Gram matrices. Zero coefficients give a cost of two. The minimum exists by removing null directions and using the growth of the first and last norms.

Then the exact compatible interval is
$$
 \boxed{\displaystyle
 1-\frac{d_{-1}^2}{4}\ \le\ p_{M+1}\ \le\ \frac{d_{+1}^2}{4}.}
$$
Every point is realized by fixed finite unitaries and a single source. This statement is for the specified table with no dimension cap. The inequalities remain valid for a smaller class of devices. If the class is smaller, the endpoints might no longer be attainable.

**Easy direction.** Let $u,v$ be the next pair. Shifting an entire linear combination within one family preserves its norm. Therefore

```math
 \|u-A_+c\|=\|a_M-A_-c\|,\qquad
 \|v-B_+d\|=\|b_M-B_-d\|.
```

Use the triangle inequality along the path from $u$ to $A_+c$ to $\sigma B_+d$ to $\sigma v$. This proves the bound for every choice of coefficients. Finally $`\|u+v\|^2+\|u-v\|^2=4`$. It remains to show that even the best such upper bound cannot be improved from this evidence.

## 2. Two projections determine the missing freedom

Let $H$ be the span of the observed vectors. Put $`E=\mathrm{im}\, A_+`$, $`F=\mathrm{im}\, B_+`$ with projections $P_E,P_F$. The history fixes

```math
 u_0=P_Eu,\quad v_0=P_Fv,\quad r=\sqrt{1-\|u_0\|^2},\quad s=\sqrt{1-\|v_0\|^2}.
```

For instance $u_0=A_+ A_-^{\dagger} a_M$ with the Moore–Penrose inverse, since $A_+$ acting on the fitted coefficients shifts the old projection. All residual directions of lengths $r,s$ perpendicular to the respective spans are allowed. They may use fresh dimensions, and the comparison-table realization then supplies one physical step and probe.

The largest possible norm of $u-\sigma v$ is

```math
 \max_{\substack{h\in H\\\|h\|\le1}}
 \left[
 \langle h,u_0-\sigma v_0\rangle+
 r\sqrt{1-\|P_Eh\|^2}+
 s\sqrt{1-\|P_Fh\|^2}
 \right].
```

Indeed take a unit direction $w$ in an enlarged space and let $h$ be its projection onto $H$. For each residual use the component of $w$ perpendicular to its corresponding span, with sign chosen to maximize that dot product. If the component vanishes any perpendicular direction suffices. Conversely any $h$ in the ball is obtained by adding one orthogonal coordinate of length $`\sqrt{1-\|h\|^2}`$. Taking the maximum over $w$ gives the claimed norm. This is a construction of a possible worst continuation, not just an inequality.

## 3. Why the two optimizations agree

The minimum defining $d_\sigma$ is the distance in a sum of three Euclidean norms from
$$
 ((u_0,r),\ 0,\ (-\sigma v_0,s))
$$
to the linear subspace of vectors
$$
 ((x,0),\ -x+\sigma y,\ (-\sigma y,0)),\qquad x\in E,\ y\in F.
$$
Subtract and take the norm to check the signs. In finite dimensions the distance to a subspace is the maximum over linear functionals of norm at most one annihilating it. This follows by extending a norming functional from the line in the quotient space and pulling it back.

Here such a functional has three rows $(f,\alpha),h,(g,\gamma)$, each of Euclidean length at most one. Annihilation is exactly $P_Ef=P_Eh$ and $P_Fg=P_Fh$. For fixed $h$, the first and last rows attain their optimum at $f=P_Eh,\ g=P_Fh$ with the remaining lengths assigned to the nonnegative scalar coordinates. Their value is the maximum in section 2. This proves equality and attainability. Convex combinations of endpoint tables give all intermediate probabilities, since the probability is affine in a single entry and the feasibility conditions are convex. This also follows by a direct sum with appropriate source weights.

## 4. How to use the solver

The accompanying program takes a symmetric real table ordered as $h,a_1,\ldots,a_M,b_1,\ldots,b_M$. It checks feasibility within a tolerance and uses a real factorization. For each sign it computes two bounds on the maximum distance. Candidate coefficients give an upper bound. A feasible direction gives a lower bound and an explicit next pair. The program reconstructs devices for these continuations and compares the two calculations. A small gap is a numerical diagnostic. The proof of equality is analytic.

The script uses Python 3.11, NumPy and SciPy. Run **python -B interval.py** to replay the examples. Import **interval(G)** for a new exact table. The reported outer interval is only as accurate as the floating-point arithmetic. The example program is intended for well-resolved ranks. It does not silently project noisy sample data to a nearest feasible history. For noisy records, either impose simultaneous confidence bands in the positive matrix completion in [Paths](Paths.md) or validate a frozen coefficient choice directly as in [Validation](Validation.md).

The mathematics uses standard finite-dimensional convex duality. See [Boyd and Vandenberghe, Convex Optimization, chapter 5](https://web.stanford.edu/~boyd/cvxbook/) for background. No priority claim is made.
