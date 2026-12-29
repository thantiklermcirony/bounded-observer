# A test on one continuous quantum record

**R377 · Written theorem for review · 29 December 2026**

[Apparatus and ensemble theorem](Predict.md) · [Classical case](Classical.md) · [Computational audit](stream.py) · [Results](stream.txt) · [Scalar iteration in Lean](Tail.lean)

## What is tested

Fix a stationary marked quantum jump apparatus satisfying the separate balance, transience and faithfulness assumptions in [Predict.md](Predict.md). Count all its events, including repeats. Start at a stationary typical event. At event $j$, after seeing its label $i$, issue a probability vector $a$ for the next label $l$. Score

```math
 A_{hl}=1_{\{i\ne l\}}-\|a-e_l\|^2=2a_l-\|a\|^2-1_{\{i=l\}},
 \qquad S_n=\sum_{j=1}^n A_{h_j i_{j+1}} .
```

Here $h$ is the available history. A large positive average is evidence against the joint assumptions. Forecasts may use any causal rule, past waiting times, observed refinements of the instrument and private coins. For every individual history and label the unweighted refinement update must satisfy $`\sum_r X_{h,i,r}=\Phi_{i*}(X_h)`$ before multiplying by the new score weight, and the prediction must be made before any information from the next interval. Extra memory may store past data but may not influence subsequent transitions. Starting ensembles must sum to the stationary post-event state for each initial label.

**Claim.** For $`0<s\le1`$,

```math
 \Pr(S_n\ge ns)\le \exp[-ns^2/(2C)],\qquad C=29+2a_*^2.
```

There are two choices of coefficient.

* For the general finite model, $`a_*=4+(6+\kappa)\gamma`$, with $\kappa=\lambda_{\max}(\rho)/\lambda_{\min}(\rho)$ and $\gamma$ defined below. These are apparatus parameters. They need independent justification for a numerical test.
* For constant scalar total rate and trace stationary state, $`a_*=10`$ always works, hence $2C=458$. This version needs no dimension, memory time or mixing rate. Rescale time to unit total rate.

For classical finite processes a separate [martingale proof](Classical.md) yields the substantially smaller denominator 32 even with silent states and variable rates. All constants here are sufficient, with no optimality claim. One may inspect after every $n$ by spending error $\alpha/[n(n+1)]$ at that $n$. Use the threshold $\sqrt{2C\log(n(n+1)/\alpha)/n}$ when at most one. Otherwise do not reject. The union bound uses a single fixed start and a prechosen forecast policy, including online learning. Fitting the forecasts to unseen outcomes or picking the best of several policies retrospectively needs a different analysis.

## 1. Changing the measure on histories

Use $R=K-D$, $KZ=(kZ+Zk)/2$ and the maps of Predict.md. The channel for label $i$ on observables is $\Phi_i=R^{-1}J_i$. Let $\Phi=\sum_i\Phi_i$, $`\omega_i=J_{i*}\rho/b`$, $\omega=\sum_i\omega_i$, and $P$ the support of $\omega$. Then $\Phi I=I$ and $`\Phi_{i*}\omega=\omega_i`$. All post-event states lie in $P$ since $\rho$ is faithful and the ranges of jump Kraus operators lie there. Work on $P$ except when explicitly lifting to the original space. Write $F_i=P\Phi_i(I)P$, the compression of $E_i=R^{-1}k_i$. Let $M$ run over the forward Kraus matrices of the compressed instrument, with label $i(M)$, so $`\Phi_{i*}X=\sum_{M:i}M X M^\dagger`$ on this support.

For Hermitian $A$ define $`\mathcal S_\omega(A)=\{\omega,A\}/2`$, $`|A|^2=\mathrm{Tr}\,\omega A^2`$ and use real polarization. For general matrices take $`|U|^2=\mathrm{Tr}\,\omega U^\dagger U`$. Write $[X]=\mathcal S_\omega^{-1}(X)$, which preserves positivity by the integral in Predict.md. In particular

```math
 \langle [X],[Y]\rangle=\mathrm{Tr}\,X[Y]\ge0\quad(X,Y\ge0).
```

Thus $-X\le Z\le X$ implies $|[Z]|\le |[X]|$ by pairing $X+Z$ with $X-Z$.

Weight the usual unnormalized history states $X_h$ by $\exp(tS_m)$ after $m$ forecasts, for $`0<t\le1/8`$. Use $X_h$ below for the weighted states. Sum them to $X$, grouped by last label to $X_i$. Start at $X_i=\omega_i$. Set

```math
 A=[X],\quad x=|A|,\quad L=[\Phi_*X],\quad
 d=x^2-|L|^2=\sum_M|MA-LM|^2\ge0 .
```

The equality follows by expanding the square, using stationarity, and writing its cross term as $`\mathrm{Tr}\,L\Phi_*X`$. It holds for every Hermitian $A$ with $X=\mathcal S_\omega(A)$. At the previous step write $y,d_-$ for $x,d$, initially both zero. The total trace after $m$ steps is the moment generating function. Integrals replace sums for continuous readings. In finite dimension one can use the scalar trace measure and positive density matrices, with all weighted integrals finite at every finite horizon.

Put $B_i=\sum_h A_{hi}X_h$ and $`V=\sum_i\Phi_{i*} B_i`$. Then for $t_0=e^{2t}-1\le3t$ the next sum $X'$ obeys

```math
 -t_0\Phi_* X\le X'-\Phi_* X\le t_0\Phi_*X,\qquad
 0\le X'-\Phi_*X-tV\le2t^2e^{2t}\Phi_*X .
```

This follows label by label from $-2\le A_{hi}\le1$ and the exponential remainder. Hence $z=|[X']|$ satisfies

```math
 z^2\le (1+15t^2)x^2-d+2t\mathrm{Tr}\,LV .
```

Indeed the quadratic error is at most $t_0^2x^2$ and the linear remainder costs at most $4t^2e^{2t}x^2$.

## 2. The two adjacent contraction errors

Cauchy-Schwarz gives

```math
 \mathrm{Tr}\,LV\le 4x\sqrt d+
 \sum_i\mathrm{Re}\,\mathrm{Tr}\,\omega [B_i]F_i A .
```

Expand the left side as the real pairing of $M[B_i]$ with $LM$, then replace $LM$ by $MA$. For the norm estimate let $Z_i=\sum_h a_{hi}X_h$, $`Z=\sum_h\|a_h\|^2 X_h`$. In the tuple norm over $M$, the term $M[Z]$ has norm at most $x$ by completeness. The term $M[Z_i]$ has squared norm at most $\sum_i |[Z_i]|^2\le x^2$ by $F_i\le I$, positivity of pairings and $\sum_i Z_i=X$. The same holds for $M[X_i]$. Use $B_i=2Z_i-Z-X_i$. The identical bound 4 holds for the map $`U\mapsto\sum_i\mathrm{Re}\,\mathrm{Tr}\,\omega[B_i]F_iU`$ in units of $x|U|$.

We also need the cost of approximating $X_i$ by $`\{\omega_i,A\}/2`$. For Hermitian tests $T_i$ such that

```math
 \sum_i|T_i|^2\le x^2,\qquad \sum_i\mathrm{Tr}\,\omega_i T_i^2\le x^2 ,
```

and Hermitian $U$, one has

```math
 \left|\sum_i\mathrm{Tr}(X_i-\{\omega_i,U\}/2)T_i\right|
 \le x(\sqrt{d_-}+2t_0 y+|A-U|). \tag{1}
```

First remove the previous tilt of each output by the labelwise order bound above. Their tuple error in the bracket norm is at most $t_0 y$ since the unweighted outputs are positive and sum to a contraction. For the previous input $A_-$ and its unweighted output $L_-$, the difference between the unweighted label states and $`\{\omega_i,L_-\}/2`$ pairs with $T_i$ as the real pairing of $MA_--L_-M$ with $T_i M$, summed over Kraus matrices. This costs at most $x\sqrt{d_-}$. Last use $|L_--A|\le t_0 y$ and Cauchy-Schwarz with weights $\omega_i$ to replace $L_-$ by $U$. At step zero use $A=I$ and the exact initial states.

## 3. The general finite apparatus

Let $\mathcal N$ be the real kernel of the quadratic form $d(A)$ in Section 1. Take $\gamma$ to be the inverse square root of its smallest strictly positive eigenvalue in the $|\cdot|$ metric, or zero if the form vanishes identically. This measures **loss of squared norm in one step**. It differs from the convergence rate of channel powers. Orthogonally project $A$ to $U\in\mathcal N$. Then $|A-U|\le\gamma\sqrt d$ and $|U|\le x$.

For $U$ in the kernel there is a Hermitian $B$ with $MU=BM$ for every compressed Kraus matrix. Conversely such an intertwining implies $`B=[\Phi_*\mathcal S_\omega(U)]`$ by stationarity and hence zero defect. Polynomials preserve this property. In particular the negative part $U_-$ belongs to the kernel. Since

```math
 -|U_-|^2=\langle U,U_-\rangle=\langle A,U_-\rangle=\mathrm{Tr}\,XU_-\ge0 ,
```

$U$ is positive. Moreover $U$ commutes with each $F_i$.

### Lifting an exactly transmitted observable

Extend $B$ by zero off the event support, and return to the full space. Write $Y=\Phi(B)$. Its compression is $U$. The operator $Z=\Phi(B^2)-Y^2$ is positive by the unital Schwarz inequality. Since $`\mathrm{Tr}\,\omega\Phi(B^2)=|B|^2=|U|^2`$ and $PY^2P\ge U^2$, we have $`\mathrm{Tr}\,\omega Z=0`$ and $YP=PU$. For the full jump Kraus matrices $N$, direct expansion using $RY=\sum_iJ_i(B)$ gives
$$
 R Z=\Gamma_D(Y)+\sum_N(NY-BN)^\dagger(NY-BN).
$$
The trace against $\rho$ equals $`b\mathrm{Tr}\,\omega Z=0`$. Faithfulness forces both terms to vanish, and invertibility gives $Z=0$. Thus $NY=BN$, $[k_i,Y]=0$, $D(Y)=0$ and $\Gamma_D(Y)=0$. The Lindblad square identity and self-adjointness of $Y$ imply that every noise matrix, its adjoint and the Hamiltonian commute with $Y$. It follows that $E_i$ commutes with $Y$ as well, by uniqueness of the solution of $RE_i=k_i$. Brackets with two arguments here are ordinary commutators.

### The prediction term on each eigenspace

Replace the final $A$ in Section 2 by $U$ at cost $4x|A-U|$. The remaining expression is

```math
 \sum_{h,i}(2a_{hi}-\|a_h\|^2-1_{\{i(h)=i\}})\mathrm{Tr}\,X_h F_i U .
```

Apply (1) to the last-label term with $T_i=F_iU$. Both norm conditions follow from $\sum F_i^2\le I$, commutation and $\sum\omega_i=\omega$. Its ideal value to be **subtracted** is $`\sum_i\mathrm{Tr}\,\omega_i F_i U^2`$.

For the other terms let $P_s$ be spectral projections of $Y$ for positive eigenvalues $s$, and subscript $s$ denote compression to that full eigenspace. Since $Y$ reduces $P$ and $U$ is positive, zero and negative eigenvalues contribute nothing. In each block put $M_{hs}=\mathcal S_{\rho_s}^{-1}(X_{hs})$, which is positive. For any Hermitian effect $E=E_{is}$ and real $a$, each of

```math
 \mathrm{Tr}\, X_{hs}(E-aI)^2,\qquad
 \mathrm{Tr}\,\rho_s (E-aI) M_{hs}(E-aI)
```

is nonnegative. The constant and linear terms agree. Average the two inequalities, multiply by $s$ and sum. The positive forecast contribution is bounded by

```math
 \sum_s s\mathrm{Tr}\,X_s H_s,\qquad
 H_s=\tfrac12\left[\sum_i E_{is}^2+
 \mathcal S_{\rho_s}^{-1}\left(\sum_i E_{is}\rho_s E_{is}\right)\right].
```

Here self-adjointness of the inverse is with respect to the trace pairing. The bounds $0\le H_s\le(1+\kappa)I/2$ follow from $\sum E_{is}^2\le I$ and positivity of the inverse.

Replace $X$ by $\mathcal S_\omega(U)$. The error is bounded by $x|A-U|(1+\kappa)/2$ since the compression of $\sum_s sP_sH_sP_s$ to $P$ commutes with $U$ and has square at most $(1+\kappa)^2 U^2/4$. The new $X_s$ is $s\omega_s$, with

```math
 \omega_s=\mathcal S_{\rho_s}(k_s)/b,\quad
 (\omega_i)_s=\mathcal S_{\rho_s}(k_{is})/b.
```

Keep $\rho_s$ unnormalized and retain the global $b$. Stationarity within that block holds because its projection commutes with all the unmarked generators. The uncentered energy identity, obtained by expanding $RE_i=k_i$, gives

```math
 \mathrm{Tr}(\omega_i)_s E_{is}=
 \tfrac12\left[\mathrm{Tr}\,\omega_s E_{is}^2+
 b^{-1}\mathrm{Tr}\,\rho_s E_{is}k_s E_{is}
 +b^{-1}\mathrm{Tr}\,\rho_s\Gamma_{D_s}(E_{is})\right].
```

The last term is nonnegative. Thus the new positive contribution is at most the ideal last-label subtraction, block by block. This is why both squares were needed when rate and stationary state fail to commute.

Combining errors gives

```math
 \mathrm{Tr}\,LV\le
 a_* x\sqrt d+x\sqrt{d_-}+2t_0 xy,\qquad
 a_*=4+(6+\kappa)\gamma . \tag{2}
```

The actual coefficient multiplying $\gamma$ from the estimates is $4+1+(1+\kappa)/2\le6+\kappa$. No division by a small empirical frequency is required. If the device class has no justified uniform bound on this coefficient, this version supplies no common numerical threshold.

## 4. Rate independent of state, stationary trace

Work at $k=I$, $\rho=\omega=I/m$ in dimension $m$. Write $\tau$ for normalized trace. In bracket coordinates densities have been multiplied by $m$. The forward event channel preserves identity and trace. We now prove (2) with $`a_*=10`$ without using Section 3.

For $C_h=[X_h]$, the weights $\tau C_h C_g$ are nonnegative and symmetric. Hence
$$
 \sum_i |[Z_i]|^2\le\tau A[Z]
$$
by $`2a_h\cdot a_g\le\|a_h\|^2+\|a_g\|^2`$. Pair $[Z_i]$ with $E_iA$ and use twice the product bounded by the sum of squares. This bounds the positive forecast part in Section 2 by $\tau A^2\sum_i E_i^2$.

For the subtraction, use the one-sided estimate
$$
 \left(\sum_i |[X_i]-A k_i|^2\right)^{1/2}
 \le\sqrt{d_-}+2t_0 y .
$$
For the prior unweighted outputs the error relative to $L_- k_i$ is $\sum_{M:i}(M A_- -L_-M)M^\dagger$ since $\sum_{M:i}MM^\dagger=k_i$. Squaring the row of errors followed by the stacked $M^\dagger$ costs at most the sum of squared norms, since $`\|\sum_{M:i}MM^\dagger\|_{\rm op}\le1`$. The tilt changes the output tuple by at most $t_0y$ as in (1). Replacing $L_-$ by $A$ costs the same by $\sum k_i^2\le I$. At initialization $[X_i]=k_i$. Taking adjoints gives the same estimate with $k_i A$. Thus the subtraction $`\sum_i\mathrm{Re}\,\tau [X_i] E_i A`$ differs from $`\sum_i\mathrm{Re}\,\tau A^2 k_i E_i`$ by at most $x(\sqrt{d_-}+2t_0 y)$.

Put $Q=\sum_i E_i^2\le I$ and $`G=Q-\sum_i\{E_i,k_i\}/2`$. By the row-column bound $`\|\sum_i E_i k_i\|_{\rm op}\le1`$, so $`\|G\|_{\rm op}\le2`$. Also $2G\le DQ$ by the Lindblad square identity and $E_i-k_i=D E_i$. Let $`W=(I-D_*)^{-1}A`$. The adjoint generator $`D_*`$ is also unital and trace preserving. The resolvent and the subsequent jump channel are contractions in normalized Hilbert-Schmidt norm, and

```math
 d\ge x^2-|W|^2=|A-W|^2+\tau\Gamma_{D_*}(W)
```

by $`D_*W=W-A`$. Consequently

```math
 \begin{aligned}
 \tau A^2 G &\le 4x\sqrt d+\tau W^2 G\\
 &\le 4x\sqrt d+\tfrac12\tau\big(\{W,W-A\}+\Gamma_{D_*}(W)\big)Q\\
 &\le 5x\sqrt d+d/2 .
 \end{aligned}
```

The first line uses $A^2-W^2=(A-W)A+W(A-W)$ and trace Cauchy-Schwarz. Since $d\le x^2$, this plus the initial $4x\sqrt d$ in Section 2 proves (2) with the stated rounded coefficient.

## 5. Accounting for the overlap

Set $u=\sqrt d$, $v=\sqrt{d_-}$. Equations (1) and (2) and $t_0\le3t$ give

```math
 z^2\le (1+15t^2)x^2-u^2+2ta_*xu+2txv+12t^2xy .
```

Use the three nonnegative squares of $`u-2ta_*x`$, $v-2tx$ and $t(x-y)$. With $B_t(x,v,y)=x^2+v^2/2+6t^2y^2$ they give
$$
 B_t(z,u,x)\le B_t(x,v,y)+Ct^2x^2\le(1+Ct^2)B_t(x,v,y).
$$
The initial budget is one. Since $`\mathrm{Tr}\,X\le|[X]|`$, iteration yields $\mathbb E e^{tS_n}\le e^{nCt^2/2}$. Markov's inequality with $t=s/C$ proves the claim. The same bound with summable tail probabilities implies $\limsup S_n/n\le0$ almost surely for each fixed policy and apparatus. No ergodicity argument has been used.

[Tail.lean](Tail.lean) verifies the scalar iteration and the resulting tail from explicit deterministic hypotheses. Sections 1–4, the probabilistic interpretation, the lift and the almost sure conclusion are written arguments for independent review. A small empirical violation may simply reflect sampling variation. A convincing rejection would challenge the joint protocol and dynamical hypotheses. It would not by itself identify a microscopic mechanism.
