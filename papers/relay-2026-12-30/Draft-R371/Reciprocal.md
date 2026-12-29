# R371 · The response forced by reciprocal coupling

[Lean proof](Reciprocal.lean) · [Axiom report](Reciprocal-log.txt)

## Joint equilibrium

The assumed energy in a real inner-product space is

```math
F_p(x,j)=\tfrac12\|x\|^2+E_j-\langle x,p+n_j\rangle .
```

The source $p$ and material contribution $n_j$ couple to the same field. Labels, costs, and material vectors are fixed across source choices. The proof assumes a minimizing pair where one is used. It does not require uniqueness, differentiable material parameters, or a finite label set.

Completing the square gives the optimal field $x=p+n_j$. Empty stability for every field and label is equivalent to $`E_j\ge\|n_j\|^2/2`$. If a reference label with zero contribution and cost exists, comparison with that label gives

```math
\langle p,x\rangle\ge\|p\|^2.
```

A joint energy within $\epsilon$ of every competitor gives the same bound minus $\epsilon$ when the field has adjusted exactly. Otherwise the proof allows a further loss of $`\|p\|\sqrt{2\epsilon}`$.

For **two** globally minimized sources, swapping the material labels and readjusting each field cancels the material costs. Neither empty stability nor a reference label is required. The resulting inequality is

```math
\langle p-q,x_p-x_q\rangle\ge\|p-q\|^2 .
```

This is a statement about the response paired with the source change. It does not on its own locate the response at a distance.

## A separate test for distant readings

Assume a weak linear equation $(K-S)(v,x)=p(v)$. A reading $L(f,x)$ that approximates the effective operator on a chosen test $f$ to absolute error $\epsilon\sqrt{K(f,f)K(x,x)}$ has magnitude at least $p(f)$ minus that error.

If $K$ is nonnegative, $S(v,v)\le\alpha K(v,v)$ with $\alpha<1$, and $p(v)\le M\sqrt{K(v,v)}$ for all $v$, $M\ge0$, then $\sqrt{K(x,x)}\le M/(1-\alpha)$. A probe calibrated to $K$ alone incurs an additional coefficient $\alpha$ when $S$ is nonnegative, $\alpha\ge0$, and $S(x,f)=S(f,x)$.

If $L(f,x)=\sum_{i\in A} w_i a_i$ on a finite nonempty shell, some $i$ satisfies $|a_i|\sum_{j\in A}|w_j|\ge b$ for any established lower bound $b$ on the reading's magnitude. A positive lower bound is informative only when the error is smaller than the source reading.

The weak operator equation, test accuracy, and shell representation are additional assumptions. Establishing them from a physical model remains separate.

Run `lake env lean -j3 -DwarningAsError=true /absolute/path/to/Reciprocal.lean` in the pinned environment.
