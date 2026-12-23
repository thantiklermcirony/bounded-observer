# A coherent write on a changing spatial cut

[Clock and gravity](README.md) · [Numerical checks](gate.py) · [Output](gate_results.txt) · [Uniform bounds](results.txt)

The object quantized here is a **register together with its allowed clock and metric configurations**. We use orthogonal configuration labels on a staggered spatial cut. The construction is reversible on the specified states. It does not provide canonical commutators for the wave, a continuum quantum metric or a microscopic Hamiltonian for the interactions. The distinct [autonomous clock result](../Clock/README.md) applies to the preceding release's dynamics.

## 1. Which states may interfere?

At one update the old cut passes through $L,S,R$. The new cut passes through $L,N,R$. Edge differences of $F$ obey (1) of [the calculation](README.md). Keep the exterior, the two side labels and the incoming wave configuration fixed. Allow the bottom clock value, bottom log scale and both incoming pointer labels to vary together. Write $d_-$ for the incoming free clock step and $d$ for the outgoing step. Keep the first station's two side clock values equal. For symbol $j$ use $f_j=j/(4J)$ and assign both carriers the fixed cost $E_j=d(f_j-f_j^2/2)$ and charge $f_j$. Equal base costs have been suppressed below.

The input and output bases for this sector are specified by

| Quantity | Old cut for word $j$ | New cut for word $k$ |
|---|---|---|
| Clock | $T_S=T_L-d_-(1-f_j)$ | $T_N=T_L+d(1-f_k)$ |
| Two carriers | $j,j$ | $k,k$ |
| Clock plus carrier cost per edge | $d_-/2+(d-d_-)(f_j-f_j^2/2)$ | $d/2$ |
| Clock plus carrier charge per edge | 1 | 1 |

The wave costs on each of the two sides may differ. For fixed exterior data, the two incoming clock and carrier contributions are equal to one another for each $j$. Hence both edges determine the same $F_S(j)$, which generally **changes** with $j$. The output similarly has a common $F_N$ independent of $k$. No additional excitation indexed by the symbol is omitted from these local constraints. A ready word has $j=0$. All words have distinct combined configurations.

For a finite set of launches and a finite horizon use the span of these allowed basis states and their reachable configurations. Branch labels in orthogonal registers can represent exact real values drawn from these finite tables. Uniform bounds hold for every input choice. They do not imply that a single finite Hilbert space stores every real number exactly. One can instead work separately at each classical input, or take the square-summable space over the labels with counting measure. This last representation has no asserted regularity under continuous coordinate shifts.

## 2. Isometry and locality

On the unforced block each basis state maps injectively. The wave inverse is given by the side midpoint and the opposite tangent divided by $-\rho$. Clock equation (2) is invertible in $T_S$. Equation (1) fixes the remaining old $F_S$ once that step and the two carrier values are known. This free update takes input word $j$ to output word $j$ with the clock and scale in the table. In particular the output block has a unique inverse, so outside basis configurations cannot collide with it.

Replace this permutation on the selected block by any unitary matrix $V$ from its input basis to its output basis. In particular choose the Fourier reader below with $x$ equal to the turn at the bottom wave vertex. The inverse can reconstruct this control from the output wave and side labels. Distinct blocks remain orthogonal. An isometry between the participating finite sectors can be completed to a unitary by completing bases with unused states. No additional copy of the old bottom configuration is left in a hidden register. Keeping an old which-word label would dephase a general superposition. The [small-sector test](gate_results.txt) checks that distinction.

This is a rule on cuts. Within a layer the side values are shared diagonal controls and individual bottom, top and carrier slots are distinct. Two preferred meetings can be identified by marker labels in the initial streams. The negative-direction stream starting at cell $(1,16)$ meets positive-direction streams starting at $(1,0)$ and $(1,-16)$ at $(9,8)$ and $(17,0)$ respectively, without wrap on the observation interval. Allow one write flag and one read flag, retained as reversible tags. Their common carrier base is included in (1). The program uses the area steps, calibrated local operations and the initial placement of these flags. There is no remote query to select a word.

Only the stated record observables have the causal dependence proved here. A general claim of local quantum dynamics for all observables would require controlling off-diagonal effects of shared side labels. Commutation of adjacent gates alone does not supply that result.

## 3. The second meeting

After the write the two carriers and the clock follow the unforced rule, with the recorded cost $E_j$ and charge held fixed on each carrier. At the second diamond use **only** the difference of the two incoming log-scale increments and the angle at its bottom as controls. The control is diagonal in the participating labels. The geometry values refer to one local diamond. Both readings can be combined at its common future, tick 18. Treat calibrated sensitivity to those increments as an apparatus assumption. In particular the decoder does not accept the first pointer value $j$ as an input.

Use two additional neutral $J$-state meters with degenerate word costs within the specified base, and a reversible lookup on retained bins with blank label cells. The deterministic lookup makes two copies of the inferred label or an invalid symbol. This is copying orthogonal outcomes. The two measured branches of the first word remain orthogonal through the second read. Conditional measurement error bounds may therefore be combined without assuming independent noise. These ideal internal controls have no separate microscopic implementation or switching-energy estimate.

## 4. Accuracy

Set $J=2^{16}$ and $m=J/8$. Let $A$ be any unitary preparing from the ready input the normalized coefficients $a_l$ of $(1+w+\cdots+w^{m-1})^8$, padded to length $J$. For a period $P$ set

```math
V(x)=Q\,\mathrm{diag}(e^{-2\pi i l x/P}) A,\qquad Q_{kl}=J^{-1/2}e^{2\pi i kl/J}.
```

This is the matrix on the **whole** constrained word sector. It does not require preparing coherent superpositions of uncompensated carrier charges. For each input $x$ at circular distance at least $\epsilon$ from an output bin, the geometric sum has modulus at most $1/\sin(\pi\epsilon/P)$. The coefficient vector before normalization has norm at least $m^8/\sqrt J$ by summing its entries. Thus the norm of the total bad component is at most

$$
T(P,\epsilon)=\frac{\sqrt J}{[m\sin(\pi\epsilon/P)]^8}.
$$

Use period 0.008 for the two angular readings and a centered period 0.0005 for the signed log contrast. The [calculation](check.py) checks ranges away from all wraps for the needed good outcomes. The combined probability of a bad classification or invalid outcome is at most

$$
[2T(0.008,10^{-5})+T(0.0005,5\cdot10^{-7})]^2<4\cdot10^{-18}.
$$

This is a mathematical design budget under the given ideal controls and exact configuration labels. The number says nothing about the likelihood of the theory being true. The [implementation check](gate.py) constructs a small constrained block with exact rational costs and a floating-point unitary. It also exercises the true-width Fourier weights without building a full $J$ by $J$ matrix.
