# Where does the other half of a source go?

**Daniel John Murray · Bounded Observer · R381 · local research draft**

[Compact changes](Patch.md) · [Nonlinear calculation](field.py) · [Numbers](field.txt) · [Formal steps](Signal.lean)

A closed finite world has no outside reservoir to absorb an imbalance. A change here may have to be paid for elsewhere. The long-wave signal depends on **where that compensation occurs**. In the following family a local compensation can erase the distant reading even in a perfectly unscreened field. Spreading the same compensation over the whole world gives a different answer.

The central assumption being tested is a scalar equilibrium law. We derive its consequences, including failures. We have not derived that law, its coupling or space itself from the founding trace law.

## 1. A response law with four observable failure modes

Use the periodic harmonic graph, tensor $A$, cell volume $R$ and pitch $p(k)=k^\top A k/R$ from [Patch](Patch.md). Set $D_r=\mathrm{diag}(r_i)$. Choose a real source $s_L$ with $\sum_i s_i=0$ and uniformly bounded $\sum_i|s_i|$. Define a scalar response by
$$
 (\mathcal L+\mu_L D_r)\psi=s_L,\qquad \sum_i r_i\psi_i=0,\qquad 0\le\mu_L\le C.
$$
The mean condition fixes the constant when $\mu_L=0$. The number $\mu_L$ has the units of squared pitch. It penalizes a uniform departure from the reference. Change the volumes and the conductances by

```math
 r'_i=r_i F(\psi_i),\qquad q'_{ij}=q_{ij}G((\psi_i+\psi_j)/2).
```

Use fixed smooth positive functions $F,G$ with $F(0)=G(0)=1$ and derivatives $a,b$ at zero. Re-solve harmonic positions for the changed conductances with the same periods. Use mean-zero displacement on the old vertices. The positions themselves need not be close near the source. Define $\widehat s(k)=\sum_i s_i e^{-ik^\top X_i}$ and the volume change and $M$ as in Patch.

**Theorem for a fixed nonzero winding $h$, $k=2\pi h/L$.** With amplitudes held finite as $L$ grows,

```math
 \boxed{\displaystyle
 M(k)=\frac{a+b}{8}\,\frac{p(k)}{p(k)+\mu_L}\,\widehat s(k)+O(L^{-1}).}
```

The error is uniform under the stated bounds for fixed graph, functions and winding. The formula concerns the projected static response. It says nothing about a propagation speed, a causal metric, the existence of this field or the equations of general relativity.

| Situation | Long-wave result |
|---|---|
| A bounded local source balanced by a uniform volume-weighted subtraction | The subtraction vanishes on every nonzero low mode. The source coefficient tends to its local total, with phase set by location. |
| The same source balanced within a diameter $o(L)$ | Its coefficient tends to zero. This holds even for $\mu_L=0$. |
| Fixed positive screening | $p/(p+\mu_L)$ tends to zero. For $\mu_L/p\to c\ge0$ the surviving fraction is $1/(1+c)$. |
| Opposite volume and conductance derivatives, $a+b=0$ | The two contributions cancel at leading order even with nonzero source and no screening. |

There is an additional directional null for separated sources. Looking along a mode whose phase is the same at both locations can miss the pair entirely.

## 2. Why the formula survives finite amplitude

All norms below are unnormalized sums over the finite system unless explicitly stated. Constants can depend on the fixed cell and the source bound. We use the elementary harmonic-gauge Fourier estimates derived in Patch. Here are details of the errors, since a nonuniform linearization could manufacture a false distant effect.

**Scalar estimate.** For a transform argument $\xi$ write the scalar amplitudes as a common part $v$ plus $w$ with zero type sum. The perpendicular block of $H(\xi)+\mu D_r$ has bounded inverse near zero. Its coupling to constants is $O(|\xi|^2+\mu)$ and its summed constant entry is $Q+\mu R+O(|\xi|^4)$, where $Q=\xi^\top A\xi$. The Schur denominator is $Q+\mu R+O((|\xi|^2+\mu)^2)$. For sufficiently small parameters its size is comparable to $|\xi|^2+\mu$. For bounded parameters away from this corner use strict positivity and compactness. Because each transformed source entry is bounded, elimination gives, on nonzero modes near zero,
$$
 \widehat\psi_a(\xi)=\frac{\widehat s(\xi)}{Q+\mu R}+O(1).
$$
At zero, the weighted-mean constraint and the zero sum of the forcing bound the cell solution, by coercivity on that fixed complement. Away from small modes the transform is bounded. Discrete inversion and Parseval give $`\|\psi\|_\infty=O(1)`$ and $`\|\psi\|_2^2=O(L)`$. In three dimensions the averages of $|\xi|^{-2}$ and $|\xi|^{-4}$ over the nonzero reciprocal grid are respectively $O(1)$ and $O(L)$ by shell counting. Uniform positivity and bounded derivatives of $F,G$ now hold on the whole attained interval.

**Coordinate estimate.** Put $u=X'-X$, $\delta q=q'-q$ and $d_{ij}=X_j-X_i$ in a consistent lift. The equation with the new Laplacian is $\mathcal L' u_i=\sum_j\delta q_{ij}d_{ij}$. Test against $u$ and sum by parts. Uniform positivity gives $`\|\nabla u\|_2\le C\|\delta q\|_2=O(\sqrt L)`$ for the edge differences. The original periodic Poincaré bound from the same symbol then gives $`\|u\|_2=O(L^{3/2})`$. To use the old inverse write

```math
 (\mathcal L u)_i=\sum_j \left[
 b q_{ij}\frac{\psi_i+\psi_j}{2}d_{ij}+E_{ij}\right].
```

The antisymmetric error flux consists of the quadratic conductance remainder times $d_{ij}$ and the product $\delta q_{ij}(u_j-u_i)$. Thus $\sum_e|E_e|=O(L)$ by Cauchy. Its transformed divergence at each type is $O(L)$, but the type sum is $O(|k| L)=O(1)$ because each edge contributes a phase difference. Both estimates matter.

**The sign of the coordinate contribution.** Write $Q=k^\top A k$ and $v_0=\widehat s(k)/(Q+\mu R)$. For an oriented edge with displacement $d$, the leading type-summed force is

```math
 bq\,d\, (1-e^{-ik^\top d})(1+e^{ik^\top d})v_0/2
 = i bq\,d\,\sin(k^\top d)v_0 .
```

The bounded perpendicular part of the scalar contributes $O(|k|)$ to the sum. Hence the summed force is $`ibAk\,v_0+O(1)`$. The individual type forces are at most $O(L^2)$, so their correction to the summed equation through the perpendicular block is at most $O(|k|^2 L^2)=O(1)$. Solving as in Patch gives

```math
 \widehat u_a(k)=i b A k\,v_0/Q+O(L^2).
```

The leading term can be of order $L^3$. The bound on the discarded perpendicular component follows from the bounded perpendicular inverse and $O(k^2)$ mixing with that leading term.

**The measured volume.** The volume perturbation gives $aR v_0+O(L)$. The shift of the phase of old weights gives $-ik^\top\sum_a r_a\widehat u_a=bR v_0+O(L)$. The nonlinear phase remainder is bounded by a constant times $`|k|^2\|u\|_2^2=O(L)`$. The product of the volume and phase changes costs at most $`C|k|\|\psi\|_2\|u\|_2=O(L)`$. The scalar weight Taylor error costs $`O(\|\psi\|_2^2)=O(L)`$. Accordingly

```math
 \Delta V=(a+b)R\,\widehat s(k)/(Q+\mu R)+O(L).
```

Multiplication by $p/8=Q/(8R)$ proves the statement. A pitch recomputed from the full changed graph has the same leading result. Indeed $\sum |\delta q|+\sum|\delta r|=O(L^2)$ and the energy gained by relaxing the positions is bounded by $`C\|\nabla u\|_2^2=O(L)`$. The relative pitch correction is $O(L^{-1})$.

## 3. A physical distinction hidden in the choice of reference

On any finite connected graph consider the quadratic functional

```math
 \tfrac12\sum_{\{i,j\}}q_{ij}(\psi_j-\psi_i)^2+
 \tfrac{\mu}{2}\sum_i r_i\psi_i^2-\sum_i f_i\psi_i
 \quad\text{with}\quad \sum_i r_i\psi_i=0 .
```

Strict convexity on the constraint gives a unique solution. The multiplier equals $\sum_i f_i/\sum_i r_i$ by summing the equations. Thus a force applied at just one vertex is balanced by a subtraction spread over the whole graph. This is a consequence of the **specific global constraint**. If $\mu=0$ an unbalanced source without that constraint would make the unconstrained functional unbounded below along constants. Calling the constraint a gauge choice does not explain how a single charged source is allowed.

A contrasting microscopic assumption gives the opposite prediction. If a local term is invariant under adding the same scalar to all its variables, differentiating that invariance shows that its forces sum to zero within its support. For a source of bounded total variation confined to a patch of lifted diameter $\ell$, subtract the phase at one point from all phases. Then $|\widehat s(k)|\le |k|\ell\sum_i|s_i|$. Any localized collection with $\ell=o(L)$ and bounded total variation is silent in the limit.

More generally if $`s=\mathrm{div}\, j`$ for a signed flow on the graph, then

```math
 |\widehat s(k)|\le\sum_e |j_e|\, |e^{-ik^\top X_{e^-}}-e^{-ik^\top X_{e^+}}|
 \le C|k|\sum_e |j_e|.
```

A surviving mode requires total absolute flow at least of order $L$. This is a transport bound, independent of whether any actual particles move along those edges. It does not require a large energy. Transport spread across many paths can have bounded squared-flow cost. The first inequality works for any phase assignment without assuming a Euclidean metric.

## 4. Reproducible comparison

[The script](field.py) takes one vertex per cell with nearest-neighbour conductances $1,1.5,0.8$, unit volume and source strength 0.6. It uses $F(z)=e^{az}$ and $G(z)=e^{bz}$ and solves for the changed harmonic positions. These rates are inputs. The comparison with $a=6,b=2$ has the normalization already used in the programme. It recovers a unit transfer by design when unscreened. This tests the argument and numerics, not the normalization against nature.

| Source and response | $L=8$ | $L=64$ | Predicted limit on winding (1,0,0) |
|---|---:|---:|---:|
| Uniform compensation, no screening | 0.669044 | 0.604886 | 0.6 |
| Uniform compensation, $\mu=0.5$ | 0.363334 | 0.011846 | 0 |
| Uniform compensation, $\mu=20/L^2$ | 0.438245 | 0.401762 | 0.398246 |
| Uniform compensation, $a=2,b=-2$ | 0.012878 | 0.000611 | 0 |
| Opposite source one cell away, magnitude | 0.480705 | 0.058926 | 0 |
| Opposite source half a period away, magnitude | 1.260492 | 1.201152 | 1.2 |

The exact first derivative in the one-site example uses $\lambda(k)=4\sum_d q_d\sin^2(k_d/2)$ and

```math
 \Delta V_{\rm lin}(k)=\frac{\widehat s(k)}{\lambda(k)+\mu}
 \left(a+b\,\frac{\sum_d q_d k_d\sin k_d}{\lambda(k)}\right).
```

The code compares this expression to a real-space assembly of the right hand side and an independent Fourier solve. It checks the residual of the full nonlinear coordinate solve too. All numbers are synthetic.

## 5. What would advance the theory?

Derive the source and the reference from the same microscopic law as the clock. Identify whether its stationary equations force a bounded local neutral response, a world-scale compensation or a different observable entirely. The formula predicts which tests distinguish these hypotheses. In particular a disturbance that cancels within a fixed neighbourhood cannot explain a lasting reading in this family. Positing a global mean constraint simply to obtain the desired answer would leave the main problem open.
