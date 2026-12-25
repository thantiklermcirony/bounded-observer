# Exactly which clock feedback can hide a current?

**R175 · A sharp obstruction** · [Guide](README.md) · [Interactive case](index.html) · [Lean core](Feedback.lean) · [Numerical replay](feedback.py) · [Record](feedback.txt)

A running clock does two different things in this calculation. Its matter contributes to the constraint. Its reading also supplies a rule for how fast to advance the slice. Confusing these two roles can hide the very failure being tested.

Assume the smooth setting of [One](One.md), with $\gamma\ne0$. Let $T(\phi)$ be one fixed scalar reading, $t=dT$, $v=m_q$, $K_i=t\cdot k_i$, $s=t\cdot v>0$, $r=\sum_i K_i^2$. Thus $s$ is the response per unit lapse at zero shift and $r$ measures spatial variation of the reading. Allow a positive feedback law
$$
 N=n(\phi,s,r).
$$
The coefficients below refer to the same scalar-constraint normalization throughout. No assumption about a power law is needed.

**Result.** At any point where the hidden current is nonzero, the rate must obey
$$
 \boxed{\gamma s n_s+2s^2 n_r=\gamma n.}                       \tag{1}
$$
In particular if $N=s^p$ in fixed units, only $p=1$ can conceal a current. Unit advance of the reading uses $p=-1$ and therefore excludes it. A constant rate uses $p=0$ and excludes it as well. This criterion concerns the controller at the tested states. Equality in (1) is necessary, with no guarantee that a given material law can realize the exception.

## 1. Proof

Use [Curl §§1–2](Curl.md). Write $F=J$ and $C=N^2F$ for the spatial vector determined by the field two-form $\Omega$. In this chapter $C$ denotes a current, separate from the scalar constraint. Let $U_j=\Omega(v,k_j)$ and use the differential operators $X_i=m_{k_i}\cdot\partial_q+v\cdot\partial_{k_i}$ on the space of local values. Put $W=n^{-2}$. The identities from that chapter are

$$
 X_i v=(\partial_q W) C_i+\gamma k_i,\quad
 X_i C=e_i\times U,\quad
 (XW)\times C=2W U.
$$

Now $X_i s=(t\cdot\partial_q W)C_i+\gamma K_i$, $X_i K_j=s\delta_{ij}$ and $X_i r=2sK_i$. Since $X_i$ fixes $\phi$, the third equation becomes

$$
 U=A K\times C,\quad
 A=\frac{\gamma W_s+2sW_r}{2W}
   =-\frac{\gamma n_s+2s n_r}{n}.
$$

At a point with $C\ne0$ choose a positive orthonormal frame with $C=c e_3$ and $K_2=0$. Keep the directions fixed when taking the derivative. In the first component,
$$
 U_1=A(K_2 C_3-K_3 C_2).
$$
At this point $X_2 U_1=-\gamma c$ since $X_2 v=\gamma k_2$, $X_2 k_1=0$ and $\Omega(k_1,k_2)=c$. Also $X_2 C_2=0$ and $X_2 K_2=s$. Differentiating the displayed identity gives $-\gamma c=A s c$. This proves (1). [Feedback.necessary](Feedback.lean) formalizes the derivative on the line with this tangent and [Feedback.hidden](Feedback.lean) gives the controller condition.

There is also a residual statement. The derivative of $U_1-A(K_2 C_3-K_3 C_2)$ is $-(\gamma+sA)c$ under the other component hypotheses. If its magnitude is at most $\epsilon$ and $|\gamma+sA|\ge d>0$, then $|c|\le\epsilon/d$. The loss of sensitivity at equality in (1) is explicit. Estimating derivatives from noisy measurements would need separate error bounds.

On an open region in $(s,r)$ where (1) holds, integrate along $dr/ds=2s/\gamma$. The possible laws are exactly $`n=s\,g(\phi,r-s^2/\gamma)`$ there. If a model reaches only a curve in $(s,r)$, the result is a condition at reached points. One cannot determine the extension off that curve.

## 2. A second obstruction from the number of active momenta

At a nonzero current, (1) makes $A=-\gamma/s$. Expanding $U=A K\times C$ gives
$$
 \Omega\left(sv-\gamma\sum_i K_i k_i,\ k_j\right)=0\quad\text{for all }j.
$$
Hold $k,\phi$ fixed and vary $q$. On this open nonzero-current region the same identity holds, giving

```math
 \Omega\left((sI+v\otimes t)\,m_{qq}\eta,\ k_j\right)=0
 \quad\text{for every }\eta,j .
```

The factor on the left is invertible. On $\ker t$ it acts by $s$, and on $v$ by $2s$. The map $`w\mapsto(\Omega(w,k_j))_j`$ has rank at least two because $C\ne0$ supplies a nonzero two-by-two alternating minor. Consequently **the momentum Hessian must lose at least two directions** at the tested point. A single missing direction is insufficient. This applies to this one-reading family of feedback rules. The regular countermodel in [Curl](Curl.md) uses more spatial data.

## 3. The obstruction is sharp

Take [the oriented example](Freedom.md) with $\gamma=1$. Its clock response is $s=\sqrt{1+|k^0|^2}$, its unweighted current is $F=\lambda(k^1\times k^2)/s^2$, and its momentum Hessian is zero. For $N=s$, $N^2F$ is a cross product of two gradients, with identically zero divergence. For general $p$ the test becomes

```math
 \frac{\mathrm{div}(N^2 F)}{N^2}
   = 2(p-1)\,\lambda\,\frac{(k^1\times k^2)\cdot\nabla s}{s^3}.
```

At a normal origin choose the two label gradients along directions one and two. Take $\phi^0=h x^3+b(x^3)^2/2$. With $\lambda=1$ the unweighted current magnitude is $1/(1+h^2)$ and the normalized defect is
$$
 2(p-1)\frac{hb}{(1+h^2)^2}.
$$
At $h=b=1$ the unit-advance rule gives $-1$, constant lapse gives $-1/2$, and $N=s$ gives zero even though the current is $1/2$. At $b=0$ every exponent passes this point test. Tilting the response through a nonzero second derivative is essential. For fixed $b,p$ the magnitude is maximized over $h\ge0$ at $h=1/\sqrt3$ unless the whole expression vanishes. These are dimensionless predictions for a countermodel. They are not gravitational measurements.
