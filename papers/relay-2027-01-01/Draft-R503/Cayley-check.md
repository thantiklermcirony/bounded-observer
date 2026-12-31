# Why the best channel is a unique phase rotation

[R503 guide](README.md) · [Central theorem](Shared.md)

**R503 · Written proof**

[Reproduce the bounds](cayley.py) · [Results](cayley.txt)

Let $x_i$ be any finite list of real levels and $p_i>0$ with sum one. For $z_{ij}=(1+i(x_i-x_j))/(1-i(x_i-x_j))$ consider

```math
f(\Phi)=\sum_{ij}p_i p_j\,\mathrm{Re}\left(\overline{z_{ij}}\langle i|\Phi(|i\rangle\langle j|)|j\rangle\right).
```

Over completely positive trace-preserving maps on the full matrix algebra, there is exactly one maximizing channel. It is conjugation by a diagonal unitary, unique up to an overall phase. Equal levels receive the same phase. This proof also gives a uniform isolation estimate without any strong-duality assumption.

## Connection to the finite clock and a reading of the score

[The finite-list calculation](Draw.md) asks for the Cayley action of the generator on observables. In a basis of energies $E_i$, the target for one step $p$ multiplies the $ij$ matrix unit by $z_{ij}$ with $x_i=p E_i/2$ in the indicated convention. Choosing the dual convention conjugates all phases. Here $p_i$ denotes a probability, independent of that time step. This score averages the disagreement in a different way from the accumulated residual in the clock calculation. The optimum below applies to the displayed score only.

A direct protocol samples $i,j$ independently with probabilities $p_i$. When $i=j$, prepare that basis state and record its survival probability. Otherwise choose $\theta$ uniformly from the four quarter phases and prepare $(|i\rangle+e^{i\theta}|j\rangle)/\sqrt2$. After the channel, measure the Hermitian operator whose $ji$ entry is $e^{i\theta}\overline{z_{ij}}$, whose $ij$ entry is its conjugate and whose other entries vanish. Its eigenvalues on the pair are $\pm1$ and its value outside the pair is zero. Averaging removes the terms carrying one or two powers of the phase, leaving the required real part. This protocol assumes control of preparations and phase references.

Each pair can be matched in isolation. With three different levels one common channel cannot match all pairs exactly. The problem concerns the Cayley rule on the **generator of observable evolution**. Applying a Cayley step to a state vector Hamiltonian and then conjugating gives a legitimate unitary channel with a different rule for the gaps. Compare [Riesch and Jirauschek on positivity of integrators](https://arxiv.org/pdf/1808.00416#page=4) and [Bandeira, Boumal and Singer on phase synchronization](https://arxiv.org/abs/1411.3272). The exact rank argument here uses this particular rational phase function. No priority claim is made.

## 1. Primal and dual from a sphere perturbation

Set $v_i=\sqrt{p_i}$, $`P=vv^*`$, $X=\mathrm{diag}(x)$ and $K_{ij}=v_i z_{ij}v_j$. If $C_{ij}$ denotes the channel matrix element above, then $C$ is positive semidefinite by taking the Gram matrix of the diagonal Kraus entries with the appropriate conjugation convention, and $C_{ii}\le1$. Put $H_{ij}=v_i C_{ij}v_j$. The score is $\mathrm{Tr}(KH)$.

Maximize over $H\succeq0$ with $H_{ii}\le p_i$. The set is compact. At a maximum the diagonal is $p$ since a positive addition to any deficient diagonal strictly increases the objective. Every feasible matrix with this diagonal can indeed be obtained by diagonal Kraus operators. Alternatively one may defer channel realization to the rank-one conclusion.

Write an optimizer as $`H=BB^*`$ with rows $b_i$ on spheres of radii $v_i$. Varying each row in its real tangent space gives $`(KB)_i=\lambda_i b_i`$ for some real $\lambda_i$. Let $\Lambda=\mathrm{diag}(\lambda)$ and $L=\Lambda-K$. Thus $LB=0$. For any complex vector $y$, append a column $\epsilon y$ while shrinking each old row by $\sqrt{1-\epsilon^2 |y_i|^2/p_i}$. This preserves row norms. The coefficient of $\epsilon^2$ in the change of the objective is $`-y^*Ly`$, hence $L\succeq0$. In particular $\lambda_i\ge p_i$. The optimum is $\sum_i p_i\lambda_i$, and for every admissible $H$ the shortfall is
$$
\sum_i\lambda_i(p_i-H_{ii})+\mathrm{Tr}(LH).
$$

## 2. Nullity, uniqueness and grouped weights

The scalar identity $d z=i(1-z)-d$ implies
$$
[X,K]=i(P-K)-[X,P].
$$
Consequently, for $w\perp v$,

```math
w^*[X,L]w=i w^* K w.
```

A nonzero such $w$ cannot be in $\ker L$, since it would have $`w^* K w=w^*\Lambda w>0`$ while the left side vanishes. This proves that the kernel has dimension one, as $LB=0$ already gives existence. Every optimum is supported on that line with trace one. Write it as $`uu^*`$, where $u_i=v_i a_i$ and $|a_i|=1$. This gives conjugation by $\mathrm{diag}(a)$. No other channel can attain the optimum. Saturation of every $C_{ii}=1$ and trace preservation force every other entry in each corresponding Kraus column to vanish. All Kraus matrices are therefore diagonal, and $C$ specifies the entire action.

From $Lu=0$ one obtains $\lambda_i a_i=\sum_j p_j z_{ij}a_j$. Equal levels have the same right hand side. Because $\lambda_i>0$ this fixes both the phase and the multiplier within each equal-level group. Testing $L$ on $v$ restricted to such a group of total weight $m$ gives $\lambda_i m\ge m^2$. Therefore the estimate $\lambda_i\ge p_i$ strengthens to $\lambda_i\ge m$ on that group. The original weights can be combined within degenerate levels without changing the optimal score.

## 3. A quantitative separation

For at least two indices, let $\delta$ be the second smallest eigenvalue of $L$ and $D=\max x_i-\min x_i$. Choose a unit vector $w\perp v$ in the span of a lowest and a second lowest eigenvector. Write $`s=w^*Lw`$. Then $0\le s\le\delta$ and $`\|(L-sI)w\|^2=s(\delta-s)`$. Subtract the spectral midpoint from $X$ and use the commutator identity to get

```math
\min_i\lambda_i\ \le w^*\Lambda w
\ \le s+D\sqrt{s(\delta-s)}
\ \le \frac{\delta}{2}(1+\sqrt{1+D^2}).
```

The last step is Cauchy–Schwarz on the semicircle with coordinates $`2s/\delta-1`$ and $`2\sqrt{s(\delta-s)}/\delta`$. With $`m_*`$ the minimum total weight of a distinct level, define

```math
b=\frac{2m_*}{1+\sqrt{1+D^2}}.
```

Both $\delta$ and all $\lambda_i$ are at least $b$. The shortfall of any channel is at least $`b(1-u^*Hu)`$. The scalar $`u^*Hu`$ is its fidelity against the optimal channel on the purification $\sum_i\sqrt{p_i}|ii\rangle$, using the squared overlap convention. A near-optimality guarantee in this metric therefore survives subdivision of a repeated level into many small weights. It is not a uniform guarantee on rare inputs.

## 4. Exact example

For $x=(0,1,2)$ and equal weights let $\eta=(\pi-2\arctan 2)/3$ and $\theta=\pi/2-\eta$. The phases $a=(e^{-i\theta},1,e^{i\theta})$ turn $\mathrm{diag}(\bar a) Z\mathrm{diag}(a)$ into a circulant with first row $(1,e^{-i\eta},e^{i\eta})$. Its largest eigenvalue is $1+2\cos\eta$ because $0<\eta<\pi/3$. This gives the matching scalar dual multiplier and the exact optimum $(1+2\cos\eta)/3$, approximately 0.968405481215.

## 5. Reproduction and limits

Run `python -B cayley.py` with Python 3.11 and NumPy. The optional arguments `--x 0 1 2 --p 1 1 1` print the exact bracket and rational phase components for that example. Use integers or decimal strings for other levels. Positive weights are automatically normalized.

The search follows the maximizer from collapsed levels using a numerical phase solve and checks the dual spectrum. The subsequent bracket uses independent exact arithmetic. Each candidate phase is replaced by a Gaussian rational of modulus one. With these exact phases, set $\lambda_i=\mathrm{Re}(\bar a_i\sum_j p_j z_{ij}a_j)$. Their weighted sum is the attained primal score. Add a common rational shift to all $\lambda_i$ and require the congruent matrix $\mathrm{diag}((\lambda_i+\mathrm{shift})/p_i)-Z$ to have strictly positive Schur pivots using exact rational arithmetic. This gives an upper bound differing from the primal by exactly that shift. The displayed optimum column is the rounded lower bound. The gap ratios use floating point as an illustration of section 3.

The script supplies certified brackets for the tested rational inputs, including repeated and widely separated levels. It reports numerical failure if the search or certificate fails. There is no convergence guarantee for arbitrary conditioning. The universal statement rests on the written proof.
