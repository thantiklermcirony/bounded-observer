# The distance to every device with one proposed rate

**Daniel John Murray · Bounded Observer R421 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Model and tilted test](Tilt.md) · [Calculation](tilt.py) · [Output](tilt.txt)

If an instrument fails calibration, how far is it from passing? There are two different tasks. A single predetermined axis detects whether the error vanishes. If we have a model of the device or a separate training set, we can choose the most informative axis. In the free-offset model this second test reaches the largest guaranteed separation allowed by any single use, even with an entangled reference.

## 1. Exactly which devices are possible?

Use $M$ from [Tilt](Tilt.md) at a fixed $l>0$. Allow arbitrary real detunings and arbitrary positive rates, including correlation. Indices run from 0 to 2. A real symmetric matrix occurs **if and only if**

```math
 M\succeq0,\qquad \mathrm{tr}\,M=1,\qquad M_{01}>0.
```

The fewest distinct pairs $(R,d)$ needed is exactly $`\mathrm{rank}\,M`$. Necessity and the rank lower bound follow by summing the positive rank-one matrices. For sufficiency factor $M=LL^\mathsf T$ with $`k=\mathrm{rank}\,M`$ columns. On the unit sphere of the factor space consider $`z\mapsto(Lz)_0(Lz)_1`$. It is a quadratic form of trace $M_{01}$. Choose a unit vector attaining its average eigenvalue $M_{01}/k$ by interpolating between the extreme eigendirections. The restriction to its orthogonal complement retains the same average. Iterate to get an orthonormal basis, ending with the forced value in one dimension. This is an equalizing rank-one decomposition of the kind studied by [Sturm and Zhang](https://doi.org/10.1287/moor.28.2.246.14485).

For each basis vector let $y=Lz$, flipping sign so both first coordinates are positive. Assign probability $`\|y\|^2`$ and pair $R=l y_0/y_1$, $d=l y_2/y_1$. The probabilities sum to one and reproduce $M$. The result does not impose the extra requirement that $d$ come from three independent energies of one specified system. Additional structural checks are needed in that case.

## 2. An exact channel norm

Let $\Phi_M$ be the channel of [Tilt](Tilt.md). Use the unhalved diamond norm, the induced trace norm maximized with an arbitrary untouched reference system. Then

```math
 \|\Phi_M-\Phi_N\|_\diamond=\|M-N\|_{\rm op}.
```

For a unit vector $v$ write $U_v=v_0 I-i v_1 X-i v_2 Z$. This is unitary by the Pauli relations. For $v=(R,l,d)/\sqrt q$, the sector acts as the equal mixture of the identity and conjugation by $U_v$. Indeed conjugation rotates the Bloch vector by twice the angle with cosine $R/\sqrt q$ about $(l,0,d)$. Averaging that rotation with identity gives the coefficients in Tilt. The output depends linearly on $vv^\mathsf T$ after the identity part is removed.

Diagonalize the traceless real symmetric difference $Q=M-N$ into unit eigenvectors $v_j$ and eigenvalues $\lambda_j$. The channel difference acts as $\frac12\sum_j\lambda_j U_{v_j}(\cdot)U_{v_j}^\dagger$. Unitary conjugation, including on a subsystem, preserves trace norm. The triangle inequality gives an upper bound $\frac12\sum_j|\lambda_j|$. In dimension three the sum of a traceless triple's positive entries equals the largest absolute entry, so the bound equals $`\|Q\|_{\rm op}`$.

For the lower bound, $T_M-T_N$ sends $(x,y,z)$ to $(-p_2,p_0,p_1)$ with $p=Q(y,-z,x)^\mathsf T$. Both coordinate changes are orthogonal. Choose the input so $(y,-z,x)$ is a unit eigenvector for the largest absolute eigenvalue. The trace norm of the difference of two qubit states equals the length of their Bloch difference, by its two opposite eigenvalues. This single unassisted input attains the bound.

## 3. A closest rival and the optimal test

Fix a proposed rate $al$, $a>0$, and set $w=(1,-a,0)^\mathsf T/\sqrt{1+a^2}$. The matrices of that rate are exactly the realizable $N$ with $Nw=0$, by the nonnegative sum in Tilt. Then

```math
 \min_{Nw=0}\|\Phi_M-\Phi_N\|_\diamond=\|Mw\|.
```

Every difference maps $w$ to $Mw$. To attain this lower bound write $M$ in the splitting $w\oplus w^\perp$ as

```math
 M=\begin{pmatrix}m&v^\mathsf T\\v&H\end{pmatrix},
 \qquad N=0\oplus(H+mss^\mathsf T)
```

where $s$ is the direction of $v$ if nonzero, otherwise any unit vector in the plane. This $N$ has trace one and is positive semidefinite. Its off-diagonal entry in the original first two coordinates is strictly positive. Indeed $p=(a,1,0)^\mathsf T/\sqrt{1+a^2}$ lies in the plane, $p^\mathsf T M p>0$, and $N_{01}=a p^\mathsf T N p/(1+a^2)$. Section 1 now supplies actual finite sectors. The only possibly nonzero block of $M-N$ is

```math
 \begin{pmatrix}m&\|v\|\\ \|v\|&-m\end{pmatrix}.
```

Its square is $`(m^2+\|v\|^2)I`$. This proves equality.

The [tilted input](Tilt.md) sends $w$ into the right coordinates. Every rival produces the same output. Measuring along the normalized output difference, if nonzero, gives sign-mean separation $`\|Mw\|`$ against every rival simultaneously. With equal prior odds between the device and a rival, the guaranteed probability of deciding correctly is $`1/2+\|Mw\|/4`$. No strategy does better against the constructed closest rival. The predetermined axis in Tilt gives separation $m=w^\mathsf T M w$, with $`m\le\|Mw\|\le\sqrt m`$ by Cauchy–Schwarz and $0\preceq M\preceq I$.

## 4. Unknown rate and measurement errors

Minimize $`\|Mw\|`$ over directions $(\cos\theta,-\sin\theta,0)$ for $0\le\theta\le\pi/2$. This gives the infimum, since rate zero and infinite rate are limiting directions. If the leading two-by-two block of $M^2$ has positive off-diagonal entry, the squared answer is its smaller eigenvalue. The minimizing coordinates have opposite signs. Otherwise the cross term is nonnegative on this quadrant and the smaller diagonal is the minimum. A positive-rate minimizer need not exist at an endpoint.

If a reconstructed matrix differs by at most $\epsilon$ in operator norm, each proposed distance and the infimum differ by at most $\epsilon$ by the triangle inequality. This does not promise that a noisy estimate is physical. A matrix outside the feasible set by more than the measurement budget challenges the model itself.

## 5. If the energy law is known

Fix masses $p_i$ at offsets $d_i$ and allow arbitrary conditional rates in $R/l\in[a,b]$, $`0<a\le b<\infty`$. Let $s_i=d_i/l$, $c_i=\sqrt{1+s_i^2}$ and let $V_i$ have columns $e_0$ and $(0,1,s_i)^\mathsf T/c_i$. The entire feasible set consists of

```math
 N=\sum_i p_i V_i B_i V_i^\mathsf T,\qquad
 B_i\succeq0,\quad \mathrm{tr}\,B_i=1,\quad
 (B_i)_{00}-(\alpha_i+\beta_i)(B_i)_{01}+\alpha_i\beta_i(B_i)_{11}\le0,
```

where $\alpha_i=a/c_i,\ \beta_i=b/c_i$ and $B_i$ is real symmetric of size two. To see this, condition on $i$ and use slope $t=R/(lc_i)$. Then $B_i$ is an average of $(t,1)^\mathsf T(t,1)/(1+t^2)$. The last inequality is the average of $(t-\alpha_i)(t-\beta_i)/(1+t^2)\le0$.

Conversely the constraints force $`(B_i)_{11}>0`$. Divide by it to obtain a reweighted mean $\mu$ and second moment for $t$. Positivity bounds the variance below by zero and the last inequality bounds it above by $(\mu-\alpha_i)(\beta_i-\mu)$. These imply $\alpha_i\le\mu\le\beta_i$. For positive variance take two atoms at $\alpha_i$ and $\mu+\mathrm{Var}/(\mu-\alpha_i)$, with weights giving mean $\mu$. For zero variance use $\mu$. Multiply the masses by $`(1+t^2)(B_i)_{11}`$ to undo the weighting. The trace condition normalizes them.

Minimizing $\delta$ subject also to $-\delta I\preceq M-N\preceq\delta I$ gives the exact channel distance to this family. An independent random rate requires the same mixing distribution at all sites. Its feasible set is the convex hull of the common-rate matrices over the allowed interval. This distinction is central to [the ambiguity result](Blind.md).

The realization and norm proofs are written here. The synthetic script reconstructs finite sectors, checks the map against a rotation resolvent, compares normalized Choi trace norms and verifies the closest-rival construction. General process reconstruction has a long history, including [Chuang and Nielsen](https://arxiv.org/abs/quant-ph/9610001). No general priority claim is intended.
