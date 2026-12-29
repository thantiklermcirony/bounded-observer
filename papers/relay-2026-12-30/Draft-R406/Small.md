# Stationary calibration without two-call tomography

**Daniel John Murray · Bounded Observer R406 · 30 December 2026 · Quantitative corollary**

[Four word comparisons](Words.md) · [Phase prediction](Marker.md) · [Tests](small.py) · [Log](small.txt)

Under the stationary mixed-input premise in [Words section 4](Words.md) the four three-call failure rates alone give an explicit error bound, including for adaptive experiments. Write $e=2\sqrt{\sum_{b,c}p_{0bc}}$ and $n\ge3$. Then
$$
 \boxed{\mathrm{TV}\le\min(1,(2n+10)e).}
$$
Equal sampling of the four tests gives $e=4\sqrt{\bar p}$. This is a sufficient bound. It can be very conservative. The four tests do not themselves certify stationarity. One physical condition that implies stationarity is a completely mixed initial finite memory and a closed unitary with one independently mixed qubit. The absence of a disturbance on a selected observation alone is insufficient.

## Proof

Work on the support of the stationary $\rho$. Each block of the unitary commutes with it. Put $`\|X\|_\rho^2=\mathrm{tr}\,\rho X^\dagger X`$. The trace weighted by $\rho$ is cyclic on the algebra commuting with $\rho$. Multiplication on either side by a contraction there is contractive for this norm. Put $`f_i=1-\|K_i\|_\rho^2`$, the probability of a bit flip on input $i$. In equation (3) of Words the leakage of each three-bit word includes its first-bit leakage. Each first bit occurs four times. Hence
$$
 f_0+f_1\le e^2/8 .
$$
Replace each diagonal contraction by a unitary polar factor in each eigenspace of $\rho$, completing on null directions. Denote the two unitaries by $A,B$. The replacement error is at most $\sqrt{f_i}$ since $(1-s)^2\le1-s^2$ on $[0,1]$. Telescoping a three-letter product costs at most $3e/\sqrt8$.

Use $R=A^\dagger B$, $S=A^\dagger R A$, $T=A^\dagger S A$. For each of the first three relations in Words, (3) bounds the original word difference by $e$. Removing $A^3$ on the left gives

```math
 \|R-T\|_\rho,\ \|TR-I\|_\rho,\ \|SR+TS\|_\rho\le r,
 \qquad r=(1+6/\sqrt8)e .
```

In particular $`\|SR+RS\|_\rho\le2r`$. Each of $R,S,SR,R^\dagger S$ has weighted trace of magnitude at most $r$. For the first two, conjugate by the other and use the anticommutator bound. For the other two, use cyclicity directly, multiplying the anticommutator on both sides by $R^\dagger$ for the adjoint case.

The two-letter polar columns, after removing $A^2$, are $I,R,S,SR$ applied to the purification, up to order. Their Gram matrix has diagonal one and off-diagonal entries of size at most $r$. Its eigenvalues differ from one by at most $3r$ by the row-sum bound. Consequently their singular values as a column map differ from one by at most $3r$, using $|s-1|\le|s^2-1|$ for $s\ge0$. Returning to the true two-letter columns costs at most $4e/\sqrt8$ in Hilbert–Schmidt norm. Thus the $\eta$ in Words obeys
$$
 \eta\le 3r+4e/\sqrt8=(3+22/\sqrt8)e <11e \quad(e>0).
$$
At zero failure it vanishes. Substitution into (2) of Words gives the asserted bound, rounding upward.

For example, when $\bar p\le10^{-6}$, a five-call prediction has absolute error at most $0.08$ before uncertainty in the calibrations and test setup. In the experiment with excitation probability $0.1$ and a retained partner on calls two and four, the ideal Bell recovery is approximately $0.8842$. Thus the specified ideal decoder must give at least $0.8041$ in this example. With only the partners on calls one and three, even an optimal decoder gives at most $0.58$. The bounds concern the full controlled experiment with the independent preparations of Marker. Estimating a failure rate as small as one per million is a significant burden. No feasibility claim follows.
