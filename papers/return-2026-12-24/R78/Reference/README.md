# When the meter swaps jobs

**R78 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [Thermal comparison](../Balance/README.md) · [Current](../Current/README.md) · [Lean](Reference.lean) · [Compiler](Lean-log.txt) · [Calculation](check.py) · [Results](results.txt)

If two microphones disagree, exchange their places. Does the difference stay with the sound or travel with the microphone? The same question exposes exactly where a calibration can fail in the [thermal probe](../Balance/README.md).

**The proposal uses a physical switch before the two imperfect sensors.** Each sensor measures the energy contribution in one run and the current contribution in another. Under that condition a pair of energy gaps of the same size gives a signed gain even if the two sensors distort amplitudes and phases differently, and even if the zero of energy changes between runs.

The numerical target for positive unit gain is **14, 10, 6**. The first two spectra predict the third. In a simulation an altered sensor changes the third value to **4.215**. A multiplier that travels with the current *before* the switch defeats every test here. This locates a remaining physical assumption.

## 1. The signal and the switch

Set the pointer gap and $\hbar$ to one. A source doublet has measured energies $m-1/2,m+1/2$. On it set the Hermitian involution $Z_\eta$ to have upper off-diagonal entry $`\eta\in\{1,i,-1,-i\}`$, lower entry $\bar\eta$ and zero diagonal. The quarter turn can be defined by conjugating $Z_1$ by the free evolution for a quarter period. This changes the coupling relative to fixed hardware. Rotating the notation for the entire experiment would leave every probability unchanged. Use $Z=I$ as the null setting.

Write $H$ for the measured Hamiltonian and $D=H+dI$ for the operator used by the response. The upper off-diagonal entries of the two terms of the [signed law](../../../measure-2026-12-24/R77/Covariance/README.md) are

```math
S=\left(\frac{Z_\eta D+DZ_\eta}{2}\right)_{lu}=\eta u,\qquad
J=\left(\frac{-i\lambda(Z_\eta D-DZ_\eta)}{2}\right)_{lu}=-i\eta y,
\qquad u=m+d,\quad y=\lambda/2 .
```

The second term is $\lambda/2$ times the corresponding Heisenberg derivative of $Z_\eta$ under $H$. Here the subscript $lu$ identifies lower row and upper column. Both entries vanish at the null.

Assume two accessible paths at this same transition frequency, one carrying $S$ and one carrying $J$. A switch interchanges them coherently before two stable real-linear maps $A,B:\mathbb C\to\mathbb C$. These maps can have different sensitivities to each quadrature. The paths recombine into **one** exchange amplitude, with an optional fixed reference $r$ at the same transition,

$$
V_{\to}(\eta)=r+A(S)+B(J),\qquad
V_{\gets}(\eta)=r+B(S)+A(J).
$$

For equal-energy paths the exchange matrix on path labels commutes with the bare energy. In the ideal model a switch with that matrix and no extra phase is sufficient. Each setting above specifies a fixed Hermitian interaction upon adding the reverse matrix element. The design assumes the two inputs can be routed with the same normalization, the switch preserves phase and the path identity leaves no record in the final state. Arbitrary real-linear phase sensitivities may require a fixed directional reference. The model does not derive these resources from equilibrium. If the source offers only its combined response, there may be no location to put this switch.

Use one or two disjoint doublets with the same gap. Set $V=\sum_j V_j|l_j\rangle\langle u_j|$ and take the generator on the source and pointer to be

```math
G=\begin{pmatrix} H & V^\dagger\\ V & H+I \end{pmatrix}.
```

The interaction commutes with the bare energy. As in [Balance](../Balance/README.md), prepare the pointer in its ground state and observe its excitation together with the arrival level. With independently known upper population $w_u>0$, at time $t$ on the branch $t|V_j|<\pi/2$, convert each forward probability to

$$
p_j=w_u\sin^2(t|V_j|),\qquad
L_j=[\arcsin\sqrt{p_j/w_u}]^2=t^2|V_j|^2 .
$$

All following sums use $L$, **after** that conversion. A Gibbs preparation gives the same forward to reverse ratio $e^{-\beta}$ at every setting where the rates are nonzero. The gain information resides in the separate probabilities.

## 2. Magnitude from a physical null

For either routing, the null gives $L_\varnothing=t^2|r|^2$. Opposite directions give

$$
N_\eta=\frac{L_\eta+L_{-\eta}}{2}-L_\varnothing=t^2|V_\eta-r|^2,\qquad
D_\eta=\frac{L_\eta-L_{-\eta}}{4}=t^2\mathrm{Re}[\bar r(V_\eta-r)] .
$$

If the reference is absent, $N_\eta=L_\eta$. Put $a=A(1), b=A(i), c=B(1), e=B(i)$. For $\eta=1,i$ the unreferenced amplitudes in the two routings are

| Routing | $1$ | $i$ |
|---|---|---|
| $\to$ | $au-ey$ | $bu+cy$ |
| $\gets$ | $cu-by$ | $eu+ay$ |

The cross term in the first row is the negative of the cross term in the second. Consequently

$$
T=\sum_{\text{both routings}}(N_1+N_i)=K(u^2+y^2),
\quad K=t^2(|a|^2+|b|^2+|c|^2+|e|^2).
$$

For a first experiment shift both levels by $s$ relative to a stationary spectator. Keep the offset $d$ fixed so $u=x+s$. This is a physical change to part of a spectrum. Adding a constant to every level would supply no observed clock shift. For $T_s=T(s)$ let

$$
K=\frac{T_{-1}+T_1-2T_0}{2},\qquad M=\frac{T_1-T_{-1}}4.
$$

For $K>0$ the recovered centre is $x=M/K$ and

$$
\boxed{\lambda^2=\frac{4(KT_0-M^2)}{K^2}},\qquad
T_2=3T_1-3T_0+T_{-1}.
$$

The unit-magnitude test is $4(KT_0-M^2)=K^2$. The fourth shift checks the parabola. The null matters because a constant error $K(z^2-y^2)$ in the total imitates $y^2\mapsto z^2$ at **every** shift. Without a reference the transformation $(B,\lambda)\mapsto(-B,-\lambda)$ preserves even the individual probabilities. The sign then remains free.

## 3. Signed gain from the same settings

Keep an unmeasured but stable coherent reference $r$ in both routings. For each take $C=D_1-iD_i$. Define the two complex sensitivities

$$
k=t^2(\mathrm{Re}(\bar r a)-i\mathrm{Re}(\bar r b)),\qquad
h=t^2(\mathrm{Re}(\bar r c)-i\mathrm{Re}(\bar r e)).
$$

The table gives $C_{\to}=ku-ihy$, $C_{\gets}=hu-iky$. Hence

$$
F_+=C_{\to}+C_{\gets}=(k+h)(u-iy),\qquad
F_-=C_{\to}-C_{\gets}=(k-h)(u+iy).
$$

If $u=x+s$, dividing $F_\pm(0)$ by $F_\pm(1)-F_\pm(0)$ gives $z_\pm=x\mp iy$. Either visible combination recovers a signed gain. If both are visible they must give conjugate answers. Both slopes vanish only if $k=h=0$. With no switch a doubled $\lambda$ and halved $B$ agree exactly. The switched rows force each sensitivity to be used twice, in different roles.

**A failure of the one-doublet scheme.** Take measured energies $(s-1/2,s+1/2,4)$ and let the interaction subtract $\mathrm{Tr}(H)/3$. Now $u=s/3-4/3$. Every one-doublet test of the shape and agreement of the two routes passes. The inferred gain for input $1$ is $3$. More generally a slope $g\ne0$ in $x+gs-iy$ factors out, leaving apparent gain $\lambda/g$. An independently measured energy shift alone cannot establish the response's choice of origin.

## 4. Two doublets eliminate an arbitrary common energy offset

Use four levels arranged as two doublets. At a given spectrum $s$ their means are $m_1(s),m_2(s)$ and $u_j(s)=m_j(s)+d(s)$. The function $d(s)$ may change arbitrarily. It must be common to the two lines at the same spectrum. Each line has its **own** fixed reference, phase convention and real-linear sensitivities. For each line take the visible $F_+$ or the conjugate of $F_-$ so $F_j(s)=k_j^\ast[u_j(s)-iy]$ with some constant nonzero coefficient $k_j^\ast$. Here the star labels the effective sensitivity. If a sensor acts real-linearly on the combined entry $S+J$ directly, the same formula follows from a single tone. Under that stronger condition the signed test needs no switch.

Compare to another spectrum $s'$ that changes $u_j$. The change is real and need not be known. For $\lambda\ne0$ form

```math
R_j(s;s')=\frac{F_j(s)}{F_j(s')-F_j(s)}
=\frac{u_j(s)-iy}{u_j(s')-u_j(s)},\qquad
q_j(s)=-\frac{\mathrm{Re}\,R_j}{\mathrm{Im}\,R_j}
=\frac{u_j(s)}{y}.
```

The first quotient removes the sensor. The second removes the unknown energy displacement. Subtraction now removes the remaining common origin,

$$
\boxed{Q(s)=q_2(s)-q_1(s)=\frac{2[m_2(s)-m_1(s)]}{\lambda}} .
$$

Distinct means therefore identify a unique nonzero signed gain within this model. At zero gain the ratios $R_j$ are real where defined. A missing line, a vanishing change, an uncontrolled phase flip or a different additive energy convention for each line falls outside this inference. Near-zero denominators make the inversion ill-conditioned. Absolute times cancel if stable between uses of a given line.

**Preassigned test.** Choose $m_1=s-5/2$, $m_2=5/2-s$ for $s=-1,0,1$. Use the first two spectra as each other's reference. Reserve $s=1$ for a prediction using $s'=0$. For any fixed nonzero gain the readings must obey

$$
5Q(-1)=7Q(0),\qquad 5Q(1)=3Q(0).
$$

At positive unit gain the three targets are $14,10,6$. A shared gain with [the frame and thermal comparison](../README.md) further requires $P Q(0)=20b$ and $10D[Q(0)^2+100]=32 Q(0)^3$ in that guide's notation and domain. A consistent change to the physical current before all instruments would still evade a comparison between them.

## 5. Tests against imperfect switching

Two weaker versions give diagnostics when some controls fail.

- If the switch sends the current to $A$ with a phase $p$ and the symmetric term to $B$ with phase $\bar p$, $|p|=1$, the switched tone becomes $\bar p h u-i p k y$. Real-linearity suffices since $D_1-iD_i$ carries a complex input phase multiplicatively. With a unit shift and both slopes nonzero, $z_\pm=x\mp ipy$. The distance $|z_+-z_-|$ still equals $|\lambda|$. An unknown $p=-1$ reverses the sign without a conjugacy error.
- If each whole tone $C_{\to},C_{\gets}$ instead has its own unknown constant nonzero multiplier, take the unit-shift ratio separately on each route. For $k,h\ne0$ the results are $z=x-iyh/k$ and $w=x-iyk/h$. Their product about the unknown centre satisfies $(z-x)(w-x)=-y^2$. If $\mathrm{Im}(z+w)\ne0$ this determines $x=\mathrm{Im}(zw)/\mathrm{Im}(z+w)$ and then the squared gain. These two extensions have separate hypotheses.

## 6. What the simulations test

[Python](check.py) exponentiates 800 six-state and 180 eight-state generators including repeat settings and rivals. It checks energy conservation, detailed balance and recovery from the forward joint probabilities. With $t=1/2$, upper-to-lower population ratio $1/2$, $d=1/4$, $m=s$ and gain one the first doublet gives the following probabilities at $s=0$.

| Route | $1$ | $i$ | $-1$ | $-i$ | Null |
|---|---:|---:|---:|---:|---:|
| Direct | .007281 | .033496 | .029086 | .004745 | .015922 |
| Swapped | .054958 | .072738 | .004933 | .014771 | .015922 |

The recovered $K$ is $0.516875$. Doubling the gain and halving sensor $B$ leaves all direct probabilities unchanged. Swapping exposes a maximum difference of $0.064051$ across the shifts. Increasing the current contribution on the swapped route alone by 25% still passes the fourth shift. It gives an inferred square of $1.278177$ and a conjugacy error of $0.021385$.

For the four-level experiment the [script](check.py) specifies the two sets of sensor coefficients, $d(s)=(1+s^2)/4$, $t=8/25$ and Gibbs ratio $4/5$. It changes the image of $1$ under the second line's $A$ by $0.1i$ in a rival at the reserved spectrum only. This changes $Q(1)$ from $6$ to $4.214677$. Independent 192-bit interval calculations use exact populations and permit an absolute error on **each** input probability. At $10^{-6}$ the inferred gain from $Q(0)$ differs from one by less than $0.008$. Even at $10^{-5}$ the predicted $Q(1)$ lies in $[5.47,6.53]$ and the altered reading in $[3.61,4.39]$. These are deterministic model bounds. No experimental observations or sampling guarantees enter them.

## 7. Where the switch must go

Suppose the current is multiplied by an unknown $h_0$ **before** the switch. The entire family of generators depends on $\lambda$ through $h_0\lambda$. For every real $c\ne0$ the transformation $(h_0,\lambda)\mapsto(h_0/c,c\lambda)$ gives the same generators at all settings. Equal generators imply identical evolution for any input, any measurement and any sequence of uses of these controls. Even perfect thermal data cannot distinguish the alternatives. A similar obstruction applies if only a combined signal with that multiplier is accessible.

A physical implementation would have to place the interchange ahead of the disputed conversion, or independently measure the current on its way into the switch. For the [moving clock](../Current/README.md) the candidate comparison is the time derivative of the separately counted link momentum. An independent measurement would also need to establish that the same current reaches this particular apparatus. The protocol supplies a test of that identification once the resources are specified. It supplies no evidence that nature makes them available or selects unit gain.

[Lean](Reference.lean) checks 32 algebraic statements including the cancellation on each real coordinate, the unit criterion, signed ratios, switch errors, changing energy origin and multiplier ambiguity. The physical construction and the interpretation of the measurements use the written argument. [Results](results.txt) are generated by running `python -B check.py` with NumPy, SciPy and python-flint.
