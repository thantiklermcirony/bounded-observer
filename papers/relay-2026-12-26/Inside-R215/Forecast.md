# Predicting sustained readout from a short, separate trial

[Guide](README.md) · [Model](Bind.md) · [Interval test](predict.py) · [Output](predict.txt) · [Formal implication](Forecast.lean)

R214 derived properties of a linear chain from a response at one end. At zero field the model of [Bind](Bind.md) with $\ell=1$ has that very structure. For each real component its linearization has speeds 1 and 2 and mass-squared matrix

```math
 \begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
```

The attraction parameter $\gamma$ is invisible at linear order. The following trial measures it using the first field alone. The functional form, initial state, mixing coefficient, time and amplitude units and range $0<\gamma<1/2$ are inputs. The two trials must obey the same law.

## 1 · A scalar calibration

In a region large enough to contain the backward domain of the central sample through $T=1/2$, start with $u=1,v=0$ and both velocities zero. Use smooth cutoffs beyond that region. A plateau radius strictly greater than one suffices. The central values are real and obey

$$
 u''=-2u+v+\gamma f(u,v),\qquad
 v''=-2v+u+\gamma f(v,u),\qquad
 f(u,v)=\frac{2uv^2(1+v^2)}{(1+u^2+v^2)^2}.
$$

At time zero the first field has $u''=-2$, $u^{(4)}=5$ and $u^{(6)}=-14+4\gamma$. Thus the unknown attraction first enters at sixth order here. Instead of taking a sixth derivative, read the single number $b(\gamma)=u(1/2)$.

**Why the reading is ordered.** Up to $T$ one has $`1/2<u<3/2`$ and $`0<v<1/4`$ for $t>0$. On this box $u''\ge-3$, $u''<1$, $0\le v''\le 3/2+1/4$ using the equations and $0\le f(v,u)\le2v$. Twice integrating rules out a first exit since $v''(0)=1$. The derivatives satisfy $|f_u|\le6$, $|f_v|\le1$ everywhere. The first bound follows from $f_u=2v^2(1+v^2)(1+v^2-3u^2)/(1+u^2+v^2)^3$. The second follows from the derivative bound in [Bind §5](Bind.md) with $\gamma$ divided out. On the positive box $f_v\ge0$.

Differentiate in $\gamma$ and set $Y=(\partial_\gamma u,\partial_\gamma v)$. Then

$$
 Y''+5Y=C(t)Y+(f(u,v),f(v,u))^T ,
$$

where $C$ has diagonal entries $3+\gamma f_u$ and off-diagonal entries $1+\gamma f_v$ in the corresponding argument order. These are nonnegative. With zero initial data the integral kernel is $\sin(\sqrt5(t-s))/\sqrt5$, positive for $`0\le s<t\le1/2`$. The Volterra series converges by bounded coefficients and factorial bounds on ordered integrals. Every iterate contributes nonnegative components and the first forcing term gives a strictly positive first component for $t>0$. Thus $b$ is strictly increasing.

## 2 · Exact error bounds for the short trial

[The calculation](predict.py) constructs polynomials $U,V$ of degree 40 with rational coefficients. It cancels degrees zero through 39 of both differential residuals after multiplication by $(1+U^2+V^2)^2$. At the expansion point this factor equals four. The next even coefficient follows by division by $4(j+1)(j+2)$ at every even order $j$. Sum absolute residual coefficients weighted by $2^{-j}$ to bound the maximum cleared residual on the interval. The divisor is at least one, so the same bound $r$ works for the differential residual.

In maximum norm the acceleration map has Lipschitz constant at most $3+7\gamma<7$ by the derivative estimates. The uniform discrepancy $D$ between the exact and polynomial fields satisfies $D\le(r+7D)/8$ by integrating twice, hence $D\le r$. The script verifies the following rounded endpoints to within $10^{-12}$ using rational inequalities.

| Attraction | Prediction at time 0.5 |
|---|---:|
| 0.20 | 0.762738222329 |
| 0.25 | 0.762742558414 |
| 0.30 | 0.762746902060 |

If the measured amplitude lies within $0.000002$ of the middle prediction and the absolute error relative to the model response is at most $0.000002$, monotonicity forces $0.20<\gamma<0.30$. Preparation, timing and model error have to fit within that second allowance. This is a demanding calibration. The example does not use a measured physical amplitude.

## 3 · A prediction made before attempting the long trial

Use the mixed, radial preparation of [Bind §4](Bind.md), with either common sign, in a separate run. Divide charges, energies and overlap integrals by $4\pi$ for the following arithmetic. The lower comparison value $1/5$ already gives

$$
 q-E\ge\frac{40^3}{45}-\frac{25000}{77}-\frac1{400}\frac{537536000}{9009}>900,\qquad E<119000 .
$$

In these units (2) of [Bind](Bind.md) is $R^2\ge4\gamma E^2\sqrt{2/a}/(a\delta)$. Using $a\ge17/40$, $\sqrt{2/a}<11/5$ and $\gamma<0.30$ shows that radius 10000 suffices. At every time in the continuum solution each field inside that radius must give the prepared sign even with absolute charge errors at most $0.0075Q_0$. A wrong sign with certified budgets falsifies the conjunction of the model, calibration and preparation assumptions.

[Forecast.lean](Forecast.lean) connects the comparison readings, calibration tolerance, initial budget and exterior bound to the two sign decisions. The differential equation, monotonicity, polynomial residuals and radial field estimates are inputs to that formal implication. The simulation uses a much smaller radius and finite duration. Its success alone cannot verify this all-time prediction.
