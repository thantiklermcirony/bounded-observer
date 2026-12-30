# Testing one spin at a time without a copy

**Daniel John Murray · Bounded Observer R434 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Detector](Gate.md) · [Cost of a universal interaction](Cost.md) · [Calculation](gate.py) · [Output](gate.txt)

The full swap need not be available. Suppose an observer can add a known static term to the unknown generator while leaving its other terms unchanged. If the proposal consists of fields and pairs, one test setting requires only field and pair additions involving one chosen spin, plus the detection and reference qubits. A single trial uses a fixed setting throughout.

## 1. Remove just what the proposal predicts would turn one axis

Take $n$ identified qubits and any finite spectator. The actual Hamiltonian $H$ is unrestricted. Write the fixed active proposal as $K$ and $D=H-K$. Draw $P$ uniformly from the $3n$ singleton Pauli axes. Set
$$
 K_\parallel=(K+PKP)/2,\qquad K_\perp=(K-PKP)/2,\qquad
 A_P=H-K_\perp=D+K_\parallel.
$$
The minus term cancels only the proposed terms anticommuting with $P$. No knowledge of the true coefficients is used. For example if $P=X_1$ and $K=Z_1 Z_2+0.3X_1+Y_2$, add $-Z_1 Z_2$.

Use [the detector](Gate.md) with $A=A_P$, $J=P$. The two sign sectors are equiprobable. Prepare the chosen spin in the selected eigenstate and every other factor of the original system in normalized identity. The reporter coupling $gZ_{\rm det}P$ is a pair term. The offset $-gsZ_{\rm det}$ is a field or a pair term with an explicit sign memory. The reference spins use fields. A selector that itself routes these settings would require an implementation in addition to the terms for a fixed setting. The required controls are specific to the candidate. [The obstruction](Cost.md) applies under a different condition on the interaction.

Since $[A_P,P]=[H-K,P]$, exact agreement in every informative setting forces $D$ to commute with the whole active algebra. Conversely every spectator-only $D$ gives zero red probability in every setting.

## 2. Uniform prediction guarantee

Let $\rho^2$ be the arithmetic mean of $\eta_P^2$ from [Gate, Section 2](Gate.md) over the $3n$ settings. Use a shared duration law independent of the random setting, including a common deterministic duration. Then
$$
 \rho^2 r(t)\le16\bar p(t)
$$
where the bar averages over settings. Let $\kappa$ be the spectral diameter of $K$ or any upper bound. Put
$$
 C_\kappa(z)=\sqrt{(2+(2g+\kappa)z)^2+(2gz)^2},\qquad
 F_m(T)=(m+\kappa|T|)C_\kappa(|T|/m)
$$
for a positive integer $m$. Then every active contraction obeys the prediction bound

```math
 \boxed{\quad r(t)\,\mathcal E(T)^2\le24n\,F_m(T)^2\,\bar p(t).\quad} \tag{1}
```

One can minimize the right side over $m$. Taking $m=\max(1,\lceil(2g+\kappa)|T|\rceil)$ already gives at most linear growth of the error itself with time. No bound on the true frequencies or spectator size enters.

### Proof

Let $Y_P,a_P,b_P$ be the approximant and the two norms from Gate, Section 3. Write $\gamma_s$ for evolution under $D$. The spectral diameter of $K_\parallel$ is at most $\kappa$, by centering $K$ then averaging two unitary conjugates. Since $K_\parallel$ commutes with $P$,

```math
 \|[D,Y_P]\|_2
 \le 2g(a_P+b_P)+\kappa a_P .
```

Integration and the two endpoint replacements give

```math
 \|\gamma_s(P)-P\|_2\le C_\kappa(|s|)\eta_P.
```

For $U=e^{isD}$ let $U_0$ be its trace projection onto spectator-only operators. Summing the squared commutator norms over singleton axes counts each active Pauli coefficient of support size $k$ with weight $8k$. For each occupied site two axes anticommute, and for a fixed axis the images of the anticommuting strings are orthogonal. Thus

```math
 8\|U-U_0\|_2^2\le\sum_P\|[U,P]\|_2^2\le3n C_\kappa(|s|)^2\rho^2 .
```

Every active contraction $X$ then satisfies

```math
 \|\gamma_s(X)-X\|_2\le 2\|U-U_0\|_2
 \le d(s)=\sqrt{3n/2}\, C_\kappa(|s|)\rho .
```

This first controls motion under the residual $D$, which can fail to commute with $K$.

To put $K$ back, set $V(s)=e^{isH}e^{-isD}$. Then $V'=i V\gamma_s(K)$. Centering $K$ gives $`\|\gamma_s(K)-K\|_2\le \kappa d(s)/2`$. Differentiate $V(s)e^{-isK}$ and integrate. Replacing both outside factors in $V(s)\gamma_s(X)V(s)^\dagger$ costs at most $`\kappa\int_0^{|s|}d(v)\,dv`$. The middle costs at most $d(s)$. The sum is at most $(1+\kappa|s|)d(s)$. Finally split the free prediction interval into $m$ pieces and telescope the actual and proposed maps, using the proposal on the input side of each replaced piece. That input remains active and is a contraction. The true evolution on the output side is a trace isometry. The bound is $m(1+\kappa|T|/m)d(T/m)$. Squaring and using the averaged detector inequality proves (1).

## 3. What this costs

For a pair proposal, preparing the sign sector and reading the detector require no many-spin parity. Setting the compensating field and pair terms can involve every neighbour of the tested spin. The preparation of a mixed spectator, freedom to add the specified terms, common scale $g$ and selection independent of inspection remain assumptions. A control that changes hidden terms alongside the proposed compensation could invalidate the comparison. The guarantee concerns the free evolution with the test disconnected. It gives no general control over a system that reacts differently to the presence of the meter than the additive Hamiltonian model allows.
