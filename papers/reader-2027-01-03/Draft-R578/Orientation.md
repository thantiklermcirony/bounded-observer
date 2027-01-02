# A rotation that nearly hides the signal

These four central J2000 positions and one-sided 99.5% likelihood limits come from [the input table](sky.csv) with [source and confidence notes](Sky.md). Denote the published limits in units of $10^{10}$ GeV by $L_i$. Rotate the columns $u_i$ toward each source by $n_i=R u_i$. Simultaneously changing their signs makes no difference.

For $s_i=L_i\sqrt{(2/3)(1-\sum_j n_{ij}^4)}$, this candidate has $\max_i s_i<0.268475$, giving a numerical upper bound on $\min_R\max_i s_i$. It is a test of the geometric minimization with fixed inputs. It makes no claim of global optimality, and the displayed digits are computational precision only.

```math
 R\simeq\begin{pmatrix}
 0.568744734238907&0.762478997815595&0.308472373423686\\
 0.244185311764101&-0.514650763864219&0.821893012972275\\
 0.785431703456249&-0.392122900560656&-0.478891083714986
 \end{pmatrix}.
```

| GRB | $L_i$ | $s_i$ |
|---|---:|---:|
|080916C|0.33|0.01880261320601|
|090510|6.40|0.26847445187502|
|090902B|0.49|0.26847445187501|
|090926A|0.47|0.26847445187501|

[Python](orientation.py) starts with the third axis on 090510, sweeps 41 starting angles and minimizes an auxiliary upper limit on all four squared scores by constrained local optimization. It evaluates the actual maximum for each trial regardless of solver status. The [run](orientation.txt) reported 39 successful terminations. It checks orthogonality and determinant, then recomputes the squared scores using $4 L_i^2(n_1^2 n_2^2+n_2^2 n_3^2+n_3^2 n_1^2)/3$. Equivalent axis permutations and signs may occur in another run.

Run `python orientation.py` with NumPy and SciPy. Keep the supplied sky.csv beside this script.
