# Matching three energies can cost interference

**Daniel John Murray · The Bounded Observer · R189 · Independent calibration route**

[Guide](README.md) · [Exact checks](budget.py) · [Lean](LoadClock.lean)

Sometimes a kinetic law and a bandwidth are easier to constrain than a full matter-dependent operator. Here we consider **one class** of ordinary clocks with a common load. A negative curvature in a dispersion curve does occur in ordinary quantum systems. See, for example, [Khamehchi and colleagues](https://doi.org/10.1103/PhysRevLett.118.155301). Merely observing curvature is insufficient.

## 1. Three lines

Let $h(t)=h_0+tV+t^2K$ be a finite Hermitian matrix, positive semidefinite for every real $t$. Use momentum $p=-(p_0+st)$ with $p_0>s>0$. The load $mI$ acts on every clock channel. At fixed total energy $E$, matching the free constraint $m=p^2/(2A)$ at $t=0,\pm1$ requires eigenvalues

$$
 e=E-p_0^2/(2A),\qquad e_\pm=e-l\mp c,\qquad
 l=s^2/(2A),\qquad c=p_0s/A .
$$

Assume these levels exist, $e>0$. Take any unit central eigenvector $u$ at $e$. At each endpoint let $P_\pm$ project onto the full target energy, $`L_\pm=1-\|P_\pm u\|^2`$ and $W_\pm=\lambda_{\max}(h(\pm1))-e_\pm$. With $\alpha=1/2+c/(4e)$,

$$
 \boxed{\quad \alpha W_+L_+ +(1-\alpha) W_-L_-\ge l+\frac{c^2}{4e}.\quad}
$$

No ground-state assumption is necessary. If $W$ bounds both widths, at least one projection loses squared weight at least $(l+c^2/(4e))/W$ for $W>0$.

**Proof.** Write $\langle u,h(t)u\rangle=e+bt+kt^2$. Evaluating at $t=2e/c$ gives $c^2+2bc+4ek\ge0$. On the endpoints, spectral resolution gives

$$
 W_\pm L_\pm\ge\langle u,h(\pm1)u\rangle-e_\pm
 = l+k\pm(b+c).
$$

Take the weighted sum. Both weights are positive because $e_+\ge0$. This proves the claim. The same algebra uses measured values $l=e-(e_++e_-)/2$, $c=(e_--e_+)/2$ whenever $`0<c\le2e`$. A finite measurement with uncertainties must bound these combinations and the widths jointly.

## 2. An exact two-channel realization

Define $g(t)=1-ct/(2e)$, $D=l+c^2/(4e)$ and $v^2=(\Lambda-1)eD$ with $\Lambda>1$. Choose any nonnegative quadratic $q$ with $q(\pm1)=e_\pm$ and $q(0)>0$, for instance the square of a line interpolating the two square roots. Put

```math
 h(t)=
 \begin{pmatrix}
 e g(t)^2 & v t g(t)\\
 v t g(t) & v^2t^2/e+\Lambda q(t)
 \end{pmatrix}.
```

This is a rank-one positive term plus a nonnegative diagonal one. The first coordinate is the central eigenvector. At either endpoint the diagonals of $h-e_\pm I$ are $D$ and $(\Lambda-1)(e_\pm+D)$. Their product equals the squared off-diagonal. Thus $e_\pm$ is an eigenvalue, the width is the sum of these diagonals and $W_\pm L_\pm=D$ exactly. Taking large $\Lambda$ drives both losses to zero at the price of a larger bandwidth.

For $A=p_0=e=1$, $s=1/2$ and $\Lambda=2$, take $q(t)=5/8-t/2+t^2/4$. Then $D=3/16$, the widths are $3/4,7/4$, and the losses are $1/4,3/28$. The three target levels are fitted exactly.

## 3. A way to ask for the projection

Supply three orthogonal matter labels carrying energies $m_j$ and the three momenta on a periodic interval where those momenta are allowed. Couple one endpoint to the centre by a weak calibrated mixer proportional to

$$
 e^{i(p_j-p_{\rm centre})x}|j\rangle\langle{\rm centre}|\otimes I + {\rm adjoint}.
$$

The addressed pair of momentum sectors is invariant. At the common energy the sum of squared matrix elements from the chosen central state into the resonant endpoint subspace, divided by the squared coupling, is precisely $`\|P_j u\|^2`$. For two simple isolated levels it is also the squared first-order avoided-crossing splitting in units of twice the coupling. This is a matrix-element prediction. Resolving a finite linewidth needs independent gap and mixer calibration.

## 4. Why the kinetic assumption matters

For any finite-dimensional $h(p)$ real analytic and positive on the **entire real line**, exact matching on an open interval would force $\det(h(p)+(p^2/(2A)-E)I)$ to vanish everywhere by analytic continuation. It is strictly positive for large $|p|$. This argument offers no finite-precision lower bound. A nonanalytic scalar $h(p)=\max(E-p^2/(2A),0)$ matches the whole allowed free interval exactly and is generally nonlocal in position. A bounded graph admits the [exact energy shift](Positive.md). A positive nonquadratic dispersion can also fit three prescribed positive values without changing internal state. The result above is a sharp diagnostic for globally positive quadratic clocks. The [bit test](Selector.md) avoids that kinetic assumption by specifying the load and budget instead.
