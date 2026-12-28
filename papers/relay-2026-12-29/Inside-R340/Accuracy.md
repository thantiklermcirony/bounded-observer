# What imperfect order tests imply

**Bounded Observer · R340 · Error propagation for measured probabilities**

[Exact result and notation](Orders.md) · [Numerical checks](words.py) · [Results](words.txt)

Use the same fixed contact and reversible commands as in the exact theorem. Let $\epsilon_s$ be an upper bound on $\sqrt{D(s,s)}$ for each primitive letter. Count the same cost for its inverse. For a word $w$ set $L_w=\sum_{s\in w}\epsilon_s$. These bounds can come from simultaneous confidence intervals. They concern the true actions in a stationary apparatus, not drift across trials.

## 1. Errors accumulate in amplitude

The identity $[XY,V]=X[Y,V]+[X,V]Y$ and unitary invariance give

$$
\sqrt{D(w,w)}\le L_w,\qquad
|\sqrt{D(w,v)}-\sqrt{D(wv^{-1},1)}|\le L_v .
$$

Use the factorization $U_w\otimes W_v=(U_{wv^{-1}}\otimes I)(U_v\otimes W_v)$ and the reverse triangle inequality. One can replace $L_v$ with a direct bound on the complete common word. [Contact.lean](Contact.lean) proves the corresponding norm identities and estimates. Since the roots are at most one, a root error $a$ implies probability error at most $2a$.

## 2. A computable calibration margin

Use $n=d^2-1$, $\kappa=\kappa_A=2s_A>0$, and the A-side ensemble in the [order theorem](Orders.md). Let $\lambda=\sqrt{F_A-1}<1$ and $\bar L=\sum p_u L_u$. For every word $z$, independently of its length,

```math
\left|D(z,1)-s_A\,\frac{d^2}{n}(1-P_A(z))\right|
\le E_A,\qquad E_A=\frac{2\sqrt{n\kappa}\,\bar L}{1-\lambda}.
```

**Proof.** Project the vector $V$ in the two matrix spaces onto the traceless part on A. This projection commutes with the joint changes. Its image $T$ has norm $\sqrt\kappa$, and its difference from its joint rotation by $u$ has norm at most $2L_u$. The partial traces of the two outer products therefore differ by at most $4\sqrt\kappa L_u$ in trace norm. Expand the difference as two rank-one terms, apply the triangle inequality and contract the Hermitian difference under partial trace. In particular the ordinary Frobenius norm is no larger. These partial traces are $G_A$ and $R_u G_A R_u^\dagger$. Hence

```math
\|G_A-\mathcal M(G_A)\|_F\le4\sqrt\kappa\bar L,\qquad
\|G_A-\kappa I/n\|_F\le\frac{4\sqrt\kappa\bar L}{1-\lambda}.
```

For the last inequality subtract the scalar and use contraction by $\lambda$ on the traceless remainder. Now apply Cauchy–Schwarz to the expression for $D(z,1)$ with $`\|R_z\|_F=\sqrt n`$. This proves the estimate. Only the calibration words enter the isotropy error. Comparing physically different words on both sides costs the additional order error above.

For the B-only experiment the same A-side prediction for $D(1,z)$ has error at most $E_A+2L_z$ since $P_A(z^{-1})=P_A(z)$. This predicts an observable on a possibly much larger B without measuring its spectrum. It is a prediction of the contact response. Replacing it with the full B return requires control of the other side as well.

## 3. A bound even if the contact strengths differ slightly

Calculate the B analogue $E_B$, with $m=e^2-1$. Write $c_A=s_A d^2/n$, $c_B=s_B e^2/m$. Combining the two results,

$$
|c_A(1-P_A(z))-c_B(1-P_B(z))|
\le E_A+E_B+2L_z .
$$

Thus $|P_A(z)-P_B(z)|$ is bounded by the right side plus $|c_A-c_B|$, divided by $\max(c_A,c_B)>0$. To see this, isolate the term with the larger multiplier and use $0\le P\le1$. Cap any probability difference bound at one.

The calibration margin can itself be estimated conservatively. For each measured interval for $P_A(u^{-1}v)$ maximize $(d^2P-1)^2$ at the two endpoints before summing with the stated weights. Use the resulting upper bound on $F_A$. Unless it lies strictly below two this argument gives no contraction. Likewise use an upper confidence limit on $\kappa$ in $E_A$ and a positive lower limit on the denominator. An almost inactive contact, a poor ensemble, long words or loose count bounds can make the result vacuous.

The formula requires that all operations denote fixed unitaries on the declared carriers with the true inverses available. A controller that changes its action according to the entire planned word has escaped the theorem.
