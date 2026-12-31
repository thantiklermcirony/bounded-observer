# What the rank proof establishes

**R480 · [Lean source](Cut.lean) · [Axiom report](Cut-log.txt) · [Finite walk](Cut.md) · [General dimensions](Dimension.md) · [All spins](Spin.md)**

The criterion answers two different questions. **Can a fixed recovery ever succeed?** For a qubit the answer is yes exactly when $h<2r$. **Can one recovery have positive success probability at every possible age?** Over the complex numbers the answer is yes exactly when each of a list of single-column additions increases $h$.

## The exact qubit criterion

Let the candidate launches have columns $a_t,b_t$ in a $D$-dimensional space, with $t$ in a finite set of $N$ possible ages. Write $a,b$ for the two column lists. The launch and constraint matrices are

```math
 A=[a\ b],\qquad
 H=\begin{pmatrix}b&0&a\\0&a&-b\end{pmatrix},
 \qquad r=\mathrm{rank}\,A,\quad h=\mathrm{rank}\,H.
```

Lean groups columns by type. [The integer calculation](cut.py) groups them by age. The two orderings differ by column permutations.

The unknown rows $u,v$ form the recovery matrix. They are linear functionals, so their coordinates include any conjugation used to represent a bra. The four equations for a list $c$ are
$$
 ua=c,\qquad ub=0,\qquad va=0,\qquad vb=c .
$$
The theorem `all_inputs` proves that these equations are equivalent to applying the same scalar $c_t$ to both components of every input at age $t$. `rows_iff` and `lists_iff` identify all attainable lists with the image of the left kernel of $H$ under $(u,v)\mapsto ua$.

On this kernel, giving zero for every age is equivalent to both rows annihilating $A$. The full map sending $(u,v)$ to $(uA,vA)$ has rank $2r$. By rank-nullity the dimension of the attainable lists is
$$
 (2D-h)-(2D-2r)=2r-h.
$$
The theorems `dimension`, `dimension_difference` and `rank_test` prove the identity and the strict criterion. No genericity or independence of the columns is required. When $3N<2r$, the column count alone guarantees a nonzero list. If $r=2N$, every list is possible.

## One operation covering every age

Append to $H$ the single column obtained by stacking $a_t$ above a zero column. Its value on a row pair is precisely $c_t$. The theorem `age_test` proves that this increases the rank exactly when at least one attainable list is nonzero there. Over an infinite field `avoid_zeros` combines the individual witnesses. Given a list $c$ already nonzero on some ages and a witness $d$ for the next age, replace $c$ by $c+xd$. At most one choice of $x$ per age with $d_t\ne0$ is forbidden. The resulting theorem `every_age` proves the simultaneous criterion. It imposes no positive lower bound on the smallest success probability.

## Arbitrary logical dimension

For logical dimension $d$ choose any one logical coordinate and subtract its diagonal value times the identity from each recovered matrix. The residual is a linear map on recovery rows. Its rank $h$ counts the independent nonscalar constraints. The Lean definition keeps redundant zero equations, which leave the rank unchanged.

The theorems `attainable_iff`, `general_dimension` and `general_rank_test` prove the corresponding list dimension $dr-h$ and existence criterion $`h<dr`$. The map giving the selected diagonal entries on unrestricted output matrices is onto. Every residual has zero in those entries. Thus `general_bound` and `general_forced` give $h\le(d^2-1)N$ and the sufficient condition $`(d^2-1)N<dr`$.

## Scope of verification

The algebra works over a field, with infinitude needed in the simultaneous nonzero argument. It starts at the scalar recovery equations. The physical reduction to those equations and the rescaling to a valid operation are explained in [the dimension paper](Dimension.md). The Lean proof does not assume a particular walk or prove its numerical ranks.

The [rank transcript](cut.txt) supplies $(r,h)=(20,39)$ at 13 ages and $(20,40)$ at 14 for the three specified launches. `at_thirteen` and `at_fourteen` prove the consequences of these rank values, respectively a one-dimensional space and only zero. The [spin certificate](Spin.md) treats all known pure spins and the exceptional rays for the stronger every-age criterion. The generic-rank construction and success probability optimization remain separate from this formal calculation.
