# One reader, two independent records

[R98](../README.md) · [Try the experiment](../Demo/index.html) · [Single-record ambiguity](../Blind/README.md) · [Checks](check.py) · [Results](results.txt)

**For three tags, three ordinary click rates and three rates after reversible addition recover both the source frequencies and the detector response**, provided the ordinary rates vary. One of the six numbers is redundant and can check the fit. No tag of known value, reference detector or second detector is required.

The cost lies in the trusted operations. Draw two independent records from the same distribution, add their labels before detection and keep the reader stable. With an unknown gate, a weaker conclusion survives under more extensive permutation tests.

## 1. The six readings

Label the tags $0,\ldots,n-1$. All label arithmetic wraps modulo $n$. Write $p_i$ for the probability of tag $i$ and $e_i$ for the probability that this tag produces a click. Each click rate uses **all trials** as denominator. Fixed tag-dependent inefficiency can be included in $e$. Renormalizing after unknown exclusions changes the model.

Shift a single tag $y$ by $j$ and read it. Then take independent $x,y$, apply $(x,y)\mapsto(x,y+x)$, shift the second output by $j$ and read only that output. The interaction is reversible since the retained $x$ allows subtraction. The rates are

$$
b_j=\sum_i p_i e_{i+j},\qquad
c_j=\sum_{i,k}p_i p_k e_{i+k+j}=\sum_i p_i b_{i+j}.
$$

Thus $\sum c_j=\sum b_j=\sum e_j$. For $n=3$ solve

```math
\begin{pmatrix}
b_0&b_1&b_2\\ b_1&b_2&b_0\\ b_2&b_0&b_1
\end{pmatrix}
p=c,\qquad
\begin{pmatrix}
p_0&p_1&p_2\\p_2&p_0&p_1\\p_1&p_2&p_0
\end{pmatrix}
e=b.
```

The first determinant is $`-\tfrac12(\sum b_j)\sum_{i<j}(b_i-b_j)^2`$. The second is $`\tfrac12\sum_{i<j}(p_i-p_j)^2`$. A nonconstant $b$ therefore suffices for both inversions. Equivalently in this three-tag case, the source must be nonuniform and the detector nonflat. Verify nonnegative normalized $p$, responses in $[0,1]$ and the predictions for unused permutations. The sum identity permits omission of one paired reading in exact arithmetic. Keeping it checks a necessary condition.

An explicit inverse is

$$
p_i=\frac{2\sum_j b_{i+j}c_j-2(b_0 b_1+b_1 b_2+b_2 b_0)}
{(b_0-b_1)^2+(b_1-b_2)^2+(b_2-b_0)^2}.
$$

Substitution uses the equality of the two off-center cyclic correlations of three numbers. The [Lean calculation](../Scale/Scale.lean) checks the first coordinate. Cyclic relabeling gives the others.

### An example with identical single-record readings

Start with $p=(.6,.3,.1)$ and $e=(.8,.2,.5)$. For a scale $t$ form $`p'_i=1/3+t(p_i-1/3)`$ and $`e'_i=.5+(e_i-.5)/t`$. Wherever both arrays are physical, the opposite scalings cancel for **all six relabelings** of one record. In the pair experiment $`c'_j=.5+t(c_j-.5)`$. The second record supplies one more factor of source contrast.

| Shift | Single, both | Pair at $t=1$ | Pair at $t=1.30$ |
|---:|---:|---:|---:|
| 0 | .59 | .515 | .5195 |
| 1 | .35 | .437 | .4181 |
| 2 | .56 | .548 | .5624 |

The shift of one gives a difference of **1.89 percentage points**. If the same tag is used twice, the second output becomes $2x$, just another permutation for three tags. For this example the independent-input solver then returns the impossible vector $(15,-6,10)/19$. Some correlations can be harder to notice. In particular switching at random between independent records and occasionally reusing one gives a continuous shift in the inferred law, which remains physical for sufficiently little reuse since the original solution is interior. The sum check still passes.

## 2. What happens with more labels?

Use $\widehat v_k=\sum_j v_j\exp(-2\pi i k j/n)$. Index substitution gives

$$
\widehat b_k=\widehat p_{-k}\widehat e_k,\qquad
\widehat c_k=\widehat p_{-k}\widehat b_k .
$$

At each visible frequency $\widehat p_{-k}=\widehat c_k/\widehat b_k$ and $\widehat e_k=\widehat b_k^2/\widehat c_k$. The zero mode of $p$ equals one and that of $e$ is the sum of $b$. All nonzero frequencies visible suffice. At $n=3$ the two nonzero frequencies are complex conjugates, which explains the simple determinant test.

**A missing frequency.** At $n=4$, take $p=(.4,.1,.4,.1)$ and $e=(.8,.5,.2,.5)$. Their nonconstant frequencies have disjoint support. Every $b_j$ and $c_j$ equals one half, as for a constant detector. Adding more independent tags in the same way only multiplies already missing frequency components by further powers of $\widehat p_{-k}$. A missing mode generally leaves a free parameter in the interior. For instance a zero source mode lets the corresponding detector mode vary, respecting conjugation. Boundary constraints may restrict this freedom.

### An exact repair using only the same adder and input swaps

For any $n\ge2$, suppose independent records can be permuted separately before the interaction. **Every nonuniform source and nonflat detector can then be recovered.** The adder never needs to change.

Let $P_i$ interchange adjacent labels $i,i+1$ for $`0\le i<n-1`$. Measure all cyclic baselines for the original source and these $n-1$ permutations. They obey

```math
b^{P_i}_j-b_j=(p_i-p_{i+1})(e_{i+1+j}-e_{i+j}).
```

Some baseline vector $B$ in this list must vary. Otherwise every vector is constant with the same mean, which contradicts this formula for a nonzero adjacent source difference and some shift of a nonzero detector difference.

Use that baseline's source permutation on the second input. The paired readings with the identity and with $P_i$ on the first input now satisfy

```math
c^{P_i}_j-c^I_j=(p_i-p_{i+1})(B_{i+1+j}-B_{i+j}).
```

Choose $j$ separately for each $i$ to use the same largest adjacent contrast of $B$. This gives every adjacent source difference. Sum the differences along the list and impose $\sum p_i=1$. Finally use the first formula with a largest adjacent source difference and vary $j$ to obtain every adjacent detector difference. Its mean is the mean of $b$. This construction costs at most $n^2+2(n-1)$ scalar settings, with one detector and one fixed reversible interaction. The bound counts two paired readings per difference and allows reuse.

When the original baseline varies, skip the preliminary search. Its $n$ rates, $2(n-1)$ paired readings and $n-1$ further single rates suffice. At the opposite extreme, suppose *all* single permutations have already been measured. By [Blind](../Blind/README.md) the centered source direction $v$ is known up to a scalar, say $p=u+t v$. Here $u$ is uniform. Choose a measured nonconstant baseline $B$ and a first-input permutation $P$ with $(Pv)^\top B\ne0$. Such a permutation exists by the spanning argument in Section 4. One paired rate $c=(Pp)^\top B$ then determines $t=(c-\mathrm{mean}(B))/((Pv)^\top B)$, including its sign. This shortcut spends the larger single-record data set.

## 3. Precision and trial cost

If every measured rate is within $\epsilon$ of its population value, every difference is within $2\epsilon$. In the swap repair let $D$ be the true absolute baseline difference used. For $D>2\epsilon$ the adjacent source error is at most $E=4\epsilon/(D-2\epsilon)$ by subtracting the two quotients and using $|p_i-p_{i+1}|\le1$. Normalization bounds the maximum source error by $(n-1)E/2$ since the average distance from a given index to the others is at most $(n-1)/2$. For a chosen true adjacent source contrast $d>E$, every inferred detector difference has error at most $(2\epsilon+E)/(d-E)$. The maximum detector error is therefore at most

$$
\epsilon+\frac{n-1}{2}\frac{2\epsilon+E}{d-E}.
$$

Use lower bounds on true contrasts from the measured ones by subtracting their error margins. For the shorter Fourier method the same issue appears when dividing by small modes. A scalar error $\epsilon$ moves each Fourier coefficient by at most $n\epsilon$. For $|\widehat b_k|>n\epsilon$, the error in $\widehat p_{-k}$ is at most $2n\epsilon/(|\widehat b_k|-n\epsilon)$ since $|\widehat p_{-k}|\le1$.

With $m$ independent Bernoulli trials per fixed setting, the chance that any of $N$ empirical rates misses by more than $\epsilon$ is at most $2N\exp(-2m\epsilon^2)$. Indeed the centered log moment generating function has zero initial value and slope, and second derivative equal to a tilted Bernoulli variance at most $1/4$. Integrate twice, optimize the exponential tail bound and sum over both signs and settings. For six rates and $\epsilon=.0094$, 40,121 trials per setting suffice for 99% simultaneous coverage. This resolves the example's shift-one midpoint between two specified alternatives. Full inversion can require much higher precision. For adaptive selection use independent follow-up trials or cover the full menu of candidates.

## 4. If the reversible interaction itself is unknown

Now allow **all** independently chosen input permutations and all corresponding single-record controls. Hold the classical reversible gate fixed. Only the second output is read. This is a larger experiment than the six-rate test. Let $g(i,j)$ be the label on that output and $T_{ij}=e_{g(i,j)}$. Reversibility means every label occurs exactly $n$ times in this table of $n^2$ cells. Conversely any such balanced labeling admits a reversible completion by numbering the $n$ preimages of each label.

**Claim.** A genuine two-input term in the observed table fixes the *magnitude* of the source contrast even if the gate is unknown. A sign ambiguity can remain.

By the [single-record theorem](../Blind/README.md), two informative models agreeing on all singles must have $p'=u+t(p-u)$ and $e'=\mu\mathbf1+(e-\mu\mathbf1)/t$ where $u=\mathbf1/n$, $\mu$ is the mean of $e$ and $t\ne0$. Decompose

$$
T_{ij}=\mu+r_i+s_j+H_{ij}
$$

with centered row and column means $r,s$ and zero row and column sums for $H$. For $z=p-u$ the observed rate at input permutations $P,Q$ is

$$
\mu+r^\top Pz+s^\top Qz+(Pz)^\top H Qz .
$$

Averaging either permutation isolates the other main effect. The permutations of nonzero $z$ span the sum-zero subspace, since subtracting a transposition of unequal coordinates and permuting gives every pair difference. Equality of the data thus forces $r'=r/t,\ s'=s/t,\ H'=H/t^2$. These conditions are sufficient as well.

Orthogonality of the three centered parts and balanced labeling yield

```math
n\|r\|^2+n\|s\|^2+\|H\|_F^2=n\|e-\mu\mathbf1\|^2.
```

In the primed table the right side scales as $1/t^2$ while the last term on the left scales as $1/t^4$. Therefore $H\ne0$ forces $t^2=1$, as checked algebraically by [dualScale](../Scale/Scale.lean). If $H=0$, the same gate works at every physically allowed scale. A nonzero $H$ is detectable by subtracting row and column averages of the **observed permutation rates** and adding their grand mean.

**Sign counterexample.** Take the three-tag example at $t=-1$, which still gives valid probabilities. Use the original adder in one model and second output $1-i-j$ modulo three in the other. This swaps labels zero and one, undoing the detector reflection. The original table has zero main effects and the same interaction term in both models. All input permutations agree. Thus unknown reversible dynamics alone need not orient the scale.

### A parity distinction with trusted output permutations

If all output relabelings can also be inserted before detection, the sign is forced for **odd** $n$ whenever an interaction is visible. For a putative $t=-1$, center the detector and vary its permutation. These centered vectors span the sum-zero subspace. Apply the table identities to their linear combinations, adding constants as needed to test each individual output label. For a label indicator matrix $D$ of the first gate and $D'$ of the other, the centered main effects must agree and the interaction must reverse. Consequently

```math
D'_{ij}+D_{ij}=2(\overline D_{i\cdot}+\overline D_{\cdot j}-1/n).
```

Each mean on the right is an integer multiple of $1/n$. A cell that differs between gates would require a sum of one on the left, impossible for odd $n$. Equal labelings cannot reverse a nonzero interaction.

For **even** $n$ pair consecutive labels. Let $g(i,j)$ be $i$ if $j$ is even and its paired neighbor if $j$ is odd. Let $g'$ exchange each output with its paired neighbor. Both admit the first output $j$. Each column is a permutation and each row splits evenly between its two labels. Thus the indicator identity holds for every label and the sign ambiguity survives all output permutations whenever the reflected source and detector are physical. The interaction is visible for a detector that distinguishes some paired neighbors. The gate here is unknown. A known modular adder has the stronger reconstruction in Sections 1–2.

The [replay](results.txt) checks the explicit three-tag inverse in exact fractions, with separate numerical Fourier checks. It exhausts all 1,680 balanced three-tag second-output tables for the example detector. Of 1,668 with a visible interaction, 12 admit the sign ambiguity at the fixed output and zero retain it under all output relabelings. These counts refer to projected tables, since many full gates have the same second output. The argument assumes classical labels, independent inputs, raw rates and specified trusted permutations. It provides no observation of an underlying physical gate.
