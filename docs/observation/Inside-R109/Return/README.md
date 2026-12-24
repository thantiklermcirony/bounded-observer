[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R109/Return/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Asking a wall to write a sign

[R109](../README.md)

A left pulse has two lobes. Give them the same sign and the returning wave leaves a permanent change $+1$ or $-1$ in a local scalar, according to the state of a reflecting sheet. Reverse the second lobe and the record returns to zero. **All four cases have exactly the same metric and total stress, even during overlap.** The right illumination is identical in all four. There is also a change of a sheet variable conjugate to the sign.

## 1. One boundary rule, two choices of query

Take $x\in\mathbb R$, a transverse torus of coordinate area $\mathcal A$, $T>0$ and a sheet at $x=L$. Let $\kappa=8\pi G$, $a=\sqrt{2\kappa/3}$ and use the wave-map action with target metric

$$
d\phi^2+e^{-a\phi}(dX^2+dY^2).
$$

The longitudinal scalar $\phi$ is common. The reflecting sheet separates **two independent one-sided traces** of $X,Y$. In particular no continuity of $X$ across the sheet is imposed. Put

$$
u=T-T_0-x,\qquad v=T-T_0+x-2L,\qquad
R^2=T/T_0,\qquad \phi=\sqrt{3/(2\kappa)}\log(T/T_0).
$$

Let $H(z)$ rise smoothly from zero for $z\le0$ to one for $z\ge1$. The check uses $H(z)=[1+\exp(1/z-1/(1-z))]^{-1}$ in between. For $`0<w<L/4`$ set

$$
F_p(s)=\tfrac12[H(1+s/w)+pH(s/w)],\qquad p=\pm1,\qquad f_p=F_p'.
$$

The two velocities have disjoint lobe interiors, so $f_p^2=f_+^2$ everywhere. Write $I=\int f_+^2 ds$ and $\epsilon=\kappa T_0 I$. The final step is $m_p=(1+p)/2$. The local fields for sheet sign $b=\pm1$ are

| Side | $X$ | $Y$ |
|---|---|---|
| Left | $F_p(u)$ | $bF_p(v)$ |
| Right | $F_-(v)$ | $bF_-(u)$ |

Both sides obey $Y=bX$ and $\partial_x X+b\partial_xY=0$ at $u=v$. With $b^2=1$ the incoming characteristic in $X$ is converted into the returning one in $Y$. For general incident derivatives the reflected derivative vector is obtained by the orthogonal matrix with rows $(0,b),(b,0)$, by differentiating the first condition in time and using the second. There is no remote readout of $b$ in the initial bulk data. At $T=T_0$ both return arguments are at most $-L$ on their respective sides.

## 2. Check gravity and the cost of the reflection

Define $\Phi'(s)=\kappa T_0 f_+(s)^2$ with $\Phi(-\infty)=0$, $\Lambda=\Phi(u)+\Phi(v)$, $B=\log R+\Lambda$, and

$$
ds^2=e^{2B}(-dT^2+dx^2)+R^2(dy^2+dz^2).
$$

In each bulk region the $X,Y$ equations are ordinary waves because $R^2 e^{-a\phi}=1$. Each gradient is null, so their source in the $\phi$ equation vanishes separately and $\partial_T(R^2\phi_T)=0$. The wave stress apart from $\phi$ is precisely

$$
T_{\rm pulse}=R^{-2}\big[f_+(u)^2du^2+f_+(v)^2dv^2\big].
$$

Here squared differentials denote tensor squares. No interference term occurs because the two counterpropagating derivatives occupy separate target axes. Direct differentiation using $\Lambda_{TT}=\Lambda_{xx}$ gives

```math
\mathrm{Ric}_{TT}=\frac3{2T^2}+\frac{\Lambda_T}{T},\qquad
\mathrm{Ric}_{xx}=\frac{\Lambda_T}{T},\qquad
\mathrm{Ric}_{Tx}=\frac{\Lambda_x}{T}
```

and zero transverse components since $R^2$ is affine. These are exactly $\kappa(d\phi^2+T_{\rm pulse})$. At the sheet the normal energy flux vanishes on each face. The normal pressures agree, each pulse pair contributing $2e^{-2B}R^{-2}f_+^2$ there. The unchanged right pulse is essential for this massless balanced sheet.

Integrating normal-frame pulse energy with volume element $`e^B R^2 dx\,dy\,dz`$ gives per incident packet and per separated return respectively

$$
E_{\rm in}=\frac{\mathcal A}{\kappa T_0}(1-e^{-\epsilon}),\qquad
E_{\rm out}(T)=E_{\rm in}e^{-\epsilon}/R(T),\qquad T\ge T_0+L+w.
$$

Indeed the integrand per coordinate area is $R^{-1}e^{-\Lambda}f_+^2$ for each stream. The other primitive is zero on the incident packet at launch and $\epsilon$ on the separated return. The geometry carries a real energy response even though its dependence on the two labels cancels.

## 3. A writable surface variable

Take an oriented sheet with a common positive coordinate measure $dT\wedge dy\wedge dz$ for the two faces. Add to the usual bulk action

$$
S_\Sigma=\int_\Sigma\left[\sum_{j=l,r}\lambda_j(Y_j-bX_j)+C\wedge db\right]
$$

where $\lambda_j$ are three-form multipliers and $C$ is a two-form. Vary $b$ as a real scalar and prepare one of its constant values $\pm1$. Variation gives the trace condition, $db=0$ and $dC=-\sum_j X_j\lambda_j$. On a face use the outward coordinate derivative $\partial_n=+\partial_x$ on the left and $-\partial_x$ on the right. The normal variation of the bulk action carries the factor $R^2e^{-a\phi}=1$. Thus $`\lambda_j=(\partial_n Y_j)\,dT\wedge dy\wedge dz`$ and $\partial_n X_j+b\partial_nY_j=0$. Both outward $Y$ derivatives are $b f_j$ evaluated at the wall, with $f_l=f_p,f_r=f_-$. No metric occurs in the surface action. Its stress vanishes, and the matching normal pressures balance the displacement variation of the sheet.

For $s=T-T_0-L$ the solution starting at $C=0$ is

```math
C=-\frac b2[F_p(s)^2+F_-(s)^2]\,dy\wedge dz .
```

The change of its integral on the torus is invariant under $C\mapsto C+d\lambda$ for globally defined one-forms $\lambda$. The integral is conjugate to the constant coordinate $b$ through the time derivative in the action. It is a global surface record. A local receiver need only access the returning scalar.

| Query | Sheet sign | Final change of $\int C/\mathcal A$ | Final change of $Y$ at $x=0$ |
|---|---:|---:|---:|
| Same lobes | $+1$ | $-1/2$ | $+1$ |
| Same lobes | $-1$ | $+1/2$ | $-1$ |
| Opposite lobes | Either | 0 | 0 |

Both queries send a return. The opposite-lobe waveform still reveals the sign during transit. It cancels the **lasting** record. The sign itself remains a supplied state. Neither a massive wall nor a reset apparatus has been derived.

## 4. What can be read, and for how long?

At $x=0$ no sign arrives before $T_0+2L-w$. After $T_0+2L+w$, $\Delta Y=bm_p$ even though its derivatives there vanish. This duration statement uses the monotone scalar $\phi$ as time reference. The local field difference is relative to the initial zero. A detector sensitive only to derivatives would miss the plateau. The labels require a calibrated $Y$ axis, orientation and reference. Reflecting the axis relabels the signs. The distance between answers measured along the fixed-$`\phi`$ target slice decreases as $2/R$.

For example assume the receiver reads $z=(1+\zeta)\Delta Y/R+n$ with $|\zeta|\le0.1$, $|n|\le0.01$ and knows $R$ from $\phi$. With $T_0=1$, $L=80$, $w=16$, $\kappa=4/3$, on $177\le T\le401$ the error in $Rz$ is below 0.31. Thresholds at $\pm1/2$ separate the three outcomes. This is a deterministic tolerance for a specified contact. A finite-noise detector need not read indefinitely. The timelike station at $x=0$ and its calibration are external.

## 5. Permanent return from compact initial matter data

The two-front construction has compact velocity and pulse energy but different constants far behind the left incident front. One extra outgoing front removes this restriction **without erasing the record**. For $T\ge T_0$ choose $D>2w$, put $r=T-T_0+x+D$, and make just two changes,

$$
X_l=F_p(u)+F_p(r)-m_p,\qquad
\Lambda=\Phi(u)+\Phi(v)+\Phi(r).
$$

Since $u+r\ge D>2w$, at least one of the two terms in $X_l$ has reached $m_p$. Their derivatives never overlap. The added stress is exactly $R^{-2} f_+(r)^2 dr^2$ on the left and vanishes on the right, where $r>w$. At the wall and receiver the extra term in $X_l$ cancels the subtraction, so the table, scalar timing and decoding estimates survive unchanged. The new metric factor is common to all choices. It multiplies the earlier main-packet energies by $e^{-\epsilon}$. The third front carries $E_{\rm in}e^{-\epsilon}$ initially since $u>w$ and $v<-w$ there.

On the initial slice the left query data are zero outside $[-D-w,w]$. The right bipolar pulse is already compact. Thus a compact prepared choice determines whether a lasting sign appears, with the same geometry for all choices. The query is encoded in the initial data and the sign in the sheet. No future choice or creation of either label is assumed.

Run `python -B check.py` to reproduce `results.txt`. The script checks the wall identities, fluxes, sampled source terms, integrated sheet change, two pulse resolutions and the decoding margin. The coupled solution is an analytic classical construction. The checks provide numerical diagnostics.
