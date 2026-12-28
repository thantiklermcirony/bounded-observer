# When can the observer carry a calibration across the room?

**R358 · A sharp loss bound and two ways to fool the switch check**

[Single-pulse calibration](Reference.md) · [Two-step separation](Quarter.md) · [Exact checks](context.py)

Suppose the same instrument receives the same signal in both experiments. Even checking every proper subset of its hidden controls can miss a complete loss of the quarter turn. A second failure is possible even if the controls themselves have exactly the same joint state. A detector can share a hidden record with the switch.

## 1. What has to be compared

Let $P$ project onto home and let the switch be the fixed unitary

$$
P\otimes U_h+(I-P)\otimes U_a .
$$

The second factor includes **all** registers that can control the turn. In a product preparation its state is $\sigma$, independent of signal and readout apparatus. It is discarded after use, with no later access. Tracing it out multiplies the home-to-away block by $m=\mathrm{Tr}(V\sigma)$ where $V=U_a^\dagger U_h$. Write $d=\Im m$. A classical random phase is a special case. Retaining access to the control later changes this reduction.

Let $C,M$ denote calibration and main use. If $`T=\frac12\|\sigma_C-\sigma_M\|_1`$, then

$$
|m_C-m_M|\le 2T,\qquad |d_M|\ge\max(0,|d_C|-2T).
$$

Diagonalize the Hermitian difference. Each diagonal entry of $V$ in this basis has modulus at most one. Summing the absolute eigenvalues proves the result. For the imaginary part alone the factor 2 can be replaced by the spectral range of $(V-V^\dagger)/(2i)$, since subtracting the midpoint times identity leaves the trace against the difference unchanged.

For nominal calibration probabilities define

```math
L=2\max\{0,p_*-\max(p_0,p_\pi),\min(p_0,p_\pi)-p_*\}.
```

[Single-pulse calibration](Reference.md) gives $|d_C|\ge L$. Thus a certified upper bound on the **joint** distance $T$ costs at most $2T$ in the guaranteed main orientation. This is a population statement. A sample frequency cannot replace $L$ without statistical allowances.

## 2. Sharpness with indistinguishable local controls

Take $n\ge2$ hidden signs $r_j$ and $\chi=\prod_j r_j$. Give the string probability $2^{-n}(1+b\chi)$ for $-1\le b\le1$. The gate always applies $i\chi$ at home. All proper marginals are uniform because summing over any omitted sign cancels the product. Yet $d=b$ and the joint distance for two choices is exactly $|b_C-b_M|/2$. This attains the factor two. Taking $b_C=L$ and $b_M=\max(0,L-2T)$ also attains the lower guarantee when $T$ is an upper bound.

Here is a full false appearance of the target. Choose $b_C=1,b_M=0$. The calibration detector tests $(i|0\rangle+|1\rangle)/\sqrt2$ on a phase-shifted equal launch. Its three answers are $(1/2,1/2,1)$. In the main run start at $|0\rangle$ and use the same two-dimensional movement twice,

```math
U=\frac1{\sqrt2}\begin{pmatrix}1&-i\\1&i\end{pmatrix}.
```

Both experiments present exactly $|+\rangle$ to the switch. The four intermediate and final pairs have probability $1/4$ each. Without a middle reading the final home probability for phase $z$ is $|z-i|^2/4$. The idle, sign and fair mixture of the two quarter turns therefore all give $1/2$. The two-dimensional signal has copied the whole ideal table by using a different joint distribution of the external controls. Counting those controls inside the rival would alter the dimension claim.

## 3. A detector can share the error

Even with $T=0$, let a fair sign $E$ control a phase $iE$. Give the calibration detector a fair bit $B$ with $\Pr(E=e,B=b)=(1+\rho eb)/4$ for $0\le\rho\le1$. Its fixed effect conditioned on $B$ tests $(iB|0\rangle+|1\rangle)/\sqrt2$. The signal at the gate is again the same independent pure $|+\rangle$. Calibration gives $(1/2,1/2,(1+\rho)/2)$, hence $L=\rho$ although $d_C=d_M=0$. The distance of the joint law of $E,B$ from its product of marginals is exactly $\rho/2$. At $\rho=1$ the ideal calibration and main answers coexist. The detector now contains a hidden route to the switch.

## 4. A quantitative replacement for independence

For each run type $j=C,M$, suppose the joint pre-gate state of controls and everything else that can affect the answer is within trace distance $\eta_j$ of the chosen product model $\sigma_j\otimes\tau_j$. Keep all subsequent operations fixed between actual and product descriptions. Any scored probability changes by at most $\eta_j$. Pull the readout back to an effect between zero and identity and use that the positive and negative parts of the state difference each have trace equal to the trace distance.

If only the third-gate probabilities differ from the nominal product reductions, and the idle, sign and intermediate read are trusted, then

```math
D_*=\max(0,L_{\rm actual}-2\eta_C-2T),\qquad
t_{\rm actual}\ \ge\ \max(0,g(D_*)-\eta_M),\qquad
g(d)=\frac{d\sqrt{4+d^2}-d^2}{8}.
```

The last inequality assumes the product rival satisfies all [small-device hypotheses](Quarter.md). Moving $`p_*`$ by $\eta_C$ changes $L$ by at most $2\eta_C$. The detector example attains that loss. The function $g$ increases for $d\ge0$ by its defining equation $d^2(1/4-g)=4g^2$. Each main event error changes by at most $\eta_M$, as does their maximum. If the other calibration rows also move by up to $\eta_C$, use $4\eta_C$ in place of $2\eta_C$. The two separate factor-two examples do not assert joint optimality of all losses.

The bound requires evidence for the distances. The seven original rows alone cannot provide it, as the two examples demonstrate. In particular the trial guarantees in [Reference](Reference.md) require their original common-model and conditional error premises, or a new calculation that budgets these losses.
