# The one diagonal that catches a third field

**Daniel John Murray · The Bounded Observer · R218 · Generated example**

[Guide](README.md) · [Turn the dial](index.html) · [Derivation](Beyond.md) · [Reconstruction script](moments.py) · [Checks](diagnose.py)

A field can leave no trace in the mean, centre or spread of a measured wave and still change a fourth spatial moment. This page specifies a synthetic test where **exactly one of 31 reports** distinguishes two candidate laws. A second example changes the number of fields without changing any report the instrument could ever obtain.

## 1 · Fix the proposed law

Use $L=4$, $T=1/4$ and the four equal intervals of [Windows](Windows.md). In model units the two-field parameters are

```math
 M=\begin{pmatrix}2&-0.8\\-0.8&2.3\end{pmatrix},\quad
 \alpha_1=(0.1,0.07,-0.02),\quad\alpha_2=(-0.15,0.1,0.09),
```

```math
 G_1=\frac1{10}\begin{pmatrix}10&1&0\\1&12&1\\0&1&9\end{pmatrix},
 \qquad G_2=\frac1{10}\begin{pmatrix}25&2&1\\2&18&-1\\1&-1&22\end{pmatrix}.
```

Now take three fields and use hidden unit vectors $w=(0,0.6,0.8)$ and $p_0=(0,-0.8,0.6)$. In the basis $e,w,p_0$ use the displayed mass block and the single extra coefficient $2.6$ with no cross terms. In the original coordinates give the second and third fields the same drift $\alpha_2$ and the same $G_2$. The span of $e,w$ is invariant. By [Beyond §4](Beyond.md) the additional field combination is **invisible to every first-field input and readout** from the specified initial state.

## 2 · Split the two hidden spatial forms

Keep the mass and drifts fixed. Change the symmetric entries $(1,2),(2,1)$ of the first hidden spatial form by $+0.16$ each, and of the other by $-0.09$ each. The weighted average change vanishes because $0.36(0.16)-0.64(0.09)=0$. Both forms stay positive definite, for example by strict diagonal dominance. Along a covector $n$ the component of the changed $B_nw$ along $p_0$ is

$$
 2(0.6)(0.8)(-0.09-0.16)n_1 n_2=-0.24 n_1 n_2 .
$$

Thus the fourth residual on the first interval is exactly

```math
 R(n)=0.24^2 n_1^2 n_2^2\int_{I_1} Z_{2.6}(t)\,dt,
```

in the notation of [Beyond §4](Beyond.md). It is zero on five of the six standard directions. All mass, first and second reports agree since there is no drift leakage and both projected shapes are unchanged. In the separate list this leaves only reading 29, the first pairwise sum $e_1+e_2$.

The [calculation](moments.txt) gives $R(e_1+e_2)\simeq 5.24813661\times10^{-23}$. The [dial](index.html) uses $n=(\cos\theta,\sin\theta,0)$, so the residual is $R(e_1+e_2)\sin^2(2\theta)/4$. The [independent direction checks](diagnose.txt) evaluate the moment equations at nineteen angles. The error allowance is a comparison with the ideal discrepancy. A real test would need measured data, a calibrated joint error bound and propagation of the candidate fit uncertainty.

## 3 · What was calculated

[moments.py](moments.py) solves the spatial moment ordinary differential equations by their time series, comparing truncations at degrees 44 and 58. The 21-report inverse uses a preconditioned numerical solve for the ordered spectral pair and weight, followed by linear systems. It uses 70-digit arithmetic to resolve the tiny residuals. The successful starting guess and truncation checks in this example give no general accuracy guarantee. No measured data were used.

[diagnose.py](diagnose.py) also evaluates both examples from [Accuracy §6](Accuracy.md). In the first, shrinking a coupling to the complementary subspace by a factor of 100 shrinks the largest report error by about 10,000. In the second, the positive lower spectral bound tends to zero. At complementary mass coefficient $10^{-8}$ the largest discrepancy in the 24 integrals is about $9.96\times10^{-24}$ while the individual readings still show $2.85\times10^{-21}$. Summing can conceal discrepancies if the assumed lower bound is lost.
