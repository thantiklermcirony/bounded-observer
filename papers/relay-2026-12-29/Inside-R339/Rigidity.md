# Which comparison is forced by silence?

**Daniel John Murray · Bounded Observer · R339 · Conditional classification**

[The device](Clicks.md) · [Formal reduction](Rigidity.lean) · [Finite checks](resources.py)

There are two potential objections to the apparatus. The interaction could encode the required answer in advance. Or there might be so many comparisons giving the same result that this one says very little. Here we fix an architecture and classify **every** choice of its two linear couplings.

## 1. Why linear combinations arise

Assume copies in a common but unspecified basis, carrier-local couplings to a pointer, and real-linear dependence on the unknown Hermitian generator. Require that changing the basis of the carrier conjugates the interaction by the same change on that carrier. A one-carrier term with these properties has the form

$$
H\otimes A + \mathrm{Tr}(H) I\otimes B.
$$

Indeed, on a diagonal input, conjugation by diagonal phases forces the output to be diagonal in the carrier index, with pointer matrices on the diagonal. Permuting the basis shows that the coefficient of the entry at that index is fixed, and all the other entries have one common coefficient. Linearity and diagonalization finish the argument. Covariance by itself allows nonlinear functions if linearity is removed. A laboratory also needs a mechanism for changing a rate in response to a pointer.

On the alternating input, the sum of all carrier energies is the trace of the one-carrier generator. Requiring invariance to the origin of energy removes any scalar-origin drift of the pointers. For two separate commuting Pauli flips, their generators in each permutation branch are thus two real linear forms $a\cdot x,b\cdot x$ on the centered list $x$. We may subtract the mean of each coefficient list. A free pointer rotation, multicarrier interaction or externally programmed function would change this problem.

## 2. Classification

Let $D=2m\ge4$. Suppose neither form vanishes identically on the centered hyperplane. Require the double flip to be impossible **at all times for every balanced pair**. For every list of $m$ plus and $m$ minus signs this means

$$
(a\cdot s)(b\cdot s)=0.
$$

The condition follows by considering short enough times, since the probability is a sum of nonnegative products over all permutations. Conversely the product condition guarantees silence on every balanced spectrum including arbitrary shifts and rescalings. We do not specify any particular spectral gap.

**Result.** For $D\ge6$, up to reordering slots, rescaling the two pointers and exchanging them, the forms must be

$$
x_i-x_j,\qquad x_i+x_j .
$$

At $D=4$ there is a larger family. Every nontrivial member still detects exactly the same centered square defect to leading order, after normalizing coupling strength.

### The diagonal reduction

The product is a quadratic form with symmetric matrix $Q=(ab^t+ba^t)/2$. Take four distinct indices. Assign opposite signs on each of two chosen pairs and keep the remainder balanced. Taking the mixed difference of the four assignments cancels all terms except a multiple of

$$
Q_{ik}-Q_{il}-Q_{jk}+Q_{jl}.
$$

This vanishes. It implies $Q_{ij}=u_i+u_j$ for unequal indices. For example, the difference of row $i$ from a fixed row $r$ is constant at columns other than $i,r$. Write it $d_i$. Symmetry implies $d_i-Q_{ri}$ is one constant $h$ over $i\ne r$. Set $u_i=Q_{ri}+h/2$ there and $u_r=-h/2$.

The matrix with all entries $u_i+u_j$ has zero quadratic form on centered lists. Subtract it. Then

$$
(a\cdot x)(b\cdot x)=\sum_i w_i x_i^2,\qquad
\sum_i w_i=0 .
$$

The last equality follows by substitution of balanced signs. This is also sufficient. [Rigidity.lean](Rigidity.lean) proves both directions for real lists, including existence of the balanced remainder.

### Why the factorization is almost unique

On the centered space the left side has rank at most two. If some $w_i=0$, the supported coordinates on the right can be assigned freely because the zero coordinate can balance their sum. Its rank is the support size. If all are nonzero, restriction of the invertible diagonal form to a hyperplane has rank at least $D-2$ since its radical has dimension at most one. For $D\ge6$ only two nonzero weights are possible. They have opposite signs and equal magnitude. The two linear factors of $w_i(x_i^2-x_j^2)$ are unique up to the stated choices.

In four dimensions, with no zero weight, rank at most two requires a vector in the radical. Thus $`(1/w_i)_i`$ is centered. Both the first and third elementary symmetric functions of the four weights vanish, so the polynomial with these roots is even. The weights are $p,-p,q,-q$ after reordering. The case of two zero weights also fits. On the centered hyperplane the expression factors as

$$
(x_1+x_2)[p(x_1-x_2)-q(x_3-x_4)].
$$

## 3. A quantitative invariant

Center $a,b$ and let $P=I-\mathbf 1\mathbf 1^t/D$. The diagonal reduction gives $Q=P\mathrm{diag}(w)P$. Taking traces shows $a\cdot b=0$. Taking squared Frobenius norms gives

```math
\tfrac12\|a\|^2\|b\|^2=(1-2/D)\sum_i w_i^2.
```

A uniformly permuted centered spectrum has squared coordinates with variance $`V=\mathrm{Var}_i(x_i^2)`$ and pair covariance $-V/(D-1)$ at different positions, since their sum is constant. The leading double-flip probability at small time $t$ is therefore

```math
t^4\frac{D^2}{2(D-1)(D-2)}\|a\|^2\|b\|^2 V+O(t^6).
```

This proves that **the exact all-time blind set of every nontrivial detector in the class is the same**, also in dimension four. The short-time coefficient is positive for every violation. The linear controls use an ordinary coefficient norm to price their strengths. They presume no spatial metric.

The theorem selects a detector given a specified family on which it must stay silent. It does not select the family of spectra that nature realizes. Other devices including the [stationary comparison](Static.md) and the [smaller register](Resources.md) use different resources.
