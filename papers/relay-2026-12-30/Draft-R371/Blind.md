# R371 · A stable path can have a blind interval

[Lean proof](Blind.lean) · [Axiom report](Blind-log.txt)

Use $n>0$ clock drops indexed from $0$ through $n-1$. Choose **any** subset $S$ of exactly one quarter of them. A central interval is one choice. Put $b=8n$ and let the diagonal entries of $U$ be $-1/b$ on $S$ and $+1/b$ elsewhere. Let $G$ be the path Laplacian on these indices plus the diagonal $2/b^2$ outside $S$, with no added diagonal on $S$.

The response equations are $y-Uz=\mathbf 1$ and $Gz=Uy$. The exact solution is

```math
z_i=b,\qquad
y_i=\begin{cases}0&i\in S,\\2&i\notin S.\end{cases}
```

Lean checks the original pointwise equations directly. It proves uniqueness on the path using the variational equations, scaled by $b$ and $b^2$. Values of the functions beyond index $n-1$ do not enter the equations.

## Why the zero readings survive stability

For $h_i=t+u_i$ with $t$ the mean, telescoping and Cauchy–Schwarz give $\sum_i u_i^2\le n^2\sum_{i=0}^{n-2}(h_{i+1}-h_i)^2$. The proof derives this finite inequality. The diagonal contribution outside $S$ uses $2h_i^2\ge 3t^2/2-6u_i^2$. Together these give

```math
b^2\langle h,Gh\rangle\ge \tfrac98\|h\|^2,
\qquad
G-U^2\succeq \tfrac1{8b^2}I.
```

The relative margin is uniform. The absolute lower bound scales as $1/n^2$. The finding is a finite counterexample to inferring a response on every chosen interval from this stability condition. It makes no measurement claim about physical clocks or gravity.

Run `lake env lean -j3 -DwarningAsError=true /absolute/path/to/Blind.lean` in the pinned environment.
